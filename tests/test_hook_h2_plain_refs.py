# -*- coding: utf-8 -*-
"""hook `H2` — 평문 절 참조는 «새로 쓴 줄» 만 되먹인다 (SR-116 · SDD §19.7 · DD-RM-50).

🔴 이 층의 위험은 «누적이 쏟아지는 것» 이다 — 옛 평문이 가득한 문서를 고칠 때마다
   그것이 다 뜨면 곧 무시된다(체계 §5.6.3). 그래서 «옮기기만 한 줄» · «git 이 모른다» 에 시험을 걸었다.
"""

from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path

from helpers import TempRepo

import check_docs as C
import doc_check_notice as H

HAS_GIT = shutil.which("git") is not None


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", *args],
                   cwd=str(repo), capture_output=True, check=True)


def _f(code: str, line: int) -> C.Finding:
    return C.Finding(code, "documents/a.md", line, "m", "n")


class TestNewLineRefs(unittest.TestCase):
    LINES = ["옛 줄 §1 을 본다.", "새 줄 §2 를 본다.", "다른 줄"]

    def test_only_new_lines_are_fed_back(self):
        old = {"옛 줄 §1 을 본다."}
        got = H.new_line_refs([_f("D22", 1), _f("D22", 2), _f("R2", 2)], self.LINES, old)
        self.assertEqual([(f.code, f.line) for f in got], [("D22", 2), ("R2", 2)])

    def test_moved_line_is_not_new(self):
        """글자가 같으면 커밋된 판에 있다 — 줄을 옮기기만 한 것이다."""
        old = {"새 줄 §2 를 본다."}
        self.assertEqual(H.new_line_refs([_f("D22", 2)], self.LINES, old), [])

    def test_unknown_history_feeds_nothing(self):
        """🔴 git 이 답하지 못하면 되먹이지 않는다 — 줄 전부를 새것으로 치면 누적이 쏟아진다."""
        self.assertEqual(H.new_line_refs([_f("D22", 2)], self.LINES, None), [])

    def test_other_codes_are_left_alone(self):
        self.assertEqual(H.new_line_refs([_f("W5", 2)], self.LINES, set()), [])


class TestCommittedLines(unittest.TestCase):
    def test_not_a_repository_is_none(self):
        with TempRepo() as r:
            f = r.doc("documents/a.md", "본문\n")
            self.assertIsNone(H.committed_lines(r.root, f, H.is_tracked(r.root, f)))

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_untracked_file_has_no_committed_lines(self):
        with TempRepo() as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/a.md", "본문\n")
            self.assertEqual(H.committed_lines(r.root, f, H.is_tracked(r.root, f)), set())

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_committed_lines_come_from_head(self):
        with TempRepo() as r:
            git(r.root, "init", "-q")
            f = r.doc("documents/a.md", "옛 줄 §1\n")
            git(r.root, "add", "documents/a.md")
            git(r.root, "commit", "-q", "-m", "x")
            f.write_bytes((f.read_bytes().decode("utf-8") + "새 줄 §2\n").encode("utf-8"))
            old = H.committed_lines(r.root, f, True)
            self.assertIn("옛 줄 §1", old)
            self.assertNotIn("새 줄 §2", old)


class TestRunOneCarriesD22(unittest.TestCase):
    """`D22` 가 파일 단위 묶음에 든다 — 종전에는 저장소 전체 검사에서만 돌았다."""

    def test_run_one_reports_a_keyless_self_reference(self):
        with TempRepo() as r:
            f = r.doc("documents/a.md", "## 1. 머리\n\n앞은 §1 이 갖는다.\n")
            self.assertIn("D22", [x.code for x in C.run_one(r.root, f)])


if __name__ == "__main__":
    unittest.main()
