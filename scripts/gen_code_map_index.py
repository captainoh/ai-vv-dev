#!/usr/bin/env python
"""박제 지도 «색인» 생성기 — `Analysis/code_map/README.md` 의 표를 만든다.

설계: `SDD_DS` §3.30<!--r441646677868--> (`DD-DS-33`) · 요구: `SR-185` · 규격: [박제지도]<!--r519830492315-->
  documents/SDD/040_SDD_documentation_system/036_code_map_undecided.md

무엇을 세나
  지도마다 «읽은 시점(`basis_commit`) 뒤로 그 지도가 읽은 코드 파일(`covers`) 가운데 몇 개가 바뀌었나».
  🔴 지도를 고치지 않는다 — 지도는 박제다. 낡음은 «짚는» 것이 아니라 «센다».
  🔴 `basis_commit` 을 이력에서 못 찾으면 «알 수 없음» 이다 — 0 은 «지금 코드와 같다» 로 읽힌다.
  `covers` 에 폴더가 적혔으면 그 아래 바뀐 파일을 센다(git 의 경로 지정이 그렇게 푼다).
  🔴 미커밋 변경도 센다 — `basis_commit` 과 «작업 트리» 를 견주고, 아직 추적하지 않는 새 파일도 든다.
     근거 파일을 고친 변경과 색인을 한 커밋에 담으려고. `basis..HEAD` 만 세면 근거 파일을 처음 고친
     커밋 직후 색인이 낡는다(2026-11-04 시범 사례 C10 · `DD-DS-33`).

한 줄
  Unit(폴더) · 주제 · 최신 판 날짜 · 이전 판 수 · 기준 커밋 · 그 뒤 바뀐 근거 파일 수.
  지도 파일 이름은 `<주제>_<YYYY-MM-DD>.md` 다 — 이 꼴이 아닌 파일은 건너뛰고 알린다.

씨앗
  `code_map/README.md` 가 «이미 있는» 루트에서만 돈다 — `gen_works_index` 와 같은 규약이다.
  표 위(머리글)는 사람이 쓴다 — 생성기는 표 본문만 갈아 끼운다(머리글 보존형 · `DD-DS-29`).
  🔴 표 «뒤» 도 남긴다 — 씨앗의 변경이력 · 용어 요약표는 표 아래에 산다(작업 원칙 WP-17 · 시범 사례 C9).
     아직 표가 없는 씨앗이면 첫 `## 변경이력` · `## 용어 요약표` 앞에 표를 넣는다 — 없으면 끝에.

사용
  python scripts/gen_code_map_index.py --root <저장소 루트>
  python scripts/gen_code_map_index.py --root . --check   # 갱신이 필요한지만 본다(exit 1)
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

from gen_common import same_ignoring_updated, write_generated  # noqa: E402

DOCS = "documents"
MAP_DIR = ("Analysis", "code_map")
INDEX = "README.md"
UNKNOWN = "알 수 없음"

TABLE_HEAD = ("| Unit | 주제 | 최신 판 | 이전 판 | 기준 커밋 | 그 뒤 바뀐 근거 파일 |\n"
              "|---|---|---|---:|---|---:|\n")

MAP_NAME = re.compile(r"^(?P<topic>.+)_(?P<date>\d{4}-\d{2}-\d{2})\.md$")
FM_BLOCK = re.compile(r"\A---\n(.*?)\n---\n", re.S)
FM_TAG = re.compile(r"^tag:\s*t(\d{12,})\s*$", re.M)


def _read_lf(path: Path) -> str:
    return path.read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


def frontmatter_value(fm: str, key: str) -> list[str]:
    """머리말의 값 — 한 줄 값 · 대괄호 목록 · `- ` 줄 목록을 다 받는다. 없으면 빈 목록."""
    lines = fm.split("\n")
    for i, line in enumerate(lines):
        if not line.startswith(key + ":"):
            continue
        rest = line.split(":", 1)[1].strip()
        if rest.startswith("["):
            buf = rest
            j = i
            while "]" not in buf and j + 1 < len(lines):
                j += 1
                buf += " " + lines[j].strip()
            inner = buf[buf.find("[") + 1: buf.rfind("]")]
            return [x.strip() for x in inner.split(",") if x.strip()]
        if rest:
            return [rest.split("#", 1)[0].strip()]
        out = []
        for nxt in lines[i + 1:]:
            m = re.match(r"^\s+-\s+(.+?)\s*$", nxt)
            if not m:
                break
            out.append(m.group(1).split("#", 1)[0].strip())
        return out
    return []


def changed_count(repo: Path, basis: str, covers: list[str]) -> str:
    """`basis_commit` 뒤에 바뀐 `covers` 파일 수 — 작업 트리의 미커밋 변경 · 추적 전 새 파일도 든다.

    기준 커밋을 못 찾으면 «알 수 없음».
    """
    if not basis or not covers:
        return UNKNOWN
    ok = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet",
                         f"{basis}^{{commit}}"], capture_output=True, text=True)
    if ok.returncode != 0:
        return UNKNOWN
    out = subprocess.run(["git", "-C", str(repo), "diff", "--name-only", basis, "--", *covers],
                         capture_output=True, text=True, encoding="utf-8")
    new = subprocess.run(["git", "-C", str(repo), "ls-files", "--others", "--exclude-standard",
                          "--", *covers], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0 or new.returncode != 0:
        return UNKNOWN
    changed = {p for p in (out.stdout + "\n" + new.stdout).splitlines() if p.strip()}
    return str(len(changed))


def build(code_map: Path, repo: Path) -> tuple[str, list[str]]:
    """`(표 본문, 건너뛴 파일)` — Unit · 주제 순. 지도 파일은 읽기만 한다."""
    groups: dict[tuple[str, str], list[tuple[str, Path]]] = {}
    skipped: list[str] = []
    for unit in sorted(p for p in code_map.iterdir() if p.is_dir()):
        for f in sorted(unit.glob("*.md")):
            m = MAP_NAME.match(f.name)
            if not m:
                skipped.append(f.relative_to(code_map).as_posix())
                continue
            groups.setdefault((unit.name, m.group("topic")), []).append((m.group("date"), f))
    rows = []
    for (unit, topic), versions in sorted(groups.items()):
        versions.sort()
        date, latest = versions[-1]
        text = _read_lf(latest)
        fm_m = FM_BLOCK.match(text)
        fm = fm_m.group(1) if fm_m else ""
        basis = (frontmatter_value(fm, "basis_commit") or [""])[0]
        covers = frontmatter_value(fm, "covers")
        key = f"<!--r{t.group(1)}-->" if (t := FM_TAG.search(fm)) else ""
        rel = latest.relative_to(code_map).as_posix()
        shown = f"`{basis[:8]}`" if basis else UNKNOWN
        rows.append(f"| `{unit}` | [{topic}]({rel}){key} | {date} | {len(versions) - 1} | "
                    f"{shown} | {changed_count(repo, basis, covers)} |\n")
    return TABLE_HEAD + "".join(rows), skipped


def _doc_roots(root: Path) -> list[Path]:
    """문서 루트 «전부» — 정본은 `check_docs.doc_roots_or_self` 다(사본을 두지 않는다)."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


