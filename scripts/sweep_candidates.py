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

갈래 1 의 넓힌 맞댐 (doc_checker Phase 268 · 4회차 · `Q-298`)
  건너뜀이 3회차 7 에서 4회차 16 으로 늘어 넓혔다(사용자 결정 · 2026-10-31).
  · 파일 닻(«절» 칸이 `(파일)`) — 그 파일의 제목 앞머리 번호에 라벨의 번호가 있나
  · 번호 없는 소절 — 닻이 선 줄 위로 더 얕은 제목 중 번호가 있는 첫 제목과 같나
  🔴 옛 «비교 · 건너뜀» 은 그대로 낸다 — 넓힌 맞댐은 그 건너뜀 안에서 따로 센다.

사용
  python scripts/sweep_candidates.py --root . --base <기준 커밋> --words <낱말 표>
  낱말 표: 한 줄에 `정규식<TAB>무엇이 바뀌었나` · `#` 로 시작하면 주석
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402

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
LINK = re.compile(r"\]\(([^)#]+)")
HEADING = re.compile(r"^(#{1,6})\s+§?(\d+(?:\.\d+)*)?")
FENCE = re.compile(r"^\s*(```|~~~)")
FILE_CELL = "(파일)"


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


def read_places(root: Path) -> dict[str, tuple[Path, str]]:
    """닻 번호 → (그 닻이 사는 파일, «절» 칸). 파일 칸의 링크는 사전 자리에서 푼다.

    파일 칸은 끝에서 세 번째 칸이다 — `read_sections()` 처럼 7열 · 8열이 같은 자리에서 읽힌다.
    """
    f = root / TAG_FILE
    out: dict[str, tuple[Path, str]] = {}
    if not f.is_file():
        return out
    for line in f.read_text(encoding="utf-8").splitlines():
        m = DICT_ROW.match(line)
        if not m:
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        link = LINK.search(cells[-3]) if len(cells) >= 3 else None
        if link:
            out.setdefault(m["num"], ((f.parent / link.group(1)).resolve(), cells[-2]))
    return out


def heading_numbers(text: str) -> list[tuple[int, int, str | None]]:
    """[(줄, 깊이, 앞머리 번호)] — 코드 블록 안의 `#` 줄은 제목이 아니다."""
    out, fenced = [], False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        m = None if fenced else HEADING.match(line)
        if m:
            out.append((n, len(m.group(1)), m.group(2)))
    return out


def _enclosing(text: str, num: str) -> str | None:
    """번호 없는 소절의 닻 — 그 줄 위로 더 얕은 제목 중 번호가 있는 첫 제목의 번호."""
    at = next((n for n, line in enumerate(text.splitlines(), 1) if f"<!--t{num}-->" in line), None)
    if at is None:
        return None
    heads = heading_numbers(text)
    depth = next((d for n, d, _ in heads if n == at), 7)
    for n, d, sec in reversed(heads):
        if n < at and d < depth and sec:
            return sec
    return None


def widened_keys(text: str, sections: dict[str, str | None],
                 places: dict[str, tuple[Path, str]]) -> tuple[list[tuple[int, str, str, str]], int, int]:
    """갈래 1 의 넓힌 맞댐 — 옛 셈법이 건너뛴 참조만 본다. (후보, 넓혀 맞댄 수, 남은 건너뜀)."""
    found, compared, left = [], 0, 0
    texts: dict[Path, str] = {}
    for n, line in enumerate(text.splitlines(), 1):
        for m in KEYED.finditer(line):
            if sections.get(m["num"]) is not None:          # 옛 셈법이 맞댔다
                continue
            path, cell = places.get(m["num"], (None, ""))
            if path is None or not path.is_file():
                left += 1
                continue
            body = texts.setdefault(path, path.read_text(encoding="utf-8", errors="replace"))
            if cell == FILE_CELL:
                have = {sec for _, _, sec in heading_numbers(body) if sec}
                want = DL.t("sweep.no_such_section")
                ok = m["sec"] in have
            else:
                want = _enclosing(body, m["num"]) or ""
                have = {want} if want else set()
                ok = m["sec"] == want
            if not have:
                left += 1
                continue
            compared += 1
            if not ok:
                found.append((n, m["label"].strip(), m["sec"], want))
    return found, compared, left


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
    sections, places = read_sections(root), read_places(root)
    res = {"files": changed_files(root, base, dirs), "wrong_keys": [], "compared": 0,
           "skipped": 0, "widened": 0, "left": 0, "retired": [], "undated": [], "added": 0}
    for rel in res["files"]:
        text = (root / rel).read_text(encoding="utf-8", errors="replace")
        if not rel.endswith(".md") and not rel.startswith("tests/"):
            found, c, s = wrong_keys(text, sections)
            res["compared"] += c
            res["skipped"] += s
            res["wrong_keys"] += [(rel, *f) for f in found]
            found, c, s = widened_keys(text, sections, places)
            res["widened"] += c
            res["left"] += s
            res["wrong_keys"] += [(rel, *f) for f in found]
        res["retired"] += [(rel, *r) for r in retired_words(text, words)]
        lines = added_lines(root, base, rel)
        res["added"] += len(lines)
        res["undated"] += [(rel, *u) for u in undated_numbers(lines)]
    return res


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("sweep.help.description"))
    ap.add_argument("--root", default=".")
    ap.add_argument("--base", required=True, help=DL.t("sweep.help.base"))
    ap.add_argument("--words", help=DL.t("sweep.help.words"))
    ap.add_argument("--dirs", nargs="+", default=DIRS)
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)
    words = read_words(Path(a.words)) if a.words else []
    r = run(root, a.base, a.dirs, words)
    src = sum(1 for f in r["files"] if not f.endswith(".md"))
    print(DL.t("sweep.head", base=a.base, files=len(r["files"]), sources=src, docs=len(r["files"]) - src))
    print(DL.t("sweep.wrong_keys_title", compared=r["compared"], skipped=r["skipped"], widened=r["widened"],
               left=r["left"], count=len(r["wrong_keys"])))
    for f, n, label, sec, want in r["wrong_keys"]:
        print(DL.t("sweep.wrong_key_row", file=f, line=n, label=label, sec=sec, want=want))
    print(DL.t("sweep.retired_title", words=len(words), count=len(r["retired"])))
    for f, n, desc, line in r["retired"]:
        print(f"  {f}:{n}  ({desc}) {line[:120]}")
    print(DL.t("sweep.undated_title", added=r["added"], count=len(r["undated"])))
    for f, n, line in r["undated"]:
        print(f"  {f}:{n}  {line[:120]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
