# -*- coding: utf-8 -*-
"""시험 표본은 문서 루트가 아니다 — `check_docs.find_doc_roots` (`Q-396`).

설계: [다중루트]<!--r679125401804--> «시험 표본은 문서 루트가 아니다».
짝으로 둔다 — `fixtures` 아래는 거르고, 그 밖의 하위 루트는 그대로 잡는다.
"""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 경로에 올린다

import check_docs as C


def _repo(rels: list[str], git: bool = True) -> tuple[tempfile.TemporaryDirectory, Path]:
    td = tempfile.TemporaryDirectory()
    root = Path(td.name)
    for rel in rels:
        p = root / rel / "README.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"# x\n")
    if git:
        subprocess.run(["git", "init", "-q"], cwd=str(root), check=True)
        subprocess.run(["git", "add", "-A"], cwd=str(root), check=True)
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t",
                        "commit", "-qm", "roots"], cwd=str(root), check=True)
    return td, root


class TestFixtureRoots(unittest.TestCase):
    def test_fixture_documents_is_not_a_root(self):
        td, root = _repo(["documents", "tests/fixtures/sample/documents"])
        with td:
            self.assertEqual(C.find_doc_roots(root, "documents"), [root])

    def test_other_sub_root_is_kept(self):
        """거름이 넓어지지 않는다 — `tests` 아래라도 `fixtures` 가 아니면 잡는다."""
        td, root = _repo(["documents", "sub/documents", "tests/real/documents"])
        with td:
            got = set(C.find_doc_roots(root, "documents"))
            self.assertEqual(got, {root, root / "sub", root / "tests" / "real"})

    def test_fallback_without_git_also_skips_fixtures(self):
        td, root = _repo(["documents", "tests/fixtures/sample/documents"], git=False)
        with td:
            self.assertEqual(C.find_doc_roots(root, "documents"), [root])


if __name__ == "__main__":
    unittest.main()
