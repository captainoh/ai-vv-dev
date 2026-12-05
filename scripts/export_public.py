#!/usr/bin/env python
"""공개본 내보내기 — 작업 저장소의 사본을 떠서 정리하고 공개용 원격에 올린다.

설계: documents/SDD/010_SDD_deploy.md — [DD-TM-07]<!--r284570143940--> 내보내기 · [DD-TM-08]<!--r461320478885--> 공개 전 검토
경위: documents/Implementation/deploy/public_export/feature_plan.md

🔴 작업 저장소는 건드리지 않는다(SR-147) — 사본을 떠서 그 사본만 고친다.
🔴 정리 규칙의 값(주소 · 경로)은 장치 설정에만 둔다 — 값 자체가 개인 정보다.

하는 것: [SDD_deploy §14.1]<!--r505962367531--> 의 1 ~ 8 — 사본 · 정리 · 대응표 · 관문 넷 · 공개 전 검토 · 이어짐 · 보내기 · 걷기.
출력에만 남기지 않는다([DD-TM-09]<!--r476096065390-->) — 보낸 기록 표 · 규칙 사본 · 정리 전 지문 견주기 · 끝의 걷기.
1겹 검증(`--verify`)은 스테이징 원격이 선 뒤 Phase 6 이 채운다.

사용
  python scripts/export_public.py                                          # 관문까지 — 보내지 않는다 · 출력은 out_root 아래 회차 폴더(첫 줄)
  python scripts/export_public.py --no-self                                # 공개본 자체 관문을 건너뛴다(빠르다 · 보내지 못한다)
  python scripts/export_public.py --keep                                   # 규칙 파일 · 기준 사본을 출력에 남긴다(진단할 때만)
  python scripts/export_public.py --clean <출력> [<출력> …]                 # 출력에만 있는 것을 옮긴 뒤 지운다([DD-TM-10]<!--r500991567046-->)
  python scripts/export_public.py --out <폴더> --repo <작업 저장소> --config <local.config.yaml>   # 자리를 직접 준다
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

sys.path.insert(0, str(Path(__file__).resolve().parent))
from doc_scope import SECRET_DIR, read_policy  # noqa: E402
import display_language as DL  # noqa: E402

HERE = Path(__file__).resolve().parent
DOCS = "documents"                 # 문서 루트 — 비밀 등급 폴더는 그 아래 `secret/<등급>/` 이다
COPY_DIR = "copy"                  # 출력 폴더 안의 사본 자리
WORK_DIR = "work"                  # 출력 폴더 안의 규칙 파일 자리 — 저장소에 들지 않는다
COMMIT_MAP = "commit_map.tsv"      # 대응표 — 열 둘(옛 SHA · 새 SHA)
EXCLUDED_ANCHORS = "excluded_anchors.txt"   # 뺀 문서의 닻 번호 — 한 줄에 하나([SDD_deploy §14.3]<!--r308453377920--> · SR-184)
REF = "main"                       # 내보내는 ref 는 하나다([SDD_deploy §14.1]<!--r505962367531--> 의 1)
ZERO = "0" * 40                    # 정리 도구가 «지운 커밋» 에 적는 값
# 출력 «밖» 에 남기는 자리([DD-TM-09]<!--r476096065390-->) — 출력은 언제 지워도 잃는 것이 없어야 한다
PUSH_LOG = f"{DOCS}/{SECRET_DIR}/level_2/public_export/pushes.tsv"   # 보낸 기록 표 — «커밋 · 안 냄»
RULES_COPY_DIR = f"{DOCS}/{SECRET_DIR}/level_1/public_export"        # 보낸 판의 규칙 사본 — «커밋 안 함» · 이 장치에만
COMMIT_MAPS_DIR = f"{DOCS}/{SECRET_DIR}/level_2/public_export/commit_maps"   # 보내지 않은 판의 대응([DD-TM-10]<!--r500991567046-->)


@dataclass
class Rules:
    """정리 규칙 — 장치 설정 `public_export:` 구역에서 온다([SDD_deploy §14.2]<!--r142470163266-->)."""
    noreply: str                                    # 작성자 · 커미터 주소가 될 GitHub noreply
    emails: list[str] = field(default_factory=list)  # 실제 주소 — 메일 대응의 대상
    replace: list[tuple[str, str]] = field(default_factory=list)  # (정규식, 바꿀 글) — 대소문자 무시
    name: str | None = None                         # 작성자 · 커미터 이름 — 주면 하나로 모은다
    remote: str | None = None                       # 공개용 원격 — 이어짐 확인과 보내기에 쓴다
    gitleaks: str | None = None                     # 비밀값 검사기 실행 파일 — 없으면 그 관문이 멈춘다
    out_root: str | None = None                     # 출력의 기본 자리(절대경로) — 없으면 --out 이 있어야 한다


@dataclass
class Gate:
    """관문 하나의 결과 — 하나라도 ok 가 아니면 아무것도 보내지 않는다([SDD_deploy §14.5]<!--r278285981390-->)."""
    name: str
    ok: bool
    detail: str = ""


@dataclass
class Export:
    """한 번 내보낸 결과."""
    copy: Path                                      # 정리한 사본(작업 트리 있음)
    commit_map: Path                                # 대응표 파일
    excluded: list[str] = field(default_factory=list)  # 이력에서 뺀 경로(지난 경로 포함)
    excluded_anchors: Path | None = None            # 뺀 문서의 닻 번호 목록 파일 — 뺄 것이 없어도 빈 파일로 있다


def _write(path: Path, text: str) -> None:
    """LF 그대로 쓴다 — `write_text` 는 Windows 에서 CRLF 로 바꾼다(tests/test_eol_write.py)."""
    path.write_bytes(text.encode("utf-8"))


def _git(*args: str, cwd: Path) -> str:
    return subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=str(cwd), check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout


def load_rules(config: Path) -> Rules:
    """장치 설정(`local.config.yaml` · git 밖)의 `public_export:` 구역을 읽는다.

    replace 는 `[정규식, 바꿀 글]` 쌍의 목록이다 — 대소문자 무시 · 구분자는 `[\\\\/]+` 로 쓴다.
    """
    import yaml
    data = yaml.safe_load(config.read_text(encoding="utf-8")) or {}
    sec = data.get("public_export") or {}
    if not sec.get("noreply"):
        raise SystemExit(DL.t("export.no_noreply", config=config))
    return Rules(noreply=sec["noreply"], emails=list(sec.get("emails") or []),
                 replace=[(str(a), str(b)) for a, b in (sec.get("replace") or [])],
                 name=sec.get("name") or None, remote=sec.get("remote") or None,
                 gitleaks=sec.get("gitleaks") or None, out_root=sec.get("out_root") or None)


# ── 뺄 경로 — «안 냄» 등급과 그 파일들의 지난 경로 ([SDD_deploy §14.2]<!--r142470163266-->) ──────────
def _grade_of(path: str) -> str | None:
    """`documents/secret/<등급>/…` 이면 등급, 아니면 None — 정책 문서(`secret/` 바로 아래 파일)는 None."""
    parts = PurePosixPath(path).parts
    if len(parts) >= 4 and parts[0] == DOCS and parts[1] == SECRET_DIR:
        return parts[2]
    return None


def excluded_paths(copy: Path) -> list[str]:
    """이력 전체에서 뺄 경로 — «안 냄» 등급 폴더 · 그 아래 파일 · 그 파일들이 거쳐 온 경로.

    🔴 정책은 «사본 끝» 의 것을 읽는다 — 공개본이 그 판으로 나간다.
    🔴 표에 없는 등급은 «안 냄» 이다 — 틀리면 덜 퍼지는 쪽(DD-DS-31).
    🔴 끝에서 지운 파일도 센다 — 이력 «전체» 의 경로를 훑으므로 옛 커밋에만 있는 비밀 문서도 빠진다.
    """
    policy = read_policy(copy / DOCS)
    names = _git("log", REF, "--name-only", "--format=", cwd=copy).split("\n")
    hidden = sorted({n for n in names if n and (g := _grade_of(n)) is not None
                     and not (policy.get(g) and policy[g].export)})
    out = {f"{DOCS}/{SECRET_DIR}/{_grade_of(n)}/" for n in hidden}
    for n in hidden:
        # 등급 폴더로 옮기기 «전» 의 판은 옛 커밋에 옛 경로로 남는다 — 그 경로까지 뺀다.
        out |= {p for p in _git("log", REF, "--follow", "--name-only", "--format=", "--", n,
                                cwd=copy).split("\n") if p}
    return sorted(out)


def excluded_anchor_numbers(copy: Path, excluded: list[str]) -> list[str]:
    """뺄 경로 안 `.md` 의 파일 닻 · 절 닻 번호 — 정리 «전» 사본의 끝에서 거둔다([SDD_deploy §14.3]<!--r308453377920--> · SR-184).

    🔴 번호만 낸다 — 뺀 문서의 경로 · 제목은 그 자체가 비밀일 수 있다(사업 문서의 파일 이름).
    🔴 정리 «전» 이다 — 정리가 그 파일들을 지우므로 정리 뒤에는 없다.
    """
    dirs = tuple(p for p in excluded if p.endswith("/"))
    files = {p for p in excluded if not p.endswith("/")}
    out: set[str] = set()
    for n in _git("ls-tree", "-r", "-z", "--name-only", REF, cwd=copy).split("\0"):
        if n.endswith(".md") and (n in files or n.startswith(dirs)):
            out |= {a or b for a, b in ANCHOR_RE.findall(_git("show", f"{REF}:{n}", cwd=copy))}
    return sorted(out)


# ── 정리 도구에 줄 파일 셋 ───────────────────────────────────────────────────
def _mailmap(rules: Rules) -> str:
    """실제 주소 → noreply. 대소문자가 섞인 주소는 소문자 꼴도 함께 적는다.

    🔴 이름도 모은다 — 주소만 바꾸면 이름 칸의 개인 이름(장치 사용자명 등)이 남는다
       (2026-10-27 연습 정리: 이름 넷 중 셋이 장치 사용자명 · 메일 앞머리였다).
    """
    proper = f"{rules.name} <{rules.noreply}>" if rules.name else f"<{rules.noreply}>"
    lines = []
    for mail in rules.emails:
        for m in dict.fromkeys((mail, mail.lower())):
            lines.append(f"{proper} <{m}>")
    return "\n".join(lines) + "\n"


def _expressions(rules: Rules) -> str:
    """문자열 치환 — 파일 내용과 커밋 메시지에 같은 규칙을 건다.

    🔴 주소도 치환한다 — 관문은 «규칙의 값 전부» 를 이력 전수에서 찾으므로, 문서 본문의 주소도 남으면 멈춘다.
    🔴 대소문자 무시 — 2026-10-24 사전 실험에서 소문자 드라이브(`c:/…`)를 놓쳤다.
    """
    lines = [f"regex:(?i){re.escape(m)}==>{rules.noreply}" for m in rules.emails]
    lines += [f"regex:(?i){pattern}==>{repl}" for pattern, repl in rules.replace]
    return "\n".join(lines) + "\n"


def rules_fingerprint(rules: Rules) -> str:
    """규칙 지문 — 메일 대응 · 치환 규칙 두 파일을 그 차례로 이은 SHA-256([DD-TM-09]<!--r476096065390-->).

    뺄 경로는 넣지 않는다 — 작업 저장소의 정책이 정하므로 장치 설정이 아니다. 원격 · 검사기 경로도 정리를 바꾸지 않는다.
    """
    return hashlib.sha256((_mailmap(rules) + _expressions(rules)).encode("utf-8")).hexdigest()


def _write_commit_map(copy: Path, dest: Path) -> None:
    """정리 도구가 남긴 `.git/filter-repo/commit-map` → 대응표(옛 SHA 순 · 탭 둘)."""
    src = copy / ".git" / "filter-repo" / "commit-map"
    rows = []
    for line in src.read_text(encoding="utf-8").splitlines()[1:]:   # 첫 줄은 머리(old new)
        old, new = line.split()
        if new != ZERO:
            rows.append((old, new))
    _write(dest, "".join(f"{o}\t{n}\n" for o, n in sorted(rows)))


def origin_map(commit_map: Path) -> dict[str, str]:
    """대응표를 뒤집는다 — 사본 커밋 → 원본(작업 저장소) 커밋.

    🔴 사본 커밋은 정리 규칙이 바뀌면 다시 나오지 않는다 — 기록에는 원본을 함께 적는다(SR-164).
    """
    rows = (ln.split("\t") for ln in commit_map.read_bytes().decode("utf-8").splitlines() if ln.strip())
    return {new: old for old, new in rows}


def export_copy(repo: Path, out: Path, rules: Rules) -> Export:
    """[SDD_deploy §14.1]<!--r505962367531--> 의 1 ~ 3 — 사본을 뜨고 정리하고 대응표를 짓는다."""
    copy, work = out / COPY_DIR, out / WORK_DIR
    work.mkdir(parents=True, exist_ok=True)
    # 1) 사본 — 커밋된 main 만 온다. 태그 · 다른 가지는 내보내지 않는다.
    subprocess.run(["git", "clone", "--no-local", "--quiet", "--single-branch", "--no-tags",
                    "--branch", REF, str(repo), str(copy)], check=True, capture_output=True)
    # 2) 정리 — 한 번 돈다. 빈 커밋 · 어긋난 합류 커밋을 지우지 않는다(SR-135).
    excluded = excluded_paths(copy)
    anchors = excluded_anchor_numbers(copy, excluded)     # 정리 «전» 에 거둔다 — 정리가 그 파일들을 지운다
    _write(work / "mailmap", _mailmap(rules))
    _write(work / "expressions", _expressions(rules))
    cmd = [sys.executable, "-m", "git_filter_repo", "--quiet",
           "--mailmap", str(work / "mailmap"),
           "--replace-text", str(work / "expressions"),
           "--replace-message", str(work / "expressions"),
           "--prune-empty", "never", "--prune-degenerate", "never"]
    if excluded:            # 🔴 빈 목록으로 --invert-paths 를 주지 않는다 — 뺄 것이 없다는 뜻이 흐려진다
        _write(work / "paths", "\n".join(excluded) + "\n")
        cmd += ["--invert-paths", "--paths-from-file", str(work / "paths")]
    subprocess.run(cmd, cwd=str(copy), check=True, capture_output=True, stdin=subprocess.DEVNULL)
    # 3) 대응표 · 뺀 닻 목록 — 뺄 것이 없어도 빈 파일을 둔다(«목록 없음» 과 «0개» 를 받는 쪽이 가른다)
    commit_map = out / COMMIT_MAP
    _write_commit_map(copy, commit_map)
    excluded_anchors = out / EXCLUDED_ANCHORS
    _write(excluded_anchors, "".join(f"{n}\n" for n in anchors))
    return Export(copy=copy, commit_map=commit_map, excluded=excluded, excluded_anchors=excluded_anchors)


# ── 관문 넷 ([SDD_deploy §14.5]<!--r278285981390-->) — 하나라도 실패하면 아무것도 보내지 않는다 ─────────
def gate_secrets(copy: Path, rules: Rules, work: Path) -> Gate:
    """비밀값 — 검사기를 사본 이력 전수에. 예외는 사본의 `.gitleaks.toml` 만 지난다(SR-133).

    🔴 검사기가 없거나 돌지 못하면 «실패» 다 — 못 돈 것을 통과로 치면 비밀값이 샌다.
    """
    exe = rules.gitleaks
    if not exe or not Path(exe).is_file():
        return Gate(DL.t("export.gate_secrets"), False, DL.t("export.secrets_no_scanner"))
    report = work / "gitleaks.json"
    cmd = [exe, "git", str(copy), "--redact", "--no-banner", "--exit-code", "1",
           "--report-format", "json", "--report-path", str(report)]
    if (copy / ".gitleaks.toml").is_file():
        cmd += ["--config", str(copy / ".gitleaks.toml")]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL)
    if r.returncode == 0:
        return Gate(DL.t("export.gate_secrets"), True)
    if r.returncode == 1 and report.is_file():
        found = json.loads(report.read_bytes().decode("utf-8") or "[]")
        where = " · ".join(f"{f['RuleID']} {f['File']} @{f['Commit'][:8]}" for f in found[:5])
        return Gate(DL.t("export.gate_secrets"), False,
                    DL.t("export.secrets_found", count=len(found), where=where, report=report))
    return Gate(DL.t("export.gate_secrets"), False,
                DL.t("export.secrets_scanner_failed", code=r.returncode, stderr=r.stderr.strip()[-200:]))


def _history_text(copy: Path) -> str:
    return _git("log", "--all", "-p", "--format=%H%n%an <%ae>%n%cn <%ce>%n%B", cwd=copy)


def gate_personal(copy: Path, rules: Rules) -> Gate:
    """개인 정보 — 정리 규칙의 값 전부를 사본 이력 전수(메시지 · 작성자 칸 포함)에서 찾는다(SR-134).

    🔴 대소문자 무시다 — 정리와 같은 꼴로 찾아야 «정리가 놓친 꼴» 이 드러난다.
    """
    text = _history_text(copy)
    probes = [(m, re.escape(m)) for m in rules.emails] + [(p, p) for p, _ in rules.replace]
    left = []
    for label, pattern in probes:
        n = len(re.findall(pattern, text, re.I))
        if n:
            left.append(DL.t("export.personal_left", label=label, count=n))
    return Gate(DL.t("export.gate_personal"), not left, " · ".join(left))


ANCHOR_RE = re.compile(r"<!--t(\d{12,})-->|^tag:\s*t(\d{12,})", re.M)


def _anchors_at(repo: Path, rev: str = REF) -> set[str]:
    """그 판의 닻 번호 — 비밀 등급 폴더 밖의 `.md` 전부. 작업 트리가 아니라 «커밋된» 판을 읽는다."""
    out = _git("grep", "-h", "-I", "-o", "-E", r"<!--t[0-9]{12,}-->|^tag:\s*t[0-9]{12,}", rev, "--",
               ":(glob)**/*.md", f":(exclude,glob){DOCS}/{SECRET_DIR}/*/**", cwd=repo) \
        if _git_ok(repo, "rev-parse", "--verify", rev) else ""
    return {a or b for a, b in ANCHOR_RE.findall(out)}


def _git_ok(cwd: Path, *args: str) -> bool:
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True).returncode == 0


def gate_anchors(repo: Path, copy: Path) -> Gate:
    """닻 번호 — 사본 끝과 작업 저장소 끝의 집합이 같아야 한다(SR-135). 치환이 주석 안을 바꾸면 여기서 드러난다."""
    a, b = _anchors_at(repo), _anchors_at(copy)
    if a == b:
        return Gate(DL.t("export.gate_anchors"), True)
    gone, new = sorted(a - b), sorted(b - a)
    return Gate(DL.t("export.gate_anchors"), False,
                DL.t("export.anchors_differ", gone_count=len(gone), gone=gone[:5], new_count=len(new), new=new[:5]))


BASELINE_DIR = "baseline"          # 출력 폴더 안의 기준 사본 — 정리하지 않은 clone
SELF_CHECKS = {
    # 🔴 시험은 `check_all` 의 시험 단계로 돈다 — `--tests` 가 미커밋 변경과 무관하게 돌린다(Q-539 (3) · [SDD_deploy §14.5]<!--r278285981390-->).
    #    조각 실행과 조각마다 따로 쓰는 임시 폴더를 그대로 받는다 — 내보내기 도구가 조각 실행을 다시 짓지 않는다.
    #    종전(2026-12-01 까지)에는 `pytest` 를 한 프로세스로 따로 돌아 느렸고, 두 쪽이 사용자 임시 폴더를 함께 썼다.
    "check_all": [sys.executable, "-X", "utf8", "scripts/check_all.py", "--root", ".", "--tests"],
}
# 기준 · 사본을 동시에 돌리고 각자 조각 실행 — 설계 결정(2026-12-01 측정 · [SDD_deploy §14.5]<!--r278285981390-->) · 조각 실행 꼴 관문에서 흔들림이 나오면 False(차례로)
SIDE_BY_SIDE = True
# 기준 결과를 다시 쓰는 자리 — 장치 설정 `out_root` 아래 · 회차 폴더 밖(Q-539 (2))
BASELINE_CACHE = "baseline_cache"
# 견줄 때 통째로 버리는 줄 — 시험 도구의 집계 줄과 `=` 로 둘러싼 구획 머리뿐이다(Q-539 (5) · 2026-12-01).
#   🔴 «숫자 뒤 s» · «passed» 가 든 줄을 통째로 버리지 않는다 — 실패 줄의 이름(`test_5s`)이나
#      메시지(«3 passed»)가 그 꼴을 품으면 사본에만 있는 실패를 놓친다. 걸린 시간은 아래 TIME_VALUE 로 «값만» 지운다.
#   집계 줄은 실패 수가 실패 줄로 따로 나오므로 버려도 잃지 않는다 — 통과 · 건너뜀 수가 두 쪽에서 갈리는 것을 세지 않으려고 버린다.
_TALLY_ITEM = r"\d+ (?:passed|failed|skipped|xfailed|xpassed|deselected|errors?|warnings?|rerun)"
# 집계 줄 끝의 시간은 «in 12.3s» 에 1 분이 넘으면 «(0:23:24)» 꼴이 덧붙는다 — 그 꼬리도 집계 줄이다(2026-12-01 측정)
VOLATILE = re.compile(rf"^=+.*=+$|^=*\s*{_TALLY_ITEM}(?:,\s*{_TALLY_ITEM})*(?:\s+in\s+\S+(?:\s+\(\d+:\d\d:\d\d\))?)?\s*=*$")
TIME_VALUE = re.compile(r"(?<![\w.])\d+(?:\.\d+)?\s*(?:s|초|seconds)\b")
SHARD_TALLY = "check_all.shards"     # `check_all` 의 조각 집계 줄 — 집계 줄과 같다
# 정리가 만드는 알려진 차이([SDD_deploy §14.5]<!--r278285981390--> · 2026-11-30) — 이 셋에 그친다. 넓히면 진짜로 늘린 지적이 묻힌다.
#   (1) 다시 쓴 이력에서 기준 커밋을 몰라 적힌 수를 둔다는 코드 지도의 알림 — 설계가 정한 동작의 알림이지 지적이 아니다
#   (2) 걸린 시간의 «값»(ms) — 값만 지운다. 통과/실패가 갈린 줄은 그대로 센다
#   (3) 뺀 닻 번호만 가리키는 «닻 없는 참조» 실패 — 그 실패 줄은 번호 없이 수만 내 줄 비교로는 못 가른다.
#       사본 검사에만 뺀 닻 목록 파일을 KNOWN_DEAD_ENV 로 넘기고, 셈은 tag-peek 검사 도구가 뺀다([SDD_tag_tool §16]<!--r678006650716-->)
KEEP_NOTICE = "gen_code_map.keep_count"
KNOWN_DEAD_ENV = "TAG_PEEK_KNOWN_DEAD"   # obsidian/tag-peek/tools/known_dead.js 가 읽는다
MS_VALUE = re.compile(r"\d+(?:\.\d+)?\s*ms\b")


def _message_heads(key: str, **fields: str) -> tuple[str, ...]:
    """알림의 머리 — 표시 언어마다 하나. 첫 자리표 앞까지다."""
    heads = []
    mark = "\x00"
    for lang in ("ko", "en"):
        heads.append(DL.message(key, lang, **{k: mark for k in fields}).split(mark)[0].strip())
    return tuple(h for h in heads if h)


def _keep_notice_heads() -> tuple[str, ...]:
    """코드 지도 «적힌 수를 둔다» 알림의 머리 — 파일 이름 앞까지다."""
    return _message_heads(KEEP_NOTICE, file="")


def _message_shapes(key: str, **fields: str) -> tuple[re.Pattern, ...]:
    """알림 «전체» 의 꼴 — 자리표는 아무 글자나. 머리만 보면 너무 넓을 때 쓴다(조각 집계 줄의 머리는 «조각» 한 낱말이다)."""
    mark = "\x00"
    shapes = []
    for lang in ("ko", "en"):
        parts = DL.message(key, lang, **{k: mark for k in fields}).strip().split(mark)
        shapes.append(re.compile(".+?".join(re.escape(x) for x in parts)))
    return tuple(shapes)


def _normalize(text: str, root: Path, rules: Rules) -> list[str]:
    """견줄 수 있는 줄로 — 사본 자리를 지우고, 정리 규칙을 걸고, 시간 줄을 버린다.

    🔴 기준 사본의 출력에도 정리 규칙을 건다 — 정리가 바꾼 «글자» 때문에 갈리는 것은 늘어난 지적이 아니다.
    """
    # 🔴 자리는 대소문자 · 구분자를 가리지 않고 지운다 — 도구마다 경로를 다르게 찍는다
    #    (`c--MyData` 대 `C--MyData` · `/` 대 `\` — 2026-10-27 재실측에서 «늘었다» 3줄이 이것이었다).
    parts = [re.escape(p) for p in re.split(r"[\\/]+", str(root)) if p]
    text = re.sub(r"[\\/]+".join(parts), "<ROOT>", text, flags=re.I)
    for mail in rules.emails:
        text = re.sub(re.escape(mail), rules.noreply, text, flags=re.I)
    for pattern, repl in rules.replace:
        text = re.sub(pattern, repl, text, flags=re.I)
    text = MS_VALUE.sub("<ms>", text)                     # 알려진 차이 (2) — 값만
    text = TIME_VALUE.sub("<t>", text)                    # 〃 — 초 단위도 값만(줄은 센다)
    heads = _keep_notice_heads()                          # 알려진 차이 (1)
    tallies = _message_shapes(SHARD_TALLY, count="", tally="")   # `check_all` 의 조각 집계 줄
    return [ln.rstrip() for ln in text.splitlines()
            if ln.strip() and not VOLATILE.search(ln.strip()) and not ln.strip().startswith(heads)
            and not any(s.fullmatch(ln.strip()) for s in tallies)]


def compare_self_checks(base: str, copy: str, base_root: Path, copy_root: Path, rules: Rules) -> list[str]:
    """사본에만 있는 줄 — 정리가 «늘린» 지적이다(줄 수까지 센다)."""
    extra = Counter(_normalize(copy, copy_root, rules)) - Counter(_normalize(base, base_root, rules))
    return sorted(extra.elements())


def env_fingerprint(repo: Path) -> str:
    """기준 결과를 다시 쓰는 열쇠의 «환경» 몫 — Python · Node 판 · 운영체제 · 작업공간의 형제 저장소 목록.

    🔴 정리 규칙은 넣지 않는다 — 날 출력에 규칙을 걸지 않고 견줄 때 두 쪽에 건다(사람 «전부 권고» 2026-12-01 · 계획 물음 3).
    🔴 형제 저장소 목록이 든다 — 작업공간 밖 clone 이면 늘 나는 지적이 있어 기준 결과가 그것에 따라 달라진다(2026-10-27 실측).
    """
    import platform
    try:
        node = subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip()
    except OSError:
        node = ""
    try:
        import check_docs as _CD                    # noqa: PLC0415 — 형제 저장소를 «발견» 하는 자리는 하나다
        siblings = sorted(_CD._sibling_repo_names(repo))
    except Exception:                               # noqa: BLE001 — 못 구하면 빈 목록으로 열쇠를 짓는다
        siblings = []
    blob = json.dumps({"python": sys.version.split()[0], "node": node, "os": platform.platform(),
                       "siblings": siblings}, sort_keys=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def baseline_cache_dir(repo: Path, rules: Rules) -> Path | None:
    """기준 결과의 자리 — `<out_root>/baseline_cache/<원본 커밋 12>_<환경 12>/`. `out_root` 가 없으면 None(다시 쓰지 않는다)."""
    if not rules.out_root:
        return None
    sha = _git("rev-parse", REF, cwd=repo).strip()
    return Path(rules.out_root) / BASELINE_CACHE / f"{sha[:12]}_{env_fingerprint(repo)[:12]}"


def gate_self(repo: Path, copy: Path, work: Path, rules: Rules, known_dead: Path | None = None,
              reuse: bool = True) -> Gate:
    """공개본 자체 — 정리하지 않은 기준 사본보다 지적 · 실패한 시험이 «늘지 않아야» 한다(SR-138 · 설계 그대로).

    🔴 «exit 0» 으로 재지 않는다 — 작업공간 밖의 새 clone 이면 늘 나는 것(형제 저장소 링크 · git 밖 파일)까지
       정리 탓이 된다(2026-10-27 실측). 그것은 공개본만의 문제가 아니라 따로 고친다(사용자 결정).
    """
    # 🔴 기준 사본을 사본과 «다른 부모» 아래에 둔다 — 시험 몇은 저장소의 부모 폴더에 탐침을 만든다
    #    (`../ws_probe_skill`). 같은 부모에서 둘이 동시에 돌면 서로의 탐침을 건드려 사본 쪽만 실패했다(2026-10-27 재실측).
    base = work.parent / BASELINE_DIR / "repo"
    # 기준 결과는 원본 커밋 · 환경 지문이 같으면 다시 쓴다 — `--push` 는 다시 쓰지 않는다(Q-539 (2) · [SDD_deploy §14.5]<!--r278285981390-->)
    cache = baseline_cache_dir(repo, rules)
    cached = {n: (cache / f"{n}.txt").read_text(encoding="utf-8")
              for n in SELF_CHECKS if reuse and cache and (cache / f"{n}.txt").is_file()}
    if len(cached) < len(SELF_CHECKS) and not base.exists():
        subprocess.run(["git", "clone", "--no-local", "--quiet", "--single-branch", "--no-tags",
                        "--branch", REF, str(repo), str(base)], check=True, capture_output=True)

    def run(where: Path, cmd: list[str], env: dict | None = None) -> str:
        r = subprocess.run(cmd, cwd=str(where), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, env=env)
        return f"{r.stdout}\n{r.stderr}"

    # 알려진 차이 (3) — 뺀 닻 목록은 «사본» 검사에만 넘긴다. 기준 사본은 아무것도 빼지 않았으니 셈을 바꾸지 않는다
    copy_env = {**os.environ, KNOWN_DEAD_ENV: str(known_dead)} if known_dead else None
    report, extra = [], []
    for name, cmd in SELF_CHECKS.items():
        if name in cached:
            b_out, c_out = cached[name], run(copy, cmd, copy_env)
            report.append(DL.t("export.baseline_reused", name=name, where=cache))
        elif SIDE_BY_SIDE:
            with ThreadPoolExecutor(max_workers=2) as ex:
                fb, fc = ex.submit(run, base, cmd), ex.submit(run, copy, cmd, copy_env)
                b_out, c_out = fb.result(), fc.result()
        else:
            b_out = run(base, cmd)
            c_out = run(copy, cmd, copy_env)
        if name not in cached and cache:
            cache.mkdir(parents=True, exist_ok=True)
            _write(cache / f"{name}.txt", b_out)        # 날 출력 — 규칙은 견줄 때 건다
        # 기준 쪽 자리는 다시 쓴 결과든 새 결과든 같은 꼴로 지운다 — 다시 쓴 결과는 그때의 기준 사본 자리를 담는다
        more = compare_self_checks(b_out, c_out, base, copy, rules)
        extra += [f"[{name}] {ln}" for ln in more]
        report.append(f"== {name} — 사본에만 {len(more)}줄\n" + "\n".join(more))
    _write(work / "self_check.txt", "\n\n".join(report) + "\n")
    if extra:
        return Gate(DL.t("export.gate_self"), False,
                    DL.t("export.self_more", count=len(extra), file=work / "self_check.txt"))
    return Gate(DL.t("export.gate_self"), True, DL.t("export.self_ok"))


# ── 이어짐 · 보내기 ([SDD_deploy §14.6]<!--r639521885576--> · [SDD_deploy §14.3]<!--r308453377920-->) ──────
HISTORY_MAP = "history-map"


class RemoteUnreachable(Exception):
    """원격에 닿지 못했다 — «원격에 그 가지가 없다» 와 섞지 않는다."""


def _remote_head(copy: Path, remote: str, ref: str) -> str | None:
    """원격의 그 가지 끝 — 없으면 None. 원격에 닿지 못하면 RemoteUnreachable."""
    r = subprocess.run(["git", "ls-remote", remote, f"refs/heads/{ref}"], cwd=str(copy),
                       capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        raise RemoteUnreachable(f"{remote} · {r.stderr.strip()[-200:]}")
    return r.stdout.split()[0] if r.stdout.strip() else None


def check_continuity(copy: Path, remote: str) -> Gate:
    """앞선 공개본 `main` 이 새 `main` 의 조상인가 — 아니면 보내지 않는다. 🔴 force push 하지 않는다.

    🔴 원격에 닿지 못해도 «실패한 관문 하나» 로 돌려준다 — 프로그램을 끝내면 앞 관문들의 결과가 사라진다
       (2026-10-27 실측: 원격이 아직 없어 관문 넷의 결과가 하나도 안 찍혔다).
    """
    try:
        old = _remote_head(copy, remote, REF)
    except RemoteUnreachable as e:
        return Gate(DL.t("export.gate_continuity"), False, DL.t("export.remote_unreachable", error=e))
    if old is None:
        return Gate(DL.t("export.gate_continuity"), True, DL.t("export.first_publish"))
    _git("fetch", "--quiet", remote, f"refs/heads/{REF}:refs/remotes/public/{REF}", cwd=copy)
    if _git_ok(copy, "merge-base", "--is-ancestor", old, REF):
        return Gate(DL.t("export.gate_continuity"), True, DL.t("export.continues", old=old[:8]))
    return Gate(DL.t("export.gate_continuity"), False, DL.t("export.not_ancestor", old=old[:8]))


def push_public(copy: Path, commit_map: Path, rules: Rules, excluded_anchors: Path) -> str:
    """`main` 을 fast-forward 로 보내고, 대응표 · 뺀 닻 목록을 `history-map` 가지 끝 위에 커밋 하나로 얹는다.

    🔴 메시지 꼴(`commit map for main <공개8>`)을 바꾸지 않는다 — 옛 tag 를 싣는 쪽이 그 꼴로 커밋을 찾는다([SDD_deploy §14.3]<!--r308453377920-->).
    """
    remote = rules.remote
    _git("push", "--quiet", remote, f"{REF}:refs/heads/{REF}", cwd=copy)     # 🔴 --force 를 주지 않는다
    prev = _remote_head(copy, remote, HISTORY_MAP)
    if prev:
        _git("fetch", "--quiet", remote, f"refs/heads/{HISTORY_MAP}:refs/remotes/public/{HISTORY_MAP}", cwd=copy)
    rows = []
    for name, path in ((COMMIT_MAP, commit_map), (EXCLUDED_ANCHORS, excluded_anchors)):   # 이름순
        blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=str(copy), input=path.read_bytes(),
                              capture_output=True, check=True).stdout.decode().strip()
        rows.append(f"100644 blob {blob}\t{name}\n")
    tree = subprocess.run(["git", "mktree"], cwd=str(copy), input="".join(rows).encode(),
                          capture_output=True, check=True).stdout.decode().strip()
    head = _git("rev-parse", REF, cwd=copy).strip()
    env = dict(os.environ, GIT_AUTHOR_NAME=rules.name or "export_public",
               GIT_AUTHOR_EMAIL=rules.noreply, GIT_COMMITTER_NAME=rules.name or "export_public",
               GIT_COMMITTER_EMAIL=rules.noreply)
    args = ["git", "commit-tree", tree, "-m", f"commit map for main {head[:8]}"] + (["-p", prev] if prev else [])
    commit = subprocess.run(args, cwd=str(copy), env=env, capture_output=True, check=True,
                            text=True).stdout.strip()
    _git("push", "--quiet", remote, f"{commit}:refs/heads/{HISTORY_MAP}", cwd=copy)
    return head


# ── 출력에만 남기지 않는다 — 보낸 기록 · 규칙 사본 · 걷기 ([DD-TM-09]<!--r476096065390-->) ──────────────
PUSH_LOG_HEAD = "date\tpublic_main\tsource_main\trules_fp"
SWEPT = (f"{WORK_DIR}/mailmap", f"{WORK_DIR}/expressions", BASELINE_DIR)   # 규칙 값 · 정리하지 않은 clone


def last_push(repo: Path) -> dict[str, str] | None:
    """보낸 기록 표의 마지막 줄 — 날짜 · 공개 main · 원본 main · 규칙 지문. 보낸 적이 없으면 None."""
    p = repo / PUSH_LOG
    if not p.is_file():
        return None
    rows = [ln.split("\t") for ln in p.read_bytes().decode("utf-8").splitlines()[1:] if ln.strip()]
    return dict(zip(("date", "public", "source", "fp"), rows[-1])) if rows else None


def rules_notice(repo: Path, fingerprint: str) -> str | None:
    """정리 «전» 에 견준다 — 마지막으로 보낸 판과 규칙이 다르면 알릴 말, 같거나 보낸 적이 없으면 None(SR-166).

    🔴 멈추지 않는다 — 규칙을 일부러 바꾼 내보내기도 있다. 멈추는 것은 이어짐 확인이다.
    """
    last = last_push(repo)
    if not last or last["fp"] == fingerprint:
        return None
    return DL.t("export.rules_changed", date=last["date"], public=last["public"][:8], rules_dir=RULES_COPY_DIR)


def record_push(repo: Path, public: str, source: str, fingerprint: str, rules: Rules,
                today: str | None = None) -> Path | None:
    """보낸 기록 표에 한 줄을 더하고, 규칙이 마지막 줄과 다르면(첫 보내기 포함) 규칙 사본을 남긴다(SR-164 · SR-165).

    🔴 작업 트리의 비밀 등급 폴더에만 쓴다 — 커밋은 사람이 한다(검토 보고서와 같다).
    🔴 사본은 판마다 폴더 하나다 — 앞선 판의 규칙도 그 판의 공개본을 다시 만들 근거라 덮지 않는다.
    """
    today = today or date.today().isoformat()
    last = last_push(repo)
    log = repo / PUSH_LOG
    log.parent.mkdir(parents=True, exist_ok=True)
    head = "" if log.is_file() else PUSH_LOG_HEAD + "\n"
    with log.open("ab") as f:
        f.write((head + f"{today}\t{public}\t{source}\t{fingerprint}\n").encode("utf-8"))
    if last and last["fp"] == fingerprint:
        return None
    dest = repo / RULES_COPY_DIR / f"{today}_{public[:8]}"
    dest.mkdir(parents=True, exist_ok=True)
    _write(dest / "mailmap", _mailmap(rules))
    _write(dest / "expressions", _expressions(rules))
    return dest


def _rmtree(path: Path) -> None:
    """git 이 읽기 전용으로 둔 객체 파일까지 지운다 — Python 3.12 부터 `onerror` 가 `onexc` 로 바뀌었다."""
    def force(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)
    if sys.version_info >= (3, 12):
        shutil.rmtree(path, onexc=force)
    else:
        shutil.rmtree(path, onerror=force)


def sweep(out: Path) -> list[str]:
    """출력의 규칙 파일과 기준 사본을 지운다 — 관문 결과와 무관하다(SR-167).

    정리한 사본 · 대응표 · 관문 보고서는 남긴다 — 실패 진단에 쓴다.
    """
    gone = []
    for rel in SWEPT:
        p = out / rel
        if p.is_dir():
            _rmtree(p)
        elif p.exists():
            p.unlink()
        else:
            continue
        gone.append(rel)
    return gone


# ── 출력을 지우는 길과 출력의 자리 — `--clean` · `--out` ([DD-TM-10]<!--r500991567046-->) ──────────────
def check_out_place(repo: Path, out: Path) -> str | None:
    """출력 자리가 작업 저장소 · 작업공간(그 부모 폴더) · 어느 git 작업 트리 안이면 그 까닭, 아니면 None(SR-169)."""
    out, repo = out.resolve(), repo.resolve()
    if out == repo or repo in out.parents:
        return DL.t("export.place_repo", path=repo)
    ws = repo.parent
    if out == ws or ws in out.parents:
        return DL.t("export.place_workspace", path=ws)
    probe = out
    while not probe.is_dir() and probe != probe.parent:      # 아직 없는 자리 — 가장 가까운 «있는» 조상에서 묻는다
        probe = probe.parent
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=str(probe), capture_output=True,
                       text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    return DL.t("export.place_worktree", path=r.stdout.strip()) if r.returncode == 0 else None


def _now() -> datetime:
    """회차 이름의 시계 — 그 장치의 로컬 시각(시험이 바꿔 끼운다)."""
    return datetime.now()


def default_out(repo: Path, rules: Rules, kind: str, now: datetime | None = None) -> Path:
    """`--out` 이 없을 때의 자리 — `<out_root>/<YYYYMMDD-HHMMSS>_<종류>`. 자리만 정하고 짓지 않는다.

    🔴 `out_root` 가 없거나 · 상대경로거나 · 가리키는 폴더가 없으면 멈춘다 — 임시 폴더나 실행 위치로 떨어지지 않는다.
    지은 자리도 출력의 자리 검사(SR-169)를 그대로 받는다.
    """
    if not rules.out_root:
        raise SystemExit(DL.t("export.no_out_root"))
    root = Path(rules.out_root)
    if not root.is_absolute():
        raise SystemExit(DL.t("export.out_root_relative", path=rules.out_root))
    if not root.is_dir():
        raise SystemExit(DL.t("export.out_root_missing", path=root))
    out = _free(root.resolve() / f"{(now or _now()):%Y%m%d-%H%M%S}_{kind}")
    if why := check_out_place(repo, out):
        raise SystemExit(DL.t("export.out_root_inside", why=why))
    return out


def output_kind(path: Path) -> str | None:
    """출력의 종류 — 표지로 가른다. 내보내기(`work/` 나 `copy/`) · 검증(`verify/`) · 그 밖은 None."""
    if (path / WORK_DIR).is_dir() or (path / COPY_DIR).is_dir():
        return "export"
    if (path / VERIFY_DIR).is_dir():
        return "verify"
    return None


def published_set(remote: str | None) -> set[str] | None:
    """공개 이력 — 공개용 원격 `history-map` 끝의 대응표 새 SHA 전체.

    원격이 없거나 닿지 못하면 None · 닿았는데 가지가 없으면(첫 공개 전) 빈 집합이다 — 둘을 섞지 않는다.
    🔴 출력 밖 임시 저장소로 받는다 — 작업 저장소에 객체를 들이지 않는다.
    """
    if not remote:
        return None
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="export_published_"))

    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *args], cwd=str(tmp), capture_output=True, text=True,
                              encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    try:
        if git("init", "-q", "--bare").returncode != 0:
            return None
        ls = git("ls-remote", remote, f"refs/heads/{HISTORY_MAP}")
        if ls.returncode != 0:
            return None
        if not ls.stdout.strip():
            return set()
        if git("fetch", "-q", remote, f"refs/heads/{HISTORY_MAP}").returncode != 0:
            return None
        show = git("show", f"FETCH_HEAD:{COMMIT_MAP}")
        if show.returncode != 0:
            return None
        return {ln.split("\t")[1] for ln in show.stdout.splitlines() if "\t" in ln}
    finally:
        _rmtree(tmp)


def _free(path: Path) -> Path:
    """같은 이름이 이미 있으면 덮지 않고 차례 번호를 붙인다."""
    k, cand = 2, path
    while cand.exists():
        cand, k = path.with_name(f"{path.stem}_{k}{path.suffix}"), k + 1
    return cand


def _moved_shas(repo: Path) -> set[str]:
    """이미 옮긴 대응의 새 SHA — 한 행은 한 파일에만 둔다([DD-TM-10]<!--r500991567046--> 의 3)."""
    base = repo / COMMIT_MAPS_DIR
    return {ln.split("\t")[1] for f in (base.glob("*.tsv") if base.is_dir() else ())
            for ln in f.read_bytes().decode("utf-8").splitlines() if "\t" in ln}


def _known_fingerprints(repo: Path) -> set[str]:
    """이미 남은 규칙의 지문 — 보낸 기록 표의 지문 열과 규칙 사본 폴더들."""
    known = set()
    log = repo / PUSH_LOG
    if log.is_file():
        known |= {r.split("\t")[3] for r in log.read_bytes().decode("utf-8").splitlines()[1:] if r.count("\t") >= 3}
    base = repo / RULES_COPY_DIR
    for d in (base.iterdir() if base.is_dir() else ()):
        m, x = d / "mailmap", d / "expressions"
        if m.is_file() and x.is_file():
            known.add(hashlib.sha256(m.read_bytes() + x.read_bytes()).hexdigest())   # rules_fingerprint 와 같은 값
    return known


def clean_output(repo: Path, out: Path, kind: str, published: set[str], today: str) -> str:
    """출력 하나 — 그 출력에만 있는 것을 옮긴 «뒤» 지운다. 무엇을 했나를 한 줄로 돌려준다(SR-168).

    🔴 옮기다 실패하면 예외가 그대로 올라가 지우지 않는다.
    """
    moved = []
    if kind == "export":
        copy = out / COPY_DIR
        head = (_git("rev-parse", REF, cwd=copy).strip()
                if (copy / ".git").exists() and _git_ok(copy, "rev-parse", "--verify", REF) else "")
        tag = f"{today}_{head[:8] if head else out.name}"
        cmap = out / COMMIT_MAP
        if cmap.is_file():
            rows = [ln.split("\t") for ln in cmap.read_bytes().decode("utf-8").splitlines() if ln.strip()]
            known = published | _moved_shas(repo)     # 공개 이력 · 이미 옮긴 대응 — 같은 행을 다시 옮기지 않는다
            hidden = [(o, n) for o, n in rows if n not in known]
            if hidden:
                dest = _free(repo / COMMIT_MAPS_DIR / f"{tag}.tsv")
                dest.parent.mkdir(parents=True, exist_ok=True)
                _write(dest, "".join(f"{o}\t{n}\n" for o, n in hidden))
                moved.append(DL.t("export.moved_map", count=len(hidden), dest=dest.relative_to(repo).as_posix()))
        m, x = out / WORK_DIR / "mailmap", out / WORK_DIR / "expressions"
        if m.is_file() and x.is_file() and \
                hashlib.sha256(m.read_bytes() + x.read_bytes()).hexdigest() not in _known_fingerprints(repo):
            dest = _free(repo / RULES_COPY_DIR / tag)
            dest.mkdir(parents=True)
            (dest / "mailmap").write_bytes(m.read_bytes())
            (dest / "expressions").write_bytes(x.read_bytes())
            moved.append(DL.t("export.moved_rules", dest=dest.relative_to(repo).as_posix()))
    _rmtree(out)
    return DL.t("export.deleted_suffix", moved=" · ".join(moved) or DL.t("export.moved_nothing"))


def clean(repo: Path, targets: list[Path], rules: Rules, today: str | None = None) -> int:
    """`--clean` — 대상마다 표지를 보고, 그 출력에만 있는 것을 옮긴 뒤 지운다. 하나라도 멈추면 1(SR-168).

    판정하지 않는다 — 표지와 공개 이력이 맞으면 지우고, 아니면 멈춘다(SR-28).
    """
    today = today or date.today().isoformat()
    repo = repo.resolve()
    plan, stopped = [], 0
    for t in (p.resolve() for p in targets):
        kind = output_kind(t) if t.is_dir() else None
        why = (DL.t("export.clean_no_folder") if not t.is_dir() else
               DL.t("export.clean_is_repo") if t == repo or repo in t.parents else
               DL.t("export.clean_is_git") if (t / ".git").exists() else
               DL.t("export.clean_no_marker") if not kind else None)
        if why:
            print(DL.t("export.clean_stop", target=t, why=why))
            stopped += 1
        else:
            plan.append((t, kind))
    published = published_set(rules.remote) if any(k == "export" for _, k in plan) else set()
    for t, kind in plan:
        if kind == "export" and published is None:
            print(DL.t("export.clean_stop_unreachable", target=t))
            stopped += 1
            continue
        try:
            print(DL.t("export.clean_deleted", target=t, result=clean_output(repo, t, kind, published, today)))
        except (OSError, subprocess.CalledProcessError) as e:
            print(DL.t("export.clean_move_failed", target=t, error=e))
            stopped += 1
    summary = "export.clean_summary_maps" if (repo / COMMIT_MAPS_DIR).is_dir() else "export.clean_summary"
    print(DL.t(summary, count=len(targets), stopped=stopped, maps_dir=COMMIT_MAPS_DIR))
    return 1 if stopped else 0


# ── 공개 전 검토 ([DD-TM-08]<!--r461320478885-->) — 도구가 후보를 고르고 · AI 가 읽고 · 사람이 판정한다 ──────
REVIEW_DIR = f"{DOCS}/{SECRET_DIR}/level_2/public_review"   # 이 저장소의 «커밋 · 안 냄» 등급 — 공개본에 실리지 않는다
REVIEW_RULES = "rules.yaml"
VERDICTS = "verdicts.tsv"
MOVE, KEEP = "옮긴다", "그대로 낸다"
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")
REPORT_BLOCK = re.compile(r"^### R-\d+ · `([0-9a-f]{16})`\s*$", re.M)


@dataclass
class ReviewRules:
    """검토 규칙 — 사람이 쓴다. 낱말 자체가 비밀일 수 있어 비밀 등급 폴더에 둔다."""
    words: list[str] = field(default_factory=list)                 # 대소문자 무시 · 부분 일치
    patterns: list[tuple[str, str]] = field(default_factory=list)  # (이름, 정규식) — 대소문자 무시


@dataclass
class Candidate:
    hash: str      # 판정의 열쇠 — 내용 해시
    body: str      # 더한 줄(앞뒤 공백을 걷은 글자)
    where: str     # 처음 본 자리 — `경로:줄 @커밋8` · 원본을 알면 ` (원본 커밋8)` 을 덧붙인다(SR-164)
    rule: str      # 걸린 규칙


def load_review_rules(path: Path) -> ReviewRules:
    import yaml
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return ReviewRules(words=[str(w) for w in data.get("words") or []],
                       patterns=[(str(p["name"]), str(p["regex"])) for p in data.get("patterns") or []])


def content_hash(body: str) -> str:
    """판정의 열쇠 — 더한 줄의 앞뒤 공백을 걷은 글자의 해시(SR-151). 자리가 달라도 같은 글자면 같은 열쇠다."""
    return hashlib.sha256(body.strip().encode("utf-8")).hexdigest()[:16]


def added_lines(copy: Path, since: str | None = None,
                origins: dict[str, str] | None = None) -> dict[str, tuple[str, str]]:
    """범위 안 커밋들의 «더한 줄» — 내용 해시 → (글자, 처음 본 자리). 오래된 커밋부터 본다.

    🔴 끝 상태가 아니라 커밋마다 더한 줄을 본다 — 중간 커밋에서 지운 것도 이력에는 남는다(SR-149).
    `origins`(사본 → 원본 커밋)를 주면 자리에 원본 커밋을 덧붙인다 — 출력이 사라져도 풀린다(SR-164).
    """
    rng = f"{since}..{REF}" if since else REF
    out = _git("log", "-p", "--reverse", "--no-color", "--format=@@@COMMIT %H", rng, cwd=copy)
    seen: dict[str, tuple[str, str]] = {}
    commit, path, n, in_hunk, at = "", None, 0, False, ""
    for line in out.split("\n"):
        if line.startswith("@@@COMMIT "):
            commit, in_hunk = line[10:].strip(), False
            at = f"@{commit[:8]}" + (f" (원본 {origins[commit][:8]})" if origins and commit in origins else "")
        elif line.startswith("diff --git "):
            path, in_hunk = None, False
        elif not in_hunk:
            if line.startswith("+++ b/"):
                path = line[6:]
            elif (m := HUNK.match(line)):
                n, in_hunk = int(m.group(1)), True
        elif (m := HUNK.match(line)):
            n = int(m.group(1))
        elif line.startswith("+"):
            body = line[1:].strip()
            if body and path:
                seen.setdefault(content_hash(body), (body, f"{path}:{n} {at}"))
            n += 1
        elif line.startswith(" "):
            n += 1                                   # 앞뒤 맥락 줄 — 줄 번호만 센다
    return seen


def review_candidates(copy: Path, rules: ReviewRules, since: str | None = None,
                      origins: dict[str, str] | None = None) -> list[Candidate]:
    """더한 줄에 검토 규칙을 건다 — 처음 본 차례대로."""
    pats = [(name, re.compile(rx, re.I)) for name, rx in rules.patterns]
    out = []
    for h, (body, where) in added_lines(copy, since, origins).items():
        low = body.lower()
        rule = next((w for w in rules.words if w.lower() in low), None) \
            or next((name for name, p in pats if p.search(body)), None)
        if rule:
            out.append(Candidate(h, body, where, rule))
    return out


def _read_verdicts(review_dir: Path) -> dict[str, tuple[str, str, str]]:
    p = review_dir / VERDICTS
    if not p.is_file():
        return {}
    rows = [ln.split("\t") for ln in p.read_bytes().decode("utf-8").splitlines()[1:] if ln.strip()]
    return {r[0]: (r[1], r[2], r[3] if len(r) > 3 else "") for r in rows}


def _report_entries(report: Path) -> list[tuple[str, str, str]]:
    """보고서의 항목 — (내용 해시, 판정, 자리). 판정이 비었으면 «»."""
    text = report.read_bytes().decode("utf-8")
    heads = list(REPORT_BLOCK.finditer(text))
    out = []
    for i, m in enumerate(heads):
        block = text[m.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)]
        verdict = re.search(r"^- 판정:[ \t]*(.*)$", block, re.M)
        where = re.search(r"^- 자리:[ \t]*`([^`]*)`", block, re.M)
        out.append((m.group(1), (verdict.group(1) if verdict else "").strip().strip("*").strip(),
                    where.group(1) if where else ""))
    return out


def harvest_verdicts(review_dir: Path, today: str) -> dict[str, tuple[str, str, str]]:
    """보고서들의 판정을 `verdicts.tsv` 로 옮겨 쌓는다 — 같은 열쇠는 나중 보고서가 이긴다."""
    verdicts = _read_verdicts(review_dir)
    changed = False
    for report in sorted(review_dir.glob("*_report.md")):
        for h, verdict, where in _report_entries(report):
            if verdict in (MOVE, KEEP) and verdicts.get(h, ("",))[0] != verdict:
                verdicts[h] = (verdict, today, where)
                changed = True
    if changed:
        rows = "".join(f"{h}\t{v}\t{d}\t{w}\n" for h, (v, d, w) in sorted(verdicts.items()))
        _write(review_dir / VERDICTS, "hash\tverdict\tdate\tfirst_seen\n" + rows)
    return verdicts


def write_report(review_dir: Path, cands: list[Candidate], today: str) -> Path:
    """후보를 보고서로 — 판독 · 권고는 AI 가, 판정은 사람이 채운다(절차는 Guide/public_review.md)."""
    path, k = review_dir / f"{today}_report.md", 2
    while path.exists():
        path, k = review_dir / f"{today}_{k}_report.md", k + 1
    head = (f"---\ntype: reference\nupdated: {today}\nstatus: draft\n---\n\n"
            f"# 공개 전 검토 — {today}\n\n<!--tag:head_table-->\n| 항목 | 내용 |\n|---|---|\n"
            "| **무엇인가** | 공개본으로 나갈 «더한 줄» 가운데 검토 규칙에 걸린 후보 |\n"
            "| **판독 · 권고** | AI 가 채운다 — 무엇이 · 왜 비공개로 보이나 · `옮긴다` 또는 `그대로 낸다` |\n"
            f"| **판정** | 사람이 `{KEEP}` 또는 `{MOVE}` 를 적는다 — 다시 내보내면 `verdicts.tsv` 로 쌓인다 |\n")
    blocks = []
    for i, c in enumerate(cands, 1):
        fence = "~~~~" if "```" in c.body else "```"
        blocks.append(f"### R-{i:03d} · `{c.hash}`\n\n- 자리: `{c.where}`\n- 규칙: {c.rule}\n- 줄:\n\n"
                      f"{fence}text\n{c.body}\n{fence}\n\n- 판독:\n- 권고:\n- 판정:\n")
    # 변경이력 구역 — `type: reference` 는 그 구역을 갖는다([체계 §5.2.4]<!--r105895485722--> · 비밀 폴더라 검사가 보지 않아도 꼴은 지킨다)
    tail = f"\n## 변경이력\n\n- **{today}** — 도구가 후보 {len(cands)} 을 실었다.\n"
    review_dir.mkdir(parents=True, exist_ok=True)
    _write(path, head + "\n" + "\n".join(blocks) + tail)
    return path


def gate_review(copy: Path, review_dir: Path, since: str | None = None, today: str | None = None,
                origins: dict[str, str] | None = None) -> Gate:
    """판정이 빈 후보가 있거나 «옮긴다» 가 사본에 남아 있으면 실패한다 — 그 전에는 보내지 않는다.

    🔴 규칙이 없으면 실패다 — 못 돈 검토를 통과로 치지 않는다.
    🔴 이미 어떤 보고서에 오른 후보는 새 보고서에 다시 싣지 않는다 — 보고서가 겹쳐 쌓이지 않게.
    """
    rules_path = review_dir / REVIEW_RULES
    if not rules_path.is_file():
        return Gate(DL.t("export.gate_review"), False, DL.t("export.review_no_rules", path=rules_path))
    today = today or date.today().isoformat()
    verdicts = harvest_verdicts(review_dir, today)
    cands = review_candidates(copy, load_review_rules(rules_path), since, origins)
    pending = [c for c in cands if c.hash not in verdicts]
    if pending:
        listed = {h for r in review_dir.glob("*_report.md") for h, _, _ in _report_entries(r)}
        fresh = [c for c in pending if c.hash not in listed]
        where = write_report(review_dir, fresh, today) if fresh else DL.t("export.review_previous_report")
        return Gate(DL.t("export.gate_review"), False, DL.t("export.review_pending", count=len(pending), where=where))
    present = set(added_lines(copy))
    moved = [h for h, (v, _, _) in verdicts.items() if v == MOVE and h in present]
    if moved:
        return Gate(DL.t("export.gate_review"), False, DL.t("export.review_moved_left", move=MOVE, count=len(moved)))
    return Gate(DL.t("export.gate_review"), True, DL.t("export.review_all_judged", count=len(cands)))


# ── 1겹 검증 — 받은 그대로 이 장치에서 돈다 ([SDD_deploy §14.7]<!--r153899241775--> · ADR-0043) ──────
VERIFY_DIR = "verify"              # 출력 폴더 안의 검증 자리 — 작업공간 · 가짜 홈 · 가상환경
# 설치 안내([install §1]<!--r614660224842-->)의 필수 Python 패키지 — 시험이 안내와 맞춘다. 빈 가상환경에는 이것만 깐다
REQUIRED_PY = ("pyyaml", "pytest")
# 배포기가 «설치됨» 으로 감지하는 CLI 홈 — 실제 홈에 있으면 가짜 홈에 빈 폴더로만 만든다
CLI_HOMES = (".claude", ".codex", ".gemini/config/plugins")
# 배포기 · 적용기가 실제 홈에서 쓰는 자리 — 검증 전후로 견준다
WATCH = (".claude/settings.json", ".claude/CLAUDE.md", ".claude/output-styles",
         ".codex/AGENTS.md", ".codex/skills", ".codex/agents", ".codex/hooks.json",
         ".gemini/GEMINI.md", ".gemini/config/plugins", ".gemini/config/hooks.json")


def verify_env(home: Path, real: Path | None = None) -> dict[str, str]:
    """홈을 가짜 홈으로 돌린 환경 — Windows 는 `USERPROFILE`, macOS · Linux 의 pwsh 는 `HOME` 을 읽는다.

    🔴 macOS · Linux 의 pwsh «사용자 모듈 경로» 는 홈 아래다(`~/.local/share/powershell/Modules`).
       홈만 바꾸면 이미 깐 `powershell-yaml` 을 못 찾아 설치기가 «모듈 필요» 로 멈췄다(2026-10-28 Mac 회차).
       실제 홈의 그 자리를 `PSModulePath` 앞에 더한다 — 읽기만 하고 실제 홈에 쓰지 않는다.
       Windows 는 그 자리가 «문서» 폴더라 홈을 바꿔도 찾으므로 그 폴더가 없어 아무것도 더하지 않는다.
    """
    env = dict(os.environ)
    real = real or Path.home()
    env["USERPROFILE"] = env["HOME"] = str(home)
    mods = Path(os.environ.get("XDG_DATA_HOME") or real / ".local" / "share") / "powershell" / "Modules"
    if mods.is_dir():
        # 🔴 Windows 의 `os.environ` 은 키를 대문자로 바꾼다 — 있는 키를 대소문자 무시로 찾아 «한 개» 만 둔다
        key = next((k for k in env if k.upper() == "PSMODULEPATH"), "PSModulePath")
        env[key] = os.pathsep.join(p for p in (str(mods), env.get(key, "")) if p)
    return env


def mirror_cli_homes(real: Path, fake: Path) -> list[str]:
    """실제 홈에 있는 CLI 홈만 가짜 홈에 «빈 폴더» 로 만든다 — 그 CLI 를 쓰는 사람을 흉내 낸다.

    🔴 내용은 옮기지 않는다 — 옮기면 «받은 그대로» 가 아니라 이 장치의 설정 위에서 재게 된다.
    """
    made = []
    for rel in CLI_HOMES:
        if (real / rel).is_dir():
            (fake / rel).mkdir(parents=True, exist_ok=True)
            made.append(rel)
    return made


def home_snapshot(home: Path) -> dict[str, str]:
    """배포기 · 적용기가 쓰는 자리의 지문 — 파일은 내용 해시, 폴더는 바로 아래 이름 목록."""
    snap: dict[str, str] = {}
    for rel in WATCH:
        p = home / rel
        if p.is_file():
            snap[rel] = "f " + hashlib.sha256(p.read_bytes()).hexdigest()
        elif p.is_dir():
            snap[rel] = "d " + "|".join(sorted(x.name for x in p.iterdir()))
        else:
            snap[rel] = "-"
    return snap


def prepare_clone(clone: Path) -> bool:
    """설치 안내([install §2]<!--r823653478601-->)의 «최초 1회» — 견본 설정을 장치 설정으로 복사한다. 이미 있으면 덮지 않는다.

    🔴 안 밟으면 선언의 기본값으로 돈다 — Codex 가 꺼진 채라 그쪽 배포(변환 · hook)를 못 잰다(2026-10-27 첫 실행).
    """
    dst = clone / "local.config.yaml"
    if dst.exists():
        return False
    dst.write_bytes((clone / "local.config.example.yaml").read_bytes())
    return True


def pwsh_cmd(script: Path, *args: str) -> list[str]:
    """pwsh 를 UTF-8 출력으로 부른다 — 한국어 Windows 의 콘솔 기본(cp949)이면 로그의 한글이 깨진다."""
    quoted = "'" + str(script).replace("'", "''") + "'"
    return ["pwsh", "-NoProfile", "-Command",
            f"[Console]::OutputEncoding = [Text.Encoding]::UTF8; & {quoted} {' '.join(args)}".rstrip()]


def _venv_python(venv: Path) -> Path:
    win = venv / "Scripts" / "python.exe"
    return win if win.exists() else venv / "bin" / "python"


def clone_name(rules: Rules, source: str) -> str:
    """검증 clone 의 폴더 이름 — 공개 저장소 이름이 있으면 그것, 없으면 받는 곳의 이름."""
    return Path((rules.remote or source).rstrip("/\\")).name.removesuffix(".git")


def _verify_known_dead(clone: Path, source: str | None, dest: Path) -> tuple[Path | None, str]:
    """받는 곳이 싣는 뺀 닻 목록 — (파일, 어디서 구했나) · 못 구하면 (None, 까닭)([SDD_deploy §14.7]<!--r153899241775-->).

    내보낸 사본(`<회차>/copy`)이면 그 회차의 목록, 그 밖(스테이징 원격)이면 받은 clone 의 원격 `history-map` 가지의 목록이다.
    🔴 못 구해도 검증을 멈추지 않는다 — 까닭을 시험 로그에 남겨 «넘겼다» 와 «못 넘겼다» 를 가른다.
    """
    if source:
        here = Path(source).parent / EXCLUDED_ANCHORS
        if Path(source).is_dir() and here.is_file():
            return here, DL.t("export.known_dead_from", where=here)
    r = subprocess.run(["git", "fetch", "--quiet", "origin", f"refs/heads/{HISTORY_MAP}"], cwd=str(clone),
                       capture_output=True, stdin=subprocess.DEVNULL)
    if r.returncode == 0:
        blob = subprocess.run(["git", "show", f"FETCH_HEAD:{EXCLUDED_ANCHORS}"], cwd=str(clone),
                              capture_output=True, stdin=subprocess.DEVNULL)
        if blob.returncode == 0:
            dest.write_bytes(blob.stdout)
            return dest, DL.t("export.known_dead_from", where=f"{HISTORY_MAP}:{EXCLUDED_ANCHORS}")
    return None, DL.t("export.known_dead_none", where=f"{HISTORY_MAP}:{EXCLUDED_ANCHORS}")


def verify(rules: Rules, out: Path, source: str | None = None) -> list[Gate]:
    """받은 그대로를 격리 폴더 · 빈 가상환경에서 설치 · 적용 · 검사 · 시험한다([SR-139]<!--r473781334833-->).

    받는 곳은 `source`(보내기 전 정리 사본 등) · 없으면 공개용 원격이다.
    🔴 공개 «뒤» 에는 원격이 곧 공개본이라, 원격에서 받아 재면 «보내기 전 검증» 이 아니다 —
       그때는 `--push` 없이 내보낸 사본(`<out>/copy`)을 잰다. 정리가 결정적이라 다시 내보내면 같은 SHA 가 나간다.
    🔴 실제 홈은 건드리지 않는다 — 하위 명령은 가짜 홈 환경으로 돌고, 끝에 실제 홈의 지문을 견준다.
    🔴 MCP 등록은 건너뛴다(`-SkipMcp`) — `claude mcp add` 는 그 장치의 Claude 설정을 쓴다.
    """
    src = source or rules.remote
    if not src:
        raise SystemExit(DL.t("export.no_source"))
    base = out / VERIFY_DIR
    ws, home, venv = base / "ws", base / "home", base / "venv"
    clone = ws / clone_name(rules, src)
    ws.mkdir(parents=True, exist_ok=True)
    home.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "--quiet", src, str(clone)], check=True, capture_output=True)
    prepare_clone(clone)
    real = Path.home()
    before = home_snapshot(real)
    mirror_cli_homes(real, home)
    env = verify_env(home)
    logs = base / "logs"
    logs.mkdir(exist_ok=True)

    def step(key: str, cmd: list[str], cwd: Path, extra: dict | None = None, note: str = "") -> Gate:
        r = subprocess.run(cmd, cwd=str(cwd), env={**env, **(extra or {})}, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
        log = logs / f"{len(list(logs.iterdir())) + 1:02d}_{key}.txt"
        head = f"# {note}\n" if note else ""
        _write(log, f"{head}$ {' '.join(cmd)}\n\n{r.stdout}\n{r.stderr}")
        return Gate(DL.t(f"export.step_{key}"), r.returncode == 0, f"exit {r.returncode} — {log}")

    install, boot = clone / "install" / "install.ps1", clone / "install" / "bootstrap_profile.ps1"
    root_arg = "-WorkspaceRoot '" + str(ws).replace("'", "''") + "'"
    gates = [
        step("install", pwsh_cmd(install), clone),
        step("install_check", pwsh_cmd(install, "-Validate"), clone),
        step("apply", pwsh_cmd(boot, root_arg, "-SkipMcp"), clone),
        step("apply_check", pwsh_cmd(boot, root_arg, "-Validate"), clone),
    ]
    subprocess.run([sys.executable, "-m", "venv", str(venv)], check=True, capture_output=True)
    vpy = str(_venv_python(venv))
    gates.append(step("packages", [vpy, "-m", "pip", "install", "--quiet", *REQUIRED_PY], clone))
    gates.append(step("checks", [vpy, "-X", "utf8", "scripts/check_all.py", "--root", "."], clone))
    # 뺀 닻 목록은 시험 단계에만 — tag-peek 검사가 그 번호만 «닻 없음» 셈에서 뺀다([SDD_tag_tool §16]<!--r678006650716-->)
    known, note = _verify_known_dead(clone, source, base / EXCLUDED_ANCHORS)
    gates.append(step("tests", [vpy, "-X", "utf8", "-m", "pytest", "tests", "-q", "-rfE", "-p", "no:cacheprovider"],
                      clone, {KNOWN_DEAD_ENV: str(known)} if known else None, note))
    after = home_snapshot(real)
    moved = [rel for rel in WATCH if before[rel] != after[rel]]
    gates.append(Gate(DL.t("export.gate_real_home"), not moved,
                      DL.t("export.home_changed", places=", ".join(moved)) if moved
                      else DL.t("export.home_same", count=len(WATCH))))
    return gates


def gate_line(g: Gate) -> str:
    """관문 결과 한 줄 — 통과 · 실패와 이름, 있으면 자세한 말."""
    name = ("export.gate_pass" if g.ok else "export.gate_fail") + ("_detail" if g.detail else "")
    return DL.t(name, gate=g.name, detail=g.detail)


def main() -> int:
    DL.bind_from_argv(flags=("--repo",))  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("export.help.description"))
    ap.add_argument("--repo", type=Path, default=HERE.parent, help=DL.t("export.help.repo"))
    ap.add_argument("--out", type=Path, default=None,
                    help=DL.t("export.help.out"))
    ap.add_argument("--clean", type=Path, nargs="+", default=None, metavar=DL.t("export.help.metavar_out"),
                    help=DL.t("export.help.clean"))
    ap.add_argument("--config", type=Path, default=None, help=DL.t("export.help.config"))
    ap.add_argument("--push", action="store_true", help=DL.t("export.help.push"))
    ap.add_argument("--no-self", action="store_true", help=DL.t("export.help.no_self"))
    ap.add_argument("--keep", action="store_true",
                    help=DL.t("export.help.keep"))
    ap.add_argument("--verify", action="store_true",
                    help=DL.t("export.help.verify"))
    ap.add_argument("--source", default=None,
                    help=DL.t("export.help.source"))
    ap.add_argument("--retry", type=Path, default=None, metavar=DL.t("export.help.metavar_out"),
                    help=DL.t("export.help.retry"))
    a = ap.parse_args()
    repo = a.repo.resolve()
    DL.bind(repo)
    if a.clean:                                     # 출력을 지우는 길은 이것 하나다([DD-TM-10]<!--r500991567046-->)
        return clean(repo, a.clean, load_rules(a.config or repo / "local.config.yaml"))
    config = a.config or repo / "local.config.yaml"
    if a.retry:                                     # 흔들린 관문만 다시 — 보낼 때는 늘 전부 다시 돈다(Q-539 (4))
        if a.push or a.verify:
            raise SystemExit(DL.t("export.retry_push_refused"))
        rules = load_rules(config)
        out = a.retry.resolve()
        print(DL.t("export.output", out=out))
        try:
            return retry(a, repo, out, rules, rules_fingerprint(rules))
        finally:
            if a.keep:
                print(DL.t("export.kept", out=out))
            elif gone := sweep(out):
                print(DL.t("export.swept", gone=" · ".join(gone)))
    rules = None
    if a.out:                                       # 0 자리를 본다 — 아무것도 만들기 전에(SR-169)
        out = a.out.resolve()
        if why := check_out_place(repo, out):
            raise SystemExit(DL.t("export.out_inside", why=why))
    else:                                           # 0 자리를 정한다 — 장치 설정의 기본 자리 아래 회차 폴더
        rules = load_rules(config)
        out = default_out(repo, rules, "verify" if a.verify else "push" if a.push else "export")
    if out.exists() and any(out.iterdir()):
        raise SystemExit(DL.t("export.out_not_empty", out=out))
    print(DL.t("export.output", out=out))              # 맨 먼저 — 공개 뒤 검증(--source)과 뒷정리(--clean)가 이 경로를 받는다
    rules = rules or load_rules(config)
    if a.verify:
        gates = verify(rules, out, a.source)
        for g in gates:
            print(gate_line(g))
        print(DL.t("export.verify_passed" if all(g.ok for g in gates) else "export.verify_failed"))
        return 0 if all(g.ok for g in gates) else 1
    dirty = _git("status", "--porcelain", cwd=repo)
    if dirty.strip():
        print(DL.t("export.dirty_tree"))
    fp = rules_fingerprint(rules)
    notice = rules_notice(repo, fp)                 # 정리 «전» 에 알린다 — 멈추지 않는다(SR-166)
    if notice:
        print(notice)
    try:
        return _export(a, repo, out, rules, fp)
    finally:
        # 8 걷는다 — 어느 단에서 끝났든(관문 실패 · 예외 포함) 규칙 파일과 기준 사본을 지운다(SR-167)
        if a.keep:
            print(DL.t("export.kept", out=out))
        elif gone := sweep(out):
            print(DL.t("export.swept", gone=" · ".join(gone)))


GATES_RECORD = "gates.json"   # 회차의 관문 기록 — 원본 커밋 · 규칙 지문 · 관문마다 통과 여부(Q-539 (4))


def run_gates(a: argparse.Namespace, repo: Path, r: Export, work: Path, rules: Rules,
              only: set[str] | None = None, kept: dict[str, bool] | None = None) -> list[tuple[str, Gate]]:
    """관문 여섯을 그 차례로 — 열쇠와 결과의 짝. `only` 를 주면 그 열쇠만 돌고 나머지는 앞 회차 결과(`kept`)를 옮겨 적는다."""
    def want(key: str) -> bool:
        return only is None or key in only

    def kept_gate(key: str, name: str) -> tuple[str, Gate]:
        return key, Gate(name, bool((kept or {}).get(key)), DL.t("export.retry_kept"))

    out: list[tuple[str, Gate]] = []
    out.append(("secrets", gate_secrets(r.copy, rules, work)) if want("secrets")
               else kept_gate("secrets", DL.t("export.gate_secrets")))
    out.append(("personal", gate_personal(r.copy, rules)) if want("personal")
               else kept_gate("personal", DL.t("export.gate_personal")))
    out.append(("anchors", gate_anchors(repo, r.copy)) if want("anchors")
               else kept_gate("anchors", DL.t("export.gate_anchors")))
    if a.no_self:
        out.append(("self", Gate(DL.t("export.gate_self"), False, DL.t("export.self_skipped"))))
    elif want("self"):
        out.append(("self", gate_self(repo, r.copy, work, rules, r.excluded_anchors, reuse=not a.push)))
    else:
        out.append(kept_gate("self", DL.t("export.gate_self")))
    since = None
    if rules.remote:
        out.append(("continuity", check_continuity(r.copy, rules.remote)) if want("continuity")
                   else kept_gate("continuity", DL.t("export.gate_continuity")))
        # 검토 범위는 앞선 공개본 «뒤» 다 — 정리가 결정적이라 그 끝이 새 사본에 같은 SHA 로 있다([DD-TM-08]<!--r461320478885-->)
        if _git_ok(r.copy, "rev-parse", "--verify", f"refs/remotes/public/{REF}"):
            since = _git("rev-parse", f"refs/remotes/public/{REF}", cwd=r.copy).strip()
    origins = origin_map(r.commit_map)              # 자리 · 보내기 결과에 원본 커밋을 함께 적는다(SR-164)
    out.append(("review", gate_review(r.copy, repo / REVIEW_DIR, since, origins=origins)) if want("review")
               else kept_gate("review", DL.t("export.gate_review")))
    return out


def record_gates(work: Path, repo: Path, fp: str, gates: list[tuple[str, Gate]]) -> None:
    """회차의 관문 기록 — `--retry` 가 읽는다. 원본 커밋과 규칙 지문을 함께 둔다."""
    _write(work / GATES_RECORD, json.dumps({
        "source": _git("rev-parse", REF, cwd=repo).strip(), "fingerprint": fp,
        "gates": {k: g.ok for k, g in gates}}, ensure_ascii=False, indent=1) + "\n")


def retry(a: argparse.Namespace, repo: Path, out: Path, rules: Rules, fp: str) -> int:
    """흔들린 관문만 다시 돈다 — 앞 회차 출력을 받아, 원본 커밋과 규칙 지문이 같을 때만(Q-539 (4) · [SDD_deploy §14.5]<!--r278285981390-->).

    🔴 다르면 다시 돌지 않고 까닭을 알린다(판정하지 않는다 — SR-28). 보낼 때(`--push`)는 이 길을 쓰지 않는다 — main 이 막는다.
    🔴 관문이 스스로 다시 돌지 않는다 — 사람이 고른다. 흔들림이 기록에 남는다.
    """
    work = out / WORK_DIR
    rec_file = work / GATES_RECORD
    if not rec_file.is_file() or not (out / COPY_DIR).is_dir():
        print(DL.t("export.retry_no_record", out=out))
        return 1
    rec = json.loads(rec_file.read_text(encoding="utf-8"))
    source = _git("rev-parse", REF, cwd=repo).strip()
    if rec.get("source") != source or rec.get("fingerprint") != fp:
        print(DL.t("export.retry_mismatch", was=str(rec.get("source", ""))[:8], now=source[:8],
                   same_rules="yes" if rec.get("fingerprint") == fp else "no"))
        return 1
    r = Export(copy=out / COPY_DIR, commit_map=out / COMMIT_MAP, excluded_anchors=out / EXCLUDED_ANCHORS)
    if not r.excluded_anchors.is_file():
        r.excluded_anchors = None
    failed = {k for k, ok in rec.get("gates", {}).items() if not ok}
    gates = run_gates(a, repo, r, work, rules, only=failed, kept=rec.get("gates", {}))
    record_gates(work, repo, fp, gates)
    for _, g in gates:
        print(gate_line(g))
    ok = all(g.ok for _, g in gates)
    print(DL.t("export.gates_passed" if ok else "export.gates_failed"))
    return 0 if ok else 1


def _export(a: argparse.Namespace, repo: Path, out: Path, rules: Rules, fp: str) -> int:
    """[SDD_deploy §14.1]<!--r505962367531--> 의 1 ~ 7 — 8(걷기)은 main 이 붙인다."""
    r = export_copy(repo, out, rules)
    n = _git("rev-list", "--count", REF, cwd=r.copy).strip()
    n_anchors = len(r.excluded_anchors.read_bytes().splitlines())
    print(DL.t("export.copy_summary", copy=r.copy, commits=n, paths=len(r.excluded), anchors=n_anchors,
               commit_map=r.commit_map))
    work = out / WORK_DIR
    gates = run_gates(a, repo, r, work, rules)
    record_gates(work, repo, fp, gates)
    origins = origin_map(r.commit_map)
    gates = [g for _, g in gates]
    for g in gates:
        print(gate_line(g))
    if not all(g.ok for g in gates):
        print(DL.t("export.gates_failed"))
        return 1
    if not a.push:
        print(DL.t("export.gates_passed"))
        return 0
    if not rules.remote:
        print(DL.t("export.no_remote"))
        return 1
    head = push_public(r.copy, r.commit_map, rules, r.excluded_anchors)
    source = origins.get(head, "")
    print(DL.t("export.pushed", head=head[:8], source=source[:8], anchors=n_anchors))
    copied = record_push(repo, head, source, fp, rules)
    # 갈래마다 그 문장의 자리표시만 넘긴다 — 사본이 없는 갈래에 `copied=None` 을 넘기면 두 갈래가 같은 값을 받는다고 읽힌다(Q-568)
    if copied:
        print(DL.t("export.push_logged_copied", log=PUSH_LOG, copied=copied))
    else:
        print(DL.t("export.push_logged", log=PUSH_LOG))
    return 0


if __name__ == "__main__":
    sys.exit(main())