_SEED_TAIL = re.compile(r"^## (변경이력|용어 요약표)", re.M)


def split_seed(cur: str) -> tuple[str, str]:
    """`(표 앞, 표 뒤)` — 생성기는 그 사이의 표만 갈아 끼운다.

    표가 있으면 표 머리 앞과 마지막 표 행 뒤로 가른다.
    아직 표가 없으면 첫 `## 변경이력` · `## 용어 요약표` 앞으로 가르고, 그것도 없으면 끝이다.
    """
    if TABLE_HEAD in cur:
        head, rest = cur.split(TABLE_HEAD, 1)
        lines = rest.split("\n")
        i = 0
        while i < len(lines) and lines[i].startswith("|"):
            i += 1
        return head, "\n".join(lines[i:])
    if m := _SEED_TAIL.search(cur):
        return cur[:m.start()], "\n" + cur[m.start():]
    return cur, ""


def run_root(doc_root: Path, check: bool, top: Path) -> int:
    code_map = doc_root.joinpath(DOCS, *MAP_DIR)
    idx = code_map / INDEX
    if not idx.is_file():
        return 0
    raw = idx.read_bytes()
    cur = raw.decode("utf-8").replace("\r\n", "\n")
    head, tail = split_seed(cur)
    table, skipped = build(code_map, doc_root)
    new = head + table + tail
    for name in skipped:
        print(f"  (skip) 지도 이름이 «<주제>_<YYYY-MM-DD>.md» 꼴이 아니다: {name}", file=sys.stderr)
    rel = idx.relative_to(top).as_posix() if idx.is_relative_to(top) else idx.as_posix()
    n = table.count("\n") - 2
    if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
        print(f"[gen_code_map] 이미 최신: {rel} ({n}건)")
        return 0
    if check:
        print(f"[gen_code_map] 🔴 색인이 지도 · 코드와 어긋난다: {rel}")
        print("  --check 없이 다시 실행할 것")
        return 1
    write_generated(idx, new)
    print(f"[gen_code_map] 색인 갱신: {rel} ({n}건)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다(exit 1)")
    a = ap.parse_args()
    top = Path(a.root).resolve()
    roots = _doc_roots(top)
    if not any(r.joinpath(DOCS, *MAP_DIR, INDEX).is_file() for r in roots):
        print(f"[gen_code_map] 대상이 없다: {DOCS}/{'/'.join(MAP_DIR)}/{INDEX} 가 있는 루트에서만 돈다",
              file=sys.stderr)
        return 0
    rc = 0
    for r in roots:
        rc |= run_root(r, a.check, top)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
