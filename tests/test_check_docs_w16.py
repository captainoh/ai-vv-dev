# -*- coding: utf-8 -*-
"""W16 — 이번 변경에서 연 작업이 «진행 중» 에 없다 (SR-247 · DD-RM-14 · IT-15).

🔴 실제 git 저장소와 떼어 낸 작업 폴더를 만들어 잰다 — 범위가 «기준 가지와의 merge-base» 라
   git 없이는 재는 것이 없다. `origin/HEAD` 도 upstream 도 두지 않는다 — 그것이 실물이다(2026-11-27 조정자 확인).
"""

from __future__ import annotations

import contextlib
import os
import io
import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — 경로 주입

import check_docs as C

PHASE = "documents/Implementation/u/f/feature_task/phase_01.md"
TASK_HEAD = "# 대기열\n\n## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|------|------|------|\n"


def git(cwd: Path, *args: str) -> str:
    r = subprocess.run(["git", "-C", str(cwd), "-c", "user.email=t@example.com", "-c", "user.name=t",
                        "-c", "core.autocrlf=false", *args], capture_output=True, text=True, check=True)
    return r.stdout


def write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def phase_text(status: str = "draft") -> str:
    return f"---\ntype: phase\nupdated: 2026-11-27\nstatus: {status}\n---\n\n## Phase 1\n"


def task_text(*links: str) -> str:
    return TASK_HEAD + "".join(f"| 일 | 진행 | [링크]({l}) |\n" for l in links) + "\n## 2. 예정\n"


class _Repo:
    """원래 작업 폴더(기준 가지) 하나 — 떼어 낸 작업 폴더를 붙일 수 있다."""

    def __init__(self, base: str = "main") -> None:
        self.base = base

    def __enter__(self) -> "_Repo":
        self._td = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        top = Path(self._td.name)
        self.orig = top / "orig"
        self.orig.mkdir()
        git(self.orig, "init", "-q", "-b", self.base)
        write(self.orig, "documents/Project_Task.md", task_text())
        git(self.orig, "add", "-A")
        git(self.orig, "commit", "-q", "-m", "seed")
        self.wt = top / "wt"
        git(self.orig, "worktree", "add", "-q", "-b", "work", str(self.wt))
        return self

    def __exit__(self, *exc) -> None:
        with contextlib.suppress(Exception):
            git(self.orig, "worktree", "remove", "--force", str(self.wt))
        self._td.cleanup()


def run(root: Path) -> tuple[list[str], str]:
    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        got = C.check_unregistered_units(root, root / "documents")
    return [f.name for f in got], err.getvalue()


class TestBranchCommits(unittest.TestCase):
    """떼어 낸 작업 폴더 — 가지에 커밋한 열린 Phase 도 «이번 변경» 이다."""

    def test_committed_unregistered_phase_is_reported(self):
        """사고 형태(Phase 302) — 가지에 커밋했고 진행 중 줄이 없다. origin/HEAD · upstream 없음."""
        with _Repo() as r:
            write(r.wt, PHASE, phase_text())
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "phase")
            names, err = run(r.wt)
            self.assertEqual(names, ["W16.not_in_progress"])
            self.assertEqual(err, "")                  # 기준 가지를 찾았다 — 정보 한 줄 없음

    def test_registered_phase_is_silent(self):
        with _Repo() as r:
            write(r.wt, PHASE, phase_text())
            write(r.wt, "documents/Project_Task.md",
                  task_text("Implementation/u/f/feature_task/phase_01.md"))
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "phase")
            self.assertEqual(run(r.wt)[0], [])

    def test_uncommitted_unregistered_phase_is_reported(self):
        with _Repo() as r:
            write(r.wt, PHASE, phase_text())
            self.assertEqual(run(r.wt)[0], ["W16.not_in_progress"])

    def test_base_branch_name_is_not_fixed(self):
        """기준 가지 이름을 박지 않는다 — `main2` 인 저장소도 같은 판정."""
        with _Repo(base="main2") as r:
            write(r.wt, PHASE, phase_text())
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "phase")
            names, err = run(r.wt)
            self.assertEqual(names, ["W16.not_in_progress"])
            self.assertEqual(err, "")


class TestOriginalFolder(unittest.TestCase):
    """원래 작업 폴더 — 기준 가지가 곧 HEAD 라 커밋하지 않은 변경만 남는다."""

    def test_committed_on_base_is_silent(self):
        with _Repo() as r:
            write(r.orig, PHASE, phase_text())
            git(r.orig, "add", "-A")
            git(r.orig, "commit", "-q", "-m", "phase")
            self.assertEqual(run(r.orig)[0], [])

    def test_uncommitted_on_base_is_reported(self):
        with _Repo() as r:
            write(r.orig, PHASE, phase_text())
            self.assertEqual(run(r.orig)[0], ["W16.not_in_progress"])


