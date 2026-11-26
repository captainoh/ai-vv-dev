#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""문서 신선도(provenance staleness) 검사 — 근거가 바뀌었는데 문서가 안 고쳐진 경우를 짚는다.

각 .md 프런트매터의 `source:`(그 글의 근거가 된 코드·문서 경로)를 sha256 으로 해시해
기준선(baseline)과 비교한다. 근거가 바뀌면 그 문서를 STALE 로 표시한다.

  🔴 기계는 «바뀌었다» 까지만 말한다. 그래서 고쳐야 하는지는 AI·사람이 문맥을 읽어 정한다
     (SyRS SR-34 · SR-28 의 boundary 안). 설계는 [SDD_RM §4.2]<!--r317732756789-->.

  🔴 mtime 이 아니라 «내용» 해시를 쓴다 — git checkout 이 파일 시각을 전부 현재로 리셋하므로,
     브랜치를 한 번 오가면 모든 문서가 STALE 이 되어 경보가 통째로 무의미해진다.

  🔴 `source:` 를 안 적은 문서는 이 층에 «보이지 않는다» — 침묵은 「신선함」이 아니다.
     관계는 문맥이라 기계가 유도할 수 없어 AI 가 선언한다.

출처 — md_to_video/scripts/check_doc_staleness.py 에서 가져왔다 (2026-08-03).
  🟢 그쪽 사본은 같은 날 «삭제» 했고 지금은 유일본이다 — 다른 저장소는 이 경로를 직접 부른다.
  🔴 다시 복사하지 말 것. 두 벌이던 반나절 동안 «실제로» 갈라졌다(한쪽에 함수 정의가 빠져 NameError).
     경위·교훈: documents/Works/staleness_dedup/walkthrough.md

동작:
  --update : 현재 근거 해시를 기준선(<root>/documents/.doc_provenance.json)에 기록·갱신 · 고아 키를 걷는다
  (기본)   : 현재 해시를 기준선과 비교 → STALE/MISSING/UNTRACKED 보고. STALE 이나 MISSING 이 하나라도 있으면 exit 1 (UNTRACKED 만이면 0)
  --migrate-baseline : 기준선을 줄끝을 접은 값으로 옮기고 고아 키를 걷는다 — 문서 루트마다 한 번

  🔴 --update 를 hook 이나 CI 에 «자동으로» 걸지 않는다. 그 순간 이 층은 아무것도 못 본다
     (「거짓 신선」 — 문서를 안 고치고 기준선만 갱신하면 최신으로 보인다).

사용:
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root .            # 검사
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root . --update   # 기준선 생성·갱신
  python <ai_agent_skills>/scripts/check_doc_staleness.py --root . --json     # 기계 판독
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doc_scope import is_secret, iter_docs  # noqa: E402
import display_language as DL  # noqa: E402 — 화면 문장은 사전에서 꺼낸다

DEFAULT_SCAN = ["documents"]                          # 이 저장소는 문서 루트 하나다
DEFAULT_BASELINE = "documents/.doc_provenance.json"   # 🔴 .doccheck.json 과 자리가 다르다([SDD_RM §4.2]<!--r317732756789-->)


def frontmatter_lines(text: str) -> list[str] | None:
    """파일 선두의 `---`…`---` 블록 줄들을 반환(없으면 None).

    legacy 한글 머리글(`갱신:` 안에 콜론·백틱 등)이 섞여 있어 **전체 YAML 파싱은 취약**하다.
    그래서 블록만 떼어내고, 필요한 `source:` 키는 라인 단위로만 뽑는다(§parse_source).
    """
    if not text.startswith("---"):
        return None
    lines = text.splitlines()
    if lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i]
    return None


def parse_source(fm: list[str]) -> list[str]:
    """프런트매터 줄들에서 최상위 `source:` 값만 추출. 블록 리스트/인라인 리스트/단일 모두 지원."""
    out: list[str] = []
    i, n = 0, len(fm)
    while i < n:
        m = re.match(r"^source:\s*(.*)$", fm[i])  # 최상위 키(들여쓰기 없음)만
        if not m:
            i += 1
            continue
        inline = m.group(1).strip()
        if inline:  # `source: a` 또는 `source: [a, b]`
            if inline.startswith("[") and inline.endswith("]"):
                out += [s.strip().strip("'\"") for s in inline[1:-1].split(",") if s.strip()]
            else:
                out.append(inline.strip("'\""))
            i += 1
            continue
        # 블록 리스트: 뒤따르는 들여쓴 `- 경로` 줄들
        j = i + 1
        while j < n:
            lm = re.match(r"^\s+-\s*(.+)$", fm[j])
            if not lm:
                break
            out.append(lm.group(1).strip().strip("'\""))
            j += 1
        i = j
    return out


def parse_generated_by(fm: list[str]) -> str | None:
    """최상위 `generated_by:` 값 — 그 문서를 짓는 생성기 경로([체계 §5.5.3]<!--r378925760456-->). 없으면 None."""
    for line in fm:
        m = re.match(r"^generated_by:\s*(.+)$", line)
        if m:
            return m.group(1).strip().strip("'\"") or None
    return None


def _hash_order(base: Path):
    """폴더 해시의 파일 순서 — 운영체제와 무관한 키 (2026-10-28 · [DD-RM-06]<!--r317732756789-->).

    🔴 경로 객체 그대로 정렬하면 Windows 는 대소문자를 무시하고 macOS 는 가른다 —
       같은 폴더가 Mac 에서만 STALE 이었다(공개본 Mac 회차 실측 6건).
    🔴 키를 «Windows 의 순서» 에 맞춘다(상대경로 · 역슬래시 · 소문자) — 이미 쌓인 기준선을 다시 적지 않는다.
       대소문자만 다른 이름 둘이 있으면 원래 경로로 한 번 더 가른다(2차 키).
    """
    def key(p: Path) -> tuple[str, str]:
        rel = p.relative_to(base).as_posix()
        return rel.replace("/", "\\").lower(), rel
    return key


