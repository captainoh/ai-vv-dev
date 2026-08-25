# -*- coding: utf-8 -*-
"""`검사 W8` — 예정 표 «차단 요소 칸» 의 첫머리 (체계 §3.13.1 · v8.139 · 예정 88).

🔴 **첫머리만 본다** — 뒤 문장은 자유여야 항목이 근거·실측을 그 칸에 담는다.
🔴 값의 «내용» 은 재지 않는다 — *"정말 차단인가"* 는 읽어야 안다(요구 SR-28).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

HEAD = "---\ntype: project_task\nupdated: 2026-08-25\nstatus: reviewed\n---\n\n# 진척\n\n"


def _codes(tmp: Path, rows: str, extra: str = "") -> list:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    body = (HEAD
            + "## 1. 진행 중\n\n| 작업 | 상태 |\n|---|---|\n" + extra
            + "\n## 2. 예정\n\n| 번호 | 항목 | 차단 요소 |\n|---|---|---|\n" + rows
            + "\n## 3. 완료\n\n- **2026-08-23** 무엇 → [경위](Works/x/walkthrough.md)\n")
    (docs / "Project_Task.md").write_bytes(body.encode("utf-8"))
    th = C.Thresholds()
    return [f.code for f in C.check_project_task(tmp, docs, th) if f.code == "W8"]


def test_three_values_pass(tmp_path: Path) -> None:
    rows = ("| 1 | 항목 | **차단 없음** — 착수 가능 |\n"
            "| 2 | 항목 | **차단: 위 항목이 먼저다** |\n"
            "| 3 | 항목 | **트리거: 그 파일을 손댈 때** |\n")
    assert _codes(tmp_path, rows) == []


def test_other_opening_is_caught(tmp_path: Path) -> None:
    """🔴 같은 뜻을 다른 낱말로 적으면 잡는다 — 「없음 —」 은 값이 아니다."""
    out = _codes(tmp_path, "| 1 | 항목 | 없음 — 착수 가능 |\n")
    assert out == ["W8"], out


def test_text_after_the_opening_is_free(tmp_path: Path) -> None:
    rows = "| 1 | 항목 | **차단 없음** · 실측(2026-08-19): 표기가 다섯 꼴이다.<br>🔴 근거를 적는다 |\n"
    assert _codes(tmp_path, rows) == []


def test_other_sections_are_silent(tmp_path: Path) -> None:
    """§1·§3 은 차단 칸이 없다 — 그 절까지 재면 오탐이 난다."""
    rows = "| 1 | 항목 | **차단 없음** |\n"
    assert _codes(tmp_path, rows, extra="| [어떤 작업](Works/x/work_task.md) | 진행 중 |\n") == []