class TestBaseUnknown(unittest.TestCase):
    """원래 작업 폴더가 가지 없이(detached) 있으면 기준을 모른다 — 미커밋만 보고 알린다."""

    def test_detached_original_checks_uncommitted_and_tells(self):
        with _Repo() as r:
            git(r.orig, "checkout", "-q", "--detach")
            write(r.wt, "documents/Implementation/u/f/feature_task/phase_02.md", phase_text())
            git(r.wt, "add", "-A")
            git(r.wt, "commit", "-q", "-m", "committed phase")      # 기준을 모르니 이것은 못 본다
            write(r.wt, PHASE, phase_text())                       # 미커밋 — 본다
            names, err = run(r.wt)
            self.assertEqual(names, ["W16.not_in_progress"])
            self.assertIn("[W16]", err)


class TestSilence(unittest.TestCase):

    def test_closed_phase_is_left_to_w11(self):
        with _Repo() as r:
            write(r.wt, PHASE, phase_text("closed"))
            self.assertEqual(run(r.wt)[0], [])

    def test_skeleton_phase_is_silent(self):
        with _Repo() as r:
            write(r.wt, PHASE, phase_text("skeleton"))
            self.assertEqual(run(r.wt)[0], [])

    def test_feature_entry_is_silent(self):
        """Feature 진입점은 «걸지 말라» 규칙이 막는다 — 이 검사가 걸게 만들지 않는다."""
        with _Repo() as r:
            write(r.wt, "documents/Implementation/u/f/feature_task.md", phase_text())
            self.assertEqual(run(r.wt)[0], [])

    def test_not_a_git_repo_is_silent(self):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
            root = Path(td)
            write(root, "documents/Project_Task.md", task_text())
            write(root, PHASE, phase_text())
            self.assertEqual(run(root), ([], ""))


class TestPlanOnlyFolder(unittest.TestCase):

    def test_plan_only_change_checks_its_progress(self):
        """계획서만 손댄 작업 폴더도 본다 — 계획부터 쓰는 차례에서 등록이 가장 잘 빠진다."""
        with _Repo() as r:
            # 진척 파일은 기준 가지에 이미 있다 — 이번 변경에 들지 않는다
            write(r.orig, "documents/Works/x/work_task.md", phase_text().replace("phase", "work_task"))
            git(r.orig, "add", "-A")
            git(r.orig, "commit", "-q", "-m", "task on base")
            git(r.wt, "merge", "-q", "--ff-only", r.base)
            self.assertEqual(run(r.wt)[0], [])                         # 아직 아무것도 안 바꿨다
            write(r.wt, "documents/Works/x/work_plan.md", "---\ntype: work_plan\nstatus: draft\n---\n")
            self.assertEqual(run(r.wt)[0], ["W16.not_in_progress"])    # 계획서만 바꿔도 그 폴더를 본다


def _link_dir(link: Path, target: Path) -> bool:
    """폴더 링크를 만든다 — POSIX 는 symlink, Windows 는 권한 없이 되는 junction. 못 만들면 False."""
    try:
        if os.name == "nt":
            r = subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], capture_output=True)
            return r.returncode == 0
        link.symlink_to(target, target_is_directory=True)
        return True
    except OSError:
        return False


class TestLinkedPath(unittest.TestCase):
    """저장소 경로가 링크를 지난다 — git 은 실경로를 내고 받은 루트는 풀지 않은 경로다(doc_checker Phase 311).

    🔴 2026-11-30 Mac 회차 — macOS 임시 폴더 `/var` 는 `/private/var` 를 가리켜 이 검사가 조용했다.
    """

    def test_linked_root_still_reports(self):
        with _Repo() as r:
            link = Path(r._td.name) / "via_link"
            if not _link_dir(link, r.wt):
                self.skipTest("폴더 링크를 만들 수 없다")
            try:
                write(r.wt, PHASE, phase_text())
                names, _ = run(link)
                self.assertEqual(names, ["W16.not_in_progress"])
            finally:
                with contextlib.suppress(OSError):
                    os.rmdir(link) if os.name == "nt" else link.unlink()


MOD = "backend"
MOD_PHASE = f"{MOD}/{PHASE}"
UP = f"../{MOD}/documents/Implementation/u/f/feature_task/phase_01.md"


