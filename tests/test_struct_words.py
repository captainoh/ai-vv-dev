# -*- coding: utf-8 -*-
"""구조 낱말의 병기를 떼는 공용 함수 — 설계 표가 곧 이 시험이다.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.1<!--r371928992937--> (DD-RM-59)
경위: documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_258.md
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import struct_words as W  # noqa: E402


class StripGloss(unittest.TestCase):
    """끝의 괄호 한 묶음을 한 번 뗀다 — 떼고 남은 것이 비면 원문 그대로."""

    CASES = [
        ("변경이력(Change History)", "변경이력"),
        ("진입점 (Entry Point)", "진입점"),
        ("변경이력", "변경이력"),
        ("(Change History)", "(Change History)"),
    ]

    def test_설계_표(self):
        for given, want in self.CASES:
            with self.subTest(given=given):
                self.assertEqual(W.strip_gloss(given), want)

    def test_한_번만_뗀다(self):
        self.assertEqual(W.strip_gloss("상위 (Parent) (위)"), "상위 (Parent)")


class HeadingRe(unittest.TestCase):
    """번호와 병기를 모두 받는 제목 정규식."""

    def test_받는_꼴(self):
        rx = re.compile(W.heading_re("완료", 2))
        for line in ("## 완료", "## 3. 완료", "## 완료(Done)", "## 3. 완료 (Done)"):
            with self.subTest(line=line):
                self.assertIsNotNone(rx.match(line))

    def test_받지_않는_꼴(self):
        rx = re.compile(W.heading_re("완료", 2))
        for line in ("### 완료", "## 완료 이력", "## 미완료"):
            with self.subTest(line=line):
                self.assertIsNone(rx.match(line))


if __name__ == "__main__":
    unittest.main()
