# -*- coding: utf-8 -*-
"""알림 사전 대조 — 고를 수 있는 언어마다 같은 이름 · 같은 자리표시.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.3<!--r368846094551--> (DD-RM-90)
요구: SR-224(언어마다 모든 알림 문장) · SR-225(언어를 더할 때 코드를 고치지 않는다)
시험 계획: IT-47(알림 이름과 사전)의 대조 몫 — 코드의 값 없는 호출과 사전 자리표시의 대조(Q-558) 포함
"""
from __future__ import annotations

import json
import re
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


SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
BARE_CALL = re.compile(r'DL\.t\(\s*"([^"]+)"\s*\)')  # 값 없이 부르는 호출 — Phase 317 의 대조가 쓴 꼴


def _value_slots(text: str) -> list[str]:
    """부르는 쪽이 값을 넘겨야 하는 자리표시 — `{@…}` 구조 낱말은 `DL` 이 스스로 채우므로 뺀다."""
    return sorted(f for f in _fields(text) if not f.startswith("@"))


def _bare_misses(sources: list[tuple[str, str]], book: dict[str, str]) -> list[tuple[str, str, list[str]]]:
    """값 없이 부르는데 그 이름의 사전 문장에 값 자리표시가 남은 호출 — (출처, 이름, 자리표시)."""
    out = []
    for origin, text in sources:
        for m in BARE_CALL.finditer(text):
            slots = _value_slots(book.get(m.group(1), ""))
            if slots:
                out.append((origin, m.group(1), slots))
    return out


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


class BareCalls(unittest.TestCase):
    """코드가 값 없이 부르는 알림의 사전 문장에 값 자리표시가 없어야 한다 — 있으면 `{tid}` 처럼 그대로 찍힌다(Q-558 · Phase 317)."""

    def setUp(self):
        self.book = DL.catalog("ko")

    def test_값_없는_호출에_값_자리표시가_없다(self):
        sources = [(p.relative_to(SCRIPTS).as_posix(), p.read_text(encoding="utf-8"))
                   for p in sorted(SCRIPTS.rglob("*.py"))]
        self.assertTrue(any(BARE_CALL.search(t) for _, t in sources),
                        "값 없는 호출을 하나도 못 찾았다 — 호출 꼴이 바뀌어 정규식이 낡았나")
        misses = _bare_misses(sources, self.book)
        self.assertEqual(misses, [], "값 없이 부르는데 사전 문장에 값 자리표시가 있다 — "
                         + " · ".join(f"{o}: {n} {s}" for o, n, s in misses))

    def test_가짜_소스를_잡는다(self):
        """돌연변이 — 값 자리표시가 든 이름을 값 없이 부르면 잡고, 값을 넘기거나 구조 낱말뿐이면 잡지 않는다."""
        valued = next(n for n, t in self.book.items() if _value_slots(t))
        self.assertEqual(len(_bare_misses([("fake.py", f'print(DL.t("{valued}"))')], self.book)), 1)
        self.assertEqual(_bare_misses([("fake.py", f'print(DL.t("{valued}", x=1))')], self.book), [])
        struct_only = next((n for n, t in self.book.items() if _fields(t) and not _value_slots(t)), None)
        if struct_only:
            self.assertEqual(_bare_misses([("fake.py", f'DL.t("{struct_only}")')], self.book), [])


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
