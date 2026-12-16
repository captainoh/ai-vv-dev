# -*- coding: utf-8 -*-
"""흡수한 module 의 품은 상위 · 자리 맞대기 — 공용 함수 단위 시험 (SR-272 · DD-RM-106 · IT-14 · IT-15).

🔴 `hook H11` · `검사 W16` 이 함께 쓰는 함수라 경계(git · fixtures · 겹겹이 흡수 · 링크 꼴)는 여기서 한 번 잰다.
   두 판정의 시험은 «흡수 상태에서 무엇을 침묵하나» 를 재고, 이 파일은 «무엇을 상위 · module 로 보나» 를 잰다.
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import helpers  # noqa: F401 — 경로 주입

import enclosing_root as ER


def _task(root: Path) -> Path:
    p = root / "documents" / "Project_Task.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("# 대기열\n", encoding="utf-8")
    return root


class _Tmp:
    def __enter__(self) -> Path:
        self._td = tempfile.TemporaryDirectory()
        return Path(self._td.name)

    def __exit__(self, *exc) -> None:
        self._td.cleanup()


class TestEnclosingTaskRoot(unittest.TestCase):

    def test_module_root_finds_top_with_git_folder(self):
        with _Tmp() as t:
            top = _task(t / "top")
            (top / ".git").mkdir()
            mod = _task(top / "backend")
            self.assertEqual(ER.enclosing_task_root(mod), top)

    def test_top_with_git_file_counts_too(self):
        """떼어 낸 작업 폴더 — `.git` 이 파일이다."""
        with _Tmp() as t:
            top = _task(t / "top")
            (top / ".git").write_text("gitdir: elsewhere\n", encoding="utf-8")
            mod = _task(top / "backend")
            self.assertEqual(ER.enclosing_task_root(mod), top)

    def test_root_itself_is_not_its_own_top(self):
        with _Tmp() as t:
            top = _task(t / "top")
            (top / ".git").mkdir()
            self.assertIsNone(ER.enclosing_task_root(top))

    def test_root_with_own_git_has_no_top(self):
        """홀로 선 저장소 · 떼어 낸 작업 폴더 — 폴더 · 파일 두 꼴."""
        for make in (lambda p: p.mkdir(), lambda p: p.write_text("gitdir: x\n", encoding="utf-8")):
            with _Tmp() as t:
                top = _task(t / "top")
                (top / ".git").mkdir()
                mod = _task(top / "backend")
                make(mod / ".git")
                self.assertIsNone(ER.enclosing_task_root(mod))

    def test_no_git_found_means_no_top(self):
        """작업공간 위로 넘지 않는다 — `.git` 을 못 찾으면 없다."""
        with _Tmp() as t:
            top = _task(t / "top")
            mod = _task(top / "backend")
            self.assertIsNone(ER.enclosing_task_root(mod))

    def test_folder_outside_git_tree_is_not_taken(self):
        """git 작업 트리 밖 바깥 폴더의 `Project_Task.md` 를 상위로 잡지 않는다."""
        with _Tmp() as t:
            outer = _task(t / "outer")
            top = _task(outer / "repo")
            (top / ".git").mkdir()
            mod = _task(top / "backend")
            self.assertEqual(ER.enclosing_task_root(mod), top)

    def test_outermost_inside_git_wins_when_nested(self):
        """겹겹이 흡수 — 가장 바깥(git 맨 위 쪽)이 상위다."""
        with _Tmp() as t:
            top = _task(t / "top")
            (top / ".git").mkdir()
            mid = _task(top / "a")
            inner = _task(mid / "b")
            self.assertEqual(ER.enclosing_task_root(inner), top)

    def test_fixtures_root_has_no_top(self):
        with _Tmp() as t:
            top = _task(t / "top")
            (top / ".git").mkdir()
            fx = _task(top / "tests" / "fixtures" / "repo")
            self.assertIsNone(ER.enclosing_task_root(fx))


class TestInAbsorbedModule(unittest.TestCase):

    def test_inside_module_docs(self):
        with _Tmp() as t:
            self.assertTrue(ER.in_absorbed_module(t, str(t / "backend/documents/Works/x/work_task.md")))

    def test_root_docs_is_not_module(self):
        with _Tmp() as t:
            self.assertFalse(ER.in_absorbed_module(t, str(t / "documents/Works/x/work_task.md")))
            self.assertFalse(ER.in_absorbed_module(t, str(t / "documents/a/documents/x.md")))

    def test_outside_root_is_not_module(self):
        with _Tmp() as t:
            self.assertFalse(ER.in_absorbed_module(t / "top", str(t / "other/documents/x.md")))

    def test_fixtures_is_not_module(self):
        with _Tmp() as t:
            self.assertFalse(ER.in_absorbed_module(t, str(t / "tests/fixtures/r/documents/x.md")))

    def test_module_root_keeps_the_given_root_letters(self):
        """module 루트는 받은 루트의 글자에 경로의 마디를 붙인다 — 대소문자를 접는 것은 «안에 드나» 판정뿐이다(Q-616)."""
        root = Path(os.path.abspath("Top"))
        got = ER.absorbed_module_root(root, str(root / "Backend" / "documents" / "Works" / "x" / "a.md"))
        self.assertEqual(got, root / "Backend")
        self.assertIsNone(ER.absorbed_module_root(root, str(root / "documents" / "Works" / "x" / "a.md")))

    def test_dotdot_is_folded_before_judging(self):
        with _Tmp() as t:
            p = str(t / "documents/Works/../../backend/documents/Works/x/work_task.md")
            self.assertTrue(ER.in_absorbed_module(t, p))


class TestStripModuleLinks(unittest.TestCase):

    def test_link_into_module_is_cut_and_own_link_kept(self):
        with _Tmp() as t:
            src = t / "documents" / "Project_Task.md"
            text = "[a](../backend/documents/Works/x/work_task.md) [b](Works/x/work_task.md)"
            got = ER.strip_module_links(text, src, t)
            self.assertNotIn("backend", got)
            self.assertIn("Works/x/work_task.md", got)

    def test_section_suffix_is_cut_with_the_link(self):
        with _Tmp() as t:
            src = t / "documents" / "Project_Task.md"
            got = ER.strip_module_links("[a](../backend/documents/Works/x/work_task.md#2)", src, t)
            self.assertNotIn("Works/x", got)

    def test_absolute_link_into_module_is_cut(self):
        with _Tmp() as t:
            src = t / "documents" / "Project_Task.md"
            link = (t / "backend/documents/Works/x/work_task.md").as_posix()
            got = ER.strip_module_links(f"[a]({link})", src, t)
            self.assertNotIn("Works/x", got)

    def test_shortcut_never_touches_the_file_system(self):
        """지름길 — 글자만으로 가린다. 실경로 풀이를 부르지 않는다."""
        with _Tmp() as t:
            src = t / "documents" / "Project_Task.md"
            with mock.patch.object(os.path, "realpath", side_effect=AssertionError("realpath")):
                ER.strip_module_links("[a](Works/x/work_task.md) [b](../backend/documents/y.md)", src, t)


class TestNorm(unittest.TestCase):

    @unittest.skipUnless(sys.platform in ("win32", "darwin"), "대소문자를 구별하지 않는 파일 시스템만")
    def test_case_is_folded(self):
        with _Tmp() as t:
            self.assertEqual(ER.norm(t / "A" / "b.md"), ER.norm(t / "a" / "B.md"))

    def test_relative_is_made_absolute_from_cwd(self):
        with _Tmp() as t:
            old = os.getcwd()
            try:
                os.chdir(t)
                self.assertEqual(ER.norm("documents/x.md"), ER.norm(t / "documents" / "x.md"))
            finally:
                os.chdir(old)

    @unittest.skipIf(sys.platform == "win32", "심볼릭 링크를 만들 권한이 없을 수 있다")
    def test_symlink_is_resolved(self):
        with _Tmp() as t:
            (t / "real").mkdir()
            os.symlink(t / "real", t / "link")
            self.assertEqual(ER.norm(t / "link" / "x.md"), ER.norm(t / "real" / "x.md"))


if __name__ == "__main__":
    unittest.main()
