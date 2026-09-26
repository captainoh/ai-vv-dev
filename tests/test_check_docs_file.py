# -*- coding: utf-8 -*-
"""Q-283 — 명령줄 `check_docs.py --file` 이 «조용히 통과» 하지 않는가 (doc_checker Phase 241).

🔴 종전에는 파일을 못 찾거나 · 루트 밖이거나 · `.md` 가 아니면 아무 말 없이 exit 0 이었다.
   작업공간 루트에서 루트 기준 경로를 치면 «검사 없이» 통과처럼 끝났다(2026-09-26 실측).
🔴 hook `H2` 는 명령줄이 아니라 `run_one()` 을 모듈로 부른다 — 그 호출 모양이 그대로인지도 묶는다.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
import check_docs as C

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_docs.py"
DOC = "---\ntype: reference\nupdated: 2026-09-26\nstatus: draft\n---\n\n# 보기\n\n본문.\n"


def _run(root: Path, file_arg: str, cwd: Path) -> tuple[int, str]:
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--file", file_arg],
                       cwd=str(cwd), capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env)
    return r.returncode, r.stdout + r.stderr


class CliFileArg(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self._other = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        self.elsewhere = Path(self._other.name)
        (self.root / "documents").mkdir()
        (self.root / "documents" / "a.md").write_bytes(DOC.encode("utf-8"))
        (self.root / "documents" / "x.txt").write_bytes(b"x\n")

    def tearDown(self):
        self._td.cleanup()
        self._other.cleanup()

    def test_root_relative_path_from_another_folder_is_checked(self):
        rc, out = _run(self.root, "documents/a.md", self.elsewhere)
        self.assertIn(rc, (0, 1), out)
        self.assertIn("[check_docs]", out, "검사를 안 돌고 조용히 끝났다")
        self.assertNotIn("찾지 못했다", out)

    def test_folder_relative_path_still_works(self):
        rc, out = _run(self.root, "a.md", self.root / "documents")
        self.assertIn(rc, (0, 1), out)
        self.assertIn("[check_docs]", out)

    def test_missing_file_is_one_line_and_exit_2(self):
        rc, out = _run(self.root, "documents/nope.md", self.elsewhere)
        self.assertEqual(rc, 2, out)
        self.assertIn("찾지 못했다", out)
        self.assertNotIn("Traceback", out)

    def test_file_outside_root_is_one_line_and_exit_2(self):
        stray = self.elsewhere / "b.md"
        stray.write_bytes(DOC.encode("utf-8"))
        rc, out = _run(self.root, str(stray), self.elsewhere)
        self.assertEqual(rc, 2, out)
        self.assertIn("루트 밖", out)

    def test_non_markdown_is_one_line_and_exit_2(self):
        rc, out = _run(self.root, "documents/x.txt", self.elsewhere)
        self.assertEqual(rc, 2, out)
        self.assertIn(".md 만", out)

    def test_run_one_contract_used_by_hook_is_unchanged(self):
        """hook `H2` 는 `run_one(root, 절대경로, th, is_new=…)` 로 부른다 — 이 모양이 그대로여야 한다."""
        target = (self.root / "documents" / "a.md").resolve()
        findings = C.run_one(self.root.resolve(), target, C.Thresholds.load(self.root, {}), is_new=False)
        self.assertIsInstance(findings, list)


if __name__ == "__main__":
    unittest.main()