def _dir_files(path: Path) -> list[Path]:
    """폴더 근거로 셀 파일 — git 이 «무시하는» 것은 뺀다 (2026-10-27 · public_release 새 clone 재현).

    🔴 git 에 묻는다 — 추적 파일 + 아직 `git add` 하지 않은 새 파일(무시 대상은 빠진다).
       git 밖 캐시(`tests/.pytest_cache/`)를 세어 작업 저장소와 새 clone 의 해시가 갈렸다.
    🔴 순서는 `_hash_order` 가 정한다 — 운영체제가 달라도 같은 해시가 나온다.
    🔴 git 이 없거나 저장소 밖이면 종전대로 폴더를 훑는다.
    """
    try:
        r = subprocess.run(["git", "-C", str(path), "ls-files", "-co", "--exclude-standard", "-z"],
                           capture_output=True, check=False)
    except OSError:
        r = None
    if r is not None and r.returncode == 0:
        names = (x for x in r.stdout.decode("utf-8").split("\0") if x)
        return sorted((p for p in (path / x for x in names) if p.is_file()), key=_hash_order(path))
    return sorted((p for p in path.rglob("*") if p.is_file()), key=_hash_order(path))


def _fold_eol(data: bytes) -> bytes:
    """줄끝을 접은 바이트 — CRLF 를 LF 로. NUL 이 든 파일은 그대로다 (`Q-347` · 2026-11-07).

    🔴 같은 커밋도 `core.autocrlf` 로 받으면 바이트가 달라진다 — 줄끝만 다른 근거는 바뀐 것이 아니다.
       실측(2026-11-07): 같은 커밋의 새 clone 에서 거짓 STALE 67 · 42 쌍, 줄끝을 안 푸는 설정에서 195 · 55 쌍.
    🔴 홀로 있는 CR 은 안 건드린다 — git 이 그 파일을 바이너리로 치는 표지다.
    """
    return data if b"\0" in data else data.replace(b"\r\n", b"\n")


def _keep_bytes(data: bytes) -> bytes:
    """바이트 그대로 — 옛 해시를 낼 때 쓴다."""
    return data


def _sha256_of_dir(path: Path, fold=_fold_eol) -> str:
    """디렉토리의 «하위 전체» 를 결정적으로 합산한다.

    🔴 경로순 정렬이 없으면 실행마다 값이 달라진다 — 파일시스템 나열 순서는 보장되지 않는다.
    🔴 «상대경로» 를 함께 넣는다 — 내용만 넣으면 **파일 이름 변경**을 놓친다.
    🔴 `fold` 는 파일마다 건다 — 옛 해시를 낼 때만 바이트 그대로 준다.
    """
    h = hashlib.sha256()
    skip = {"__pycache__", ".git"}
    # 🔴 «검사기 자신의 산출물» 을 뺀다 (2026-08-16).
    #    기준선을 `documents/` 안에 쓰므로, `source: documents/` 인 문서는
    #    쓰는 순간 폴더 해시가 바뀌어 **방금 만든 기준선이 무효**가 된다 —
    #    --update 를 몇 번 돌려도 STALE 이 안 꺼진다(실측 triangle_game 4건).
    #    꺼지지 않는 경보는 곧 무시된다([체계 §5.6.3]<!--r384691331686-->).
    skip_names = {".doc_provenance.json", ".doc_warnings.json"}
    for f in _dir_files(path):
        if skip & set(f.parts) or f.name in skip_names:
            continue
        h.update(f.relative_to(path).as_posix().encode("utf-8"))
        h.update(b"\0")
        h.update(hashlib.sha256(fold(f.read_bytes())).digest())
        h.update(b"\n")
    return h.hexdigest()


IMMUTABLE_TYPES = {"decision", "analysis", "test_result", "report"}


def is_immutable(fm: list[str]) -> bool:
    """박제 문서인가 — 🔴 [체계 §5.2.2]<!--r724679467044--> 의 유도 규칙을 «그대로» 쓴다.

    박제는 «다시 읽고 고치지 않는» 문서다. STALE 이 떠도 할 일이 없어 «할 일 없는 경보» 가 된다.
    🔴 여기서 다른 기준을 세우면 같은 문서가 두 층에서 달리 판정된다 — 새 기준을 만들지 않는다.
       `plan`·`runbook` 은 문맥 의존이라 `status: closed` 로 가른다(체계가 정한 예외 그대로).
    """
    ty = st = ""
    for ln in fm:
        m = re.match(r"^type:\s*(\S+)", ln)
        if m:
            ty = m.group(1).strip("'\"")
        m = re.match(r"^status:\s*(.+)$", ln)
        if m:
            st = m.group(1).strip().strip("'\"")
    # 🔴 `status` 는 «목록» 일 수 있다 — `[closed, corrected]`([체계 §5.2.1]<!--r497268568364--> 축 4).
    #    등호로 비교하면 «침묵» 쪽으로 깨진다: 박제인데 추적 대상이 되어
    #    영영 STALE 로 뜨고, 그 소음이 진짜 STALE 을 덮는다.
    closed = "closed" in {v.strip() for v in st.strip("[]").split(",")}
    return ty in IMMUTABLE_TYPES or closed


def sha256_of(path: Path) -> str | None:
    """파일이면 내용 해시, **디렉토리면** 하위 전체의 합산 해시 — 줄끝을 접어 잰다.

    🔴 디렉토리를 지원하는 이유 — `skills/`·`profiles/` 처럼 **폴더 전체가 근거**인 경우가 흔하다.
       대표 파일 하나로 대신하면 **나머지가 바뀌어도 안 떠서** 「거짓 신선」과 구조가 같아진다.
    """
    if path.is_dir():
        return _sha256_of_dir(path)
    if not path.is_file():
        return None
    return hashlib.sha256(_fold_eol(path.read_bytes())).hexdigest()


