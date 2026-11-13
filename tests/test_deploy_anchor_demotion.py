# -*- coding: utf-8 -*-
"""배포 사본에서 «닻» 을 참조로 낮춘다 (SDD §16.3 · DD-RM-36).

🔴 이 시험은 «구조» 를 잰다 — PowerShell 을 부르지 않는다.
   이 저장소의 시험은 `.ps1` 을 읽어 판정하는 관행이다 — 실제 배포 전후 비교는 하지 않는다
   (마커 밖 보존은 `IT-06` 이 `test_merge_block.py` 에서 합성 파일로 잰다).

무엇을 지키나 — **어디서 도는가** 하나다.
  · copy 경로에서 «돈다»       — 사본이 생기는 유일한 자리다
  · junction·plugin 은 «안 돈다» — 거기서 낮추면 «원본이 사라진다»
"""
from __future__ import annotations

import re
from pathlib import Path

PS = Path(__file__).resolve().parent.parent / "install" / "install.ps1"
FN = "Convert-AnchorsToRefs"


def _text() -> str:
    return PS.read_text(encoding="utf-8", errors="replace")


def _body(name: str) -> str:
    """그 함수의 본문 — 다음 최상위 `function` 전까지."""
    t = _text()
    i = t.index(f"function {name}(")
    j = t.find("\nfunction ", i + 1)
    return t[i: j if j > 0 else len(t)]


def test_함수가_있다() -> None:
    assert f"function {FN}(" in _text()


def test_copy_경로에서_돈다() -> None:
    """사본을 만드는 그 자리에서 낮춘다 — 다른 데서 부르면 조건이 흐려진다."""
    assert FN in _body("Invoke-CopyItemDir")


def test_부르는_곳이_하나뿐이다() -> None:
    """🔴 자리가 곧 조건이다 — 설정 축을 새로 만들지 않았다.

    junction·plugin 은 배포본이 «곧 저장소 파일» 이라 거기서 낮추면 원본이 사라진다.
    부르는 곳이 늘면 그 보호가 조용히 풀린다.
    """
    hits = re.findall(rf"\b{FN}\b", _text())
    assert len(hits) == 2, (
        f"정의 하나 + 호출 하나여야 하는데 {len(hits)} 이다 — "
        "늘었으면 «어느 지형에서 도는지» 를 다시 본다")


def test_frontmatter_는_건드리지_않는다() -> None:
    """frontmatter 는 `skill_fm`/strip 의 몫이다 — 여기는 «본문» 이다."""
    b = _body(FN)
    assert "$start = $i + 1" in b, "frontmatter 를 건너뛰는 자리가 없다"


def test_닻만_낮춘다() -> None:
    """참조(`r`)는 사본에서도 유효하다 — 건드리면 안 된다."""
    b = _body(FN)
    assert "<!--t(" in b and "<!--r$1-->" in b
