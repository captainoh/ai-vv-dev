# -*- coding: utf-8 -*-
"""알림이 가리키는 구조 낱말 — 문장은 표시 언어 · 낱말은 문서 언어.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.4 (DD-RM-92)
요구: SR-229
시험 계획: IT-50

🔴 판정선 넷 — 한국어 표시 · 한국어 문서면 옮기기 전 문장 그대로 · 표시 영어에서 문서 언어만 바꾸면 낱말만 바뀐다 ·
   한 언어 사전에 낱말을 박으면 자리표시 대조가 짚는다 · 규격 문장은 그대로 두고 곁 대응만 낸다.
"""
from __future__ import annotations

import json
import shutil
import string
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import display_language as DL  # noqa: E402
import edition_step as ES  # noqa: E402
import struct_words as W  # noqa: E402

# 🔴 옮기기 전(2026-11-23 · 3-2 들이기 `665f9850`)의 한국어 문장 — 문장 단언은 이 한 자리뿐이다(DD-RM-90)
BEFORE = {
    "D15.use_alias_form": "`--sync-refs` 는 `[별명]<!--r번호-->` 만 본다 — 평문형은 별명이 영영 안 따라온다. `[별명]<!--r번호-->` 로 편다(체계 §5.3.1). 「대상」 기록 행은 대상이 아니다",
    "D20.use_queue_row": "어느 대기열 항목에서 왔나는 머리글 「대기열」 행이 갖는다 (체계 §5.5.3)",
    "D21.lower_row_many_docs": "머리글 「하위」 행이 문서 {v1}개를 가리킨다",
    "D23.adr_closed_item_fix": "{act} — 판정은 그 ADR 과 완료 항목이 갖는다 (체계 §6.2). 그 ADR 이 항목을 닫지 않았으면 머리글 표에 관계를 밝힌다 — 「계기」·「경위」 행, 또는 「대기열」 행에 「일부」 (체계 §4.13.1)",
    "D34.conditional_no_trigger": "「제외」가 조건부인데 트리거가 없다",
    "D34.desc": "「제외」 행의 성격·트리거·실재",
    "D34.excluded_exists": "「제외」한 `{name}` 이 실재한다",
    "D34.excluded_exists_fix": "선언이 거짓이다 — 채택했으면 「제외」에서 빼고 채택 이력으로 옮긴다 (체계 §5.1.1)",
    "D34.no_kind": "「제외」 행에 성격이 없다",
    "D5.completion_links_output_only": "완료 등재가 «경위» 를 가리키지 않는다 — 산출물만 링크됐다",
    "D5.history_row_links_output_only": "「경위」 행이 경위를 가리키지 않는다 — 산출물만 링크됐다",
    "D5.missing_history_row": "항목 파일에 「경위」 행이 없다",
    "H1.ledger_while_working": "  작업 중: 계획서 «변경 대상» 밖 파일을 고치게 되면 먼저 멈추고 조정자에게 알린다 · 앞 묶음이 들어가면 제 가지에 main 을 합쳐 회귀를 돈다",
    "L2.three_forms": "`상위`(이행) · `변경 대상`(설계 변경) · 없는 이유 한 줄 (체계 §5.9)",
    "W14.desc": "최상위 구역이 빠졌다 (머리글 표 · 변경이력 · 용어 요약표)",
    "W14.exact_changelog_name": "사슬 문서는 «정확히 「변경이력」» 이다 (체계 §5.2.4) — 다른 낱말이면 위치 규정도 grep 도 그 구역을 못 찾는다",
    "W14.missing_changelog": "변경이력 구역이 없다",
    "W14.missing_glossary": "용어 요약표가 없다",
    "W8.in_progress_date_list": "§1 진행 중에 날짜 목록이 있다",
    "W8.queue_date_list": "§2 예정에 날짜 목록이 있다",
    "W8.queue_order_reversed": "§2 예정 번호가 거꾸로다 — {queue_prev} 뒤에 {n}",
    "gen_completed.heading_hint": "  «완료» 절의 제목(`## 3. 완료`)을 둔다 — 제목이 씨앗이다(체계 §4.13.2)",
    "gen_completed.no_heading": "`## … 완료` 제목이 없다",
    "gen_completed.stale": "[gen_completed_index] 🔴 «완료» 절이 구간 파일과 어긋난다: {path}",
    "gen_completed.written": "[gen_completed_index] {path} («완료» 절)",
    "gen_module_task.bad_done_head": "`## 완료` 표의 머리가 `| {cols} |` 가 아니다",
    "gen_module_task.done_table": "{path} («완료» 표)",
    "gen_module_task.no_done_section": "`## 완료` 절이 없다",
    "gen_module_task.no_done_table": "`## 완료` 절에 표가 없다",
    "gen_module_task.table_hint": "  `## 완료` 아래에 `| 구간 | 기간 | 항목 | 파일 |` 표를 둔다(체계 §4.14.2)",
    "ledger.check_outside_plan": "[장부] warning — 계획 밖: {path} — 계획서 «변경 대상» 에 더하거나 조정자 AI 세션에게 알린다(SR-213)",
    "ledger.feature_missing": "[장부] 거부 — Feature 가 없다: {feature} · --feature 는 Implementation 아래 <Unit>/<Feature> 다 · 있는 Feature: {features} · 새 Feature 면 계획서 «변경 대상» 에 `documents/Implementation/<Unit>/<Feature>/feature_task/` 를 적고 open-branch {branch} --plan <계획서> 로 등록한 가지에서 받는다",
    "ledger.new_feature_from_plan": "[장부] 새 Feature {feature} — 원래 작업 폴더에 아직 없어 {branch} 의 계획서 «변경 대상» 에서 받았다",
    "ledger.no_target_row": "«변경 대상» 칸이 없다",
    "ledger.schedule_bump_unknown": "  판 올림 판정 못 함: {plans} — «판 올림 예측» 칸의 첫 마디를 «올림» · «안 올림» 으로 적는다",
    "ledger.schedule_cycle": "[장부] 멈춤 — 제공 · 필요가 고리를 이룬다: {plans} — 계획서의 «제공 · 필요» 행을 고친다",
    "normalize.changelog_moved": "갱신: {count}건 -> 말미 ## 변경이력",
}

