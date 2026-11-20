# -*- coding: utf-8 -*-
"""표면 검사기 줄의 언어와 무관한 표지 — 다시 읽는 쪽 셋 (`Q-509` 구현 묶음 2-4b · DD-RM-89 «다시 찾는 표지»).

- 회차 줄은 `[check_surface:round doc= asked= findings=]` 를, 건너뛴 줄은 `[check_surface:skip]` 을 싣는다.
- 계측(`measure/count_c2_target.rounds`)은 표지로 회차를 센다 — 영어 줄에서도 · 옛 한국어 줄도.
- hook `H10` 은 표지로 «지적 N» 과 건너뛴 줄을 가른다 — 옛 한국어 줄도.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_surface as S  # noqa: E402
import display_language as DL  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "measure"))
sys.path.insert(0, str(ROOT / "hooks"))

import count_c2_target as T  # noqa: E402
import surface_check_notice as H  # noqa: E402


def _round_line(lang: str, doc: str, asked: int, found: int) -> str:
    return (DL.message("check_surface.round", lang, where=doc, asked=asked, found=found)
            + "  " + S.ROUND_TAG.format(doc=doc, asked=asked, found=found))


class RoundMarker(unittest.TestCase):
    def test_계측이_두_언어에서_같은_답(self):
        doc = "documents/SDD/a.md"
        for lang in ("ko", "en"):
            with tempfile.TemporaryDirectory() as td:
                p = Path(td) / "sweep.txt"
                p.write_text("\n".join([
                    "  [x] C2 — y",
                    _round_line(lang, doc, 3, 1),
                ]) + "\n", encoding="utf-8")
                fire, rows, seen = T.rounds([p], "C2")
            self.assertEqual(seen[doc], 1, lang)
            self.assertEqual(rows[0][1:], (doc, "Yes", 3), lang)

    def test_계측이_옛_한국어_줄도_읽는다(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "old.txt"
            p.write_text("[표면] documents/SDD/a.md — 물음 2 · 지적 0\n", encoding="utf-8")
            _fire, rows, seen = T.rounds([p], "C2")
        self.assertEqual(rows[0][1:], ("documents/SDD/a.md", "No", 2))

    def test_hook_은_표지로_지적_N_을_본다(self):
        for lang in ("ko", "en"):
            self.assertTrue(H.FINDING.search(_round_line(lang, "d.md", 2, 1)), lang)
            self.assertFalse(H.FINDING.search(_round_line(lang, "d.md", 2, 0)), lang)
        self.assertTrue(H.FINDING_OLD.search("[표면] d.md — 물음 2 · 지적 1"))

    def test_영어_회차_줄에_한국어가_없다(self):
        self.assertNotIn("지적", _round_line("en", "d.md", 2, 1))


class SkipMarker(unittest.TestCase):
    def test_표지가_hook_과_같다(self):
        self.assertEqual(S.SKIP_TAG, H.SKIP_TAG)

    def test_영어_건너뛴_줄도_표지를_싣는다(self):
        line = DL.message("check_surface.nothing_new", "en", rel="d.md") + "  " + S.SKIP_TAG
        self.assertIn(H.SKIP_TAG, line)
        self.assertNotIn(H.SKIP_OLD, line)


if __name__ == "__main__":
    unittest.main()
