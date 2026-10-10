#!/usr/bin/env python
"""주석·문서 정합성 스윕의 후보 추출기 — 회차마다 손으로 짜던 스크립트를 도구로 둔다.

왜 도구인가 (doc_checker Phase 249 · `Q-286`)
  1·2회차가 후보 추출을 손 스크립트로 다시 짰고, 2회차가 *«한 번 더 손으로 짜게 되면
  그때 도구로 둔다»* 고 넘겼다. 주기가 2주로 바뀌어 회차가 계속 온다(2026-10-10).

셈법 — 2회차 분석의 «세는 규칙» 그대로다
  🔴 회차 사이에 셈법을 바꾸지 않는다 — 바꾸면 결과를 견줄 수 없다.
  1 잘못 붙인 열쇠  소스(`tests/` · `.md` 제외)의 `[라벨]<!--r번호-->` — 라벨의 `§번호` 와
                    사전(`documents/Tag.md`) «절» 칸 앞머리의 번호가 다르다
  2 회수된 규격    회차가 넘긴 낱말 표(정규식 · 무엇이 바뀌었나)를 바뀐 파일 전부에서 찾는다
  3 날짜 없는 수치  기준 커밋 뒤 «더해진 줄» 에서 `지금·현재·오늘·이제` 뒤 30자 안의
                    수+단위(`건·개·곳·줄·초·%·회`) — 날짜가 없는 줄만

판정은 하지 않는다
  후보만 낸다 — 진짜인지는 사람이 읽고 정한다. 그래서 `check_all` 에 넣지 않았다.
  🔴 갈래 1 은 «비교한 수 · 건너뛴 수» 를 함께 낸다 — 사전의 «절» 칸이 번호가 아니면
     비교를 못 하는데, 그것을 0 으로 내면 «거짓 0» 이 된다.

사용
  python scripts/sweep_candidates.py --root . --base <기준 커밋> --words <낱말 표>
  낱말 표: 한 줄에 `정규식<TAB>무엇이 바뀌었나` · `#` 로 시작하면 주석
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

DIRS = ["scripts", "hooks", "tests", "install", "adapters", "skills", "documents/Guide"]
TAG_FILE = "documents/Tag.md"
# 🔴 자기 자신과 그 시험은 셈법의 낱말을 «담고» 있어 늘 걸린다 — 후보에서 뺀다.
SELF = {"scripts/sweep_candidates.py", "tests/test_sweep_candidates.py"}

DICT_ROW = re.compile(r"^\|\s*[^|]+?\s*\|\s*`(?P<num>\d{12,})`\s*\|")
LEADING = re.compile(r"^(\d+(?:\.\d+)*)\b")
KEYED = re.compile(r"\[(?P<label>[^\]]*?§\s*(?P<sec>\d+(?:\.\d+)*)[^\]]*)\]<!--r(?P<num>\d{12,})-->")
NOW = re.compile(r"(지금|현재|오늘|이제)(?P<tail>.{0,30})")
COUNT = re.compile(r"\d[\d,]*\s*(건|개|곳|줄|초|%|회)")
DATE = re.compile(r"20\d\d-\d\d(-\d\d)?")
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def read_sections(root: Path) -> dict[str, str | None]:
    """닻 번호 → 그 닻이 걸린 절의 번호. «절» 칸이 번호로 시작하지 않으면 None.

    «절» 칸은 끝에서 두 번째 칸이다 — 7열 옛 판과 8열 새 판이 같은 자리에서 읽힌다.
    """
    f = root / TAG_FILE
    out: dict[str, str | None] = {}
    if not f.is_file():
        return out
    for line in f.read_text(encoding="utf-8").splitlines():
        m = DICT_ROW.match(line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        lead = LEADING.match(cells[-2]) if len(cells) >= 2 else None
        out.setdefault(m["num"], lead.group(1) if lead else None)
    return out


def wrong_keys(text: str, sections: dict[str, str | None]
               ) -> tuple[list[tuple[int, str, str, str]], int, int]:
    """갈래 1 — ([(줄, 라벨, 라벨의 절, 닻의 절)], 비교한 수, 건너뛴 수)."""
    found, compared, skipped = [], 0, 0
    for n, line in enumerate(text.splitlines(), 1):
        for m in KEYED.finditer(line):
            want = sections.get(m["num"])
            if want is None:                       # 모르는 닻 · 번호가 아닌 절 칸
                skipped += 1
                continue
            compared += 1
            if m["sec"] != want:
                found.append((n, m["label"].strip(), m["sec"], want))
    return found, compared, skipped


def read_words(path: Path) -> list[tuple[str, str]]:
    """낱말 표 — `정규식<TAB>무엇이 바뀌었나`. 빈 줄과 `#` 줄은 건너뛴다."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        pat, _, desc = line.partition("\t")
        out.append((pat.strip(), desc.strip()))
    return out


