# -*- coding: utf-8 -*-
"""seed 가 `Works/README.md` 에 견본 행 · 표 머리 꼬리를 심지 않는다 — Mac 회차(2026-12-10) `R2`.

설계: documents/SDD/040_SDD_documentation_system/031_seed.md (DD-DS-13 «운영 문서의 본문 예시는 걷는다»)

🔴 결함의 꼴: 예시 걷기(`strip_examples`)가 «첫 `##` 앞의 표 = 머리글 표» 로만 갈라,
   절이 없는 생성물 본보기(`works_index`)의 견본 행과 «← 여기부터 생성기가 쓴다» 꼬리가 그대로 심겼다.
   생성기는 꼬리 없는 표 머리를 글자 그대로 찾다 못 찾아 표를 하나 더 붙였다 — 표 둘.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — scripts/ 를 sys.path 에 넣는다

import gen_works_index as G
import seed_docs as S

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
SAMPLE_ROW = "alias_target_mismatch"                # 본보기의 견본 행
WALKTHROUGH = """---
type: walkthrough
updated: 2026-12-10
status: closed
---

# 첫 작업

본문.
"""


def run(script: str, root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / script), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def rows_after_head_mark(text: str) -> list[str]:
    """`<!--tag:head_table-->` 바로 아래 표의 행들."""
    lines = text.split("\n")
    at = next(i for i, l in enumerate(lines) if l.strip() == "<!--tag:head_table-->")
    out = []
    for line in lines[at + 1:]:
        if not line.lstrip().startswith("|"):
            break
        out.append(line)
    return out


class TestSeededWorksIndex(unittest.TestCase):
    """빈 저장소에 심고 → 생성기 → `--check` (Mac 재측정 `M-R2` 와 같은 길)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="seed_works_index_"))
        cls.root = cls.tmp / "proj"
        cls.root.mkdir()
        r = run("seed_docs.py", cls.root, "--type", "tool")
        assert r.returncode == 0, (r.stdout, r.stderr)
        cls.docs = cls.root / "documents"
        cls.seeded = (cls.docs / "Works" / "README.md").read_text(encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_견본_행과_꼬리를_심지_않는다(self):
        self.assertNotIn(SAMPLE_ROW, self.seeded)
        self.assertNotIn("← 여기부터", self.seeded)
        self.assertEqual(self.seeded.count(G.TABLE_HEAD), 1)

    def test_생성기가_표를_하나만_둔다(self):
        issue = self.docs / "Works" / "first_task"
        issue.mkdir(exist_ok=True)
        (issue / "walkthrough.md").write_bytes(WALKTHROUGH.encode("utf-8"))
        r = run("gen_works_index.py", self.root)
        self.assertEqual(r.returncode, 0, (r.stdout, r.stderr))
        text = (self.docs / "Works" / "README.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("| issue |"), 1)
        self.assertIn("first_task", text)
        self.assertNotIn(SAMPLE_ROW, text)
        r = run("gen_works_index.py", self.root, "--check")
        self.assertEqual(r.returncode, 0, (r.stdout, r.stderr))

    def test_다른_운영_문서의_머리글_표는_남는다(self):
        for name in ("Project_Task.md", "Traceability.md", "Works/README.md"):
            with self.subTest(doc=name):
                text = (self.docs / name).read_text(encoding="utf-8")
                self.assertGreater(len(rows_after_head_mark(text)), 2)   # 머리 · 구분 · 본문 행


class TestStripExamples(unittest.TestCase):
    """걷기 규칙 자체 — 표지가 있으면 그 아래 표만 머리글 표, 없으면 «첫 `##` 앞» 규칙 그대로."""

    MARKED = ("# 문서\n\n<!--tag:head_table-->\n| 항목 | 내용 |\n|---|---|\n| **성격** | 머리 |\n\n"
              "| 열 | 값 |\n|---|---|\n| 견본 | 행 |\n\n## 1. 절\n\n| 가 | 나 |\n|---|---|\n| 예 | 시 |\n")
    UNMARKED = "# 문서\n\n| 항목 | 내용 |\n|---|---|\n| **성격** | 머리 |\n\n## 1. 절\n\n| 가 | 나 |\n|---|---|\n| 예 | 시 |\n"

    def test_표지_아래_표만_남는다(self):
        out = S.strip_examples(self.MARKED)
        self.assertIn("| **성격** | 머리 |", out)
        self.assertIn("| 열 | 값 |", out)          # 표 머리는 남는다
        self.assertNotIn("| 견본 | 행 |", out)
        self.assertNotIn("| 예 | 시 |", out)

    def test_표지가_없으면_옛_규칙(self):
        out = S.strip_examples(self.UNMARKED)
        self.assertIn("| **성격** | 머리 |", out)
        self.assertNotIn("| 예 | 시 |", out)


if __name__ == "__main__":
    unittest.main()
