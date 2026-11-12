# -*- coding: utf-8 -*-
"""떼어 낸 작업 폴더의 «작업공간» — 원래 작업 폴더의 부모다 (`Q-373`).

설계: [SDD_tag_tool §11.13]<!--r311048614776--> · `검사 D6` 의 밖 이름([상태검사집합]<!--r132571989905-->).
짝으로 둔다 — 딸린 worktree 는 원래 폴더의 부모를 보고, 딸리지 않은 저장소는 종전 그대로다.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402

GIT = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]


def _repo(p: Path) -> Path:
    (p / "documents").mkdir(parents=True)
    (p / "documents" / "Tag.md").write_bytes(b"# Tag\n")
    subprocess.run(["git", "init", "-q"], cwd=str(p), check=True)
    subprocess.run(["git", "add", "-A"], cwd=str(p), check=True)
    subprocess.run([*GIT, "commit", "-qm", "x"], cwd=str(p), check=True)
    return p


class TestWorktreeWorkspace(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name).resolve()
        self.ws = base / "ws"
        self.main = _repo(self.ws / "spec")
        _repo(self.ws / "follower")
        self.wt = base / "outside" / "spec-wt"
        self.wt.parent.mkdir()
        subprocess.run(["git", "-C", str(self.main), "worktree", "add", "-q", "-b", "w",
                        str(self.wt), "HEAD"], check=True)
        C._worktree_layout.cache_clear()

    def tearDown(self):
        subprocess.run(["git", "-C", str(self.main), "worktree", "remove", "--force", str(self.wt)])
        C._worktree_layout.cache_clear()
        self._td.cleanup()

    def test_linked_worktree_sees_the_original_workspace(self):
        self.assertEqual(C.workspace_of(self.wt), self.ws)

    def test_siblings_exclude_the_same_repo(self):
        """원래 폴더(`spec`)는 형제가 아니다 — 같은 사전이 한 벌 더 잡힌다."""
        self.assertEqual(C._sibling_repo_names(self.wt), {"follower"})

    def test_dictionaries_exclude_the_same_repo(self):
        got = {p.parts[-3] for p in G.workspace_dicts(self.wt)}
        self.assertEqual(got, {"follower"})

    def test_original_folder_is_unchanged(self):
        """대조군 — 딸리지 않은 저장소의 답은 종전 그대로다."""
        self.assertEqual(C.workspace_of(self.main), self.ws)
        self.assertEqual(C._sibling_repo_names(self.main), {"follower"})

    def test_without_git_falls_back_to_parent(self):
        plain = Path(self._td.name).resolve() / "plain" / "repo"
        (plain / "documents").mkdir(parents=True)
        self.assertEqual(C.workspace_of(plain), plain.parent)


if __name__ == "__main__":
    unittest.main()
