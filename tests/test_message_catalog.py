# -*- coding: utf-8 -*-
"""알림 사전 대조 — 고를 수 있는 언어마다 같은 이름 · 같은 자리표시.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.3<!--r368846094551--> (DD-RM-90)
요구: SR-224(언어마다 모든 알림 문장) · SR-225(언어를 더할 때 코드를 고치지 않는다)
시험 계획: IT-47(알림 이름과 사전)의 대조 몫
"""
from __future__ import annotations

import json
import shutil
import string
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import display_language as DL  # noqa: E402


def _fields(text: str) -> set[str]:
    return {f for _, f, _, _ in string.Formatter().parse(text) if f}


class Catalogs(unittest.TestCase):
    """기준 언어(한국어) 사전과 이름 · 자리표시 집합이 같아야 한다."""

    def setUp(self):
        self.books = {lang: DL.catalog(lang) for lang in DL.available()}

    def test_한국어와_영어가_있다(self):
        self.assertIn("ko", self.books)
        self.assertIn("en", self.books)

    def test_이름_집합이_같다(self):
        base = set(self.books["ko"])
        for lang, book in self.books.items():
            self.assertEqual(set(book), base, f"{lang} 사전의 이름이 한국어와 다르다")

    def test_자리표시가_같다(self):
        for name, text in self.books["ko"].items():
            for lang, book in self.books.items():
                self.assertEqual(_fields(book[name]), _fields(text), f"{lang}:{name} 의 자리표시가 다르다")

    def test_구조_낱말_자리표시는_표의_이름이다(self):
        """`{@<중립 이름>}` 은 구조 낱말표에 있는 이름이어야 한다 — 없으면 채워지지 않고 그대로 나온다(DD-RM-92 · DD-RM-90)."""
        import struct_words as W
        names = set(W.table(W.BASE_LANGUAGE))
        for lang, book in self.books.items():
            for name, text in book.items():
                for slot in DL.STRUCT_SLOT.findall(text):
                    self.assertIn(slot, names, f"{lang}:{name} 의 자리표시 {{@{slot}}} 가 구조 낱말표에 없다")

    def test_빈_문장이_없다(self):
        for lang, book in self.books.items():
            for name, text in book.items():
                self.assertTrue(isinstance(text, str) and text.strip(), f"{lang}:{name} 이 비었다")

    def test_이름의_꼴(self):
        for name in self.books["ko"]:
            source, _, branch = name.partition(".")
            self.assertTrue(source and branch, f"{name} — 이름은 «출처.갈래» 다")


class AddLanguage(unittest.TestCase):
    """시험용 언어의 사전 한 벌만 더하면 코드를 고치지 않고 그 언어로 나온다."""

    def test_사전_한_벌로_언어가_는다(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for f in DL.CATALOG_DIR.glob("*.json"):
                shutil.copy(f, folder / f.name)
            ko = json.loads((folder / "ko.json").read_text(encoding="utf-8"))
            zz = {name: "ZZ " + text for name, text in ko.items()}
            (folder / "zz.json").write_text(json.dumps(zz, ensure_ascii=False), encoding="utf-8")
            old = DL.CATALOG_DIR
            try:
                DL.use_catalog_dir(folder)
                self.assertIn("zz", DL.available())
                text = DL.message("display_language.unknown_language", "zz", value="a", available="b")
                self.assertTrue(text.startswith("ZZ "))
            finally:
                DL.use_catalog_dir(old)


if __name__ == "__main__":
    unittest.main()
