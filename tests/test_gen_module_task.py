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



class TestDeleteScope(unittest.TestCase):
    """🔴 삭제는 «계획에 든 구간 안» 으로만 한다 (2026-08-16).

    생성기는 상위에서 사라진 항목을 지운다 — 그것이 copy 와 다른 값이다.
    그런데 범위를 좁히지 않으면 **손으로 만든 옛 구간까지 삼킨다.**
    top 에 항목 파일이 아직 없는 저장소에서는 계획이 비어 **전부** 지워진다.

    🔴 **두 시험을 짝으로 둔다** — 범위를 좁히다 「아무것도 안 지우게」 되면
       생성기의 값이 통째로 사라진다. 좁힘과 여전함을 함께 잰다.
    """

    def _handmade(self, r):
        d = r.mod / "module_task/completed_000_early"
        d.mkdir(parents=True)
        f = d / "entry_2026-07-20_old.md"
        f.write_text("---\ntype: completed_entry\n---\n\n# 손으로 만든 것\n",
                     encoding="utf-8")
        idx = r.mod / "module_task/completed_000_early.md"
        idx.write_text("---\ntype: completed\n---\n\n# 색인\n", encoding="utf-8")
        return f, idx

    def test_unplanned_section_survives(self):
        """계획에 «없는» 구간은 건드리지 않는다."""
        with Repo() as r:
            f, idx = self._handmade(r)
            G.run(r.root, apply=True)
            self.assertTrue(f.is_file(), "손으로 만든 항목이 지워졌다")
            self.assertTrue(idx.is_file(), "손으로 만든 색인이 지워졌다")

    def test_unplanned_section_is_not_reported_by_check(self):
        """`--check` 도 조용해야 한다 — 아니면 check_all 9단계가 늘 붉다."""
        with Repo() as r:
            self._handmade(r)
            self.assertEqual(0, G.run(r.root, apply=False))

    def test_planned_section_still_prunes(self):
        """🔴 짝 — 계획에 «든» 구간 안에서는 여전히 지운다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md", ENTRY)
            G.run(r.root, apply=True)
            stray = r.mod / "module_task/completed_151_180/entry_2026-08-16_gone.md"
            stray.write_text("---\ntype: completed_entry\n---\n\n# 떠돌이\n",
                             encoding="utf-8")
            G.run(r.root, apply=True)
            self.assertFalse(stray.exists(), "계획 안 구간의 떠돌이가 남았다")


class TestEarlySection(unittest.TestCase):
    """🔴 초기 구간을 못 보면 생성기가 **한 번도 돌지 않는다** (2026-08-16).

    세 저장소가 아직 `completed_000_early` 안에 있어, 숫자 구간만 받던 종전에는
    발췌를 통째로 지워도 «이미 최신» 이라 답했다 — **빈 통과**였다.
    """

    def test_regex_accepts_early(self):
        self.assertTrue(G.SECTION.match("completed_000_early"))
        self.assertTrue(G.SECTION.match("completed_151_180"))
        self.assertFalse(G.SECTION.match("completed_junk"))

    def test_early_entry_is_extracted(self):
        with Repo() as r:
            sec = r.root / "documents/Project_Task/completed_000_early"
            sec.mkdir(parents=True)
            (sec / "entry_2026-07-20_quizzes.md").write_bytes(ENTRY.encode("utf-8"))
            G.run(r.root, apply=True)
            out = r.mod / "module_task/completed_000_early/entry_2026-07-20_quizzes.md"
            self.assertTrue(out.is_file(), "초기 구간이 발췌되지 않았다")

    def test_deleting_the_projection_is_caught(self):
        """🔴 판정선 — 지웠는데 «이미 최신» 이면 그 장치는 없는 것과 같다."""
        with Repo() as r:
            sec = r.root / "documents/Project_Task/completed_000_early"
            sec.mkdir(parents=True)
            (sec / "entry_2026-07-20_quizzes.md").write_bytes(ENTRY.encode("utf-8"))
            G.run(r.root, apply=True)
            (r.mod / "module_task/completed_000_early"
             / "entry_2026-07-20_quizzes.md").unlink()
            self.assertEqual(1, G.run(r.root, apply=False))

    def test_section_index_link_is_not_demoted(self):
        """🔴 「구간」 줄은 **양쪽에 짝이 있다** — 강등하면 발췌본에서 위로 갈 길이 없다."""
        with Repo() as r:
            r.entry("entry_2026-08-16_quiz.md",
                    ENTRY + "\n| **구간** | [151~180차](../completed_151_180.md) |\n")
            G.run(r.root, apply=True)
            text = r.out.read_text(encoding="utf-8")
            self.assertIn("[151~180차](../completed_151_180.md)", text)

    def test_index_title_and_label(self):
        """색인은 «읽을 수 있어야» 한다 — 파일명이 아니라 제목을 건다."""
        text = G.index_of("backend", "completed_000_early",
                          {"entry_2026-07-20_quizzes.md": "# 2026-07-20 — 퀴즈 표 도입\n"})
        self.assertIn("초기 구간", text)
        self.assertIn("[퀴즈 표 도입]", text)


if __name__ == "__main__":
    unittest.main()
