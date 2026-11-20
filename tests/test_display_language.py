# -*- coding: utf-8 -*-
"""표시 언어를 고르는 차례 — 개인 덮어쓰기 → project → 본문 언어 → 한국어.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.1<!--r640568254027--> (DD-RM-88)
시험 계획: IT-46(표시 언어의 차례)의 바탕 몫
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import display_language as DL  # noqa: E402
import message_assert as MA  # noqa: E402


class Order(unittest.TestCase):
    """처음 값이 있는 차례를 쓴다 — 설정이 없으면 한국어다."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / ".git").mkdir()
        DL.reset_notices()

    def tearDown(self):
        self._tmp.cleanup()

    def _project(self, **keys):
        (self.root / ".doccheck.json").write_text(json.dumps(keys), encoding="utf-8")

    def _personal(self, value):
        (self.root / ".surface_check.json").write_text(
            json.dumps({"display_language": value}), encoding="utf-8")

    def _resolve(self):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            lang = DL.resolve(self.root)
        return lang, err.getvalue()

    def test_설정이_없으면_한국어(self):
        self.assertEqual(self._resolve()[0], "ko")

    def test_본문_언어를_따른다(self):
        self._project(doc_language="en")
        self.assertEqual(self._resolve()[0], "en")

    def test_project_표시_언어가_본문_언어를_이긴다(self):
        self._project(display_language="en", doc_language="ko")
        self.assertEqual(self._resolve()[0], "en")

    def test_개인_덮어쓰기가_project_를_이긴다(self):
        self._project(display_language="en")
        self._personal("ko")
        self.assertEqual(self._resolve()[0], "ko")

    def test_사전이_없는_값은_다음_차례로_넘기고_알린다(self):
        self._project(display_language="en")
        self._personal("xx")
        lang, err = self._resolve()
        self.assertEqual(lang, "en")
        MA.assert_has_message(self, err, "display_language.unknown_language", "en",
                              value="xx", available=", ".join(DL.available()))

    def test_알림은_한_번만(self):
        self._personal("xx")
        _, first = self._resolve()
        _, second = self._resolve()
        self.assertTrue(first)
        self.assertEqual(second, "")

    def test_깨진_설정_파일은_없는_값으로(self):
        (self.root / ".doccheck.json").write_text("{ 깨짐", encoding="utf-8")
        self.assertEqual(self._resolve()[0], "ko")


class Bound(unittest.TestCase):
    """도구는 한 번 고르고(bind) 여러 번 꺼낸다(t) — 고르는 함수는 resolve 하나다."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / ".git").mkdir()
        DL.reset_notices()
        DL.unbind()

    def tearDown(self):
        DL.unbind()
        self._tmp.cleanup()

    def test_고른_언어로_꺼낸다(self):
        (self.root / ".doccheck.json").write_text(json.dumps({"display_language": "en"}), encoding="utf-8")
        self.assertEqual(DL.bind(self.root), "en")
        self.assertEqual(DL.t("display_language.unknown_language", value="a", available="b"),
                         DL.message("display_language.unknown_language", "en", value="a", available="b"))

    def test_고른_값은_resolve_와_같다(self):
        (self.root / ".doccheck.json").write_text(json.dumps({"doc_language": "en"}), encoding="utf-8")
        self.assertEqual(DL.bind(self.root), DL.resolve(self.root))


class Message(unittest.TestCase):
    """이름으로 문장을 꺼낸다 — 없는 이름은 이름 자체를 낸다."""

    def test_자리표시를_채운다(self):
        text = DL.message("display_language.unknown_language", "ko", value="xx", available="en, ko")
        self.assertIn("xx", text)
        self.assertIn("en, ko", text)

    def test_없는_이름은_이름_자체(self):
        self.assertEqual(DL.message("no_such.name", "ko"), "no_such.name")

    def test_없는_언어는_한국어_사전(self):
        self.assertEqual(DL.message("display_language.unknown_language", "xx", value="a", available="b"),
                         DL.message("display_language.unknown_language", "ko", value="a", available="b"))

    def test_넘기지_않은_자리표시는_그대로_남는다(self):
        self.assertIn("{available}", DL.message("display_language.unknown_language", "ko", value="a"))


if __name__ == "__main__":
    unittest.main()