def byte_sha256_of(path: Path) -> str | None:
    """옛 해시 — 바이트 그대로. 2026-11-07 전의 기준선 값이 이것이다."""
    if path.is_dir():
        return _sha256_of_dir(path, _keep_bytes)
    if not path.is_file():
        return None
    return hashlib.sha256(_keep_bytes(path.read_bytes())).hexdigest()


def _is_current(value: str | None, path: Path) -> bool:
    """기준선 값이 지금 근거와 맞나 — 정규화 값이나 바이트 값 가운데 하나와 같으면 맞다.

    🔴 옛 해시도 받는다 — 엔진은 따르는 저장소가 함께 쓴다. 안 받으면 코드가 들어가는 순간
       옮기기 전의 저장소에 거짓 STALE 이 뜬다. 바이트 값이 맞는 것은 옛 규칙 그대로라 거짓 신선이 안 생긴다.
    """
    return value == sha256_of(path) or value == byte_sha256_of(path)


def _may_move(value: str | None, path: Path) -> bool:
    """옮겨도 되는 항목인가 — 바이트 해시가 기준선과 같은 항목뿐이다.

    🔴 그 항목만 찍은 뒤 안 바뀐 것이 확인된다. 다른 것을 옮기면 STALE 이 꺼져 거짓 신선이 된다.
    """
    return value == byte_sha256_of(path)


ENTRYPOINT_DIR = re.compile(r"^entrypoint:\s*directory\s*$")


def sibling_folder(root: Path, src: str) -> str | None:
    """`entrypoint: directory` 를 선언한 진입 파일이면 그 짝 폴더(`<이름>/`)를 낸다 — [DD-RM-64]<!--r206470931883-->.

    🔴 나뉜 문서는 진입 파일 경로가 그대로라 그 파일을 건 선언이 «살아 있는 채» 아무것도 안 뜬다 —
       고치는 자리가 짝 폴더 안의 나뉜 파일이기 때문이다(SR-163).
    🔴 `entrypoint: file` 은 넓히지 않는다 — 자기 폴더 «전체» 의 진입점이라 넓히면 폴더 전부가 근거가 된다.
    """
    p = root / src
    if p.suffix != ".md" or not p.is_file():
        return None
    folder = p.with_suffix("")
    if not folder.is_dir():
        return None
    try:
        fm = frontmatter_lines(p.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, OSError):
        return None
    if not fm or not any(ENTRYPOINT_DIR.match(x) for x in fm):
        return None
    return src.replace("\\", "/")[:-3] + "/"


def with_sibling_folders(root: Path, doc: str, sources: list[str],
                         implied: set[tuple[str, str]] | None = None) -> list[str]:
    """근거 목록 끝에 짝 폴더를 덧붙인다 — 선언은 고쳐 쓰지 않고 «읽는 순간» 만 넓힌다.

    🔴 이미 적었으면 덧붙이지 않는다 · 근거를 건 문서가 그 폴더 «안» 이면 덧붙이지 않는다 —
       나뉜 파일이 자기 진입 파일을 걸면 자기를 고칠 때마다 자기가 뜬다.
    `implied` 를 주면 덧붙인 (문서, 폴더) 쌍을 거기 모은다 — 보고가 «덧붙인 근거» 임을 밝히는 재료다.
    """
    out = list(sources)
    listed = {s.replace("\\", "/").rstrip("/") for s in sources}
    for s in sources:
        folder = sibling_folder(root, s)
        if folder is None or folder.rstrip("/") in listed or doc.startswith(folder):
            continue
        out.append(folder)
        listed.add(folder.rstrip("/"))
        if implied is not None:
            implied.add((doc, folder))
    return out


def collect_source_docs(root: Path, scan_dirs: list[str],
                        implied: set[tuple[str, str]] | None = None,
                        generators: dict[str, str] | None = None) -> dict[str, list[str]]:
    """{문서 상대경로: [근거 상대경로, ...]} — `source:` 프런트매터가 있는 .md 만.

    🔴 검사 · 기준선 갱신(`run`) · 역조회(`who_uses`) 가 모두 이 목록을 받는다 —
       짝 폴더 덧붙이기를 여기 두어야 세 모드가 같은 근거를 본다([DD-RM-64]<!--r206470931883-->).
    `generators` 를 주면 생성물(`generated_by:`)의 {문서: 생성기} 를 채운다 — 보고가 처방을 가른다.
    """
    result: dict[str, list[str]] = {}
    for d in scan_dirs:
        base = root / d
        if not base.exists():
            continue
        # 🔴 비밀 등급 폴더는 뺀다(DD-RM-61) — 기준선 파일은 커밋되어 공개본에 실린다. 세면 비밀 문서의 경로가 그리로 간다.
        for md in iter_docs(base):
            try:
                fm = frontmatter_lines(md.read_text(encoding="utf-8"))
            except (UnicodeDecodeError, OSError):
                continue
            if not fm:
                continue
            if is_immutable(fm):          # 🔴 박제는 추적하지 않는다([체계 §5.2.2]<!--r724679467044-->)
                continue
            src = parse_source(fm)
            if not src:
                continue
            rel = md.relative_to(root).as_posix()
            result[rel] = with_sibling_folders(root, rel, src, implied)
            if generators is not None and (gen := parse_generated_by(fm)):
                generators[rel] = gen
    return result


def _strip_dot_slash(path: str) -> str:
    """앞의 `./` 만 되풀이해 벗긴다 — `.gitignore` · `.claude-plugin/` 의 점은 남긴다.

    🔴 `lstrip("./")` 를 쓰지 않는다 — 글자 «집합» 을 벗겨 `.doccheck.json` 이 `doccheck.json` 이 된다.
    """
    while path.startswith("./"):
        path = path[2:]
    return path


