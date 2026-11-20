# -*- coding: utf-8 -*-
"""저장소마다 꾸러미를 켜는 경로 · 켜짐 단계 — 시험 IT-35 · IT-37 · 설계 DD-TM-11 · DD-RM-69.

🔴 **사람의 설정을 건드리지 않는다** — 사용자 설정은 임시 파일로 주고(`--user-settings`),
   대상 저장소도 임시 폴더다. 도구 명령(`claude plugin …`)은 부르지 않는다.
"""

from __future__ import annotations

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
import message_assert as MA

HAS_GIT = shutil.which("git") is not None
PID = RP.plugin_id()
MARKET = PID.split("@", 1)[1]


def _canon(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


class _Repo:
    def __init__(self, marked: bool = True, local: dict | None = None, user: dict | None = None):
        self._td = tempfile.TemporaryDirectory()
        base = Path(self._td.name)
        self.root = base / "repo"
        self.root.mkdir()
        if HAS_GIT:
            subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        if marked:
            (self.root / ".doccheck.json").write_text("{}\n", encoding="utf-8")
        self.local = self.root / ".claude" / "settings.local.json"
        if local is not None:
            self.local.parent.mkdir()
            self.local.write_text(_canon(local), encoding="utf-8", newline="")
        self.user = base / "user_settings.json"
        self.user.write_text(_canon(user if user is not None else
                                    {"extraKnownMarketplaces": {MARKET: {"source": {"source": "directory"}}}}),
                             encoding="utf-8", newline="")

    def close(self):
        self._td.cleanup()

    def run(self, action: str, **kw) -> tuple[int, str]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            if action == "status":
                rc = RP.status(self.root, user=self.user)
            else:
                rc = RP.change(self.root, disable=action == "disable", user=self.user, **kw)
        return rc, buf.getvalue()

    def git_status(self) -> str:
        return subprocess.run(["git", "-C", str(self.root), "status", "--porcelain", "--ignored=no"],
                              capture_output=True, text=True).stdout


@unittest.skipUnless(HAS_GIT, "git 이 없다")
class TestEnablePath(unittest.TestCase):
    """IT-35 — 미리보기 · 멱등 · 끄기 · 다른 열쇠 보존 · 표지 없는 대상 거절."""

    OTHER = {"permissions": {"allow": ["Bash(git status)", "Read(//c/x/**)"]}, "outputStyle": "한글 그대로"}

    def test_preview_writes_nothing(self):
        r = _Repo(local=self.OTHER)
        try:
            before = r.local.read_bytes()
            rc, out = r.run("enable", dry_run=True)
            self.assertEqual(rc, 0)
            self.assertTrue(MA.has_parts(out, "repo_plugin.preview", "ko"), out)
            self.assertEqual(r.local.read_bytes(), before)
        finally:
            r.close()

    def test_enable_adds_only_that_key_and_keeps_other_bytes(self):
        r = _Repo(local=self.OTHER)
        try:
            rc, _ = r.run("enable", dry_run=False)
            self.assertEqual(rc, 0)
            text = r.local.read_text(encoding="utf-8")
            self.assertEqual(text, _canon({**self.OTHER, "enabledPlugins": {PID: True}}))
            self.assertTrue(text.startswith(_canon(self.OTHER)[:-3]))   # 앞쪽 다른 열쇠는 바이트 그대로
        finally:
            r.close()

    def test_second_run_changes_nothing(self):
        r = _Repo(local=self.OTHER)
        try:
            r.run("enable", dry_run=False)
            once = r.local.read_bytes()
            rc, out = r.run("enable", dry_run=False)
            self.assertEqual(rc, 0)
            self.assertTrue(MA.has_parts(out, "repo_plugin.nothing_already_on", "ko"), out)
            self.assertEqual(r.local.read_bytes(), once)
        finally:
            r.close()

    def test_disable_returns_to_the_bytes_before(self):
        r = _Repo(local=self.OTHER)
        try:
            before = r.local.read_bytes()
            r.run("enable", dry_run=False)
            rc, _ = r.run("disable", dry_run=False)
            self.assertEqual(rc, 0)
            self.assertEqual(r.local.read_bytes(), before)
        finally:
            r.close()

    def test_new_file_is_removed_on_disable(self):
        r = _Repo()
        try:
            r.run("enable", dry_run=False)
            self.assertTrue(r.local.is_file())
            r.run("disable", dry_run=False)
            self.assertFalse(r.local.exists())
        finally:
            r.close()

    def test_git_status_does_not_change(self):
        r = _Repo()
        try:
            before = r.git_status()
            r.run("enable", dry_run=False)
            self.assertEqual(r.git_status().replace("?? .claude/\n", ""), before)   # 로컬 설정은 무시 목록 밖이면 «?? » 로만 보인다
        finally:
            r.close()

    def test_unmarked_target_is_refused(self):
        r = _Repo(marked=False)
        try:
            rc, out = r.run("enable", dry_run=False)
            self.assertEqual(rc, 2)
            self.assertTrue(MA.has_parts(out, "repo_plugin.no_marker", "ko"), out)
            self.assertFalse(r.local.exists())
        finally:
            r.close()

    def test_unknown_marketplace_is_refused(self):
        r = _Repo(user={})
        try:
            rc, out = r.run("enable", dry_run=False)
            self.assertEqual(rc, 2)
            self.assertIn("install.md", out)
        finally:
            r.close()

    def test_hand_formatted_file_is_not_rewritten(self):
        r = _Repo()
        try:
            r.local.parent.mkdir()
            r.local.write_text('{"permissions": {"allow": []}}\n', encoding="utf-8")
            rc, out = r.run("enable", dry_run=False)
            self.assertEqual(rc, 2)
            self.assertEqual(r.local.read_text(encoding="utf-8"), '{"permissions": {"allow": []}}\n')
        finally:
            r.close()


class TestStatusStep(unittest.TestCase):
    """IT-37 — 켜짐 단계는 층 차례로 판정하고, 어느 경우든 종료 0 이다."""

    def _status(self, *, local=None, project=None, user=None, user_file=True, marked=True):
        r = _Repo(marked=marked, local=local, user=user if user is not None else {})
        try:
            if project is not None:
                p = r.root / ".claude" / "settings.json"
                p.parent.mkdir(exist_ok=True)
                p.write_text(_canon(project), encoding="utf-8")
            if not user_file:
                r.user.unlink()
            return r.run("status")
        finally:
            r.close()

    def test_off_everywhere_says_off(self):
        rc, out = self._status()
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("repo_plugin.off_none", "ko"), out)

    def test_user_true_is_on(self):
        rc, out = self._status(user={"enabledPlugins": {PID: True}})
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("repo_plugin.on", "ko", layer=MA.rendered("repo_plugin.layer_user", "ko")), out)

    def test_local_false_beats_user_true(self):
        rc, out = self._status(local={"enabledPlugins": {PID: False}}, user={"enabledPlugins": {PID: True}})
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("repo_plugin.off_layer", "ko", layer=MA.rendered("repo_plugin.layer_local", "ko")), out)

    def test_project_true_is_on(self):
        rc, out = self._status(project={"enabledPlugins": {PID: True}})
        self.assertIn(MA.rendered("repo_plugin.on", "ko", layer=MA.rendered("repo_plugin.layer_project", "ko")), out)

    def test_no_user_settings_skips(self):
        rc, out = self._status(user_file=False)
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("repo_plugin.no_user_settings", "ko"), out)

    def test_unmarked_folder_is_not_judged(self):
        rc, out = self._status(marked=False)
        self.assertEqual(rc, 0)
        self.assertIn(MA.rendered("repo_plugin.no_marker_status", "ko"), out)


if __name__ == "__main__":
    unittest.main()
