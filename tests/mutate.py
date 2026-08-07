#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""시험이 «실제로 잡는가» 를 확인한다 — 코드를 일부러 망가뜨려 본다.

  python tests/mutate.py

**초록인 시험과 무언가를 지키는 시험은 다르다.** 검사를 넓히다 보면
「돌긴 도는데 아무것도 확인하지 않는」 시험이 남는데, 그것은 있는 것보다 나쁘다 —
안전망이 없는데 있다고 믿게 만든다.

각 뮤테이션은 **과거에 실제로 났던 결함**을 되살린다.
그 자리를 지키던 시험이 실패하지 않으면 그 시험은 비어 있는 것이다.

🔴 시험을 새로 쓰거나 검사기를 크게 고친 뒤에 돌린다. 매번 돌릴 것은 아니다.
"""

from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS))

import helpers  # noqa: E402,F401 — scripts/ · hooks/ 를 sys.path 에 넣는다
import check_docs as C  # noqa: E402
import session_close_notice as H  # noqa: E402


def failures(*names: str) -> int:
    """그 시험들을 돌려 «실패 + 오류» 개수를 센다."""
    suite = unittest.TestLoader().loadTestsFromNames(list(names))
    r = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    return len(r.failures) + len(r.errors)


def narrow_classify(paths: list[str]) -> dict:
    """2026-08-03 결함 재현 — `documents/` 밖의 `.md` 를 코드로 센다."""
    g: dict[str, list[str]] = {"docs": [], "handoff": [], "other": []}
    for p in paths:
        if any(k.replace("\\", "/") in p for k in H.IGNORE_PARTS):
            continue
        if "/session_handoff/" in p:
            g["handoff"].append(p)
        elif "/documents/" in p and p.endswith(".md"):
            g["docs"].append(p)
        else:
            g["other"].append(p)
    return g


def main() -> int:
    rows = []

    def mutate(label: str, target: str, value, *tests: str) -> None:
        """`H`·`C` 의 이름 하나를 바꿔 끼우고 시험을 돌린 뒤 되돌린다."""
        mod = H if hasattr(H, target) else C
        orig = getattr(mod, target)
        setattr(mod, target, value)
        try:
            rows.append((label, failures(*tests)))
        finally:
            setattr(mod, target, orig)

    # (1) 턴 경계를 못 찾게 한다 — H3 가 «그 뒤 모든 턴에» 발화하던 결함(2026-08-04)
    mutate("턴 경계 무력화", "is_real_user_turn", lambda e: False,
           "test_hook_h3.TestTurnScope")

    # (2) 분류를 좁힌다 — documents/ 밖의 .md 를 코드로 셈(2026-08-03)
    mutate("분류를 documents/ 로 좁힘", "classify", narrow_classify,
           "test_hook_h3.TestClassify")

    # (3) 문턱을 없앤다 — 작은 변경에도 발화해 곧 무시된다
    mutate("문턱 제거", "MIN_NONDOC_EDITS", 0, "test_hook_h3.TestModeStop")

    # (4)(5) 검사 하나를 통째로 죽인다 — 「검사기가 조용히 아무것도 안 하는」 상태
    mutate("W9 무력화", "check_circle_emphasis", lambda doc: [],
           "test_check_docs.TestCircleEmphasis")
    mutate("R1 무력화", "check_references", lambda doc: [],
           "test_check_docs.TestReferences")
    mutate("R2 무력화", "check_section_refs", lambda doc, root, docs="documents": [],
           "test_check_docs.TestSectionRefs")
    mutate("E1 무력화", "check_tables", lambda doc: [],
           "test_check_docs.TestTables")

    # (7) 전수 목록 검사를 죽인다 — 「목록이 낡는 것」이 다시 안 보이게 된다
    mutate("D3 무력화", "check_code_registry", lambda root: [],
           "test_check_docs.TestCodeRegistry")

    # (8) 이름 판정을 죽인다 — 한 지점이라 `run` 과 `run_one` 이 함께 멎는다
    mutate("W10 무력화", "name_finding", lambda root, p: None,
           "test_check_docs.TestAsciiNames")

    # (9) 「진행 중인데 끝나 있다」를 죽인다 — 변경 계약이 못 보는 자리가 다시 열린다
    mutate("W11 무력화", "_closed_while_running",
           lambda root, docs_dir, rel, line_no, line: [],
           "test_check_docs.TestClosedWhileRunning")

    print()
    holes = [n for n, f in rows if not f]
    for name, f in rows:
        print(f"  {name:26} 실패 {f:>2}건  {'잡음' if f else '!! 못 잡음'}")
    print()
    if holes:
        print("🔴 못 잡은 뮤테이션이 있다 — 그 자리의 시험은 비어 있다:")
        for n in holes:
            print(f"     - {n}")
        return 1
    print(f"모든 뮤테이션({len(rows)}종)이 잡혔다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
