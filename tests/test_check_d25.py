# -*- coding: utf-8 -*-
"""`검사 D25` — 요구가 사슬에서 «멎는» 자리 (2026-08-26 · 체계 v8.144).

🔴 `검사 D13` 과 «방향이 반대» 다 — 저쪽은 「시험이 주장하는데 안 닿는다」,
   이쪽은 「요구가 섰는데 받는 설계가 없다」. 한 검사로 묶지 않은 근거가 그것이다.

함께 재는 것 둘
  · `검사 D10` 확장 — 상위를 선언했는데 이행표가 없다
  · 🔴 **출력 경로** — `report()` 를 타는 시험. `CODE_DESC` 누락을 잡는다
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SYRS = """---
type: syrs
entrypoint: file
updated: 2026-08-26
status: draft
implements: [OC-0001]
---

# SyRS

| 항목 | 내용 |
|------|------|
| **상위** | OCD |

## 0.1 어느 요구가 어느 시나리오를 이행하나

| 시나리오 | 이 요구들이 이행한다 |
|---|---|
| OC-0001 첫 흐름 | SR-01 · SR-02 |

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 조건 |
| **SR-02** | 다른 것을 한다 | 관찰 조건 |
| ~~**SR-03**~~ | 철회했다 | — |

## 3. `boundary` — 하지 않는 것

| ID | 하지 않는 것 | 왜 |
|---|---|---|
| **SR-90** | 안 한다 | 범위 밖 |

## 4. 미작성

## 변경이력

- 없음

## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""

