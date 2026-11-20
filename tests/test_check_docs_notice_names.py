# -*- coding: utf-8 -*-
"""검사 지적의 알림 이름 · 판 거름 줄의 표지 (`Q-509` 구현 묶음 2-4a · DD-RM-89 · DD-RM-90).

- 지적을 만드는 자리마다 알림 이름이 기준 언어 사전에 있다 — 빠지면 지적이 이름 그대로 나온다.
- 지적은 검사 코드와 함께 알림 이름을 갖고, 문장은 묶은 표시 언어로 나온다.
- 판 거름 줄은 언어와 무관한 표지를 싣고, `check_all` 은 그 표지로 찾는다 — 영어 출력에서도 거른 지적이 요약에 남는다.
"""
from __future__ import annotations

import contextlib
import io
import re
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_all as A  # noqa: E402
import check_docs as C  # noqa: E402
import display_language as DL  # noqa: E402

NAME_CALL = re.compile(r'finding\(\s*"([EFWLDR]\d+\.[a-z0-9_]+)"')
T_CALL = re.compile(r'DL\.t\(\s*"([A-Za-z0-9_]+\.[a-z0-9_]+)"')


class NamesExist(unittest.TestCase):
    """소스가 부르는 이름이 사전에 있다 — 사전 대조(ko · en)는 `test_message_catalog` 가 한다."""

    def test_소스의_이름이_사전에_있다(self):
        src = Path(C.__file__).read_text(encoding="utf-8")
        names = set(NAME_CALL.findall(src)) | set(T_CALL.findall(src))
        self.assertGreater(len(names), 300)
        missing = sorted(n for n in names if n not in DL.catalog(DL.DEFAULT_LANGUAGE))
        self.assertEqual(missing, [])

    def test_코드마다_설명이_있다(self):
        for code in C.CODE_ORDER:
            self.assertIn(f"{code}.desc", DL.catalog(DL.DEFAULT_LANGUAGE), code)
        self.assertEqual(set(C.CODE_DESC), set(C.CODE_ORDER))


class FindingCarriesName(unittest.TestCase):
    def tearDown(self):
        DL.unbind()

    def _bound(self, lang: str) -> None:
        DL.unbind()
        DL._bound = lang                               # 시험만 — 루트 없이 언어를 묶는다

    def test_이름의_앞마디가_검사_코드다(self):
        self._bound("ko")
        f = C.finding("D6.closed_queue_ref", "a.md", 3, "", refs="예정 7")
        self.assertEqual((f.code, f.name, f.line), ("D6", "D6.closed_queue_ref", 3))
        self.assertIn("예정 7", f.message)

    def test_영어로_묶으면_영어_문장이다(self):
        self._bound("en")
        f = C.finding("D6.closed_queue_ref", "a.md", 3, "", refs="예정 7")
        self.assertEqual(f.message, DL.message("D6.closed_queue_ref", "en", refs="예정 7"))
        self.assertNotEqual(f.message, DL.message("D6.closed_queue_ref", "ko", refs="예정 7"))


class HeldLineMarker(unittest.TestCase):
    """판 거름 첫 줄의 표지 — 언어가 바뀌어도 `check_all` 이 찾는다(DD-RM-89 «다시 찾는 표지»)."""

    def tearDown(self):
        DL.unbind()

    def _held_out(self, lang: str) -> str:
        DL.unbind()
        DL._bound = lang
        held = [(C.Finding("D69", "documents/a.md", 1, "m", "", "D69.x"), "v8.305")]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            orig = C._config_data
            C._config_data = lambda root: {C.EDITION_KEY: "v8.300"}
            try:
                C.report_held(held, Path("."))
            finally:
                C._config_data = orig
        return buf.getvalue()

    def test_두_언어에서_같은_답(self):
        for lang in ("ko", "en"):
            out = self._held_out(lang)
            self.assertIn("[check_docs:held count=1 have=v8.300 early=v8.305]", out, lang)
            self.assertEqual(A.code_held(out), (1, "v8.300", "v8.305"), lang)

    def test_영어_줄에는_한국어_머리가_없다(self):
        self.assertNotIn(C.HELD_MARK, self._held_out("en"))

    def test_표지_전의_한국어_줄도_읽는다(self):
        old = "  [판 거름] 거른 지적 2건 · 이 저장소 v8.300 · 가장 이른 판 v8.305 부터\n"
        self.assertEqual(A.code_held(old), (2, "v8.300", "v8.305"))


if __name__ == "__main__":
    unittest.main()