def _path_overlaps(target: str, source: str) -> bool:
    """역조회 맞춤 — 경로 «조각» 단위로 견준다 ([DD-RM-06]<!--r317732756789-->).

    같은 경로이거나, 한쪽이 다른 쪽 폴더 안일 때만 맞는다(양방향 — 폴더를 물으면 그 안 파일을 건 문서도 나온다).
    🔴 글자 포함으로 견주지 않는다 — `000_SyRS_ai_agent_skills/…` 를 물으면 `skills/` 를 건 문서가 떴다(2026-11-26).
    """
    a, b = target.rstrip("/"), source.rstrip("/")
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


def who_uses(root: Path, scan_dirs: list[str], targets: list[str]) -> int:
    """이 경로를 «근거로 선언한» 문서를 찾는다 — `source:` 의 역인덱스 (SR-36 · `doc-trace` 1단).

    🔴 기준선(.doc_provenance.json)이 아니라 «살아 있는 선언» 을 읽는다 —
       기준선은 마지막 --update 시점이라, 그 뒤에 생긴 선언이 빠진다.
    🔴 비어도 «관련 문서가 없다» 는 뜻이 «아니다» — `source:` 는 사람이 다는 것이라 빠진다.
       그래서 doc-trace 는 여기서 끝내지 않고 변경 계약·grep 으로 이어 간다.
    """
    docs = collect_source_docs(root, scan_dirs)
    norm = [_strip_dot_slash(t.replace("\\", "/")) for t in targets]
    total = 0
    for t, n in zip(targets, norm):
        hits = {d: [s for s in srcs if _path_overlaps(n, s)] for d, srcs in sorted(docs.items())}
        hits = {d: s for d, s in hits.items() if s}
        print()
        print(DL.t("staleness.who_uses_head", target=t))
        if not hits:
            print(DL.t("staleness.who_uses_none"))
            continue
        for d, s in hits.items():
            print(f"  {d}\n      ← {' · '.join(s)}")
        total += len(hits)
    print()
    print(DL.t("staleness.who_uses_total", total=total, docs=len(docs)))
    return 0


def changed_sources(root: Path) -> set[str] | None:
    """이번 변경(미커밋 · 추적 안 된 새 파일)이 바꾼 파일 — **`root` 기준** 상대경로.

    🔴 «내 것» 을 가르는 재료다 (2026-09-26 · [SDD_RM §4.2]<!--r317732756789-->).
       `--file` 의 «읽은 것만 찍는다» 가 «내 문서만» 으로 읽혀, 근거를 바꾼 세션이
       그 근거에 매달린 남의 문서를 판정하지 않고 남겼다(2회차 쓸이: 12 커밋 중 8).
    🔴 목록을 두 벌로 구하지 않는다 — 계약 엔진의 `changed_files()` 를 쓴다.
       그 목록은 저장소 꼭대기 기준이라, 하위 문서 루트(`--all-roots`)면 앞머리를 벗긴다.
    🔴 git 을 못 쓰면 `None` — 재료가 없을 때 틀린 표시를 달지 않는다.
    """
    try:
        from check_change_contract import _git, changed_files  # noqa: PLC0415
    except (ImportError, SystemExit):               # PyYAML 이 없으면 엔진이 SystemExit 을 낸다
        return None
    top = _git(root, "rev-parse", "--show-toplevel").strip()
    if not top:
        return None
    try:
        prefix = root.resolve().relative_to(Path(top).resolve()).as_posix()
    except ValueError:
        return None
    files = changed_files(Path(top).resolve(), None)
    if prefix in ("", "."):
        return set(files)
    head = prefix + "/"
    return {f[len(head):] for f in files if f.startswith(head)}


def _is_changed(src: str, changed: set[str]) -> bool:
    """그 근거가 이번 변경에 있나 — 폴더 근거면 «그 안의 파일» 이 있나."""
    s = src.rstrip("/")
    return s in changed or any(f.startswith(s + "/") for f in changed)


def load_baseline(path: Path) -> dict:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def _orphan_doc(root: Path, doc: str, scan_dirs: list[str]) -> bool:
    """이 문서 키가 고아인가 — 파일을 보고 정한다 (`Q-341` · `Q-363` · [DD-RM-06]<!--r317732756789-->).

    🔴 «추적 목록에 없다» 로 정하지 않는다 — `--scan` 을 좁히면 그 밖의 산 키까지 지운다.
    문서 파일이 없다 · 박제다 · `source:` 가 없다 · 비밀 등급이다.
    """
    p = root / doc
    if not p.is_file():
        return True
    for d in scan_dirs:
        head = d.replace("\\", "/").rstrip("/") + "/"
        if doc.startswith(head) and is_secret(doc[len(head):]):
            return True
    try:
        fm = frontmatter_lines(p.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, OSError):
        return False                      # 못 읽으면 고아라고 단정하지 않는다
    return not fm or is_immutable(fm) or not parse_source(fm)


def prune_orphans(root: Path, baseline: dict, scan_dirs: list[str]) -> tuple[int, int]:
    """기준선에서 추적하지 않는 키를 걷는다 — 걷은 (문서 키, 근거 키) 수를 낸다.

    🔴 **걷기는 찍기가 아니다** — 어떤 쌍도 신선해지지 않는다. 남은 항목의 값은 건드리지 않는다.
       다시 선언하면 `UNTRACKED` 로 뜨고 읽은 뒤 찍는다. 문서를 옮겨도 해시를 이어 주지 않는다.
    🔴 근거 키는 «짝 폴더 덧붙임» 까지 넣어 견준다 — 선언에 없어도 산 근거다.
    """
    docs_gone = sources_gone = 0
    for doc in list(baseline):
        if _orphan_doc(root, doc, scan_dirs):
            sources_gone += len(baseline.pop(doc) or {})
            docs_gone += 1
            continue
        fm = frontmatter_lines((root / doc).read_text(encoding="utf-8", errors="replace")) or []
        declared = set(with_sibling_folders(root, doc, parse_source(fm)))
        entry = baseline[doc]
        for src in [s for s in entry if s not in declared]:
            del entry[src]
            sources_gone += 1
    return docs_gone, sources_gone


