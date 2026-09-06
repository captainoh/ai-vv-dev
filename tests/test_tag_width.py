# -*- coding: utf-8 -*-
"""Tag 의 «숨은 번호» 가 폭·식별자 계산에서 빠지는가 — 회귀 시험 (체계 §5.3.1).

읽는 화면에 없는 글자를 세면 `검사 W6` 이 **없는 초과**를 보고한다.
`check_answer.py` 가 같은 함수를 import 해 쓰므로 **두 축이 한 정의를 공유**한다.

🔴 규격 밖 표기는 «빼지 않는다» — 하이픈이 섞이거나 자릿수가 모자라면
   폭에서도 드러나야 `검사 D15` 가 붙기 전까지 조용히 지나가지 않는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

BASE = "#### 3.7.3 문서 구성 — Work 3종 · Feature 2종 [구성]"
ANCHOR = "<!--t478213905566-->"
REF = "<!--r478213905566-->"


def test_anchor_is_removed() -> None:
    assert C.strip_tags(BASE + ANCHOR) == BASE


def test_reference_is_removed() -> None:
    assert C.strip_tags(BASE + REF) == BASE


def test_width_is_unchanged_by_a_tag() -> None:
    """붙이기 전과 뒤의 «표시 폭» 이 같아야 한다."""
    assert C.display_width(C.strip_tags(BASE + ANCHOR)) == C.display_width(BASE)


def test_width_would_change_without_stripping() -> None:
    """시험 자체가 성립하는지 — 안 빼면 폭이 «실제로» 늘어야 한다."""
    assert C.display_width(BASE + ANCHOR) > C.display_width(BASE)


def test_hyphen_form_is_not_stripped() -> None:
    """하이픈은 규격이 금지한다 — 폭에서 숨겨 주지 않는다."""
    bad = BASE + "<!--t478213-905566-->"
    assert C.strip_tags(bad) == bad


def test_short_number_is_not_stripped() -> None:
    """12자리 미만은 규격 밖이다."""
    bad = BASE + "<!--t47821390556-->"
    assert C.strip_tags(bad) == bad


def test_other_html_comments_survive() -> None:
    """Tag 가 아닌 주석은 건드리지 않는다 — metrics marker 등."""
    other = "<!-- metrics:tests:begin -->"
    assert C.strip_tags(other) == other


def test_answer_checker_shares_the_definition() -> None:
    """두 축이 «한 정의» 를 쓴다 — 갈라지면 답변만 다르게 재게 된다."""
    import check_answer as A

    assert A.strip_tags is C.strip_tags


def test_multiple_tags_on_one_line() -> None:
    line = f"[구성]{ANCHOR} 와 [마감]{REF} 를 함께 쓴다."
    assert C.strip_tags(line) == "[구성] 와 [마감] 를 함께 쓴다."
