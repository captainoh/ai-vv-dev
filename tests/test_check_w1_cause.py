# -*- coding: utf-8 -*-
"""`검사 W1` 의 «원인 안내» — 백틱 안 파이프를 가려 말한다 (301차 · 2026-08-26).

🔴 **이 시험의 무게는 «안 붙는 쪽» 에 있다.** 모든 W1 에 *「이스케이프하라」* 가 붙으면
   원인이 다른 지적(헤더·본문 칸 수 불일치)에 **틀린 처방**을 대게 되고,
   그러면 헤더를 두고 본문을 고치는 실수를 부른다 — `04a_checks.md` 가 경고하는 그 형태다.

🟡 잡는 쪽 표본은 **2026-08-26 하루에 실제로 물린 넷**을 그대로 옮겼다.
   지어낸 것이 아니라 그날 `Project_Task.md` 에 들어갔던 꼴이다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

BS = chr(92)
HINT = "인라인 코드 안 파이프"


def _note(row: str, width: int = 4) -> str:
    return C._cell_note(row, width)


# ── 원인을 «말해야» 하는 것 — 그날 물린 넷 ──────────────────
def test_정규식_리터럴(tmp_path: Path) -> None:
    """Q-128 꼴 — 폴더 이름 대안을 백틱에 넣었다."""
    assert HINT in _note("| a | `(scripts|hooks|profiles)` | b |")


def test_주석_리터럴(tmp_path: Path) -> None:
    """Q-130 꼴 — 표면 표기 리터럴."""
    assert HINT in _note("| a | `<!--surface:ID|갈래|범위-->` | b |")


def test_세는_규칙의_정규식(tmp_path: Path) -> None:
    """Q-138 꼴 — 표 행을 세는 정규식을 그대로 적었다."""
    assert HINT in _note("| a | `^| " + BS + "d+ |` 행 수 | b |")


def test_규칙을_설명하다_물린_것(tmp_path: Path) -> None:
    """🔴 Q-139 꼴 — «파이프가 칸을 쪼갠다» 를 쓰며 쪼갰다."""
    assert HINT in _note("| a | 적으면 `|` 가 칸을 쪼갠다 | b |")


# ── 원인을 «말하면 안» 되는 것 ────────────────────────────
def test_진짜_칸_수_불일치에는_안_붙는다() -> None:
    """🔴 백틱이 아예 없다 — 헤더와 본문이 어긋난 것이다."""
    row = "| a | b | c | d | e |"
    assert HINT not in _note(row)
    assert _note(row) == row[:60]


def test_백틱이_있어도_원인이_아니면_안_붙는다() -> None:
    """🔴 백틱은 있으나 그 안에 파이프가 없다 — 마스킹해도 칸이 안 맞는다."""
    row = "| a | `코드` | c | d | e |"
    assert HINT not in _note(row)
