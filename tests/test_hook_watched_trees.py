# -*- coding: utf-8 -*-
"""hook 관문 — 어느 «트리» 를 보는가 (2026-08-14 · 예정 14(d)).

🔴 이 시험이 지키는 것은 «넓힌 것» 과 «넓히지 않은 것» 둘 다이다.
   `skills/` 를 받지 않으면 그 트리를 고치는 동안 되먹임이 사라지고,
   반대로 무엇이든 받으면 저장소 루트의 `README.md` 나 `install/*.md` 까지
   문서 체계 규격으로 재게 되어 매 편집마다 울린다(체계 §5.6.3).

넓히기 전에는 `find_root` 가 `documents/` 밖을 전부 None 으로 돌려보냈고,
그래서 `skills/` 축 경고가 2026-08-08 81건 → 08-13 92건으로 «늘었다».
"""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import TempRepo

import doc_check_notice as H


class TestFindRoot(unittest.TestCase):

    def test_documents_tree_is_watched(self):
        with TempRepo() as r:
            f = r.doc("documents/Guide/a.md", "본문\n")
            self.assertEqual(H.find_root(f), r.root)

    def test_skills_tree_is_watched(self):
        """🔴 이것이 이번에 열린 자리다."""
        with TempRepo() as r:
            f = r.root / "skills" / "doc-work" / "SKILL.md"
            f.parent.mkdir(parents=True)
            f.write_text("본문\n", encoding="utf-8")
            self.assertEqual(H.find_root(f), r.root)

    def test_skills_subtree_file_is_watched(self):
        """`references/*.md` 도 같은 트리다 — 모델이 그 자리에서 읽는다."""
        with TempRepo() as r:
            f = r.root / "skills" / "wiki-compile" / "references" / "x.md"
            f.parent.mkdir(parents=True)
            f.write_text("본문\n", encoding="utf-8")
            self.assertEqual(H.find_root(f), r.root)

    def test_repo_root_readme_is_not_watched(self):
        """🔴 넓히면서 여기까지 받으면 매 편집마다 울린다."""
        with TempRepo() as r:
            f = r.root / "README.md"
            f.write_text("본문\n", encoding="utf-8")
            self.assertIsNone(H.find_root(f))

    def test_sibling_tree_is_not_watched(self):
        with TempRepo() as r:
            f = r.root / "install" / "guide.md"
            f.parent.mkdir(parents=True)
            f.write_text("본문\n", encoding="utf-8")
            self.assertIsNone(H.find_root(f))

    def test_outside_any_project_is_none(self):
        with TempRepo() as r:
            outside = r.root.parent / "loose_note_for_test.md"
            self.assertIsNone(H.find_root(outside))

    def test_watched_trees_matches_check_all_axes(self):
        """🔴 «검사하는 축» 과 «편집 순간에 말해 주는 축» 이 갈라지면 안 된다."""
        self.assertEqual(set(H.WATCHED_TREES), {"documents", "skills"})


class TestFeedbackGrades(unittest.TestCase):
    """되먹일 등급 — `W9` 가 «신설» 밖에서도 도달하는가 (2026-08-14 · 예정 14(d))."""

    def test_w9_is_fed_back_always(self):
        """🔴 누적을 0 으로 만든 뒤에야 켤 수 있었다 — 남아 있으면 그것이 먼저 쏟아진다."""
        self.assertIn("W9", H.FEEDBACK_PREFIX)

    def test_density_codes_stay_swallowed(self):
        """W5~W7 은 글을 다 쓴 뒤에야 판정이 뜻을 갖는다 — 올리지 않는다."""
        for code in ("W5", "W6", "W7"):
            self.assertFalse(code.startswith(H.FEEDBACK_PREFIX), code)

    def test_r1_stays_swallowed(self):
        """지칭어는 건수가 많아 한 번에 고치려다 문서 쓰기가 멈춘다."""
        self.assertFalse("R1".startswith(H.FEEDBACK_PREFIX))

    def test_w2_only_on_new_docs(self):
        """`W2` 는 아직 신설 문서에만 — 잔여 1건(생성물)이 남아 있었다(2026-08-11 스냅샷)."""
        self.assertFalse("W2".startswith(H.FEEDBACK_PREFIX))
        self.assertIn("W2", H.NEW_DOC_EXTRA)


if __name__ == "__main__":
    unittest.main()
