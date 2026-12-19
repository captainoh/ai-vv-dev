# -*- coding: utf-8 -*-
"""hook 이 대본에서 알림을 «다시 찾는» 자리는 언어와 무관한 표지로 찾는다.

설계: documents/SDD/020_SDD_rule_monitoring/033_hook_code.md «남의 문자열 셋에 묶여 있다» ·
      260_display_language.md [DD-RM-89] 표 «다시 찾는 표지»
시험 계획: IT-46(표시 언어의 차례)의 hook 몫

🔴 알림 문장은 표시 언어 사전에서 온다 — 대본에 든 문장이 어느 언어여도 판정이 같아야 한다.
🔴 표지를 달기 전(2026-11-20 전)의 한국어 대본도 받는다 — 그때 쓴 대본이 있는 세션이 다시 울지 않게.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from helpers import (REPO, marked_new_dir_notice_turn, new_dir_notice_turn, skill_turn,
                     stop_feedback_turns)

sys.path.insert(0, str(REPO / "hooks"))
sys.path.insert(0, str(REPO / "scripts"))

import display_language as DL  # noqa: E402
import doc_check_notice as D  # noqa: E402
import harness  # noqa: E402
import session_close_notice as H  # noqa: E402

REL = "documents/Works/new_thing/work_plan.md"
LANGS = ("ko", "en")


def _write(tmp: Path, *entries: dict) -> Path:
    p = tmp / "t.jsonl"
    p.write_bytes(("\n".join(json.dumps(e, ensure_ascii=False) for e in entries) + "\n").encode("utf-8"))
    return p


class _Base(unittest.TestCase):
    def setUp(self):
        self._tmp = TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        (self.tmp / "documents" / "Works" / "new_thing").mkdir(parents=True)
        (self.tmp / REL).write_bytes(b"x\n")

    def tearDown(self):
        self._tmp.cleanup()

    def transcript(self, *entries: dict) -> Path:
        # `cwd` 로 경로가 실재하는지 본다 — 대본 줄마다 cwd 를 단다
        return _write(self.tmp, *[{**e, "cwd": str(self.tmp)} for e in entries])


class H7FindsTheNoticeInEveryLanguage(_Base):
    """«폴더 첫 문서» 환기가 어느 언어로 나왔든 H7 이 그 문서를 집는다."""

    def test_표지를_단_환기를_언어마다_집는다(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                tp = self.transcript(marked_new_dir_notice_turn(REL, lang))
                self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_skill_을_부르면_언어와_무관하게_풀린다(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                tp = self.transcript(marked_new_dir_notice_turn(REL, lang), skill_turn())
                self.assertEqual(H.unfollowed_placement(tp), [])

    def test_표지를_달기_전의_대본도_받는다(self):
        tp = self.transcript(new_dir_notice_turn(REL))
        self.assertEqual(H.unfollowed_placement(tp), [REL])

    def test_doc_check_가_내는_줄과_H7_이_찾는_표지가_같다(self):
        """두 hook 이 같은 표지를 쓴다 — 실물 출력을 왕복시킨다(리터럴을 베끼지 않는다)."""
        target = self.tmp / REL
        out = "\n".join(D.new_doc_notice(REL, target))
        self.assertIn(harness.MARK_NEW_DOC, out)
        self.assertTrue(H.NOTICE_RE.findall(out) == [REL])


class SaidBeforeByMarker(_Base):
    """«이미 냈나» 는 표지로 센다 — 문장이 영어여도 같다."""

    def test_H7_자기_출력은_언어마다_다시_울지_않게_한다(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                own = stop_feedback_turns(f"{harness.MARK_H7} " + DL.message("H7.unfollowed", lang, docs=REL))
                tp = self.transcript(marked_new_dir_notice_turn(REL, lang), *own)
                self.assertEqual(H.unfollowed_placement(tp), [])

    def test_H11_은_표지로_이미_냈나를_센다(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                said = {"type": "attachment",
                        "content": f"{harness.MARK_H11} " + DL.message("H11.no_entry", lang, docs="x")}
                tp = self.transcript(said)
                self.assertTrue(H._said_before(tp, H.H11_HEAD))

    def test_마감_환기는_표지로_이미_냈나를_센다(self):
        for lang in LANGS:
            with self.subTest(lang=lang):
                said = {"type": "attachment",
                        "content": D.CLOSING_HEAD.format(rel=REL) + " " + DL.message("H2.closing", lang)}
                tp = self.transcript(said)
                self.assertTrue(H._said_before(tp, D.CLOSING_HEAD.format(rel=REL)))

    def test_표지를_글로_언급만_해서는_세지_않는다(self):
        """우리가 «쓴» 줄(assistant)은 세지 않는다 — 이 시험 같은 코드를 쓰는 세션이 판정을 끄지 않게."""
        wrote = {"type": "assistant", "message": {"role": "assistant", "content": [
            {"type": "tool_use", "name": "Edit", "input": {"new_string": harness.MARK_H11}}]}}
        tp = self.transcript(wrote)
        self.assertFalse(H._said_before(tp, H.H11_HEAD))


class MarkersStayOutOfTheCatalog(unittest.TestCase):
    """표지는 사전 밖이다 — 어느 언어 사전에도 표지 글자가 문장으로 들어가지 않는다."""

    def test_사전_문장에_표지가_없다(self):
        marks = (harness.MARK_NEW_DOC, harness.MARK_NEW_DIR, harness.MARK_CLOSING,
                 harness.MARK_H7, harness.MARK_H11)
        for lang in DL.available():
            for name, text in DL.catalog(lang).items():
                for m in marks:
                    self.assertNotIn(m, text, f"{lang}:{name} 에 표지 {m} 가 들었다 — 표지는 hook 이 붙인다")

    def test_표지는_충분히_길다(self):
        """짧으면(`[H7]`) 글로 언급만 해도 판정이 꺼진다 — 식별자에 갈래를 붙인 꼴."""
        for m in (harness.MARK_NEW_DOC, harness.MARK_NEW_DIR, harness.MARK_CLOSING,
                  harness.MARK_H7, harness.MARK_H11):
            self.assertRegex(m, r"^\[H\d+:[a-z_]{5,}\]$")


if __name__ == "__main__":
    unittest.main()
