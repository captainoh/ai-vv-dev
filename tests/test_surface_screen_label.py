# -*- coding: utf-8 -*-
"""화면 라벨은 «찍히는 이유» 를 말한다 (2026-08-28 · 335차).

🔴 화면에 찍히는 것은 «전부» 지적이다 — `run_one` 이 `bad + yes` 만 찍는다.
   `yes` 는 정의상 등급이 `통과` 라, 그 낱말이 화면에 나오면 **그 자리에서 거짓**이다.
   실측: 찍힌 162건 중 **87건(54%)** 이 `[통과]` 로 떴고 나는 그것을 두 번 오독했다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402


def test_화면_라벨에_통과가_없다():
    """🔴 본 시험 — 되돌리면 여기서 붉어진다.

    찍힌다는 것이 곧 지적이므로 «통과» 는 라벨이 될 수 없다.
    """
    assert "통과" not in S.SCREEN_LABEL.values(), S.SCREEN_LABEL


def test_등급마다_라벨이_있다():
    """대조군 — `verify()` 가 내는 등급 셋이 모두 사상된다."""
    for g in ("통과", "표시", "오류"):
        assert g in S.SCREEN_LABEL, g


def test_모르는_등급은_숨기지_않는다():
    """대조군 — 사상표에 없는 값은 «그대로» 보인다. 삼키면 조용히 사라진다."""
    assert S.screen_label("새등급") == "새등급"


def test_오류는_그대로다():
    """대조군 — `오류` 는 이미 «지적임» 을 말한다. 바꿀 이유가 없다."""
    assert S.screen_label("오류") == "오류"


def test_통과는_위반으로_보인다():
    """본 시험 — 답변 형식은 타당하고 «문서에» 위반이 있다는 뜻이다."""
    assert S.screen_label("통과") == "위반"


def test_라벨이_폭을_안_넘긴다():
    """대조군 — 한 줄이 터미널 100칸을 넘으면 계층이 끊긴다."""
    for lab in S.SCREEN_LABEL.values():
        width = sum(2 if ord(c) > 0x1100 else 1 for c in lab)
        assert width <= 16, (lab, width)
