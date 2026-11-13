# -*- coding: utf-8 -*-
"""`검사 D24` — 머리글 표에 «두면 안 되는» 행이 있나 (2026-08-26 · 체계 v8.143).

🔴 `검사 D12` 와 «축이 반대» 다 — 저쪽은 「있어야 할 행」, 이쪽은 「있으면 안 되는 행」이다.
   한 검사로 묶지 «않은» 근거가 그것이고, 이 시험이 두 방향을 함께 잰다.

함께 재는 것 둘 (같은 Phase 에서 났다)
  · 사슬 문서의 변경이력 «이름» — 「개정 이력」이면 W14 가 운다
  · 이행표는 §0 «안» 만 읽는다 — 본문의 무관한 표를 오인하지 않는다
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

HEAD = "---\ntype: {kind}\nupdated: 2026-08-26\nstatus: draft\n---\n\n# 탐침\n\n"
TAIL = "\n## 용어 요약표\n\n| 용어 | 뜻 |\n|---|---|\n| x | y |\n"


def _write(tmp: Path, name: str, body: str, kind: str = "sdd") -> Path:
    d = tmp / "documents" / "SDD"
    d.mkdir(parents=True, exist_ok=True)
    f = d / name
    f.write_bytes((HEAD.format(kind=kind) + body + TAIL).encode("utf-8"))
    return f


def _codes(tmp: Path, f: Path) -> list[str]:
    return [x.code for x in C.run_one(tmp, f)]


def _msgs(tmp: Path, f: Path, code: str) -> list[str]:
    return [x.message for x in C.run_one(tmp, f) if x.code == code]


TABLE_OK = "| 항목 | 내용 |\n|---|---|\n| **진입점** | x |\n\n## 변경이력\n\n- 없음\n"
TABLE_BAD = ("| 항목 | 내용 |\n|---|---|\n| **진입점** | x |\n"
             "| **수명주기** | 갱신 |\n\n## 변경이력\n\n- 없음\n")


def test_금지된_행이_있으면_잡는다(tmp_path: Path) -> None:
    f = _write(tmp_path, "a_design.md", TABLE_BAD)
    assert "D24" in _codes(tmp_path, f)


def test_없으면_조용하다(tmp_path: Path) -> None:
    f = _write(tmp_path, "b_design.md", TABLE_OK)
    assert "D24" not in _codes(tmp_path, f)


def test_수식어가_붙어도_잡는다(tmp_path: Path) -> None:
    """🔴 라벨은 «낱말 포함» 으로 본다 — `D12` 의 판정과 같은 규율이다."""
    body = TABLE_BAD.replace("**수명주기**", "**이 문서의 수명주기**")
    f = _write(tmp_path, "c_design.md", body)
    assert "D24" in _codes(tmp_path, f)


def test_본문의_수명주기는_대상이_아니다(tmp_path: Path) -> None:
    """머리글 표 «밖» 은 안 본다 — 문서 앞 30행 안의 표만 잰다."""
    body = TABLE_OK + "\n" * 40 + "| **수명주기** | 갱신 |\n"
    f = _write(tmp_path, "d_design.md", body)
    assert "D24" not in _codes(tmp_path, f)


def test_사슬_문서의_변경이력_이름이_규격_밖이면_잡는다(tmp_path: Path) -> None:
    """실사고: `개정 이력` 으로 «넉 달» 어겼고 문서 앞 36.6% 를 차지했다."""
    f = _write(tmp_path, "e_design.md", TABLE_OK.replace("## 변경이력", "## 개정 이력"))
    assert any("이름이 규격 밖" in m for m in _msgs(tmp_path, f, "W14"))


def test_규격_이름이면_조용하다(tmp_path: Path) -> None:
    f = _write(tmp_path, "f_design.md", TABLE_OK)
    assert not any("이름이 규격 밖" in m for m in _msgs(tmp_path, f, "W14"))


def test_사슬_밖은_느슨하게_둔다(tmp_path: Path) -> None:
    """🔴 옛 표기를 가진 다른 계열까지 깨우면 경보 피로다(체계 §5.6.3)."""
    d = tmp_path / "documents" / "Analysis"
    d.mkdir(parents=True)
    f = d / "g.md"
    f.write_bytes((HEAD.format(kind="analysis")
                   + "| 항목 | 내용 |\n|---|---|\n| **성격** | x |\n\n## 개정 이력\n\n- 없음\n"
                   + TAIL).encode("utf-8"))
    assert not any("이름이 규격 밖" in m for m in _msgs(tmp_path, f, "W14"))


MAP_DOC = (
    "## 0. 어느 절이 어느 요구를 이행하나\n\n"
    "| 요구 | 절 | 이행물 |\n|---|---|---|\n"
    "| SR-30 | **§2** | 검사기 |\n\n"
    "## 2. 본체\n\n"
    "| 무엇 | 값 |\n|---|---|\n"
    "| SR-99 가 안 걸린다 | **§9** 로 고친다 |\n"
)


def test_이행표는_영번_절_안만_읽는다(tmp_path: Path) -> None:
    """🔴 종전에는 문서 «전체» 를 훑어 본문 표를 이행표로 읽었다(실측 1건)."""
    f = _write(tmp_path, "h_design.md", MAP_DOC + "\n## 변경이력\n\n- 없음\n")
    tbl = C._mapping_table(C.load(f, tmp_path))
    assert "SR-30" in tbl and "SR-99" not in tbl


def test_영번_절이_없으면_문서_전체로_물러선다(tmp_path: Path) -> None:
    """넓지만 살아 있다 — 조용해지는 것보다 낫다(체계 §4.4.2)."""
    body = MAP_DOC.replace("## 0. 어느 절이 어느 요구를 이행하나", "## 1. 머리")
    f = _write(tmp_path, "i_design.md", body + "\n## 변경이력\n\n- 없음\n")
    tbl = C._mapping_table(C.load(f, tmp_path))
    assert "SR-99" in tbl
