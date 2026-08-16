# -*- coding: utf-8 -*-
"""`gen_module_task.py` 회귀 시험 — 완료 항목을 module 로 옮긴다.

이 생성기는 **`검사 D7` 을 대체한다**. 그러므로 시험도 그 검사가 보던 것을
함께 본다 — 「빠뜨렸나」가 아니라 「옮겨 놓았나」.

🔴 **가장 위험한 것은 조용한 실패다** — 생성기가 아무것도 안 써도 exit 0 이면
   사람은 «옮겨졌다» 고 믿는다. 그래서 「안 쓴다」쪽 시험을 짝으로 둔다.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — `scripts/` 를 sys.path 에 넣는다
import gen_module_task as G

ENTRY = """---
type: completed_entry
updated: 2026-08-16
status: reviewed
modules: [backend]
---

# 152차 — 퀴즈 스키마 정리 (2026-08-16)

RLS 를 테이블로 내렸다 → [경위](../../../Works/quizzes_table/walkthrough.md)
그리고 [상위 계획](../../../Implementation/Core/x/feature_plan.md) 도 함께.
"""

TOP_ONLY = ENTRY.replace("modules: [backend]\n", "")


class Repo:
    """top 하나 + module 하나를 가진 최소 저장소."""

    def __enter__(self) -> "Repo":
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)
        self.sec = self.root / "documents/Project_Task/completed_151_180"
        self.sec.mkdir(parents=True)
        (self.root / "documents/Works/quizzes_table").mkdir(parents=True)
        (self.root / "documents/Works/quizzes_table/walkthrough.md").write_text(
            "# x\n", encoding="utf-8")
        self.mod = self.root / "backend/documents"
        self.mod.mkdir(parents=True)
        (self.mod / "module_task.md").write_text(
            "---\ntype: module_task\nupdated: 2026-08-16\nstatus: reviewed\n---\n\n"
            "# module_task\n\n## 완료\n\n", encoding="utf-8")
        return self

    def __exit__(self, *exc) -> None:
        self._td.cleanup()

    def entry(self, name: str, body: str) -> Path:
        p = self.sec / name
        p.write_bytes(body.encode("utf-8"))
        return p

    @property
    def out(self) -> Path:
        return self.mod / "module_task/completed_151_180/entry_2026-08-16_quiz.md"


class TestGenerate(unittest.TestCase):
    def test_entry_with_modules_is_written(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertTrue(r.out.is_file(), "modules: 가 있는데 안 쓰였다")

    def test_entry_without_modules_is_not_written(self):
        """🔴 침묵 쪽의 반대 — top 전용은 «안 가야» 한다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", TOP_ONLY)
            G.run(r.root, apply=True)
            self.assertFalse(r.out.exists(), "top 전용이 module 로 샜다")

    def test_link_inside_module_is_kept(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("Works/quizzes_table/walkthrough.md", r.out.read_text("utf-8"))

    def test_link_outside_module_is_demoted(self):
        """그 저장소 밖 링크는 **평문으로** 낮춘다 — 경로는 남긴다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            got = r.out.read_text("utf-8")
            self.assertNotIn("](../../../Implementation", got, "밖 링크가 살아 있다")
            self.assertIn("feature_plan.md", got, "경로까지 지워졌다")

    def test_banner_is_added(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            self.assertIn("생성물", r.out.read_text("utf-8"))

    def test_removed_entry_is_deleted(self):
        """top 에서 사라지면 module 에서도 지운다 — copy 로는 못 하는 것이다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            (r.sec / "entry_2026-08-16_quiz.md").unlink()
            G.run(r.root, apply=True)
            self.assertFalse(r.out.exists(), "사라진 항목이 남았다")

    def test_check_reports_drift(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            self.assertEqual(1, G.run(r.root, apply=False), "--check 가 어긋남을 안 알렸다")
            G.run(r.root, apply=True)
            self.assertEqual(0, G.run(r.root, apply=False), "쓴 직후인데 어긋난다고 한다")

    def test_index_is_written(self):
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            idx = r.mod / "module_task/completed_151_180.md"
            self.assertTrue(idx.is_file(), "구간 색인이 없다")
            self.assertIn("entry_2026-08-16_quiz.md", idx.read_text("utf-8"))

    def test_no_module_repo_is_silent(self):
        """module 이 없는 저장소에서는 아무것도 하지 않는다."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "documents").mkdir()
            self.assertEqual(0, G.run(root, apply=False))


if __name__ == "__main__":
    unittest.main()