def _pruned_note(docs_gone: int, sources_gone: int) -> str:
    return DL.t("staleness.pruned_note", docs=docs_gone, pairs=sources_gone) if docs_gone or sources_gone else ""


def _stale_count(root: Path, docs: dict[str, list[str]], baseline: dict) -> int:
    """STALE 쌍의 수 — 옮기기 앞뒤를 견준다. 판정은 검사와 같다."""
    n = 0
    for doc, sources in docs.items():
        entry = baseline.get(doc) or {}
        for s in dict.fromkeys(sources):       # 선언이 겹쳐도 한 쌍이다
            if s in entry and (root / s).exists() and not _is_current(entry[s], root / s):
                n += 1
    return n


def migrate_baseline(root: Path, scan_dirs: list[str], baseline_path: Path) -> int:
    """기준선을 줄끝을 접은 값으로 옮기고 고아 키를 걷는다 — 문서 루트마다 한 번 (`Q-347`).

    🔴 찍기가 아니다 — 바이트 해시가 기준선과 같은 항목만 고쳐 적는다. STALE 은 그대로 STALE 이다.
    🔴 앞뒤 STALE 수가 다르면 쓰지 않는다 — 거짓 신선을 커밋하지 않는다.
    🔴 CRLF 로 받은 작업 사본에서 돌린다 — LF 사본에서는 바이트 값이 안 맞아 «못 옮김» 으로 남는다
       (2026-07-25 위키 도구의 재발: Mac 에서 건너뛰어 Windows 에서 139 건).
    """
    docs = collect_source_docs(root, scan_dirs)
    old = load_baseline(baseline_path)
    new = {d: dict(v) for d, v in old.items()}
    before = _stale_count(root, docs, old)
    moved = same = stuck = 0
    for doc, sources in docs.items():
        entry = new.get(doc) or {}
        for s in dict.fromkeys(sources):       # 선언이 겹쳐도 한 쌍이다
            if s not in entry or not (root / s).exists():
                continue
            folded = sha256_of(root / s)
            if entry[s] == folded:
                same += 1
            elif _may_move(entry[s], root / s):
                entry[s] = folded
                moved += 1
            else:
                stuck += 1
    pruned = prune_orphans(root, new, scan_dirs)
    after = _stale_count(root, docs, new)
    print(DL.t("staleness.migrate_result", moved=moved, same=same, stuck=stuck,
               pruned=_pruned_note(*pruned), before=before, after=after))
    if before != after:
        print(DL.t("staleness.migrate_mismatch"))
        return 1
    if new == old:
        print(DL.t("staleness.migrate_nothing"))
        return 0
    baseline_path.write_bytes(json.dumps(new, ensure_ascii=False, indent=2).encode("utf-8"))
    where = baseline_path.relative_to(root).as_posix() if baseline_path.is_relative_to(root) else baseline_path
    print(DL.t("staleness.migrate_written", path=where))
    return 0


def run_all_roots(root: Path, scan_dirs: list[str], update: bool, as_json: bool,
                  migrate: bool = False) -> int:
    """흡수한 Unit 의 `documents/` 까지 «루트마다» 돈다 ([체계 §2.2]<!--r730113140384--> · 예정 42(b)).

    🔴 **기준선은 루트마다 갖는다.** `source:` 가 루트 상대이고, push-back 하면
       sub 기준선이 원 저장소로 따라가 **단독에서도 성립**한다.
       top 에 모으면 prefix 밖이라 실리지 않는다.

    🔴 `check_docs.py --all-roots` 와 대가가 다르다 — 그쪽은 경고 기준선이 루트마다
       갈려 **대조를 껐지만**, 여기는 파일이 자연히 갈리므로 대조를 유지한다.
       그래서 `check_all` 은 단계를 «더하지» 않고 2단계를 «바꾼다».

    🔴 루트 판정을 다시 구현하지 않는다 — `check_docs.find_doc_roots` 를 쓴다.
       두 벌이 되면 흡수·제거 때 갈라진다(Phase 85 가 `has_subtree` 에서 한 판단과 같다).
    """
    from check_docs import find_doc_roots           # noqa: PLC0415 — 순환 import 회피

    roots = find_doc_roots(root, scan_dirs[0] if scan_dirs else "documents")
    rc = 0
    for r in roots:
        if len(roots) > 1:
            print(f"\n---- {r.relative_to(root) if r != root else '.'} ----")
        if migrate:
            rc |= migrate_baseline(r, scan_dirs, r / DEFAULT_BASELINE)
        else:
            rc |= run(r, scan_dirs, r / DEFAULT_BASELINE, update, as_json)
    return rc


def resolve_in_root(root: Path, given: str) -> tuple[str | None, str]:
    """`--file` 을 «루트 상대» 문자열로 푼다. 반환은 (상대경로, 못 풀었을 때의 사유).

    🔴 루트 기준이 «먼저» 다 (Q-282 · 2026-09-26) — ◆ 안내문이 루트 기준 경로를 준다.
       종전에는 현재 폴더 기준으로만 풀어, 저장소 밖에서 안내대로 치면 오류 추적으로 죽었다.
    🔴 현재 폴더 기준은 «뒤» 로 남긴다 — 저장소 안에서 치던 명령은 두 기준이 같은 파일을 가리켜 결과가 같다.
    """
    p = Path(given)
    base = root.resolve()                  # 🔴 견주는 쪽도 풀어 둔다 — 짧은 이름·심볼릭 링크가 섞이면 relative_to 가 어긋난다
    for cand in ([p] if p.is_absolute() else [base / p, Path.cwd() / p]):
        cand = cand.resolve()
        if cand.is_file():
            try:
                return cand.relative_to(base).as_posix(), ""
            except ValueError:
                return None, DL.t("staleness.outside_root", path=cand)
    return None, DL.t("staleness.file_not_found", root_path=root / p, given=given)


