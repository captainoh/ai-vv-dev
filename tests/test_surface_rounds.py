# -*- coding: utf-8 -*-
"""표면 검토 기록의 «회차 층» — 지적 0 회차 · 회전 몫 · 부른 길 · `--log` 기본값 (`Q-397`).

설계: [감시범주]<!--r199595199472--> 범주 `D` 기록의 회차 층 · 자리는 [DD-RM-72]<!--r405974970011-->.
종전에는 지적 1 이상만 남아 «검토가 돈 회차» 를 기록만으로 셀 수 없었다(2026-11-12 측정: 690 행 중 0).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402


def _row(answer_rows: int = 0, zero_rows: int = 0) -> list[str]:
    a = [json.dumps({"repo": "r", "findings": 1, "verdict": [{"item": "C1", "grade": "위반"}], "n": i})
         for i in range(answer_rows)]
    z = [json.dumps({"repo": "r", "findings": 0, "verdict": [{"item": "C1", "grade": "통과"}], "n": i})
         for i in range(zero_rows)]
    return a + z


def test_zero_rows_do_not_push_out_answer_rows(monkeypatch) -> None:
    """지적 0 행이 많아도 답 행은 남는다 — 종전 몫(답 · 실패 200)에 섞이면 회전 한 번에 밀려났다."""
    monkeypatch.setattr(S, "LOG_MAX", 3)
    monkeypatch.setattr(S, "LOG_ZERO_MAX", 2, raising=False)
    kept = [json.loads(x) for x in S.rows_to_keep(_row(answer_rows=3, zero_rows=5))]
    assert sum(1 for r in kept if r["findings"] == 1) == 3
    assert [r["n"] for r in kept if r["findings"] == 0] == [3, 4]     # 지적 0 은 최근 것부터 남는다


def test_finding_row_counts_and_names_the_path(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(S, "_VIA", "hook", raising=False)
    log = tmp_path / "a.jsonl"
    S.keep_answer(str(log), "f.md", "f.md", [("C1", "위반", "Yes"), ("C2", "통과", "Yes")], "x", "본문")
    row = json.loads(log.read_text(encoding="utf-8"))
    assert row["findings"] == 2 and row["via"] == "hook"


def test_failure_row_names_the_path(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(S, "_VIA", "direct", raising=False)
    log = tmp_path / "a.jsonl"
    S.keep_failure(str(log), "f.md", "f.md", "시간 초과", 10, 3, "r")
    assert json.loads(log.read_text(encoding="utf-8"))["via"] == "direct"


def _main(monkeypatch, tmp_path: Path, *extra: str) -> dict:
    """`main()` 이 `run_one` 에 넘기는 기록 자리를 잡는다 — 검토자를 부르지 않는다."""
    got: dict = {}

    def fake(root, rel, cmd, timeout, dry, log=None, **k):
        got.update(log=log, via=S._VIA)
        return 0

    monkeypatch.setattr(S, "run_one", fake)
    monkeypatch.setattr(sys, "argv", ["check_surface.py", "--root", str(tmp_path), "--file", "x.md", *extra])
    S.main()
    return got


def test_direct_call_logs_to_the_hook_place(monkeypatch, tmp_path: Path) -> None:
    """`--log` 를 안 주면 hook 과 같은 자리 — 손 검토도 회차다(종전에는 기록이 없었다)."""
    got = _main(monkeypatch, tmp_path)
    assert got["log"] == str(S.default_log(tmp_path.resolve()))
    assert got["via"] == "direct"


@pytest.mark.parametrize("flag", ["--no-log", "--dry-run"])
def test_no_log_and_dry_run_write_nothing(monkeypatch, tmp_path: Path, flag: str) -> None:
    assert _main(monkeypatch, tmp_path, flag)["log"] is None


def test_given_log_wins(monkeypatch, tmp_path: Path) -> None:
    mine = str(tmp_path / "mine.jsonl")
    assert _main(monkeypatch, tmp_path, "--log", mine, "--via", "hook") == {"log": mine, "via": "hook"}


def test_sweep_child_without_log_is_told_not_to_log() -> None:
    """부모가 기록하지 않으면 자식도 — 자식은 `--log` 가 없으면 기본 자리에 바로 쓴다."""
    src = (Path(S.__file__)).read_text(encoding="utf-8")
    assert 'cmd += ["--log", part] if part else ["--no-log"]' in src


def test_hook_says_it_is_the_hook() -> None:
    src = (Path(S.__file__).resolve().parent.parent / "hooks" / "surface_check_notice.py").read_text(encoding="utf-8")
    assert '"--via", "hook"' in src
