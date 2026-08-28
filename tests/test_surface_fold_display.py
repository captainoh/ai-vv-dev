# -*- coding: utf-8 -*-
"""표면 검토 결과를 «절로 접어» 보인다 (2026-08-28 · 334차).

🔴 판정은 «줄» 이고 화면만 «절» 이다 — 로그의 원자료를 버리지 않는다.
   332차 실측: 같은 답을 절로 접어 읽으면 교차율이 52% → 70% 다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402

LF = chr(10)
DOC = LF.join([
    "---", "type: syrs", "---", "",          # 1~4
    "# 요구", "",                              # 5~6
    "## 1. 기능 요구", "",                      # 7~8
    "첫째 줄이다.", "",                         # 9~10
    "### 1.1 하위", "",                        # 11~12
    "둘째 줄이다.", "",                         # 13~14
    "## 2. 품질 요구", "",                      # 15~16
    "셋째 줄이다.", "",                         # 17~18
]) + LF


def _ans(lines: str, item: str = "C1", judge: str = "Yes") -> str:
    return f"ITEM  {item}{LF}JUDGE {judge}{LF}LINES {lines}{LF}WHY   까닭{LF}"


def test_절_지도가_줄을_절로_접는다():
    """본 시험 — 절 밖은 `0`, 그 뒤는 그 절 번호."""
    m = S.section_map(DOC)
    assert m[5] == "0"          # 「# 요구」 — 절 밖
    assert m[9] == "1"
    assert m[13] == "1.1"
    assert m[17] == "2"


def test_여러_줄이_한_절로_접힌다():
    """본 시험 — 같은 절의 줄 둘은 좌표 하나가 된다."""
    m = S.section_map(DOC)
    assert S.fold_sections(_ans("L9, L10"), "C1", m) == "§1"


def test_절이_여럿이면_번호순이다():
    """본 시험 — 답변 순서가 아니라 «번호순» 이라 두 판을 견주기 쉽다."""
    m = S.section_map(DOC)
    assert S.fold_sections(_ans("L17, L9, L13"), "C1", m) == "§1·§1.1·§2"


def test_절이_많으면_줄인다():
    """대조군 — 한 줄이 길어지면 안 읽힌다. 상한을 넘으면 «…» 다."""
    m = dict.fromkeys(range(1, 40), "0")
    for n, s in ((1, "1"), (2, "2"), (3, "3"), (4, "4")):
        m[n] = s
    got = S.fold_sections(_ans("L1, L2, L3, L4"), "C1", m)
    assert got.endswith("…") and got.count("§") == S.FOLD_MAX


def test_절_밖은_영이다():
    """대조군 — 머리글·표지를 짚으면 `§0` 이다. 빈칸을 두지 않는다."""
    m = S.section_map(DOC)
    assert S.fold_sections(_ans("L5"), "C1", m) == "§0"


def test_근거가_없으면_빈다():
    """대조군 — `No` 회차는 붙일 좌표가 없다."""
    m = S.section_map(DOC)
    assert S.fold_sections(_ans("-", judge="No"), "C1", m) == ""


def test_남의_항목은_안_본다():
    """🔴 대조군 — 항목이 섞이면 «다른 물음의 자리» 를 보이게 된다."""
    m = S.section_map(DOC)
    two = _ans("L9", "C1") + LF + _ans("L17", "C2")
    assert S.fold_sections(two, "C2", m) == "§2"
