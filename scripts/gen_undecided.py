#!/usr/bin/env python
"""«미정» 목록을 `metrics.md` 에 쓰는 «공용» 생성기 — metrics 생성기가 없는 문서 루트의 것.

설계: `SDD_DS` §3.31<!--r852962784319--> (`DD-DS-34`) · 요구: `SR-186` · 규격: [미정목록]<!--r708907531025-->
  documents/SDD/040_SDD_documentation_system/036_code_map_undecided.md

누가 쓰나 — 한 파일은 한 생성기가 쓴다(`generated_by:`)
  · 그 루트에 자기 metrics 생성기가 있다 → 그 생성기가 `gen_common.undecided_section` 을 불러
    «미정» 절을 자기 출력에 싣는다. 🔴 이 생성기는 그 파일을 «건드리지 않는다» —
    따르는 저장소의 metrics 생성기는 파일을 통째로 다시 지어, 따로 쓴 절이 오류 없이 지워진다.
  · 없다 → 이 생성기가 `metrics.md` 를 «미정» 절 하나로 쓴다(틀 재생성형 · 옛 머리를 이어받는다).

언제 만드나
  `metrics.md` 가 없으면 그 루트에 `SDD` 가 하나라도 있을 때만 만든다 — 셀 것이 없는 루트에
  빈 수치 문서를 세우지 않는다.

날짜
  «지난 날수» 는 날마다 바뀐다. `--check` 는 그 파일에 적힌 기준일로 다시 지어 견준다 —
  표지가 바뀌었을 때만 «낡았다» 로 운다([체계 §5.5.5]<!--r569348331303--> (6)).
  쓸 때는 부른 루트만 오늘로 짓는다 — 품은 저장소에서 `--root .` 로 돌면 흡수한 module 은
  표지가 그대로일 때 고치지 않는다(`_reads_recorded_date`).

사용
  python scripts/gen_undecided.py --root <저장소 루트> [--today YYYY-MM-DD]
  python scripts/gen_undecided.py --root . --check
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 구조 낱말은 표에서 고른다(DD-RM-91)
from gen_common import (inherited_frontmatter, same_ignoring_updated, undecided_basis_date,
                        undecided_section, write_generated, _sdd_docs)  # noqa: E402

DOCS = "documents"
TARGET = "metrics.md"
ME = "scripts/gen_undecided.py"
_GEN_BY = re.compile(r"^generated_by:\s*(\S+)\s*$", re.M)


def _doc_roots(root: Path) -> list[Path]:
    """문서 루트 «전부» — 정본은 `check_docs.doc_roots_or_self` 다(사본을 두지 않는다)."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


def owner_of(text: str) -> str | None:
    """그 파일의 `generated_by:` — 없으면 None."""
    m = _GEN_BY.search(text.split("\n---\n", 1)[0])
    return m.group(1) if m else None


def render(doc_root: Path, today: str | None, old: Path) -> str:
    """`metrics.md` 전체 — 머리말 · 머리글 · «미정» 절 · 용어 요약표."""
    inh = inherited_frontmatter(old)
    fm = ["---", "type: metrics", "updated: " + (today or "0000-00-00"),
          "status: " + inh.get("status", "reviewed")]
    if "tag" in inh:
        fm.append("tag: " + inh["tag"])
    fm += ["generated_by: " + ME, "source:", "  - documents/SDD/", "---", ""]
    head = [
        "# metrics — 수치 (자동 생성)", "",
        "> **생성물이다 — 고치지 않는다.** 고쳐도 다음 실행에 덮인다(overwrite).",
        "> 수가 틀렸으면 «세는 규칙» 을 고친다 — 다시 만드는 명령: "
        "`python scripts/gen_undecided.py --root <루트>`", "",
        "<!--tag:head_table-->",
        "| 항목 | 내용 |", "|------|------|",
        "| **성격** | **생성물** — 이 루트에는 자기 metrics 생성기가 없어 공용 생성기가 «미정» 절 하나로 쓴다 |",
        "| **다루는 것** | 설계 문서(`SDD`)의 «미정» 표지 — 자리 · 날짜 · 지난 날수 |",
        "| **다루지 않는 것** | 진척 · 성능 · 위치 참조 — 그 자리는 체계 §5.5.1 이 정한다 |", "",
        "---", "",
    ]
    tail = ["## 용어 요약표", "",
            "| 용어 | 쉬운 설명 |", "|------|-----------|",
            "| 미정 | 지금 동작이 의도인지 사람이 아직 정하지 않은 것 — 설계 문서에 표지로 적는다 |",
            "| 기준일 | «지난 날수» 를 센 날 — 견주기는 이 날로 다시 지어 표지만 바뀌었나를 본다 |", ""]
    # 🔴 두 제목 앞에 빈 줄 — 절 함수는 그대로 두고 이 틀에서만 띄운다(2026-11-04 · 시범 되먹임).
    #    절 함수를 건드리면 그 함수를 싣는 따르는 저장소의 metrics 생성기 대조가 깬다.
    return SW.localize("\n".join(fm + head) + "\n" + undecided_section(doc_root, today)
            + "\n" + "\n".join(tail))


