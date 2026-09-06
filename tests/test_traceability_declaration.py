# -*- coding: utf-8 -*-
"""이행 «선언» — 정본은 `Traceability.md` §4 다 (체계 §3.4.2 · 2026-08-28 이동).

🔴 옛 자리(진입점 §0)로 «물러서지 않는다» — 남겨 두면 진입점에 표를 되살려도
   조용히 도는 «두 벌» 이 생긴다. 그 회수를 이 시험이 못 박는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_docs as C  # noqa: E402
from helpers import C_clear  # noqa: E402

LF = chr(10)
DECL = ("---" + LF + "type: traceability" + LF + "updated: 2026-08-28" + LF
        + "status: reviewed" + LF + "---" + LF + LF + "# 집계" + LF + LF
        + "## 4. 이행 선언" + LF + LF + "### 4.1 운용 → 요구" + LF + LF
        + "| 시나리오 | 이 요구들이 이행한다 |" + LF + "|---|---|" + LF
        + "| OC-0001 첫 흐름 | SR-01 · SR-02 |" + LF + LF
        + "### 4.2 요구 → 설계" + LF + LF
        + "| 요구 | 어느 설계 | 절 | 이행물 |" + LF + "|---|---|---|---|" + LF
        + "| SR-01 | `x_design` | **§2** | 무엇 |" + LF)
SDD = ("---" + LF + "type: sdd" + LF + "status: draft" + LF
       + "implements: [SR-01]" + LF + "---" + LF + LF + "# 설계" + LF)
SYRS = ("---" + LF + "type: syrs" + LF + "status: draft" + LF
        + "implements: [OC-0001]" + LF + "---" + LF + LF + "# 요구" + LF)


def _build(tmp: Path, decl: str = DECL) -> Path:
    d = tmp / "documents"
    (d / "SDD").mkdir(parents=True)
    (d / "SyRS").mkdir(parents=True)
    (d / "Traceability.md").write_bytes(decl.encode("utf-8"))
    (d / "SDD" / "x_design.md").write_bytes(SDD.encode("utf-8"))
    (d / "SyRS" / "000_SyRS_ai_agent_skills.md").write_bytes(SYRS.encode("utf-8"))
    C_clear()
    return d


def test_두_축을_읽는다(tmp_path):
    """본 시험 — §4.1 은 시나리오, §4.2 는 요구를 돌려준다."""
    _build(tmp_path)
    assert C.decl_scenarios(tmp_path) == {"OC-0001": ["SR-01", "SR-02"]}
    assert C.decl_designs(tmp_path) == {"SR-01": {"x_design": ["2"]}}


def test_설계마다_자기_행만_본다(tmp_path):
    """본 시험 — 「어느 설계」 칸이 문서를 가른다."""
    d = _build(tmp_path)
    mine = C.decl_mapping(C.load(d / "SDD" / "x_design.md", tmp_path), tmp_path)
    assert mine == {"SR-01": ["2"]}


def test_남의_설계_행은_안_센다(tmp_path):
    """대조군 — 이름이 다르면 그 설계의 것이 아니다."""
    decl = DECL.replace("`x_design`", "`y_design`")
    d = _build(tmp_path, decl=decl)
    assert C.decl_mapping(C.load(d / "SDD" / "x_design.md", tmp_path), tmp_path) == {}


def test_옛_자리로_물러서지_않는다(tmp_path):
    """🔴 본 시험 — 진입점에 표를 «되살려도» 세지 않는다 (2026-08-28 회수).

    남겨 두면 두 자리가 조용히 함께 돌아 «두 벌» 이 생긴다.
    """
    decl = DECL.replace("| SR-01 | `x_design` | **§2** | 무엇 |", "")
    d = _build(tmp_path, decl=decl)
    f = d / "SDD" / "x_design.md"
    f.write_bytes((SDD + LF + "## 0. 이행표" + LF + LF
                   + "| 요구 | 절 | 이행물 |" + LF + "|---|---|---|" + LF
                   + "| SR-01 | **§2** | 무엇 |" + LF).encode("utf-8"))
    C_clear()
    assert C.mapping_of(C.load(f, tmp_path), tmp_path) == {}


def test_선언이_없으면_빈다(tmp_path):
    """대조군 — 파일이 없어도 터지지 않는다. 다른 저장소에는 없을 수 있다."""
    d = tmp_path / "documents"
    d.mkdir(parents=True)
    C_clear()
    assert C.decl_scenarios(tmp_path) == {}
    assert C.decl_designs(tmp_path) == {}


def test_범위_표기를_펼친다(tmp_path):
    """본 시험 — `SR-01~SR-03` 을 펼쳐 읽는다(옮겨도 그 성질을 잃지 않는다)."""
    decl = DECL.replace("| SR-01 | `x_design` | **§2** | 무엇 |",
                        "| SR-01~SR-03 | `x_design` | **§2** | 무엇 |")
    _build(tmp_path, decl=decl)
    assert sorted(C.decl_designs(tmp_path)) == ["SR-01", "SR-02", "SR-03"]


def test_철회_행도_옮겨진다(tmp_path):
    """🔴 본 시험 — 취소선 행을 «흘리지» 않는다.

    이동하며 실제로 놓쳤다 — `~~SR-54~~` 가 정규식에 안 걸려 `검사 D10` 이 5 → 4 로
    줄었고, 그 «줄어듦» 이 데이터를 잃었다는 신호였다.
    """
    decl = DECL.replace("| SR-01 | `x_design` | **§2** | 무엇 |",
                        "| SR-01 | `x_design` | **§2** | 무엇 |" + LF
                        + "| ~~`SR-09`~~ | `x_design` | ~~**§3**~~ | 철회 |")
    _build(tmp_path, decl=decl)
    assert "SR-09" in C.decl_designs(tmp_path)
