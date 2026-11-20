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
import message_assert as MA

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
        self.repo = base / "ws" / "ai_agent_skills"   # 작업공간(ws) 밖에 자리를 둔다 — W1 위치 규칙
        self.repo.mkdir(parents=True)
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
        self.assertTrue(MA.has_parts(out, "spec_worktree.already_worktree", "ko"), out)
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
        self.assertTrue(MA.has_parts(out, "spec_worktree.copy_differs_sr03", "ko"), out)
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
        self.assertTrue(MA.has_parts(out, "spec_worktree.check_failed", "ko"), out)


class TestPluginOff(_Base):
    local = {"enabledPlugins": {}}

    def test_plugin_off_fails_loudly(self):
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertTrue(MA.has_parts(out, "spec_worktree.plugin_off_layer", "ko")
                        or MA.rendered("spec_worktree.plugin_off_none", "ko") in out, out)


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

    def test_failed_remove_reports_leftover_folder_not_uncommitted(self):
        """`Q-407` — 등록만 지워지고 폴더가 남으면 그 사실을 말한다(«미커밋» 이 까닭이 아니다)."""
        from unittest import mock
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        before = SW.worktrees(self.repo)          # 🔴 `_git` 를 막기 «전» 에 읽는다
        fail = subprocess.CompletedProcess([], 1, "", "error: failed to delete: Permission denied")
        with mock.patch.object(SW, "_git", return_value=fail), \
             mock.patch.object(SW, "worktrees", side_effect=[before, {self.repo.resolve(): "main"}]):
            rc, out = self.remove()
        self.assertEqual(rc, 1, out)
        self.assertTrue(MA.has_parts(out, "spec_worktree.folder_left", "ko"), out)
        self.assertIn("Permission denied", out)
        self.assertNotIn("미커밋", out)


class TestPlacementW1(_Base):
    """W1 덧 — 작업공간 안 거부 · 기본 자리 · 밖 캐시 복사([DD-TM-12]<!--r938986521241-->)."""

    def _prepare_default(self, **kw) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = SW.prepare(self.repo, None, user=self.user, names=self.names, **kw)
        return rc, buf.getvalue()

    def test_refuses_place_inside_workspace(self):
        inside = self.repo.parent / "aas-wt"
        rc, out = self.prepare(inside, branch="b1")
        self.assertEqual(rc, 1, out)
        self.assertTrue(MA.has_parts(out, "spec_worktree.inside_workspace", "ko"), out)
        self.assertFalse(inside.exists())

    def test_default_place_is_spec_worktrees_beside_the_workspace(self):
        rc, out = self._prepare_default(branch="b1")
        self.assertEqual(rc, 0, out)
        want = (self.repo.parent.parent / SW.WORKTREES_DIR / "b1").resolve()
        self.assertIn(want, SW.worktrees(self.repo))
        self.assertEqual(SW.default_path(self.repo, "b1"), want)

    def test_external_cache_copied_when_present(self):
        cache = self.repo / "documents" / "Tag_external.md"
        cache.parent.mkdir()
        cache.write_bytes(b"| a | `123456789012` | x | f | s |\r\n")
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 0, out)
        self.assertEqual((self.wt / "documents" / "Tag_external.md").read_bytes(), cache.read_bytes())

    def test_missing_external_cache_is_not_a_failure(self):
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 0, out)
        self.assertIn("Tag_external.md", out)
        self.assertFalse((self.wt / "documents" / "Tag_external.md").exists())


class TestPrinciplesCopies(_Base):
    """`Q-412` — 작업 원칙의 git 밖 사본 셋([DD-TM-12]<!--r938986521241--> · [SR-199]<!--r672352014415-->).

    작업공간 `CLAUDE.md` · `GEMINI.md` → 떼어 낸 폴더의 «부모» · 원래 폴더 `AGENTS.md` → 떼어 낸 폴더 «안».
    """

    def setUp(self):
        super().setUp()
        self.ws = self.repo.parent
        (self.ws / "CLAUDE.md").write_bytes("<!-- >>> ai_agent_skills profile >>> -->\n원칙\r\n".encode("utf-8"))
        (self.ws / "GEMINI.md").write_bytes("<!-- >>> ai_agent_skills profile >>> -->\n원칙 G\n".encode("utf-8"))
        # 적용기가 하듯 — `AGENTS.md` 는 git 밖(`.git/info/exclude`)이다
        with (self.repo / ".git" / "info" / "exclude").open("a", encoding="utf-8") as f:
            f.write("/AGENTS.md\n")
        (self.repo / "AGENTS.md").write_bytes("<!-- >>> ai_agent_skills profile >>> -->\n원칙 A\n".encode("utf-8"))

    def _pairs(self):
        return [(self.ws / "CLAUDE.md", self.wt.parent / "CLAUDE.md"),
                (self.ws / "GEMINI.md", self.wt.parent / "GEMINI.md"),
                (self.repo / "AGENTS.md", self.wt / "AGENTS.md")]

    def test_three_copies_placed_byte_for_byte(self):
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 0, out)
        for src, dst in self._pairs():
            self.assertEqual(dst.read_bytes(), src.read_bytes(), dst)
        # 떼어 낸 폴더에 새 미추적이 없다 — `AGENTS.md` 는 공용 exclude 가 무시한다
        self.assertEqual(_git(self.wt, "status", "--porcelain"), "")
        self.assertEqual(_git(self.repo, "status", "--porcelain"), "")

    def test_dry_run_places_no_copies(self):
        rc, out = self.prepare(branch="b1", dry_run=True)
        self.assertEqual(rc, 0, out)
        for _, dst in self._pairs():
            self.assertFalse(dst.exists(), dst)

    def test_differing_copy_is_rewritten_and_reported(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        (self.wt.parent / "CLAUDE.md").write_bytes(b"old principles\n")
        (self.wt / "AGENTS.md").write_bytes(b"old agents\n")
        rc, out = self.prepare()
        self.assertEqual(rc, 0, out)
        self.assertTrue(MA.has_parts(out, "spec_worktree.principle_rewrite", "ko"), out)
        for src, dst in self._pairs():
            self.assertEqual(dst.read_bytes(), src.read_bytes(), dst)

    def test_rerun_with_same_copies_changes_nothing(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        stamps = {dst: dst.stat().st_mtime_ns for _, dst in self._pairs()}
        rc, out = self.prepare()
        self.assertEqual(rc, 0, out)
        self.assertFalse(MA.has_parts(out, "spec_worktree.principle_rewrite", "ko"), out)
        self.assertEqual({dst: dst.stat().st_mtime_ns for _, dst in self._pairs()}, stamps)

    def test_missing_sources_are_notices_not_failure(self):
        for src, _ in self._pairs():
            src.unlink()
        rc, out = self.prepare(branch="b1")
        self.assertEqual(rc, 0, out)
        for name in ("CLAUDE.md", "GEMINI.md", "AGENTS.md"):
            self.assertIn(name, out)
        for _, dst in self._pairs():
            self.assertFalse(dst.exists(), dst)

    def test_remove_keeps_parent_copies(self):
        self.assertEqual(self.prepare(branch="b1")[0], 0)
        rc, out = self.remove()
        self.assertEqual(rc, 0, out)
        self.assertFalse(self.wt.exists())
        self.assertTrue((self.wt.parent / "CLAUDE.md").is_file())
        self.assertTrue((self.wt.parent / "GEMINI.md").is_file())


if __name__ == "__main__":
    unittest.main()
