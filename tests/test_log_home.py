# -*- coding: utf-8 -*-
"""hook 기록의 자리 — 그 저장소 «원래 작업 폴더» 의 부모다 (`Q-402` · `Q-408`).

설계: [DD-RM-72]<!--r405974970011--> — 답변 측정(`H5`)과 표면 검토(`H10`)가 같은 함수로 자리를 정한다.
종전에는 «루트의 부모» 라 흡수한 module 루트에서는 품은 저장소 «안», 떼어 낸 작업 폴더에서는
그 모음 폴더(`0.spec_worktrees`)에 쌓였다(2026-11-12 측정).
"""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `hooks/` · `scripts/` 를 sys.path 에 넣는다

import check_answer as A
import check_surface as S
import harness
import surface_check_notice as H

GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]


def _marked(p: Path) -> Path:
    (p / "documents").mkdir(parents=True)
    (p / harness.MARKER).write_text("{}\n", encoding="utf-8")
    return p


class TestLogHome(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name).resolve()
        self.ws = base / "ws"
        self.repo = _marked(self.ws / "spec")
        self.module = _marked(self.repo / "backend")       # 흡수한 module — 자기 표지가 있다
        (self.repo / "documents" / "a.md").write_text("# a\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q"], cwd=str(self.repo), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(self.repo), check=True)
        subprocess.run([*GIT, "commit", "-qm", "x"], cwd=str(self.repo), check=True)
        self.wt = base / "outside" / "spec-wt"
        self.wt.parent.mkdir()
        subprocess.run(["git", "-C", str(self.repo), "worktree", "add", "-q", "-b", "w",
                        str(self.wt), "HEAD"], check=True)

    def tearDown(self):
        subprocess.run(["git", "-C", str(self.repo), "worktree", "remove", "--force", str(self.wt)])
        self._td.cleanup()

    # ── 공용 함수 ──────────────────────────────────────────────
    def test_plain_repo(self):
        self.assertEqual(harness.original_folder(self.repo), self.repo)
        self.assertEqual(harness.log_home(self.repo), self.ws)

    def test_subfolder_session(self):
        self.assertEqual(harness.log_home(self.repo / "documents"), self.ws)

    def test_module_root_is_outside_the_repo(self):
        """module 루트의 부모는 품은 저장소 «안» 이다 — 자리는 품은 저장소의 부모다."""
        self.assertEqual(harness.original_folder(self.module), self.repo)
        self.assertEqual(harness.log_home(self.module), self.ws)

    def test_worktree_goes_to_the_original_workspace(self):
        self.assertEqual(harness.original_folder(self.wt), self.repo)
        self.assertEqual(harness.log_home(self.wt), self.ws)

    def test_without_git_falls_back_to_marker_root(self):
        plain = _marked(Path(self._td.name).resolve() / "nogit" / "repo")
        self.assertEqual(harness.log_home(plain / "documents"), plain.parent)

    def test_without_git_or_marker_is_none(self):
        bare = Path(self._td.name).resolve() / "nothing"
        bare.mkdir()
        self.assertIsNone(harness.log_home(bare))

    # ── 쓰는 쪽 셋이 같은 자리를 쓴다 ────────────────────────────
    def test_answer_log_dir_module_and_worktree(self):
        """`H5` — 종전 «표지 루트의 부모» 는 module 에서 `spec/`, worktree 에서 `outside/` 였다."""
        self.assertEqual(A._log_dir(self.module), self.ws)
        self.assertEqual(A._log_dir(self.wt), self.ws)

    def test_surface_hook_log_file(self):
        """`H10` — 종전 `root.parent` 는 module 에서 `spec/`, worktree 에서 `outside/` 였다."""
        self.assertEqual(H.log_file(self.module), self.ws / ".surface_answers.jsonl")
        self.assertEqual(H.log_file(self.wt), self.ws / ".surface_answers.jsonl")

    def test_repo_name_is_the_original_folder(self):
        """행의 저장소 이름 — 떼어 낸 폴더 이름(`spec-wt`)이 아니다."""
        self.assertEqual(S.repo_name(self.wt), "spec")
        self.assertEqual(S.repo_name(self.repo), "spec")


if __name__ == "__main__":
    unittest.main()
