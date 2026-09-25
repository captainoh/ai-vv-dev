# -*- coding: utf-8 -*-
"""`gen_work_task_index.py --next` — 새 Phase 번호는 도구가 답한다 (체계 §4.13.3 · Q-272).

🔴 2026-09-19 사고의 역이다 — `ls` 가 사전순이라 `phase_99` 다음을 100 으로 골랐는데
   100 이 이미 있었고, 같은 이름으로 써서 옛 Phase 가 사라졌다([doc_rules Phase 172]).
   도구는 «숫자로» 세고, 그 답은 정의상 «빈 이름» 이다.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import gen_work_task_index as G  # noqa: E402

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "gen_work_task_index.py"


def _feature(tmp: Path, names: list[str]) -> Path:
    feat = tmp / "documents" / "Implementation" / "unit" / "feat"
    (feat / "feature_task").mkdir(parents=True)
    (feat / "feature_task.md").write_text("# 진척\n", encoding="utf-8")
    for n in names:
        (feat / "feature_task" / n).write_text("---\nstatus: closed\n---\n", encoding="utf-8")
    return feat


def test_숫자로_센다(tmp_path):
    """★ 사전순이면 `phase_99` 가 끝으로 보여 100 을 답한다 — 100 은 이미 있다."""
    feat = _feature(tmp_path, ["phase_98.md", "phase_99.md", "phase_100.md"])
    assert G.next_phase(feat) == (101, "phase_101.md")


def test_slug_붙은_이름도_센다(tmp_path):
    feat = _feature(tmp_path, ["phase_01_skeleton.md", "phase_02.md"])
    assert G.next_phase(feat) == (3, "phase_03.md")


def test_빈_폴더는_01(tmp_path):
    feat = _feature(tmp_path, [])
    assert G.next_phase(feat) == (1, "phase_01.md")


def test_경로_두_꼴이_같은_답(tmp_path):
    """사람이 들고 있는 경로가 Feature 폴더 · 진입점 · Phase 폴더 중 하나다."""
    feat = _feature(tmp_path, ["phase_07.md"])
    got = {G.next_phase(p) for p in (feat, feat / "feature_task.md", feat / "feature_task")}
    assert got == {(8, "phase_08.md")}


def test_답한_이름은_비어_있다(tmp_path):
    feat = _feature(tmp_path, ["phase_09.md", "phase_10.md", "phase_100.md", "phase_11_x.md"])
    n, name = G.next_phase(feat)
    assert not (feat / "feature_task" / name).exists()
    assert n == 101


def test_명령으로_부른다(tmp_path):
    """사람이 부르는 그대로 — `--root` 기준 상대경로를 받는다."""
    _feature(tmp_path, ["phase_03.md"])
    r = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(tmp_path),
         "--next", "documents/Implementation/unit/feat"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    assert r.returncode == 0, r.stderr
    assert "phase_04.md" in r.stdout
