# -*- coding: utf-8 -*-
"""`fence_mask()` — 코드 펜스 판정의 «정본» (체계 §5.3.1 · SDD §2.3).

🔴 옛 방식(`lstrip()` 뒤 백틱으로 시작하나)이 못 보던 둘을 본 시험으로 삼는다 —
   인용부호 안 펜스와 중첩 펜스다. 나머지는 대조군이다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

T3 = "```"
T4 = "````"


def _mask(text: str) -> list:
    return C.fence_mask(text.split("\n"))


def test_plain_fence():
    """대조군 — 여느 펜스는 종전과 같이 잡힌다."""
    assert _mask(f"a\n{T3}text\nb\n{T3}\nc") == [False, True, True, True, False]


def test_quoted_fence():
    """본 시험 — 인용부호 안 펜스. 옛 방식은 «밖» 으로 봤다."""
    assert _mask(f"a\n> {T3}text\n> b\n> {T3}\nc") == [False, True, True, True, False]


def test_nested_fence():
    """본 시험 — 4백틱 안의 3백틱이 바깥을 «닫지 못한다»."""
    m = _mask(f"{T4}markdown\n{T3}text\nx\n{T3}\n{T4}\nafter")
    assert m == [True, True, True, True, True, False]


def test_tilde_fence():
    """물결 펜스도 본다 — 백틱으로는 닫히지 않는다."""
    assert _mask(f"~~~text\n{T3}\nb\n~~~\nc") == [True, True, True, True, False]


def test_quote_depth_must_match():
    """인용 깊이가 다르면 짝이 아니다 — 안 닫힌 채로 이어진다."""
    m = _mask(f"> {T3}text\nb\n{T3}\nc")
    assert m == [True, True, True, True]


def test_unclosed_is_reported():
    """`검사 E2` — 끝 상태로 판정한다."""
    assert C.fence_unclosed([f"{T3}text", "b"]) is True
    assert C.fence_unclosed([f"{T3}text", "b", T3]) is False


def test_unclosed_survives_nesting():
    """🔴 홀짝 세기가 틀리던 자리 — 펜스 줄이 «짝수» 인데 안 닫혔다."""
    lines = [f"{T4}markdown", f"{T3}text", "x", T3, T3]
    # 옛 판정은 «백틱 3개 이상으로 시작하는 줄» 을 세어 홀짝으로 갈랐다
    assert len([l for l in lines if l.startswith(T3)]) % 2 == 0
    assert C.fence_unclosed(lines) is True


def test_quoted_fence_hides_keys():
    """인용 안 펜스의 열쇠는 «예시» 로 빠진다 — 도구가 손대지 않는다."""
    m = _mask(f"a\n> {T3}text\n> [별명]<!--r123456789012-->\n> {T3}\n")
    assert m[2] is True
