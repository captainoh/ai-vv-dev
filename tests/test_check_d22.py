# -*- coding: utf-8 -*-
"""`검사 D22` — 갱신형 본문의 평문 절 참조에 열쇠가 있나 (체계 §4.3.1 · 예정 99).

🔴 «닻이 있을 때만 운다» 가 이 검사의 뼈대다 — `검사 D16` 이 죽은 번호에
   침묵하는 것과 같은 규율이다. 고칠 수 없는 것을 요구하면 경보 피로가 된다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

# 닻이 있는 절과 «없는» 절을 한 파일에 둔다
SPEC = (
    "## 4.3.1 살아 있는 절 [체계 §4.3.1]<!--t813540782699-->\n"
    "## 4.9 닻이 없는 절\n"
)
ENTRY = (
    "| 절 | 무엇 | 파일 |\n"
    "|---|---|---|\n"
    "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |\n"
)


def _codes(tmp: Path, body: str, fm: str = "type: work_plan\nstatus: draft") -> list:
    docs = tmp / "documents"
    sysdir = docs / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    f = docs / "a.md"
    head = f"---\n{fm}\nupdated: 2026-08-25\n---\n\n# 문서\n\n"
    f.write_bytes((head + body).encode("utf-8"))
    C._ref_targets.cache_clear()
    C._section_index.cache_clear()
    return C.check_body_section_keys(C.load(f, tmp), tmp)


def test_live_section_with_an_anchor_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "판정은 체계 §4.3.1 이 갖는다.\n")
    assert len(out) == 1 and out[0].code == "D22", out


def test_section_without_an_anchor_is_silent(tmp_path: Path) -> None:
    """🔴 뼈대 — 붙일 닻이 없으면 고칠 수 없다."""
    assert _codes(tmp_path, "판정은 체계 §4.9 가 갖는다.\n") == []


def test_dead_section_is_silent(tmp_path: Path) -> None:
    assert _codes(tmp_path, "판정은 체계 §9.9 가 갖는다.\n") == []


def test_existing_key_passes(tmp_path: Path) -> None:
    assert _codes(tmp_path, "판정은 [체계 §4.3.1]<!--r813540782699--> 이 갖는다.\n") == []


def test_self_section_reference_is_silent(tmp_path: Path) -> None:
    """자기 절 참조는 문서와 «함께» 움직인다 — 다리가 필요 없다."""
    assert _codes(tmp_path, "## 1. 머리\n\n앞은 이 문서 §1 이 갖는다.\n") == []


def test_frozen_document_is_silent(tmp_path: Path) -> None:
    """박제는 「손댈 때 함께」다 (체계 §5.4)."""
    body = "판정은 체계 §4.3.1 이 갖는다.\n"
    assert _codes(tmp_path, body, fm="type: walkthrough\nstatus: closed") == []


def test_generated_index_is_silent(tmp_path: Path) -> None:
    """생성물은 손으로 고치는 자리가 아니다."""
    body = "| 별명 | 절 |\n|---|---|\n| 체계 §4.3.1 | 살아 있는 절 |\n"
    assert _codes(tmp_path, body, fm="type: tag_index\nstatus: reviewed") == []


def test_backticked_reference_is_ignored(tmp_path: Path) -> None:
    assert _codes(tmp_path, "예시는 `체계 §4.3.1` 처럼 적는다.\n") == []