def _no_blank(text: str) -> str:
    """빈 줄을 접은 글 — 견주기에만 쓴다([DD-DS-34]<!--r852962784319-->).

    🔴 따르는 저장소는 이 생성기를 그대로 부른다. 틀의 빈 줄을 고친 커밋이 들어가는 순간
       판을 따라가기 전의 저장소에서 대조가 깨므로, 빈 줄만 다른 옛 파일은 «맞다» 로 본다.
       쓰기는 늘 지금의 틀로 쓴다 — 다시 돌리면 빈 줄이 맞춰진다.
    """
    return "\n".join(line for line in text.split("\n") if line.strip())


def _reads_recorded_date(check: bool, doc_root: Path, top: Path) -> bool:
    """그 파일에 적힌 기준일로 견주나 — 아니면 오늘로 짓나.

    `--check` 는 늘 적힌 날로 견준다. 쓸 때는 부른 루트만 오늘로 짓는다.
    🔴 품은 저장소에서 `--root .` 로 돌면 흡수한 module 은 표지가 그대로일 때 고치지 않는다 —
       «지난 날수» 만 바뀐 파일을 쓰면 module 의 날짜가 움직여 되돌려야 했다(대기열 `Q-372` ·
       `triangle_game` 2026-11-05 · 2026-11-07). 표지가 바뀌었으면 쓴다 — 안 쓰면 `--check` 가 운다.
    """
    return check or doc_root.resolve() != top


def run_root(doc_root: Path, today: str | None, check: bool, top: Path) -> int:
    target = doc_root / DOCS / TARGET
    rel = target.relative_to(top).as_posix() if target.is_relative_to(top) else target.as_posix()
    cur = ""
    if target.is_file():
        raw = target.read_bytes()
        cur = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        owner = owner_of(cur)
        if owner and owner != ME:
            print(DL.t("gen_undecided.skipped_owner", path=rel, owner=owner))
            return 0
    elif not _sdd_docs(doc_root / DOCS):
        return 0
    recorded = bool(cur) and _reads_recorded_date(check, doc_root, top)
    day = today
    if recorded:
        day = undecided_basis_date(cur) or today
    new = render(doc_root, day, target)
    if cur and same_ignoring_updated(cur, new) and target.read_bytes() == cur.encode("utf-8"):
        print(DL.t("gen_undecided.up_to_date", path=rel))
        return 0
    if recorded and same_ignoring_updated(_no_blank(cur), _no_blank(new)) \
            and target.read_bytes() == cur.encode("utf-8"):
        print(DL.t("gen_undecided.up_to_date_blank", path=rel))
        return 0
    if check:
        print(DL.t("gen_undecided.stale", path=rel))
        print(DL.t("gen_common.rerun_without_check"))
        return 1
    if recorded:                       # 표지가 바뀐 module — 적힌 날이 아니라 오늘로 쓴다
        day = today
        new = render(doc_root, day, target)
    write_generated(target, new, today=day)
    print(DL.t("gen_undecided.updated", path=rel))
    return 0


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_undecided.help.check"))
    ap.add_argument("--today", help=DL.t("gen_undecided.help.today"))
    a = ap.parse_args()
    top = Path(a.root).resolve()
    DL.bind(top)
    SW.bind_root(top)                                   # 구조 낱말의 문서 언어(DD-RM-91) — gen_common 의 변경이력 제목
    rc = 0
    for r in _doc_roots(top):
        rc |= run_root(r, a.today, a.check, top)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