def norm_source(given: str, known: set[str]) -> str:
    """`--source` 표기를 선언의 꼴로 맞춘다 — 역슬래시 · 앞의 `./` · 폴더 끝 `/` 의 있고 없음.

    🔴 경로를 «풀지» 않는다 — 선언이 이미 루트 기준 문자열이라 글자로 견준다. 맞출 것은 표기뿐이다.
    """
    s = _strip_dot_slash(given.replace("\\", "/"))
    for alt in (s, s.rstrip("/") + "/", s.rstrip("/")):
        if alt in known:
            return alt
    return s


def run(root: Path, scan_dirs: list[str], baseline_path: Path, update: bool,
        as_json: bool, only: str | None = None,
        only_sources: list[str] | None = None) -> int:
    implied: set[tuple[str, str]] = set()
    generators: dict[str, str] = {}
    docs = collect_source_docs(root, scan_dirs, implied, generators)

    # 🔴 «부분» 모드 — 그 문서 하나만 본다 (Q-126 · 294차).
    #    두 세션이 돌면 «남의 문서에 검토 도장을 찍는» 형태가 된다. 읽은 것만 찍게 한다.
    #    🔴 경고 기준선(.doc_warnings.json)에는 이 모드가 «없다» — 그쪽은 «총계» 라
    #       한 파일로는 판정 자체가 성립하지 않는다(`check_docs.py` 의 --file 주석).
    if only:
        rel, why = resolve_in_root(root, only)
        if rel is None:
            print(DL.t("staleness.file_why", why=why))
            return 2
        if rel not in docs:
            print(DL.t("staleness.file_not_tracked", path=rel))
            print(DL.t("staleness.file_not_tracked_hint"))
            return 2
        docs = {rel: docs[rel]}

        # 🔴 «맞지 않는 근거» 를 조용히 넘기지 않는다 (Q-219).
        #    빈 채로 지나가면 「찍었다」고 읽히는데 아무것도 안 찍힌다.
        if only_sources:
            known = set(docs[rel])
            only_sources = [norm_source(x, known) for x in only_sources]
            unknown = [x for x in only_sources if x not in known]
            if unknown:
                print(DL.t("staleness.source_not_declared", sources=", ".join(unknown)))
                print(DL.t("staleness.source_declared", doc=rel, sources=", ".join(sorted(known))))
                return 2

    baseline = load_baseline(baseline_path)

    if update:
        # 🔴 부분 모드면 «기존 기준선을 읽어» 그 문서만 갈아 끼운다.
        #    새로 쓰면 남의 문서 41건이 통째로 날아간다(V2 가 그것을 지킨다).
        snapshot: dict[str, dict[str, str | None]] = (
            dict(load_baseline(baseline_path)) if only else {})
        stamped: list[tuple[str, str]] = []
        for doc, sources in sorted(docs.items()):
            # 🔴 «근거» 단위로 갈아 끼운다 (2026-09-08 · Q-219 · Phase 90).
            #    종전에는 그 문서의 근거를 «통째로» 다시 썼다 — 읽은 것은 문서인데
            #    찍히는 것은 근거라 한 칸이 어긋났고, 근거 둘이 함께 바뀐 문서에서
            #    «읽지 않은 근거까지» 신선해졌다([SR-34] 의 검증 칸을 깬다).
            #    안 바뀐 근거는 해시가 같아 흔적이 없어 오래 안 보였다.
            picked = [x for x in sources if x in only_sources] if only_sources else sources
            base = dict(snapshot.get(doc) or {}) if only_sources else {}
            for x in picked:
                base[x] = sha256_of(root / x)
                stamped.append((doc, x))
            snapshot[doc] = base
        # 🔴 고아 키를 함께 걷는다 — 부분 갱신이 다른 문서의 «죽은 키» 만 지운다. 찍는 것은 그 문서뿐이다.
        pruned = prune_orphans(root, snapshot, scan_dirs)
        baseline_path.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        #    CRLF 로 기록한 기준선은 checkout 뒤 해시가 어긋나 «거짓 STALE» 이 된다.
        #    경위: documents/Works/crlf_write_fix/walkthrough.md
        snap = json.dumps(snapshot, ensure_ascii=False, indent=2)
        baseline_path.write_bytes(snap.encode("utf-8"))
        n_docs = len(snapshot)
        n_src = sum(len(v) for v in snapshot.values())
        where = baseline_path.relative_to(root).as_posix()
        if only:
            print(DL.t("staleness.update_partial", docs=n_docs, sources=n_src, changed=len(docs),
                       pruned=_pruned_note(*pruned), path=where))
        else:
            print(DL.t("staleness.update_full", docs=n_docs, sources=n_src,
                       pruned=_pruned_note(*pruned), path=where))
        if only:
            _report_stamped(root, baseline, stamped, bool(only_sources))
        return 0

    findings = {"ok": [], "stale": [], "missing": [], "untracked": []}
    for doc, sources in sorted(docs.items()):
        base_doc = baseline.get(doc, {})
        for s in sources:
            cur = sha256_of(root / s)
            if cur is None:
                findings["missing"].append((doc, s))
            elif doc not in baseline or s not in base_doc:
                findings["untracked"].append((doc, s))
            elif base_doc.get(s) != cur and not _is_current(base_doc.get(s), root / s):
                findings["stale"].append((doc, s))
            else:
                findings["ok"].append((doc, s))

    # «내 것» — 이번 변경이 근거를 바꾼 STALE 쌍 (2026-09-26). 판정·종료 코드는 그대로다.
    #  🔴 STALE 이 없으면 git 을 부르지 않는다 — 조용한 날에 값을 치르지 않는다.
    if findings["stale"]:
        changed = changed_sources(root)
        if changed is not None:
            findings["stale_changed"] = [(d, s) for d, s in findings["stale"]
                                         if _is_changed(s, changed)]

    # 덧붙인 근거 — 사람이 적지 않은 경로가 뜨면 «어디서 왔나» 를 묻게 된다([DD-RM-64]<!--r206470931883-->).
    #  🔴 없으면 키를 두지 않는다 — 종전 JSON 을 읽는 쪽이 그대로 산다.
    if implied:
        findings["implied"] = sorted(implied)

    # 생성물 — 읽고 판정할 문서가 아니라 «다시 지을» 문서다 (2026-10-31 · Q-343 · [체계 §5.5.3]<!--r378925760456-->).
    #  🔴 검사기는 생성기를 돌리지 않는다 — 알리기만 한다. 판정 · 종료 코드는 그대로다.
    #  🔴 없으면 키를 두지 않는다 — 종전 JSON 을 읽는 쪽이 그대로 산다.
    regen = sorted({(d, generators[d]) for d, _ in findings["stale"] if d in generators})
    if regen:
        findings["regenerate"] = [list(x) for x in regen]

    if as_json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
    else:
        _print_report(findings)

    return 1 if (findings["stale"] or findings["missing"]) else 0


