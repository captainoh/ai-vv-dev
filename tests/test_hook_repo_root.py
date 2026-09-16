# -*- coding: utf-8 -*-
"""Stop 판정이 «어느 저장소» 를 보나 — 경로가 정한다 (SR-32 · SR-47 · DD-RM-55 · SDD §3.14).

🔴 종전에는 셸의 현재 디렉토리를 루트로 삼았다. 작업공간에 저장소가 여럿이라
   한 턴에 두 곳을 오가면 **없는 문제를 외치고 정말 사라진 작업은 놓쳤다**(2026-09-16 실측).

🔴 «cwd 로 되돌아가지 않는다» 를 시험으로 고정한다 — 되돌아가면 같은 오판이 조용히 남는다.

🔴 경로는 «절대» 로 넘긴다 — 뒤 판정이 그 경로로 파일을 읽는다.
   상대로 바꾸면 읽기가 다시 cwd 에 매여 고치려던 것이 되돌아온다.
"""

from __future__ import annotations

import os
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  경로 주입 — hooks/ 를 sys.path 에 올린다

import session_close_notice as H

CLOSED = "---\ntype: work_task\nupdated: 2026-09-16\nstatus: closed\n---\n\n# 진척\n"
RUNNING = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
UNIT = "documents/Works/gone/work_task.md"


def _repo(ws: Path, name: str) -> Path:
    """저장소 하나 — 진입점만 갖춘 최소 실물."""
    root = ws / name
    (root / "documents").mkdir(parents=True, exist_ok=True)
    (root / "documents" / "Project_Task.md").write_text(RUNNING + "\n## 3. 완료\n",
                                                        encoding="utf-8")
    return root


def _closed_unit(root: Path) -> str:
    p = root / UNIT
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(CLOSED, encoding="utf-8")
    return str(p).replace("\\", "/")


class TestRepoRootOf(unittest.TestCase):

    def test_저장소_안_경로는_그_루트를_준다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a = _repo(ws, "A")
            self.assertEqual(H.repo_root_of(_closed_unit(a)), a)

    def test_어느_저장소도_아니면_None_이다(self):
        """🔴 cwd 로 되돌아가지 않는다 — 되돌아가면 오판이 조용히 남는다."""
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            _repo(ws, "A")
            loose = ws / "밖.md"
            loose.write_text("밖이다", encoding="utf-8")
            self.assertIsNone(H.repo_root_of(str(loose).replace("\\", "/")))

    def test_cwd_가_다른_저장소여도_경로가_이긴다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a, b = _repo(ws, "A"), _repo(ws, "B")
            here = Path.cwd()
            try:
                os.chdir(b)                        # 셸은 B 에 있는데 편집은 A 에서 났다
                self.assertEqual(H.repo_root_of(_closed_unit(a)), a)
            finally:
                os.chdir(here)


class TestRelativePathForm(unittest.TestCase):
    """🔴 harness 마다 경로 꼴이 다르다 — Codex 의 `apply_patch` 는 cwd 기준 «상대» 다."""

    def test_상대경로도_루트를_찾는다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a = _repo(ws, "A")
            here = Path.cwd()
            try:
                os.chdir(a)                        # Codex 는 그 저장소에서 열린다
                root = H.repo_root_of("documents/Project_Task.md")
                self.assertIsNotNone(root)
                self.assertTrue(H.rel_in(root, "documents/Project_Task.md")
                                .startswith(H.TASK_PREFIX))
            finally:
                os.chdir(here)


class TestByRepo(unittest.TestCase):

    def test_저장소별로_묶는다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a, b = _repo(ws, "A"), _repo(ws, "B")
            pa, pb = _closed_unit(a), _closed_unit(b)
            got = H.by_repo([pa, pb])
            self.assertEqual(set(got), {a, b})
            self.assertEqual(got[a], [pa])

    def test_절대경로를_그대로_준다(self):
        """🔴 상대로 바꾸면 뒤 판정이 파일을 못 읽는다."""
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a = _repo(ws, "A")
            pa = _closed_unit(a)
            self.assertEqual(H.by_repo([pa])[a], [pa])
            self.assertTrue(Path(H.by_repo([pa])[a][0]).is_file())

    def test_저장소_밖_경로는_빠진다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            _repo(ws, "A")
            loose = ws / "밖.md"
            loose.write_text("밖이다", encoding="utf-8")
            self.assertEqual(H.by_repo([str(loose).replace("\\", "/")]), {})


class TestRelIn(unittest.TestCase):

    def test_문턱이_상대경로에서_걸린다(self):
        """🔴 이것이 안 되면 `H8` 이 영영 안 돈다 — 편집 경로는 절대다."""
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a = _repo(ws, "A")
            task = str(a / "documents" / "Project_Task.md").replace("\\", "/")
            self.assertTrue(H.rel_in(a, task).startswith(H.TASK_PREFIX))
            self.assertFalse(task.startswith(H.TASK_PREFIX), "절대경로는 문턱을 못 넘는다")

    def test_남의_루트면_빈_문자열이다(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a, b = _repo(ws, "A"), _repo(ws, "B")
            self.assertEqual(H.rel_in(b, _closed_unit(a)), "")


class TestUnregisteredPerRepo(unittest.TestCase):

    def test_cwd_가_남의_저장소여도_제_저장소로_판정한다(self):
        """🔴 이 Phase 의 본체 — 2026-09-16 에 실제로 난 오판이다."""
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp)
            a, b = _repo(ws, "A"), _repo(ws, "B")
            pa = _closed_unit(a)
            here = Path.cwd()
            try:
                os.chdir(b)
                root = H.repo_root_of(pa)
                self.assertEqual(H.unregistered_closures(root, [pa]),
                                 ["Works/gone/work_task.md"])
                # 대조군 — B 를 루트로 주면 그 저장소에는 그 단위가 없다
                self.assertEqual(H.unregistered_closures(b, []), [])
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
