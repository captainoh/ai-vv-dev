# -*- coding: utf-8 -*-
"""`검사 D61` — 시험 항목 표의 요구가 머리글 `verifies` 에 없다 (`Q-405`).

설계: [DD-RM-71]<!--r407229113227--> · 요구 [SR-198]<!--r550141757537-->.
검증 칸 넷을 그대로 짝으로 둔다 — 뜬다 · 더하면 침묵 · 머리글에만 있으면 침묵 · 시험 아닌 문서는 침묵.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _doc(tmp: Path, verifies: str, rows: list[str], typ: str = "test") -> Path:
    d = tmp / "documents" / "Integration_Test"
    d.mkdir(parents=True, exist_ok=True)
    body = [
        "---", f"type: {typ}", "updated: 2026-11-12", "status: draft",
        f"verifies: [{verifies}]", "---", "", "# 시험", "",
        "| ID | 무엇 | 요구 | 방법 | 기준 |", "|---|---|---|---|---|", *rows, "",
    ]
    f = d / "Integration_Test.md"
    f.write_bytes(LF.join(body).encode("utf-8"))
    return f


def _d61(tmp: Path) -> list:
    return [x for x in C.check_chain_consistency(tmp, tmp / "documents") if x.code == "D61"]


def test_행에만_있는_요구는_이름과_함께_뜬다(tmp_path: Path):
    _doc(tmp_path, "SR-01", ["| **IT-01** | a | SR-01 | m | c |",
                             "| **IT-02**[IT-02]<!--t1--> | b | SR-02[SR-02]<!--r2--> | m | c |"])
    got = _d61(tmp_path)
    assert len(got) == 1 and "SR-02" in got[0].message and "SR-01" not in got[0].message


def test_머리글에_더하면_침묵한다(tmp_path: Path):
    _doc(tmp_path, "SR-01, SR-02", ["| **IT-01** | a | SR-01 | m | c |",
                                    "| **IT-02** | b | SR-02 | m | c |"])
    assert _d61(tmp_path) == []


def test_머리글에만_있는_요구는_침묵한다(tmp_path: Path):
    _doc(tmp_path, "SR-01, SR-09", ["| **IT-01** | a | SR-01 | m | c |"])
    assert _d61(tmp_path) == []


def test_시험_계획이_아니면_침묵한다(tmp_path: Path):
    _doc(tmp_path, "SR-01", ["| **IT-01** | a | SR-02 | m | c |"], typ="reference")
    assert _d61(tmp_path) == []


def test_사슬이_없어도_돈다(tmp_path: Path):
    """🔴 `D13` 은 사슬이 없으면 건너뛴다 — 이 검사는 그 앞이라 사슬 없이도 뜬다."""
    _doc(tmp_path, "", ["| **IT-01** | a | SR-03 | m | c |"])
    assert len(_d61(tmp_path)) == 1
