# -*- coding: utf-8 -*-
"""구조 낱말표 대조 — 언어마다 중립 이름 집합이 한국어 표와 같다.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.5<!--r358318052856--> (DD-RM-91) «표가 빠짐없나»
요구: SR-227 — 구조 낱말을 문서 언어의 낱말로 써도 한국어 낱말 · 병기와 같은 구조로 읽힌다

🔴 빈칸이 있는 언어는 «고를 수 없는 언어» 다 — 한국어 낱말만 받는다. 이 시험은 그 판정과 실물 표를 함께 본다.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import struct_words as W  # noqa: E402

VOCAB = Path(__file__).resolve().parent.parent / "scripts" / "struct_vocab"


def load(lang: str) -> dict:
    return json.loads((VOCAB / f"{lang}.json").read_text(encoding="utf-8"))


class RealTables(unittest.TestCase):
    """저장소의 실물 표."""

    def test_언어마다_이름_집합이_같다(self):
        base = set(load("ko"))
        for p in sorted(VOCAB.glob("*.json")):
            with self.subTest(lang=p.stem):
                self.assertEqual(set(load(p.stem)) ^ base, set())

    def test_빈칸이_없다(self):
        for p in sorted(VOCAB.glob("*.json")):
            for name, value in load(p.stem).items():
                with self.subTest(lang=p.stem, name=name):
                    words = [value] if isinstance(value, str) else value
                    self.assertTrue(words and all(isinstance(w, str) and w.strip() for w in words))

    def test_칸에서_먼저_나온_값을_고른다(self):
        """DD-RM-91 ««형태» 칸을 읽는 법» — 뒤에 붙은 설명은 판정을 바꾸지 않는다."""
        names = ("value.form.chain", "value.form.map")
        for cell, want in (("**지도형** — 사슬형이 아니다", "value.form.map"), ("사슬형 (Chain-type)", "value.form.chain"),
                           ("chain-type — split", "value.form.chain"), ("Chain type", None), ("—", None), ("", None)):
            with self.subTest(cell=cell):
                self.assertEqual(W.first_named(cell, *names, lang="en"), want)

    def test_영어를_고를_수_있다(self):
        self.assertIn("en", W.available())


class MissingName(unittest.TestCase):
    """한 언어에서 이름 하나를 지우면 그 언어는 고를 수 없게 된다 — 대조가 짚는다."""

    def setUp(self) -> None:
        self.td = Path(tempfile.mkdtemp())
        shutil.copy(VOCAB / "ko.json", self.td / "ko.json")
        en = load("en")
        en.pop("label.parent")
        (self.td / "en.json").write_text(json.dumps(en, ensure_ascii=False), encoding="utf-8")
        W.use_vocab_dir(self.td)

    def tearDown(self) -> None:
        W.use_vocab_dir(W.VOCAB_DIR)
        W.bind(W.BASE_LANGUAGE)
        shutil.rmtree(self.td, ignore_errors=True)

    def test_빠진_언어는_고를_수_없다(self):
        self.assertNotIn("en", W.available())
        self.assertEqual(W.bind("en"), "ko")
        self.assertEqual(W.words("label.parent"), ["상위"])


if __name__ == "__main__":
    unittest.main()
