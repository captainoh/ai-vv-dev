#!/usr/bin/env python
"""체계 변경이력 «색인» 생성기 — Changelog/ 의 로그 파일에서 CHANGELOG.md 표를 만든다.

왜 생성기인가
  색인을 손으로 쓰면 로그 파일의 제목·대상을 고칠 때마다 두 곳이 갈라진다(작업 원칙 [21]).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.

로그 파일에서 읽는 것 (형식은 체계 §4.1 머리글 표 규약을 따른다)
  H1        `# <날짜> · <판> — <제목>`   (판은 없을 수 있다: `# <날짜> · <제목>`)
  머리글 표 `| **대상** | <절 목록> |`

사용
  python scripts/gen_changelog_index.py --root <저장소 루트>
  python scripts/gen_changelog_index.py --root . --check   # 갱신이 필요한지만 본다(exit 1)
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REL_DIR = "documents/documentation_system/Changelog"
REL_INDEX = "documents/documentation_system/CHANGELOG.md"

# 표 위쪽(머리글·주의)은 사람이 쓴다. 생성기는 «표 본문» 만 갈아 끼운다.
TABLE_HEAD = "| 날짜 | 판 | 제목 | 대상 |\n|---|---|---|---|\n"

H1 = re.compile(r"^#\s+(20\d\d-\d\d-\d\d)\s*·\s*(?:([^\s—]+)\s*—\s*)?(.+?)\s*$", re.M)
TARGET = re.compile(r"^\|\s*\*\*대상\*\*\s*\|\s*(.+?)\s*\|\s*$", re.M)


def parse(path: Path) -> tuple[str, str, str, str] | None:
    text = path.read_text(encoding="utf-8")
    m = H1.search(text)
    if not m:
        return None
    date, ver, title = m.group(1), (m.group(2) or ""), m.group(3)
    t = TARGET.search(text)
    return date, ver, title, (t.group(1) if t else "—")


def build(root: Path) -> str:
    rows: list[tuple[str, str, str, str, str]] = []
    for f in sorted((root / REL_DIR).glob("change_log_*.md")):
        got = parse(f)
        if not got:
            print(f"  (skip) 머리 형식을 못 읽음: {f.name}", file=sys.stderr)
            continue
        date, ver, title, target = got
        rows.append((date, ver, title, target, f.name))
    # 날짜 내림차순 · 같은 날은 «판 번호» 내림차순.
    #   🔴 문자열로 비교하면 v7.9 > v7.11 이 된다 — 숫자 조각으로 갈라 비교한다.
    def vkey(ver: str) -> tuple:
        nums = [int(x) for x in re.findall(r"\d+", ver)]
        return (1 if ver.startswith("v") else 0, nums)

    rows.sort(key=lambda r: (r[0], vkey(r[1]), r[4]), reverse=True)
    out = [TABLE_HEAD]
    for date, ver, title, target, name in rows:
        v = f"`{ver}`" if ver else "—"
        out.append(f"| {date} | {v} | [{title}](Changelog/{name}) | {target} |\n")
    return "".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    idx = root / REL_INDEX
    if not idx.is_file():
        print(f"[gen_changelog] 색인이 없다: {idx}", file=sys.stderr)
        return 2

    cur = idx.read_text(encoding="utf-8")
    head = cur.split(TABLE_HEAD)[0] if TABLE_HEAD in cur else cur
    new = head + build(root)

    if new == cur:
        print("[gen_changelog] 이미 최신")
        return 0
    if a.check:
        print("[gen_changelog] 🔴 색인이 로그와 어긋난다 — --check 없이 다시 실행할 것")
        return 1
    idx.write_text(new, encoding="utf-8")
    print(f"[gen_changelog] 색인 갱신: {idx}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
