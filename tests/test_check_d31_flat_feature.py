# -*- coding: utf-8 -*-
"""`검사 D31` 의 분모 — 한 단 Feature 는 Unit 이 아니다 (`Q-312` · 2026-10-21).

🔴 분모(`implementation_units()`)가 `Implementation/` 바로 아래 폴더 «전부» 였다.
   규격은 `Implementation/<Feature>/` 를 기본으로 두므로(체계 §2.1) 한 단 Feature 가
   «설계 지도에 없는 Unit» 으로 짚였다 — 한 단을 쓰는 두 루트에서 하나씩 났다.

🔴 «계획서가 있나» 로 가르지 않는다 — Unit 도 제 계획서를 둔다(`triangle_game` 의 `Ad` 등).
   «아래에 Feature 폴더가 있나» 로 가른다. 계획서 없이 비어 있는 폴더는 Unit 으로 남긴다.
   설계: SDD_RM 개요의 «`검사 D31`» 절.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402


def _plan(d: Path) -> None:
    d.mkdir(parents=True, exist_ok=True)
    (d / "feature_plan.md").write_bytes(b"---\ntype: feature_plan\nupdated: 2026-10-21\nstatus: draft\n---\n")


def _impl(tmp: Path) -> Path:
    return tmp / "documents" / "Implementation"


def _sdd_entry(tmp: Path) -> None:
    d = tmp / "documents" / "SDD"
    d.mkdir(parents=True, exist_ok=True)
    (d / "000_SDD_demo.md").write_bytes(
        b"---\ntype: sdd\nupdated: 2026-10-21\nstatus: draft\nentrypoint: file\n---\n\n# design\n\nno map yet\n")


def test_한_단_Feature_는_Unit_이_아니다(tmp_path: Path) -> None:
    _plan(_impl(tmp_path) / "hybrid_platform")
    assert C.implementation_units(tmp_path) == []


def test_아래에_Feature_가_있으면_Unit_이다(tmp_path: Path) -> None:
    """제 계획서가 있어도(`Ad`) · 없어도(`Quiz`) 아래에 Feature 폴더가 있으면 Unit 이다."""
    impl = _impl(tmp_path)
    _plan(impl / "Ad")
    _plan(impl / "Ad" / "banner_ad")
    _plan(impl / "Quiz" / "quiz_feed")
    assert C.implementation_units(tmp_path) == ["Ad", "Quiz"]


def test_비어_있는_폴더는_Unit_으로_남는다(tmp_path: Path) -> None:
    """막 연 Unit 을 놓치지 않는다 — 빈 폴더는 `검사 D1` 이 따로 짚는다."""
    (_impl(tmp_path) / "deploy").mkdir(parents=True)
    assert C.implementation_units(tmp_path) == ["deploy"]


def test_D31_이_한_단_Feature_로_울지_않는다(tmp_path: Path) -> None:
    _plan(_impl(tmp_path) / "multisite_brand")
    _sdd_entry(tmp_path)
    assert C.check_unit_design(tmp_path, tmp_path / "documents") == []


def test_D31_은_지도에_없는_진짜_Unit_에는_운다(tmp_path: Path) -> None:
    _plan(_impl(tmp_path) / "Ad" / "banner_ad")
    _sdd_entry(tmp_path)
    out = C.check_unit_design(tmp_path, tmp_path / "documents")
    assert out and "Ad" in out[0].message