def _fields(text: str) -> set[str]:
    return {f for _, f, _, _ in string.Formatter().parse(text) if f}


def _project(td: Path, name: str, display: str, doc: str) -> Path:
    root = td / name
    root.mkdir()
    (root / ".doccheck.json").write_text(json.dumps({"display_language": display, "doc_language": doc}), encoding="utf-8")
    return root


class KoreanUnchanged(unittest.TestCase):

    def test_한국어_표시_한국어_문서면_옮기기_전_문장_그대로(self):
        for name, before in BEFORE.items():
            self.assertIn("{@", DL.catalog("ko")[name], f"{name} 에 구조 낱말 자리표시가 없다")
            got = DL.message(name, "ko", doc_lang="ko")
            # 값 자리표시는 남긴다 — 넘기지 않은 값은 그대로 나온다(`_Keep`)
            self.assertEqual(got, before, name)

    def test_문서_언어가_없으면_한국어(self):
        self.assertEqual(DL.message("W14.missing_changelog", "ko", doc_lang=None), BEFORE["W14.missing_changelog"])


class DisplayVsDocument(unittest.TestCase):

    def setUp(self):
        self.td = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.td, ignore_errors=True)
        self.addCleanup(DL.unbind)

    def test_표시_영어_문서만_바꾸면_낱말만_바뀐다(self):
        ko_doc = _project(self.td, "a", "en", "ko")
        en_doc = _project(self.td, "b", "en", "en")
        for name in BEFORE:
            a = DL.say(name, ko_doc)
            b = DL.say(name, en_doc)
            slots = DL.STRUCT_SLOT.findall(DL.catalog("en")[name])
            for slot in slots:
                a = a.replace(W.written(slot, "ko"), "\0")
                b = b.replace(W.written(slot, "en"), "\0")
            self.assertEqual(a, b, name)                   # 문장은 같은 영어
            self.assertNotIn("{@", a + b, name)

    def test_bind_가_문서_언어도_묶는다(self):
        DL.bind(_project(self.td, "c", "en", "en"))
        self.assertIn("«Change History»", DL.t("W14.missing_changelog"))
        DL.bind(_project(self.td, "d", "en", "ko"))
        self.assertIn("«변경이력»", DL.t("W14.missing_changelog"))


class CatalogCatchesHardcodedWord(unittest.TestCase):

    def test_한_언어_사전에_낱말을_박으면_대조가_짚는다(self):
        ko = DL.catalog("ko")
        en = dict(DL.catalog("en"))
        en["W14.missing_changelog"] = en["W14.missing_changelog"].replace("{@section.changelog}", "Change History")
        bad = [n for n in ko if _fields(ko[n]) != _fields(en[n])]
        self.assertEqual(bad, ["W14.missing_changelog"])


class SidePairs(unittest.TestCase):

    def test_규격_문장은_그대로_두고_곁_대응만(self):
        text = "«변경이력» 절과 머리글 「상위」 행을 본다 · 맨 글자 진입점은 본문이다"
        self.assertEqual(ES.struct_pairs(text, "en"), [("상위", "Parent"), ("변경이력", "Change History")])
        self.assertEqual(ES.struct_pairs(text, "ko"), [])
        self.assertEqual(ES.struct_pairs(text, "xx"), [])


if __name__ == "__main__":
    unittest.main()
