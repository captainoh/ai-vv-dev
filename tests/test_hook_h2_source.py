# -*- coding: utf-8 -*-
"""hook `H2` — 소스를 고치면 «새로 쓴 줄» 의 절 참조(`R3`·`D52`)를 되먹인다 (SR-119 · DD-RM-53).

🔴 이 층의 위험도 «누적이 쏟아지는 것» 이다 — 옛 주석이 가득한 소스를 고칠 때마다 다 뜨면 곧 무시된다.
   그래서 관문(어느 파일을 받나)과 «새로 쓴 줄만» 에 시험을 걸었다.
"""

from __future__ import annotations

import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

from helpers import TempRepo

import check_docs as C
import doc_check_notice as H

HAS_GIT = shutil.which("git") is not None
LF = chr(10)
SPEC = LF.join(("# 체계", "", "## 4.3 SSOT <!--t111111111111-->", "",
                "#### 4.3.1 Tag <!--t222222222222-->", ""))
ENTRY = LF.join(("| 절 | 무엇 | 파일 |", "|---|---|---|",
                 "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |", ""))


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", *args],
                   cwd=str(repo), capture_output=True, check=True)


def put(root: Path, rel: str, text: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return p


def spec(root: Path) -> None:
    put(root, "documents/documentation_system/04b_reference.md", SPEC)
    put(root, "documents/documentation_system/README.md", ENTRY)
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchor_files):
        fn.cache_clear()


class TestFindSourceRoot(unittest.TestCase):
    def test_source_folder_is_taken(self):
        with TempRepo() as r:
            f = put(r.root, "scripts/tool.py", "x = 1" + LF)
            self.assertEqual(H.find_source_root(f), r.root)

    def test_tests_folder_is_not_taken(self):
        """`tests/` 는 검사 설정의 소스 폴더에 없다 — 시험 자산은 대상 밖이다."""
        with TempRepo() as r:
            self.assertIsNone(H.find_source_root(put(r.root, "tests/test_x.py", "x = 1" + LF)))

    def test_unknown_language_is_not_taken(self):
        with TempRepo() as r:
            self.assertIsNone(H.find_source_root(put(r.root, "scripts/notes.txt", "§1" + LF)))

    def test_outside_a_project_is_not_taken(self):
        with TempRepo() as r:
            self.assertIsNone(H.find_source_root(put(r.root, "other/tool.py", "x = 1" + LF)))


class TestNewLineRefsCodes(unittest.TestCase):
    def test_source_codes_are_filtered_by_new_lines(self):
        lines = ["# 옛 체계 §4.3.1", "# 새 체계 §4.3.1"]
        found = [C.Finding("D52", "scripts/t.py", 1, "m", "n"),
                 C.Finding("D52", "scripts/t.py", 2, "m", "n"),
                 C.Finding("D22", "scripts/t.py", 2, "m", "n")]
        got = H.new_line_refs(found, lines, {"# 옛 체계 §4.3.1"}, H.SOURCE_REF_CODES)
        self.assertEqual([(f.code, f.line) for f in got], [("D52", 2)])


class TestMain(unittest.TestCase):
    """통합 — stdin 으로 실물과 같은 payload 를 넣는다."""

    def run_hook(self, root: Path, f: Path) -> tuple[int, str]:
        payload = {"tool_name": "Edit", "cwd": str(root), "tool_input": {"file_path": str(f)}}
        buf, old = io.StringIO(), sys.stdin
        sys.stdin = io.StringIO(json.dumps(payload))
        try:
            with contextlib.redirect_stderr(buf):
                rc = H.main()
        finally:
            sys.stdin = old
        return rc, buf.getvalue()

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_new_keyless_comment_speaks_with_the_key(self):
        with TempRepo() as r:
            git(r.root, "init", "-q")
            spec(r.root)
            f = put(r.root, "scripts/tool.py", "# 옛 줄 — 체계 §4.3.1" + LF)
            git(r.root, "add", "-A")
            git(r.root, "commit", "-q", "-m", "x")
            f.write_bytes(("# 옛 줄 — 체계 §4.3.1" + LF + "# 새 줄 — 체계 §4.3.1 을 따른다" + LF).encode("utf-8"))
            rc, err = self.run_hook(r.root, f)
            self.assertEqual(rc, 2)
            self.assertIn("scripts/tool.py:2", err)
            self.assertIn("<!--r222222222222-->", err)
            self.assertNotIn("scripts/tool.py:1 ", err)

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_untouched_old_comment_is_silent(self):
        """🔴 옛 줄만 있으면 조용하다 — 누적을 편집마다 쏟지 않는다."""
        with TempRepo() as r:
            git(r.root, "init", "-q")
            spec(r.root)
            f = put(r.root, "scripts/tool.py", "# 옛 줄 — 체계 §4.3.1" + LF)
            git(r.root, "add", "-A")
            git(r.root, "commit", "-q", "-m", "x")
            f.write_bytes(("# 옛 줄 — 체계 §4.3.1" + LF + "x = 1" + LF).encode("utf-8"))
            rc, err = self.run_hook(r.root, f)
            self.assertEqual((rc, err), (0, ""))

    def test_not_a_repository_is_silent(self):
        """git 이 답하지 못하면 되먹이지 않는다 — 줄 전부를 새것으로 치면 누적이 쏟아진다."""
        with TempRepo() as r:
            spec(r.root)
            f = put(r.root, "scripts/tool.py", "# 체계 §4.3.1" + LF)
            rc, err = self.run_hook(r.root, f)
            self.assertEqual((rc, err), (0, ""))

    @unittest.skipUnless(HAS_GIT, "git 이 없다")
    def test_output_string_is_silent(self):
        """출력 문자열에는 숨은번호를 넣지 않는다 — 새로 써도 `D52` 는 조용하다."""
        with TempRepo() as r:
            git(r.root, "init", "-q")
            spec(r.root)
            f = put(r.root, "scripts/tool.py", 'print("체계 §4.3.1")' + LF)
            rc, err = self.run_hook(r.root, f)
            self.assertEqual((rc, err), (0, ""))


if __name__ == "__main__":
    unittest.main()
