# -*- coding: utf-8 -*-
"""표면 로그의 «요약층» — 화면에 뜬 지적은 반드시 남는다 (`Q-143` · 2026-08-27).

🔴 종전에는 «세는 조건» 과 «남기는 조건» 이 달랐다 — 화면의 「지적」은 `bad + yes` 로
   세는데 로그는 `bad` 가 있어야 남겼다. 등급이 모두 「통과」이고 답만 `Yes` 인 회차는
   **화면에만 뜨고 사라졌다.** 실측: 회차 32 중 21만 남아 **11회(34%)를 잃었다.**

🔴 되살릴 수 없다 — 검토자가 비결정적이라 다시 물으면 다른 답이 온다(실측 1 → 2 → 1).
   그래서 «그 자리에서 남기는» 것 말고는 길이 없다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402

ANSWER = ("ITEM  C2\nJUDGE Yes\nLINES L76, L142\nWHY   가변 수치가 본문에 남아 있다.\n\n"
          "ITEM  C1\nJUDGE No\nLINES -\nWHY   없다.\n")


def _row(log: Path) -> dict:
    return json.loads(log.read_text(encoding="utf-8").splitlines()[0])


def test_pass_with_yes_is_kept(tmp_path: Path) -> None:
    """등급이 모두 「통과」여도 답이 `Yes` 면 남는다 — 화면에 「지적」으로 떴기 때문이다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md",
                  [("C2", "통과", "Yes"), ("C1", "통과", "No")], ANSWER, "본문")
    assert log.exists(), "화면에 뜬 지적이 로그에 없다"
    row = _row(log)
    assert [v["item"] for v in row["verdict"]] == ["C2", "C1"]


def test_summary_carries_line_coordinates(tmp_path: Path) -> None:
    """🔴 좌표가 요약층의 값이다 — 없으면 원문 없이 되짚을 수 없다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md",
                  [("C2", "통과", "Yes"), ("C1", "통과", "No")], ANSWER, "본문")
    got = {v["item"]: v["lines"] for v in _row(log)["verdict"]}
    assert "L76" in got["C2"] and "L142" in got["C2"]
    assert got["C1"] == "-"


def test_violation_only_round_keeps_full_answer(tmp_path: Path) -> None:
    """원문은 «지적 1 이상» 회차에 — 위반만 찾은 회차(«통과» + `Yes`)도 싣는다(`Q-421` · 2026-11-13).

    종전에는 «어긋난 회차» 에만 실어, 화면에 «위반» 으로 뜬 이 회차는 검토자의 이유 문장이
    기록에 없었다(실측 29 회차) — 통과 항목의 `why` 는 `Yes` · `No` 뿐이다.
    """
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md",
                  [("C2", "통과", "Yes")], ANSWER, "본문")
    assert _row(log)["answer"] == ANSWER


def test_bad_round_keeps_full_answer(tmp_path: Path) -> None:
    """대조군 — 등급이 「통과」가 아니면 종전대로 원문까지 남는다."""
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md",
                  [("C2", "표시", "후보 밖 [76]")], ANSWER, "본문")
    row = _row(log)
    assert row["answer"] == ANSWER
    assert "L76" in row["verdict"][0]["lines"]


def test_no_finding_round_is_one_grades_only_row(tmp_path: Path) -> None:
    """지적 0 회차도 한 행 — 등급만 · 지적 수 0 · 부른 길(`Q-397` · 2026-11-12).

    종전 규격은 «지적 0 은 남지 않는다» 였다 — 그래서 기록만으로 오탐률의 분모를 셀 수 없었다.
    """
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "e.md",
                  [("C1", "통과", "No"), ("C2", "통과", "No")], ANSWER, "본문")
    rows = [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 1
    assert rows[0]["findings"] == 0 and rows[0]["via"] in S.VIAS
    assert all(set(v) == {"item", "grade"} for v in rows[0]["verdict"])