class TestAbsorbedModule(unittest.TestCase):
    """흡수한 module 루트 — 품은 상위의 «진행 중» 표도 본다 (SR-272 · DD-RM-106 · IT-15).

    🔴 맨 위는 떼어 낸 작업 폴더(`.git` 이 파일)다 — 상위를 찾는 길이 그 꼴에서도 멈추는지를 함께 잰다.
    """

    def _module(self, r: "_Repo", module_task: str = "") -> Path:
        write(r.wt, f"{MOD}/documents/Project_Task.md", module_task or task_text())
        write(r.wt, MOD_PHASE, phase_text())
        return r.wt / MOD

    def test_top_table_silences(self):
        with _Repo() as r:
            write(r.wt, "documents/Project_Task.md", task_text(UP))
            self.assertEqual(run(self._module(r))[0], [])

    def test_module_table_silences(self):
        with _Repo() as r:
            root = self._module(r, task_text("Implementation/u/f/feature_task/phase_01.md"))
            self.assertEqual(run(root)[0], [])

    def test_neither_table_reports(self):
        with _Repo() as r:
            self.assertEqual(run(self._module(r))[0], ["W16.not_in_progress"])

    def test_top_same_name_does_not_cover_module(self):
        with _Repo() as r:
            write(r.wt, "documents/Project_Task.md", task_text("Implementation/u/f/feature_task/phase_01.md"))
            self.assertEqual(run(self._module(r))[0], ["W16.not_in_progress"])

    def test_module_line_does_not_cover_top_same_name(self):
        with _Repo() as r:
            self._module(r)
            write(r.wt, PHASE, phase_text())
            write(r.wt, "documents/Project_Task.md", task_text(UP))
            names, _ = run(r.wt)
            self.assertEqual(names, ["W16.not_in_progress"])

    def test_section_and_absolute_links_resolve_by_place(self):
        with _Repo() as r:
            root = self._module(r)
            write(r.wt, "documents/Project_Task.md", task_text(UP + "#2"))
            self.assertEqual(run(root)[0], [])
            write(r.wt, "documents/Project_Task.md", task_text((r.wt / MOD_PHASE).as_posix()))
            self.assertEqual(run(root)[0], [])

    def test_module_with_own_git_ignores_top(self):
        with _Repo() as r:
            root = self._module(r)
            git(root, "init", "-q", "-b", "main")
            write(r.wt, "documents/Project_Task.md", task_text(UP))
            self.assertEqual(run(root)[0], ["W16.not_in_progress"])


TOP_TO_MOD = f"../{MOD}/documents/Implementation/u/f/feature_task/phase_01.md"


class TestModuleWithoutTask(unittest.TestCase):
    """자기 `Project_Task.md` 가 없는 흡수 module 안의 단위는 맨 위 루트가 묻는다 (Q-617 · DD-RM-106 · Phase 335).

    🔴 종전에는 맨 위가 문서 폴더 밖을 건너뛰고 module 루트는 `Project_Task.md` 가 없어 돌아서 — 어느 루트도 묻지 않았다.
    """

    def test_top_reports_unregistered_module_unit(self):
        with _Repo() as r:
            write(r.wt, MOD_PHASE, phase_text())
            self.assertEqual(run(r.wt)[0], ["W16.not_in_progress"])

    def test_top_table_silences_module_unit(self):
        with _Repo() as r:
            write(r.wt, MOD_PHASE, phase_text())
            write(r.wt, "documents/Project_Task.md", task_text(TOP_TO_MOD))
            self.assertEqual(run(r.wt)[0], [])

    def test_module_task_only_is_still_asked_by_top(self):
        """`module_task.md` 는 «진행 중» 표가 없다 — 그것만 가진 module 도 맨 위가 묻는다."""
        with _Repo() as r:
            write(r.wt, MOD_PHASE, phase_text())
            write(r.wt, f"{MOD}/documents/module_task.md", "---\ntype: project_task\nstatus: reviewed\n---\n## 완료\n")
            self.assertEqual(run(r.wt)[0], ["W16.not_in_progress"])

    def test_module_with_own_task_is_left_to_module(self):
        """자기 `Project_Task.md` 가 있으면 맨 위는 묻지 않는다 — 두 루트가 함께 묻지 않는다."""
        with _Repo() as r:
            write(r.wt, MOD_PHASE, phase_text())
            write(r.wt, f"{MOD}/documents/Project_Task.md", task_text())
            self.assertEqual(run(r.wt)[0], [])
            self.assertEqual(run(r.wt / MOD)[0], ["W16.not_in_progress"])


if __name__ == "__main__":
    unittest.main()