SDD = """---
type: sdd
updated: 2026-08-26
status: draft
implements: [SR-01]
---

# 설계

| 항목 | 내용 |
|------|------|
| **진입점** | x |
| **상위** | SyRS |

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 | 이행물 |
|---|---|---|
| SR-01 | **§2** | 무엇 |

## 2. 본체 (DD-XX-01)

## 변경이력

- 없음

## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""


def _build(tmp: Path, sdd: str = SDD, syrs: str = SYRS) -> Path:
    d = tmp / "documents"
    (d / "SyRS").mkdir(parents=True)
    (d / "SDD").mkdir(parents=True)
    (d / "SyRS" / "000_SyRS_ai_agent_skills.md").write_bytes(syrs.encode("utf-8"))
    (d / "SDD" / "x_design.md").write_bytes(sdd.encode("utf-8"))
    # 🔴 이행 선언은 `Traceability.md` §4 가 갖는다 (2026-08-28 이동)
    from helpers import move_impl_tables
    move_impl_tables(d)
    return d


def _codes(tmp: Path) -> list[str]:
    return [f.code for f in C.check_chain_gap(tmp, tmp / "documents")]


def _msg(tmp: Path) -> str:
    fs = C.check_chain_gap(tmp, tmp / "documents")
    return fs[0].message if fs else ""


def test_받는_설계가_없으면_잡는다(tmp_path: Path) -> None:
    _build(tmp_path)
    assert "D25" in _codes(tmp_path)
    assert "SR-02" in _msg(tmp_path)


def test_이행표에_있으면_조용하다(tmp_path: Path) -> None:
    sdd = SDD.replace("| SR-01 | **§2** | 무엇 |",
                      "| SR-01 | **§2** | 무엇 |\n| SR-02 | **§2** | 무엇 |")
    _build(tmp_path, sdd=sdd)
    assert not _codes(tmp_path)


def test_boundary_는_침묵한다(tmp_path: Path) -> None:
    """`boundary` 요구는 설계가 «없는 것이 정상» 이다 (SDD §10.5)."""
    _build(tmp_path)
    assert "SR-90" not in _msg(tmp_path)


def test_boundary_가_남을_가리키기만_하면_세지_않는다(tmp_path: Path) -> None:
    """🔴 «과잉 침묵» 을 재는 시험이다 (2026-09-09 · Q-232).

    `boundary` 절이 다른 요구를 **가리키기만** 해도 그것까지 boundary 로 세면,
    받는 설계가 없는 요구가 «이어짐» 이 되어 `검사 D25` 가 조용해진다.
    🔴 종전의 `test_boundary_는_침묵한다` 로는 못 잡는다 —
       침묵을 재는 시험은 «침묵하면 안 되는 것까지 침묵하는 것» 을 못 본다.
    """
    syrs = SYRS.replace(
        "| **SR-90** | 안 한다 | 범위 밖 |",
        "| **SR-90** | 안 한다 | 범위 밖 — 그 몫은 SR-02 가 갖는다 |")
    _build(tmp_path, syrs=syrs)
    assert "SR-02" in _msg(tmp_path), "boundary 행이 «가리킨» 요구까지 면제되면 안 된다"


def test_boundary_로_세는_수가_정의_수와_같다(tmp_path: Path) -> None:
    """행 머리에 있는 것만 센다 — 언급은 세지 않는다."""
    syrs = SYRS.replace(
        "| **SR-90** | 안 한다 | 범위 밖 |",
        "| **SR-90** | 안 한다 | 범위 밖 — SR-01 · SR-02 와 다르다 |")
    _build(tmp_path, syrs=syrs)
    assert C._boundary_reqs(tmp_path, tmp_path / "documents") == {"SR-90"}


def test_철회는_침묵한다(tmp_path: Path) -> None:
    """취소선이 그은 것은 살아 있는 요구가 아니다."""
    _build(tmp_path)
    assert "SR-03" not in _msg(tmp_path)


def test_DD_미부여는_침묵한다(tmp_path: Path) -> None:
    """🔴 이행표엔 «있는데» 그 절에 항목 ID 가 없는 것 — `ADR-DS-0014` 가 정한 정책이다."""
    sdd = SDD.replace("| SR-01 | **§2** | 무엇 |",
                      "| SR-01 | **§2** | 무엇 |\n| SR-02 | **§3** | 무엇 |")
    sdd = sdd.replace("## 2. 본체 (DD-XX-01)", "## 2. 본체 (DD-XX-01)\n\n## 3. 항목 없는 절")
    _build(tmp_path, sdd=sdd)
    assert not _codes(tmp_path), "DD- 가 없어도 이행표에 있으면 조용해야 한다"


def test_SyRS_가_없으면_조용하다(tmp_path: Path) -> None:
    """다른 저장소에는 그 문서가 없다 — 없는 것을 결함으로 보고하지 않는다."""
    d = tmp_path / "documents" / "SDD"
    d.mkdir(parents=True)
    (d / "x_design.md").write_bytes(SDD.encode("utf-8"))
    assert not _codes(tmp_path)


def test_D10_상위_선언은_있는데_이행표가_없다(tmp_path: Path) -> None:
    sdd = SDD.replace("| SR-01 | **§2** | 무엇 |", "| 요구 없음 | — | — |")
    d = _build(tmp_path, sdd=sdd)
    codes = [f.code for f in C.run_one(tmp_path, d / "SDD" / "x_design.md")]
    assert "D10" in codes


def test_D10_이행표가_있으면_조용하다(tmp_path: Path) -> None:
    d = _build(tmp_path)
    codes = [f.code for f in C.run_one(tmp_path, d / "SDD" / "x_design.md")]
    assert "D10" not in codes


def test_출력_경로가_모든_코드를_안다(tmp_path: Path) -> None:
    """🔴 `CODE_ORDER` 에만 넣고 `CODE_DESC` 를 빠뜨리면 «전 검사 정지» 가 된다.

    2026-08-26 에 `D24` 로 실제로 났다 — 판정 함수만 부르는 시험은 못 잡는다.
    """
    missing = [c for c in C.CODE_ORDER if c not in C.CODE_DESC]
    assert not missing, f"CODE_DESC 에 없는 코드: {missing}"


def test_report_가_죽지_않는다(tmp_path: Path, capsys) -> None:
    """출력 경로를 «실제로» 태운다 — 위 시험이 놓칠 자리를 막는다."""
    findings = [C.Finding(code, "documents/x.md", 1, "메시지", "노트")
                for code in C.CODE_ORDER]
    C.report(findings, tmp_path, "documents")
    assert "메시지" in capsys.readouterr().out