def retired_words(text: str, words: list[tuple[str, str]]) -> list[tuple[int, str, str]]:
    """갈래 2 — [(줄, 무엇이 바뀌었나, 그 줄)]."""
    pats = [(re.compile(p), d) for p, d in words]
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        for pat, desc in pats:
            if pat.search(line):
                out.append((n, desc, line.strip()))
    return out


def undated_numbers(lines: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """갈래 3 — [(줄, 그 줄)]. «더해진 줄» 만 넘겨받는다."""
    out = []
    for n, line in lines:
        if DATE.search(line):
            continue
        if any(COUNT.search(m["tail"]) for m in NOW.finditer(line)):
            out.append((n, line.strip()))
    return out


def _git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True,
                          text=True, encoding="utf-8", errors="replace").stdout


def changed_files(root: Path, base: str, dirs: list[str]) -> list[str]:
    """기준 커밋 뒤 바뀐 파일 중 «지금 있는 것»."""
    names = _git(root, "diff", "--name-only", base, "HEAD", "--", *dirs).splitlines()
    return sorted(n for n in names if n and (root / n).is_file() and n not in SELF)


def added_lines(root: Path, base: str, path: str) -> list[tuple[int, str]]:
    """기준 커밋 뒤 «더해진 줄» — 지금 파일의 줄 번호와 함께."""
    out, n = [], 0
    for line in _git(root, "diff", "-U0", base, "HEAD", "--", path).splitlines():
        h = HUNK.match(line)
        if h:
            n = int(h.group(1))
            continue
        if line.startswith("+") and not line.startswith("+++"):
            out.append((n, line[1:]))
            n += 1
    return out


def run(root: Path, base: str, dirs: list[str], words: list[tuple[str, str]]) -> dict:
    sections = read_sections(root)
    res = {"files": changed_files(root, base, dirs), "wrong_keys": [], "compared": 0,
           "skipped": 0, "retired": [], "undated": [], "added": 0}
    for rel in res["files"]:
        text = (root / rel).read_text(encoding="utf-8", errors="replace")
        if not rel.endswith(".md") and not rel.startswith("tests/"):
            found, c, s = wrong_keys(text, sections)
            res["compared"] += c
            res["skipped"] += s
            res["wrong_keys"] += [(rel, *f) for f in found]
        res["retired"] += [(rel, *r) for r in retired_words(text, words)]
        lines = added_lines(root, base, rel)
        res["added"] += len(lines)
        res["undated"] += [(rel, *u) for u in undated_numbers(lines)]
    return res


def main() -> int:
    ap = argparse.ArgumentParser(description="주석·문서 정합성 스윕 — 후보 추출기 (판정은 사람이 한다)")
    ap.add_argument("--root", default=".")
    ap.add_argument("--base", required=True, help="기준 커밋 — 이 회차가 «그 뒤에 바뀐 것» 을 센다")
    ap.add_argument("--words", help="갈래 2 의 낱말 표 (정규식<TAB>무엇이 바뀌었나)")
    ap.add_argument("--dirs", nargs="+", default=DIRS)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    words = read_words(Path(a.words)) if a.words else []
    r = run(root, a.base, a.dirs, words)
    src = sum(1 for f in r["files"] if not f.endswith(".md"))
    print(f"[sweep] 기준 {a.base} · 대상 파일 {len(r['files'])} (소스 {src} · 문서 {len(r['files']) - src})")
    print(f"── 1 잘못 붙인 열쇠 — 비교 {r['compared']} · 건너뜀 {r['skipped']} · 후보 {len(r['wrong_keys'])}")
    for f, n, label, sec, want in r["wrong_keys"]:
        print(f"  {f}:{n}  [{label}] — 라벨의 §{sec} · 닻의 절 {want}")
    print(f"── 2 회수된 규격 — 낱말 {len(words)} · 후보 {len(r['retired'])}")
    for f, n, desc, line in r["retired"]:
        print(f"  {f}:{n}  ({desc}) {line[:120]}")
    print(f"── 3 날짜 없는 수치 — 더해진 줄 {r['added']} · 후보 {len(r['undated'])}")
    for f, n, line in r["undated"]:
        print(f"  {f}:{n}  {line[:120]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
