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


class TableChoice(unittest.TestCase):
    """구조 낱말표로 받을 낱말을 고른다 — 설계 DD-RM-91(SDD_RM §22.5) «받는 낱말» · «옛 꼴» · «문서 언어를 읽는 차례»."""

    def tearDown(self) -> None:
        W.bind(W.BASE_LANGUAGE)

    def test_한국어로_묶이면_한국어_낱말만(self):
        W.bind("ko")
        self.assertEqual(W.words("label.parent"), ["상위"])

    def test_영어로_묶이면_영어_먼저_한국어도_받는다(self):
        self.assertEqual(W.bind("en"), "en")
        self.assertEqual(W.words("label.parent"), ["Parent", "상위"])

    def test_고를_수_없는_언어면_한국어(self):
        self.assertEqual(W.bind("xx"), "ko")
        self.assertEqual(W.words("section.done"), ["완료"])

    def test_쓰는_낱말은_목록의_첫째(self):
        self.assertEqual(W.written("section.changelog", "ko"), "변경이력")
        self.assertEqual(W.written("section.changelog", "en"), "Change History")

    def test_옛_꼴은_받기만_한다(self):
        self.assertIn("변경 이력", W.words("section.changelog", "ko"))
        self.assertNotEqual(W.written("section.changelog", "ko"), "변경 이력")

    def test_표에_없는_이름은_오류(self):
        with self.assertRaises(KeyError):
            W.words("label.no_such_name")

    def test_제목_정규식(self):
        W.bind("en")
        rx = re.compile(W.heading_name_re("section.done", level=2), re.I)
        for line in ("## Done", "## 3. Done", "## 완료", "## 완료 (Done)"):
            with self.subTest(line=line):
                self.assertIsNotNone(rx.match(line))
        for line in ("## Finished", "### Done"):
            with self.subTest(line=line):
                self.assertIsNone(rx.match(line))

    def test_낱말_포함_판정(self):
        W.bind("en")
        self.assertTrue(W.has("Entry Point (진입점)", "label.entry_point"))
        self.assertTrue(W.has("진입점", "label.entry_point"))
        self.assertFalse(W.has("Entrance", "label.entry_point"))

    def test_문서_언어를_설정에서_읽는다(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(W.doc_language(Path(td)), "ko")
            (Path(td) / ".doccheck.json").write_text(json.dumps({"doc_language": "en"}), encoding="utf-8")
            self.assertEqual(W.bind_root(Path(td)), "en")


class HeadTableRow(unittest.TestCase):
    """머리글 표 머리 줄 — 표지 바로 아래 행만 바꾼다(DD-RM-91 «심기만 하는 낱말» · Q-583)."""

    BLOCK = "\n".join(["# 제목", "", "<!--tag:head_table-->", "| 항목 | 내용 |", "|------|------|",
                       "| **상위** | x |", "", "| 항목 | 왜 아직 없나 |", "|---|---|", "| a | b |"])

    def test_영어면_표지_아래_머리만_바꾼다(self):
        out = W.localize(self.BLOCK, "en").split("\n")
        self.assertEqual(out[3], "| Item | Content |")
        self.assertEqual(out[7], "| 항목 | 왜 아직 없나 |")       # 다른 표의 같은 낱말은 그대로

    def test_한국어면_그대로(self):
        self.assertEqual(W.localize(self.BLOCK, "ko"), self.BLOCK)

    def test_표지가_펜스_안이면_예시라_그대로(self):
        block = "```markdown\n<!--tag:head_table-->\n| 항목 | 내용 |\n```"
        self.assertEqual(W.localize(block, "en"), block)


class TableHead(unittest.TestCase):
    """생성기가 쓰고 다시 찾는 표 머리 — 행 «전체» 가 그 표의 한국어 머리일 때만 바꾼다(DD-RM-91 · Q-590)."""

    def tearDown(self):
        W.bind(W.BASE_LANGUAGE)

    def test_행_전체가_맞으면_그_표의_머리로(self):
        block = "| 단 | 항목 | 이어짐 | 끊김 |\n|---|---:|---:|---|\n| OCD | 1 | — | — |"
        self.assertEqual(W.localize(block, "en").split("\n")[0], "| Stage | Items | Linked | Broken |")

    def test_낱말을_나눠_가진_다른_표는_그대로(self):
        for row in ("| 항목 | 왜 아직 없나 |", "| 항목 | 어디서 |", "| 날짜 | 항목 | 비고 |"):
            block = f"{row}\n|---|---|"
            self.assertEqual(W.localize(block, "en"), block, row)

    def test_구분선이_없으면_표_머리가_아니다(self):
        self.assertEqual(W.localize("| 날짜 | 항목 |", "en"), "| 날짜 | 항목 |")

    def test_한국어면_그대로(self):
        block = "| 구간 | 기간 | 항목 | 파일 |\n|---|---|---:|---|"
        self.assertEqual(W.localize(block, "ko"), block)

    def test_쓰는_꼴과_받는_꼴(self):
        W.bind("en")
        self.assertEqual(W.table_head("module_excerpt"), "| Date | Item |")
        self.assertEqual(W.table_heads("module_excerpt"), ["| Date | Item |", "| 날짜 | 항목 |"])
        W.bind("ko")
        self.assertEqual(W.table_heads("module_excerpt"), ["| 날짜 | 항목 |"])

    def test_진입_문서_표_머리와_절_이름(self):
        """Q-592 — 심기만 하는 표 머리(행 전체) · 절 이름 «판단»(번호 뒤 전체)(DD-RM-91 «심기만 하는 낱말»)."""
        for ko, en in (("| 작업 | 상태 | 링크 |", "| Task | Status | Link |"),
                       ("| 번호 | 목적 | 차단 요소 |", "| No. | Purpose | Blocker |"),
                       ("| 알고 싶은 것 | 볼 곳 |", "| What you want to know | Where to look |"),
                       ("| 정보 | 정본 |", "| Information | Source of truth |"),
                       ("| 시장 요구 | 이 운용들이 이행한다 |", "| Market requirement | Fulfilled by these scenarios |"),
                       ("| 시나리오 | 이 요구들이 이행한다 |", "| Scenario | Fulfilled by these requirements |"),
                       ("| # | Phase | 상태 |", "| # | Phase | Status |")):
            self.assertEqual(W.localize(f"{ko}\n|---|---|", "en").split("\n")[0], en, ko)
        self.assertEqual(W.localize("## 3. 판단", "en"), "## 3. Judgement")

    def test_같은_낱말이_다른_자리에_오면_그대로(self):
        """«상태» · «판단» 이 한 칸 · 문장 · 다른 제목에 와도 바뀌지 않는다(Q-592)."""
        for row in ("| 상태 | 비고 |", "| # | 항목 | 통과 기준 |", "| 작업 | 상태 |"):
            block = f"{row}\n|---|---|"
            self.assertEqual(W.localize(block, "en"), block, row)
        for line in ("## 판단 근거", "**표는 «끊겼다» 까지만 말한다** — 판단은 여기", "| 작업 | 상태 | 링크 |"):
            self.assertEqual(W.localize(line, "en"), line, line)     # 마지막 줄은 구분선이 없어 표 머리가 아니다

    def test_모든_표의_모든_칸이_두_언어에_있다(self):
        for name, cols in W.TABLE_HEADS.items():
            for lang in ("ko", "en"):
                cells = W.table_head_cells(name, lang)
                self.assertEqual(len(cells), len(cols), (name, lang))
                self.assertTrue(all(cells), (name, lang))


class Lookup(unittest.TestCase):
    """낱말을 찾는 길 — 어느 언어로 주든 이름을 답한다(DD-RM-91 «낱말을 찾는 길» · Q-588)."""

    def tearDown(self) -> None:
        W.bind(W.BASE_LANGUAGE)

    def test_한국어_영어_병기_모두_같은_이름(self):
        for w in ("경위", "Background", "background", "경위(Background)"):
            self.assertEqual(W.lookup(w), ["label.background"], w)

    def test_표에_없으면_빈_목록(self):
        self.assertEqual(W.lookup("사과"), [])

    def test_명령이_그_루트의_낱말을_답한다(self):
        import subprocess
        import tempfile
        script = Path(__file__).resolve().parent.parent / "scripts" / "struct_words.py"
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / ".doccheck.json").write_text('{"doc_language": "en"}', encoding="utf-8")
            hit = subprocess.run([sys.executable, str(script), "--root", td, "--word", "경위"],
                                 capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(hit.returncode, 0, hit.stderr)
            self.assertIn("label.background", hit.stdout)
            self.assertIn("Background", hit.stdout)
            miss = subprocess.run([sys.executable, str(script), "--root", td, "--word", "사과"],
                                  capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(miss.returncode, 1)
            self.assertIn("사과", miss.stdout)


if __name__ == "__main__":
    unittest.main()
