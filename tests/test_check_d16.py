# -*- coding: utf-8 -*-
"""`검사 D16` — 기록 행의 절 참조에 열쇠가 있나 (체계 §5.2.1 · v8.116).

🔴 «죽은 번호는 안 운다» 가 이 검사의 뼈대다. 고칠 수 없는 것을 요구하면
   경보 피로가 되고, 그러면 살아 있는 것도 안 보게 된다(체계 §6).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SPEC = "## 4.3.1 살아 있는 절 [체계 §4.3.1]<!--t813540782699-->\n"
# 🔴 대응표는 «진입점» 에서 읽는다 — 마지막 칸이 링크여야 한다(`_ref_targets`).
ENTRY = (
    "| 절 | 무엇 | 파일 |\n"
    "|---|---|---|\n"
    "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |\n"
)
FM = "---\ntype: work_plan\nupdated: 2026-08-22\nstatus: closed\n---\n\n# 문서\n\n"


def _codes(tmp: Path, row: str) -> list:
    docs = tmp / "documents"
    sysdir = docs / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    f = docs / "a.md"
    f.write_bytes((FM + row).encode("utf-8"))
    C._ref_targets.cache_clear()
    C._section_index.cache_clear()
    return C.check_record_row_keys(C.load(f, tmp), tmp)


def test_live_section_without_a_key_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "| **변경 대상** | 체계 §4.3.1 · `check_docs.py` |\n")
    assert len(out) == 1 and out[0].code == "D16", out


def test_a_bare_key_is_enough(tmp_path: Path) -> None:
    """별명 대괄호는 두지 «않는다» — 숨은 열쇠만으로 통과해야 한다."""
    row = "| **변경 대상** | 04_format.md §4.3.1<!--r813540782699--> |\n"
    assert _codes(tmp_path, row) == []


def test_dead_section_is_silent(tmp_path: Path) -> None:
    """🔴 뼈대 — 지금 없는 절에는 울지 않는다. 붙일 닻이 없다."""
    assert _codes(tmp_path, "| **변경 대상** | 체계 §9.9 예외 |\n") == []


def test_a_normal_row_is_not_a_record_row(tmp_path: Path) -> None:
    """대조군 — 기록 행이 아니면 보지 않는다."""
    assert _codes(tmp_path, "| **진척** | 체계 §4.3.1 |\n") == []


def test_backticked_reference_is_ignored(tmp_path: Path) -> None:
    """대조군 — 백틱 안은 본보기다."""
    assert _codes(tmp_path, "| **변경 대상** | `체계 §4.3.1` 꼴로 쓴다 |\n") == []