def stamp_all_users(root: Path, scan_dirs: list[str], baseline_path: Path,
                    sources: list[str], update: bool) -> int:
    """근거 하나로 모아 찍기 — 그 근거를 둔 문서 «전부» 의 (문서 · 그 근거) 쌍 ([SDD_RM §4.2]<!--r317732756789--> · Q-365).

    🔴 `--update` 없이는 찍지 않는다 — 찍을 쌍과 문서마다 «다른 근거도 바뀌었나» 를 보이기만 한다.
       읽었는지는 기계가 알 수 없다 — 대상을 보이는 데까지가 기계의 몫이다.
    🔴 그 근거 «하나» 의 쌍만 찍는다 — 같은 문서에서 함께 바뀐 다른 근거는 STALE 로 남는다([SR-34]).
    🔴 상한을 두지 않는다 — 실제 사례가 49쌍 · 72쌍이었다. 찍은 쌍은 다 나열한다.
    🔴 생성물은 찍지 않는다 — «다시 지어라» 로 거른다. «주석만의 변경» 을 스스로 거르지 않는다.
    """
    generators: dict[str, str] = {}
    docs = collect_source_docs(root, scan_dirs, set(), generators)
    baseline = load_baseline(baseline_path)
    pairs: list[tuple[str, str]] = []
    regen: list[tuple[str, str]] = []
    unmatched: list[str] = []
    for want in sources:
        hit = False
        for doc, srcs in sorted(docs.items()):
            key = norm_source(want, set(srcs))
            if key not in srcs:
                continue
            hit = True
            (regen if doc in generators else pairs).append((doc, key))
        if not hit:
            unmatched.append(want)
    if unmatched:
        # 🔴 조용히 넘기지 않는다 — 빈 채로 지나가면 「찍었다」고 읽힌다(Q-219 와 같은 까닭).
        print(DL.t("staleness.all_users_unmatched", sources=", ".join(unmatched)))
        print(DL.t("staleness.all_users_unmatched_hint"))
        return 2
    if not update:
        print(DL.t("staleness.all_users_preview", count=len(pairs)))
        for doc, key in pairs:
            others = [s for s in docs[doc] if s != key and _stale_pair(root, baseline, doc, s)]
            print(DL.t("staleness.preview_row_others", doc=doc, key=key, others=", ".join(others))
                  if others else f"  {doc} ← {key}")
        for doc, gen in sorted({(d, generators[d]) for d, _ in regen}):
            print(DL.t("staleness.preview_generated", generator=gen, doc=doc))
        return 0
    snapshot: dict[str, dict[str, str | None]] = dict(load_baseline(baseline_path))
    for doc, key in pairs:
        base = dict(snapshot.get(doc) or {})
        base[key] = sha256_of(root / key)
        snapshot[doc] = base
    pruned = prune_orphans(root, snapshot, scan_dirs)
    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    # 🔴 write_bytes 다 — `run` 과 같은 까닭(CRLF 로 쓰면 거짓 STALE).
    baseline_path.write_bytes(json.dumps(snapshot, ensure_ascii=False, indent=2).encode("utf-8"))
    print(DL.t("staleness.all_users_stamped", count=len(pairs), pruned=_pruned_note(*pruned),
               path=baseline_path.relative_to(root).as_posix()))
    _report_stamped(root, baseline, pairs, True)
    for doc, gen in sorted({(d, generators[d]) for d, _ in regen}):
        print(DL.t("staleness.stamped_generated", generator=gen, doc=doc))
    return 0


def _stale_pair(root: Path, baseline: dict, doc: str, src: str) -> bool:
    """그 쌍이 지금 STALE 인가 — 검사 본체와 같은 판정이다."""
    base_doc = baseline.get(doc, {})
    if src not in base_doc:
        return False
    cur = sha256_of(root / src)
    return cur is not None and base_doc.get(src) != cur and not _is_current(base_doc.get(src), root / src)


def _report_stamped(root: Path, baseline: dict, stamped: list[tuple[str, str]],
                    narrowed: bool) -> None:
    """무엇을 «실제로» 찍었는지 밝힌다 — 안 밝히면 되돌릴 것을 못 고른다 (Q-219).

    🔴 막지 «않는다» — 막으면 이 절차를 따르던 자리가 그 자리에서 선다([SR-27]).
       늘 뜨는 줄(찍은 것)과 «물릴 때만» 뜨는 줄(함께 찍힘)을 갈라 둔다.
    """
    changed = [(d, x) for d, x in stamped
               if not _is_current((baseline.get(d) or {}).get(x), root / x)]
    for doc, src in stamped:
        mark = "*" if (doc, src) in changed else " "
        print(f"   {mark} {doc}  ←  {src}")
    if not narrowed and len(changed) > 1:
        print(DL.t("staleness.stamped_many", count=len(changed)))
        print(DL.t("staleness.stamped_many_hint"))


