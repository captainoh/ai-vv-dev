#!/usr/bin/env python
"""규격버전 이행표 생성기 — Changelog/ 의 로그 파일에서 «버전마다 한 줄» 을 세운다.

왜 생성기인가 ([SDD_DS §3.16]<!--r901636723580--> · DD-DS-19)
  규격은 하루에 여러 번 오른다. 손으로 세면 반드시 빠지고, 빠진 버전은 줄이 없어
  «대조가 볼 것» 자체가 없어진다. 그래서 줄은 기계가 세우고 칸은 사람·AI 가 채운다.

무엇을 세우나
  로그 파일 하나 = 버전 하나다. 파일 이름이 버전을 담고 있어 그것을 재료로 쓴다.
  각 줄은 «이전 버전에서 이 버전으로 갈 때 무엇을 해야 하나» 를 담는다 — 전이(轉移)다.

두 가지를 함께 잰다 (`--check`)
  1) 실행 절차 칸이 «빈» 줄       — 아직 판단하지 않았다
  2) 버전 번호의 «끊김»            — 있으면 구간 계산이 성립하지 않는다([SR-93])

도입은 «래칫» 으로 시작한다
  이 표가 설 때 이미 200판이 넘게 쌓여 있었다. 전부를 빈 칸으로 울리면 경고가 죽는다.
  그래서 머리글의 «시작» 행이 «어느 판부터 채우나» 를 정하고, 그 앞은 조용하다.
  🔴 줄은 «전부» 선다 — 시작 행이 정하는 것은 «어디부터 채우라고 조르나» 뿐이다.
  소급은 별도 작업으로 «시작 행을 내리며» 한다.
  🔴 「빈 칸」과 「이행 없음」은 다르다 — 앞은 미판단이라 울리고 뒤는 판단이라 조용하다.
  🔴 두 실행으로 가르지 않는다 — 가르면 한쪽만 돌게 된다.

사용
  python scripts/gen_migration_table.py --root <저장소 루트>
  python scripts/gen_migration_table.py --root . --check         # 어긋남만 본다(exit 1)
  python scripts/gen_migration_table.py --root . --since v8.180  # 구간만 찍는다([SR-93])
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
import display_language as DL  # noqa: E402
from gen_common import (inherited_frontmatter, same_ignoring_updated,  # noqa: E402
                        write_generated)
from migration_table_path import TABLE_REL  # noqa: E402,F401 — 경로는 그 모듈이 정본이다 · 이 이름을 지킨다(check_all 15단계 · edition_step)

# 로그 파일 이름에서 버전을 뽑는다 — `change_log_<날짜>_v<판>_<슬러그>.md`
FILE_VER = re.compile(r"_v(\d+)\.(\d+)_")
# 이행표의 한 줄 — `| v8.188 | <절차> |`
ROW = re.compile(r"^\|\s*(v\d+\.\d+)\s*\|(.*)\|\s*$")
# 머리글의 «시작» 행 — 어느 판부터 빈 칸을 조르나 (래칫)
START = re.compile(r"^\|\s*\*\*시작\*\*\s*\|\s*`?(v\d+\.\d+)`?")

NONE_MARK = "이행 없음"          # 판단했고 할 일이 없다 — 빈 칸과 다르다
LOG_REL = "documents/documentation_system/Changelog"

HEADER = """---
type: reference
updated: {today}
status: {status}
tag: {tag}
---

# 규격버전 이행표 — 어느 버전으로 갈 때 무엇을 하나

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **성격** | **생성물** — 줄은 기계가 세우고 **실행 절차 칸은 사람·AI 가 채운다** |
| **다시 만들기** | `python scripts/gen_migration_table.py --root .` |
| **설계** | [DD-DS-19](../SDD/040_SDD_documentation_system/032_edition.md)<!--r901636723580--> |
| **시작** | `{start}` — 이 버전부터 빈 칸을 «조른다». 앞은 소급 대상이라 조용하다 |

> **한 줄은 «전이» 다** — 이전 버전에서 그 버전으로 갈 때 따르는 쪽이 할 일을 담는다.
> **빈 칸과 「{none}」은 다르다** — 빈 칸은 *아직 판단하지 않았다*, 「{none}」은 *판단했고 할 일이 없다* 다.

---

| 버전 | 이전 버전에서 이 버전으로 갈 때 |
|---|---|
"""

FOOTER = """
---

## 변경이력

