# -*- coding: utf-8 -*-
"""규격 저장소의 떼어 낸 작업 폴더 준비 경로 — 시험 IT-42 · 설계 DD-TM-12 · DD-SK-12.

🔴 **사람의 설정 · 이 저장소를 건드리지 않는다** — 원래 작업 폴더 · 자리 · 사용자 설정 · 약자 표는 전부 임시다.
"""

from __future__ import annotations

import datetime as dt
import io
import json
import shutil
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from helpers import REPO  # noqa: F401 — scripts 경로를 sys.path 에 넣는다

import repo_plugin as RP
import spec_worktree as SW

HAS_GIT = shutil.which("git") is not None
PID = RP.plugin_id()


def _canon(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(cwd), *args], check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout


@unittest.skipUnless(HAS_GIT, "git 이 없다")
class _Base(unittest.TestCase):
    surface: dict = {"cmd": "reviewer --x", "log_file_arg": "--log"}
    local: dict | None = None

    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name)
        self.repo = base / "ai_agent_skills"
        self.repo.mkdir()
        _git(self.repo, "init", "-q", "-b", "main")
        _git(self.repo, "config", "user.email", "t@example.invalid")
        _git(self.repo, "config", "user.name", "t")
        (self.repo / ".gitignore").write_text(".claude/settings.local.json\n.surface_check.json\n", encoding="utf-8")
        (self.repo / "a.md").write_text("한 줄\n", encoding="utf-8")
        _git(self.repo, "add", ".")
        _git(self.repo, "commit", "-q", "-m", "init")
        local = self.local if self.local is not None else {"permissions": {"allow": ["Bash(git:*)"]},
                                                           "enabledPlugins": {PID: True}}
        (self.repo / ".claude").mkdir()
        (self.repo / ".claude" / "settings.local.json").write_text(_canon(local), encoding="utf-8", newline="")
        (self.repo / ".surface_check.json").write_text(_canon(self.surface), encoding="utf-8", newline="")
        self.user = base / "user_settings.json"
        self.user.write_text("{}\n", encoding="utf-8")
        self.names = base / "worker_names.md"
        self.names.write_text("| 저장소 | 약자 |\n|---|---|\n| `ai_agent_skills` | `aas` |\n", encoding="utf-8")
        self.wt = base / "outside" / "aas-wt"

    def tearDown(self):
        for p in list(SW.worktrees(self.repo)):
            if p != self.repo.resolve():
                subprocess.run(["git", "-C", str(self.repo), "worktree", "remove", "--force", str(p)],
                               capture_output=True)
        self._td.cleanup()

    def prepare(self, path: Path | None = None, **kw) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = SW.prepare(self.repo, path or self.wt, user=self.user, names=self.names, **kw)
        return rc, buf.getvalue()

    def remove(self, path: Path | None = None, **kw) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = SW.remove(self.repo, path or self.wt, **kw)
        return rc, buf.getvalue()


class TestPrepare(_Base):
    def test_creates_outside_worktree_and_copies_bytes(self):
        rc, out = self.prepare(branch="aas-worker-20261112")
        self.assertEqual(rc, 0, out)
        self.assertIn(self.wt.resolve(), SW.worktrees(self.repo))
        for rel in SW.COPIED:
            self.assertEqual((self.wt / rel).read_bytes(), (self.repo / rel).read_bytes())
        self.assertEqual(_git(self.wt, "branch", "--show-current").strip(), "aas-worker-20261112")
        # 원래 작업 폴더는 그대로 비어 있다 — 따르는 쪽이 읽는 자리다
        self.assertEqual(_git(self.repo, "status", "--short"), "")

    def test_rerun_changes_nothing(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        before = {rel: (self.wt / rel).read_bytes() for rel in SW.COPIED}
        rc, out = self.prepare()
        self.assertEqual(rc, 0, out)
        self.assertIn("만들지 않는다", out)
        self.assertEqual({rel: (self.wt / rel).read_bytes() for rel in SW.COPIED}, before)

    def test_dry_run_writes_nothing(self):
        rc, out = self.prepare(branch="b1", dry_run=True)
        self.assertEqual(rc, 0, out)
        self.assertFalse(self.wt.exists())
        self.assertEqual(list(SW.worktrees(self.repo)), [self.repo.resolve()])

    def test_refuses_path_inside_repo(self):
        rc, out = self.prepare(self.repo / ".claude" / "worktrees" / "x", branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertFalse((self.repo / ".claude" / "worktrees").exists())

    def test_refuses_existing_non_worktree_folder(self):
        self.wt.mkdir(parents=True)
        (self.wt / "keep.txt").write_text("사람의 것", encoding="utf-8")
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertEqual((self.wt / "keep.txt").read_text(encoding="utf-8"), "사람의 것")

    def test_differing_settings_are_kept_not_overwritten(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        mine = self.wt / ".claude" / "settings.local.json"
        changed = _canon({"permissions": {"allow": ["Bash(ls:*)"]}, "enabledPlugins": {PID: True}})
        mine.write_text(changed, encoding="utf-8", newline="")
        rc, out = self.prepare()
        self.assertEqual(rc, 0, out)
        self.assertIn("고쳐 쓰지 않고 둔다", out)
        self.assertEqual(mine.read_text(encoding="utf-8"), changed)

    def test_default_branch_follows_worker_name_form(self):
        day = dt.date(2026, 11, 12)
        self.assertEqual(SW.default_branch(self.repo, day, self.names), "aas-worker-20261112")
        _git(self.repo, "branch", "aas-worker-20261112")
        self.assertEqual(SW.default_branch(self.repo, day, self.names), "aas-worker-20261112-2")

    def test_unknown_abbr_needs_branch(self):
        self.names.write_text("| 저장소 | 약자 |\n|---|---|\n", encoding="utf-8")
        rc, out = self.prepare()
        self.assertEqual(rc, 1, out)
        self.assertIn("--branch", out)


class TestCheckFails(_Base):
    surface = {"log_file_arg": "--log"}  # cmd 가 없다

    def test_missing_reviewer_cmd_fails_loudly(self):
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertIn("확인 실패", out)


class TestPluginOff(_Base):
    local = {"enabledPlugins": {}}

    def test_plugin_off_fails_loudly(self):
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertIn("꾸러미가 꺼져 있다", out)


class TestRemove(_Base):
    def test_removes_only_that_worktree_and_keeps_branch(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        rc, out = self.remove()
        self.assertEqual(rc, 0, out)
        self.assertFalse(self.wt.exists())
        self.assertIn("b1", _git(self.repo, "branch", "--list", "b1"))
        self.assertTrue((self.repo / "a.md").is_file())

    def test_refuses_unlisted_path_and_repo_itself(self):
        other = self.wt.parent / "not-a-worktree"
        other.mkdir(parents=True)
        self.assertEqual(self.remove(other)[0], 1)
        self.assertTrue(other.is_dir())
        self.assertEqual(self.remove(self.repo)[0], 1)

    def test_dry_run_keeps_worktree(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        self.assertEqual(self.remove(dry_run=True)[0], 0)
        self.assertTrue(self.wt.is_dir())


if __name__ == "__main__":
    unittest.main()