def _print_report(f: dict) -> None:
    if not any(f.values()):
        print(DL.t("staleness.no_docs"))
        return
    print(DL.t("staleness.summary", ok=len(f["ok"]), stale=len(f["stale"]),
               missing=len(f["missing"]), untracked=len(f["untracked"])))
    mine = set(f.get("stale_changed") or [])
    implied = {tuple(x) for x in f.get("implied") or []}

    def why(doc: str, s: str) -> str:
        return DL.t("staleness.implied_note", doc=s[:-1]) if (doc, s) in implied else ""

    if mine:
        # 🔴 «내 것» 을 먼저 말한다 — 남의 것과 섞이면 제 것이 안 보였다(2026-09-26).
        print(DL.t("staleness.mine", count=len(mine)))
    regen = {d: g for d, g in f.get("regenerate") or []}
    if regen:
        # 🔴 생성물을 따로 말한다 — «재검토 후 찍어라» 를 따르면 다시 짓지 않고 찍는 거짓 신선이 된다(Q-343).
        print(DL.t("staleness.regen", count=len(regen)))
        for gen in sorted(set(regen.values())):
            made = " · ".join(d for d, g in sorted(regen.items()) if g == gen)
            print(DL.t("staleness.regen_row", generator=gen, docs=made))
    for doc, s in f["stale"]:
        tag = DL.t("staleness.tag_mine") if (doc, s) in mine else DL.t("staleness.tag_changed")
        hint = (DL.t("staleness.hint_regen", generator=regen[doc], doc=doc)
                if doc in regen else DL.t("staleness.hint_review", doc=doc, source=s))
        print(DL.t("staleness.stale_row", doc=doc, tag=tag, source=s, why=why(doc, s), hint=hint))
    for doc, s in f["missing"]:
        print(DL.t("staleness.missing_row", doc=doc, source=s))
    for doc, s in f["untracked"]:
        print(DL.t("staleness.untracked_row", doc=doc, source=s, why=why(doc, s)))
    if f["stale"]:
        # STALE 이 있을 때만 낸다 — 평소에 내면 곧 무시된다([체계 §5.6.3]<!--r384691331686-->).
        # 개별 줄마다가 아니라 블록 한 번인 이유도 같다.
        print()
        print(DL.t("staleness.look_two"))
        print(DL.t("staleness.look_repeat"))
        print(DL.t("staleness.look_wrong"))


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("staleness.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("staleness.help.root"))
    ap.add_argument("--scan", nargs="*", default=DEFAULT_SCAN, help=DL.t("staleness.help.scan", default_scan=DEFAULT_SCAN))
    ap.add_argument("--baseline", default=None, help=DL.t("staleness.help.baseline", default_baseline=DEFAULT_BASELINE))
    ap.add_argument("--update", action="store_true",
                    help=DL.t("staleness.help.update"))
    ap.add_argument("--migrate-baseline", action="store_true",
                    help=DL.t("staleness.help.migrate_baseline"))
    ap.add_argument("--json", action="store_true", help=DL.t("staleness.help.json"))
    ap.add_argument("--source", metavar=DL.t("staleness.help.metavar_path"), action="append",
                    help=DL.t("staleness.help.source"))
    ap.add_argument("--all-users", action="store_true", dest="all_users",
                    help=DL.t("staleness.help.all_users"))
    ap.add_argument("--file", metavar=DL.t("staleness.help.metavar_path"),
                    help=DL.t("staleness.help.file"))
    ap.add_argument("--all-roots", action="store_true",
                    help=DL.t("staleness.help.all_roots"))
    ap.add_argument("--who-uses", nargs="+", metavar=DL.t("staleness.help.metavar_path"),
                    help=DL.t("staleness.help.who_uses"))
    args = ap.parse_args()

    root = Path(args.root).resolve()
    DL.bind(root)
    # 🔴 섞지 않는다 — 옮기기는 찍기가 아니다. 찍기와 한 번에 돌리면 무엇을 찍었나를 못 읽는다.
    if args.migrate_baseline and (args.update or args.file or args.source):
        print(DL.t("staleness.migrate_mixed"))
        return 2
    # 🔴 `--source` 는 모아 찍기(`--all-users`) 밖의 어느 모드든 `--file` 과 함께다 (2026-11-12 `W4` · [DD-RM-06]<!--r317732756789-->) —
    #    종전에는 이 거절이 `--who-uses` · `--all-roots` 갈래 «뒤» 에 있어 그 값을 버렸고,
    #    `--all-roots --update` 와 섞이면 모든 루트를 찍었다(거짓 신선).
    # 🔴 모아 찍기는 `--source` 와만 — `--file` · `--all-roots` · 옮기기와 섞지 않는다 (Q-365 · [DD-RM-06]<!--r317732756789-->).
    if args.all_users:
        if not args.source or args.file or args.all_roots or args.who_uses:
            print(DL.t("staleness.all_users_mixed"))
            return 2
        baseline_path = Path(args.baseline) if args.baseline else (root / DEFAULT_BASELINE)
        return stamp_all_users(root, args.scan, baseline_path, args.source, args.update)
    if args.source and not args.file:
        print(DL.t("staleness.source_needs_file"))
        return 2
    if args.who_uses:
        return who_uses(root, args.scan, args.who_uses)
    if args.all_roots:
        # 🔴 `--baseline` 과 섞지 않는다 — 루트마다 갖는 것이 이 모드의 뜻이다.
        if args.baseline:
            print(DL.t("staleness.all_roots_baseline"))
            return 2
        if args.file:
            # 🔴 섞지 않는다 — 부분 갱신은 «어느 기준선» 인지가 정해져야 한다.
            print(DL.t("staleness.all_roots_file"))
            return 2
        return run_all_roots(root, args.scan, args.update, args.json, args.migrate_baseline)
    baseline_path = Path(args.baseline) if args.baseline else (root / DEFAULT_BASELINE)
    if args.migrate_baseline:
        return migrate_baseline(root, args.scan, baseline_path)
    return run(root, args.scan, baseline_path, args.update, args.json,
               args.file, args.source)


if __name__ == "__main__":
    raise SystemExit(main())