**이 파일은 변경이력을 갖지 않는다** — 생성물이라 다시 만들면 덮인다.
무엇이 바뀌었나는 [체계 변경이력](CHANGELOG.md)<!--r562333878984--> 이 갖는다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 전이 | 이전 버전에서 다음 버전으로 **가는 것**. 이 표의 한 줄이 담는 단위 |
| 시작 | 빈 칸을 **조르기 시작하는** 버전. 그 앞은 소급 대상이라 조용하다 |
| {none} | 판단했고 **할 일이 없다**. 빈 칸(미판단)과 다르다 |
"""


def versions(root: Path) -> list[tuple[int, int]]:
    """로그 폴더에서 버전을 모아 «차례대로» 낸다."""
    out = set()
    for f in sorted((root / LOG_REL).glob("*.md")):
        m = FILE_VER.search(f.name)
        if m:
            out.add((int(m.group(1)), int(m.group(2))))
    return sorted(out)


def fmt(v: tuple[int, int]) -> str:
    return f"v{v[0]}.{v[1]}"


def existing(path: Path) -> dict[str, str]:
    """이미 채워진 칸을 읽는다 — 다시 만들어도 «사람이 적은 값» 을 잃지 않는다."""
    if not path.is_file():
        return {}
    got: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ROW.match(line)
        if m and m.group(1) != "버전":
            got[m.group(1)] = m.group(2).strip()
    return got


def start_of(path: Path) -> tuple[int, int] | None:
    """머리글의 «시작» 행 — 없으면 None(전부 조른다)."""
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8").splitlines()[:40]:
        m = START.match(line)
        if m:
            n = FILE_VER.search(f"_{m.group(1)}_")
            return (int(n.group(1)), int(n.group(2))) if n else None
    return None


def gaps(vs: list[tuple[int, int]]) -> list[str]:
    """번호의 끊김 — 구간 계산이 성립하려면 빠진 것이 없어야 한다([SR-93])."""
    out = []
    for a, b in zip(vs, vs[1:]):
        if a[0] == b[0] and b[1] - a[1] > 1:
            out += [fmt((a[0], n)) for n in range(a[1] + 1, b[1])]
    return out


def build(root: Path, tag: str, today: str, start: str, status: str = "reviewed") -> str:
    path = root / TABLE_REL
    kept = existing(path)
    lines = [HEADER.format(today=today, tag=tag, status=status, none=NONE_MARK, start=start)]
    for v in versions(root):
        key = fmt(v)
        lines.append(f"| {key} | {kept.get(key, '')} |\n")
    lines.append(FOOTER.format(none=NONE_MARK))
    return "".join(lines)


def check(root: Path) -> list[str]:
    """빈 칸과 끊김을 «같은 실행» 에서 잰다."""
    path = root / TABLE_REL
    out: list[str] = []
    if not path.is_file():
        return [DL.t("gen_migration.no_table", path=TABLE_REL)]
    kept = existing(path)
    vs = versions(root)
    missing = [fmt(v) for v in vs if fmt(v) not in kept]
    if missing:
        out.append(DL.t("gen_migration.missing_rows", count=len(missing),
                        versions=" · ".join(missing[:8])))
    lo = start_of(path)
    blank = [fmt(v) for v in vs
             if (lo is None or v >= lo) and fmt(v) in kept and not kept[fmt(v)]]
    if blank:
        out.append(DL.t("gen_migration.blank_rows", count=len(blank),
                        versions=" · ".join(blank[:8]), none_mark=NONE_MARK))
    g = gaps(vs)
    if g:
        out.append(DL.t("gen_migration.gaps", count=len(g), versions=" · ".join(g[:8])))
    return out


def span(root: Path, since: str) -> list[str]:
    """m 다음부터 최신까지 — 「이행 없음」은 뺀다([SR-93] · DD-DS-20)."""
    kept = existing(root / TABLE_REL)
    m = FILE_VER.search(f"_{since}_")
    if not m:
        return []
    base = (int(m.group(1)), int(m.group(2)))
    out = []
    for v in versions(root):
        if v <= base:
            continue
        key = fmt(v)
        if kept.get(key, "").strip() == NONE_MARK:
            continue
        out.append(key)
    return out


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--since", help=DL.t("gen_migration.help.since"))
    ap.add_argument("--tag", default="", help=DL.t("gen_migration.help.tag"))
    ap.add_argument("--today", default="")
    ap.add_argument("--start", default="", help=DL.t("gen_migration.help.start"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    DL.bind(root)

    if a.since:
        got = span(root, a.since)
        print("\n".join(got) if got else DL.t("gen_migration.nothing_to_follow"))
        return 0

    if a.check:
        bad = check(root)
        for b in bad:
            print(f"  {b}")
        print(DL.t("gen_migration.check_bad", count=len(bad)) if bad else DL.t("gen_migration.check_ok"))
        return 1 if bad else 0

    path = root / TABLE_REL
    # 🔴 머리말부터 틀로 다시 짓는다 — 닻과 상태는 옛 파일에서 이어받는다(SR-130 · DD-DS-29).
    head = inherited_frontmatter(path)
    tag = a.tag or head.get("tag", "")
    if not tag:
        print(DL.t("gen_migration.need_tag"), file=sys.stderr)
        return 2
    today = a.today or __import__("datetime").date.today().isoformat()
    cur_start = start_of(path)
    start = a.start or (fmt(cur_start) if cur_start else fmt(versions(root)[-1]))
    new = build(root, tag, today, start, head.get("status", "reviewed"))
    # 🔴 내용이 같으면 쓰지 않는다 — 매 실행 날짜만 바뀌면 SR-127 의 «바이트까지 같다» 가 깨진다.
    #    바이트로 비교하는 까닭은 `gen_works_index` 와 같다(CRLF 디스크를 «이미 최신» 으로 오판).
    raw = path.read_bytes() if path.is_file() else b""
    cur = raw.decode("utf-8").replace("\r\n", "\n")
    if raw and same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
        print(DL.t("gen_migration.up_to_date", path=TABLE_REL, count=len(versions(root))))
        return 0
    write_generated(path, new, today=today)
    print(DL.t("gen_migration.updated", path=TABLE_REL, count=len(versions(root))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
