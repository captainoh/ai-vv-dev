# -*- coding: utf-8 -*-
"""`check_answer.py` — 요구 `SR-39` 수준의 회귀 시험 (2026-08-15).

`SyRS` 가 `SR-39` 의 검증을 넷으로 적어 두었고 그것을 그대로 옮겼다.

   | 검증 문구 | 시험 |
   |---|---|
   | 규격을 어긴 답변에서 걸리는가 | `test_over_threshold_is_caught` |
   | 어기지 않은 답변에서 안 걸리는가 | `test_clean_answer_is_silent` |
   | 결과가 모델 맥락에 «오지 않는가» | `DoesNotReachTheModel` 넷 |
   | 사람이 나중에 잴 수 있게 «남는가» | `test_log_records_every_turn` |

🔴 넷째가 이 시험 묶음의 계기다 — 2026-08-15 이전에는 `--log` 가 option 이라
   그 검증을 **쓸 수조차 없었다**. 그래서 `SyRS` 이행표가 🟡 였다.

경위: `documents/Works/answer_log_and_req_tests/`
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — sys.path 에 scripts/ 를 넣어 준다
import check_answer as C


CLEAN = "\n".join([
    "짧은 문장이다.",
    "여기에 근거를 적는다.",
    "**하나만** 강조한다.",
] + ["평범한 줄이다." for _ in range(25)])

# 볼드가 줄마다 둘씩 — 밀도 상한을 크게 넘긴다
NOISY = "\n".join([f"**{i}번** 항목은 **중요**하다." for i in range(30)])


class Measure(unittest.TestCase):
    """SR-39 — 「어긴 답변에서 걸리고, 안 어긴 답변에서 조용한가」."""

    def _judge(self, text: str):
        return C.judge(C.measure(text), C.Thresholds())

    def test_over_threshold_is_caught(self):
        feedback, notice = self._judge(NOISY)
        self.assertTrue(feedback or notice, "볼드가 포화인데 아무것도 걸리지 않았다")

    def test_clean_answer_is_silent(self):
        """🔴 침묵 쪽이 짝이다 — 「잡는가」만 두면 조건을 넓혀도 초록이다."""
        feedback, notice = self._judge(CLEAN)
        self.assertEqual([], feedback + notice, f"규격 안인데 걸렸다: {feedback + notice}")

    def test_table_rows_do_not_count_as_overflow(self):
        """🔴 표 행은 «넘친 줄» 로 세지 않는다 · 센 줄에는 남긴다 — 문서 검사와 같은 규칙이다
        (2026-11-12 `W4` · 대기열 `Q-371` · 감시 설계 §3.2)."""
        wide = "| " + "가" * 80 + " | " + "나" * 80 + " |"
        text = "\n".join(["| 머리 | 칸 |", "|---|---|"] + [wide] * 8 + ["짧은 줄."] * 4)
        m = C.measure(text)
        self.assertEqual(0, m["overflow_pct"])
        self.assertGreaterEqual(m["lines"], 14)

    def test_code_block_is_not_measured(self):
        """코드 블록은 산문 잣대를 대면 전부 걸린다 — 분모에서 뺀다(SDD §3.2)."""
        text = CLEAN + "\n\n```\n" + "\n".join("x = 1" for _ in range(40)) + "\n```\n"
        self.assertEqual([], sum(self._judge(text), []), "코드 블록이 측정에 들어갔다")


class DoesNotReachTheModel(unittest.TestCase):
    """SR-39 — 「결과가 모델 맥락에 «오지 않는가»」.

    🔴 이 층이 이 검사기의 boundary 다(SDD §3.2) — 그 자리에서 알리면
       백틱·표 우회가 비용 0 으로 성립한다. `--strict` 없이는 **항상 exit 0** 이어야 한다.
    """

    def _transcript(self, td: str, text: str) -> Path:
        p = Path(td) / "t.jsonl"
        rows = [
            {"type": "user", "message": {"content": "질문"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": text}]}},
        ]
        p.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
                       + "\n").encode("utf-8"))
        return p

    def _run(self, text: str, extra: list[str]) -> int:
        with tempfile.TemporaryDirectory() as td:
            t = self._transcript(td, text)
            argv = sys.argv
            sys.argv = ["check_answer.py", "--transcript", str(t), "--quiet"] + extra
            try:
                return C.main()
            finally:
                sys.argv = argv

    def test_noisy_answer_still_exits_zero(self):
        self.assertEqual(0, self._run(NOISY, []), "되먹임 없이 turn 을 되돌렸다")

    def test_clean_answer_exits_zero(self):
        self.assertEqual(0, self._run(CLEAN, []))

    def test_strict_does_not_block_on_notice_only(self):
        """🔴 등급 2층 — 볼드 밀도«만»이면 `--strict` 여도 막지 «않는다»(SDD §3.2).

        *"볼드 밀도 하나로 답변을 되돌리면 곧 우회 대상이 된다"* — 그 선행 조건이
        코드에 실제로 들어 있는지를 굳힌다. 🔴 **이 시험은 착수 때 반대로 적었다가
        실패로 드러나 고친 것**이다(계획의 전제가 틀렸다).
        """
        self.assertEqual(0, self._run(NOISY, ["--strict"]),
                         "notice 등급 하나로 답변을 되돌렸다 — 등급 2층이 무너졌다")

    def test_strict_blocks_on_feedback_grade(self):
        """짝 — 되먹임 등급(`R1`)이면 `--strict` 로 막는다. 2단으로 올릴 길이 살아 있다."""
        bare = "\n".join(["§4.6 을 보라.", "WP-28 도 함께 본다.", "W2 가 잡는다."] * 8)
        self.assertEqual(2, self._run(bare, ["--strict"]),
                         "되먹임 등급인데 막지 않았다")


class LogPersistence(unittest.TestCase):
    """SR-39 — 「사람이 나중에 잴 수 있게 남는가」 · 회전 · 실패 삼키기."""

    def _rec(self, text: str, path: Path) -> None:
        m = C.measure(text)
        f, n = C.judge(m, C.Thresholds())
        C.write_log(str(path), m, f, n)

    def test_log_records_every_turn(self):
        """🔴 통과한 턴도 남는다 — 분모가 없으면 발화율을 못 잰다."""
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "sub" / "metrics.jsonl"
            self._rec(CLEAN, log)      # 통과하는 턴
            self._rec(NOISY, log)      # 걸리는 턴
            rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(2, len(rows), "통과한 턴이 빠졌다 — 분모가 사라진다")
            self.assertEqual([], rows[0]["codes"])
            self.assertTrue(rows[1]["codes"], "걸린 턴인데 코드가 안 남았다")

    def test_log_keeps_no_answer_text(self):
        """🔴 내용은 남기지 않는다 — 수치와 코드명뿐이다."""
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "metrics.jsonl"
            self._rec(NOISY, log)
            blob = log.read_text(encoding="utf-8")
            self.assertNotIn("항목은", blob, "답변 텍스트가 로그에 남았다")

    def test_rotation_drops_the_front(self):
        """회전 — 상한을 넘으면 «앞» 이 잘리고 마지막 줄은 살아 있다."""
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "metrics.jsonl"
            row = json.dumps({"at": "x", "pad": "y" * 200}, ensure_ascii=False)
            over = C.LOG_MAX_LINES + 50
            log.write_bytes(("\n".join(f'{row[:-1]},"i":{i}}}' for i in range(over))
                             + "\n").encode("utf-8"))
            self.assertGreater(log.stat().st_size, C.LOG_CHECK_BYTES, "시험 전제가 깨졌다")
            C.rotate_log(log)
            lines = log.read_text(encoding="utf-8").splitlines()
            self.assertEqual(C.LOG_MAX_LINES, len(lines))
            self.assertIn(f'"i":{over - 1}', lines[-1], "마지막 줄이 잘렸다")

    def test_small_log_is_untouched(self):
        """🔴 짝 — 상한 아래면 손대지 않는다(매 턴 전체를 읽지 않는다)."""
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "metrics.jsonl"
            log.write_bytes(b'{"a":1}\n{"a":2}\n')
            C.rotate_log(log)
            self.assertEqual(2, len(log.read_text(encoding="utf-8").splitlines()))

    def test_unwritable_path_is_silent(self):
        """실패가 턴을 막지 않는다 — 기록은 부수적이다."""
        with tempfile.TemporaryDirectory() as td:
            blocked = Path(td) / "file.txt"
            blocked.write_bytes(b"x")
            self._rec(CLEAN, blocked / "under_a_file.jsonl")   # 파일 아래 경로 — 쓸 수 없다


if __name__ == "__main__":
    unittest.main()


# ── IT-51 — 답변의 언어 (SR-230 · DD-RM-94 · 2026-11-23 · 대기열 Q-519) ────────────────────
import shutil  # noqa: E402

import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402
from check_docs import REF_CLASSES, SECTION_MARKS  # noqa: E402

KO_MARK = "체계 §5.6 을 본다.\n검사 W5 가 운다."
EN_MARK = "See system §5.6.\nThe check code W5 fires."
NO_MARK_EN = "See §5.6.\nIt is W5 here."   # 🔴 `W5.` 처럼 점이 붙으면 검사 코드로 안 문다(2026-09-02 · check_docs)
NO_MARK_KO = "§5.6 을 본다.\nW5 가 운다."
MIXED = "체계 §5.6 을 본다.\nThe check code W5 fires."
# 흔한 영어 낱말이 «다른 뜻» 으로 번호 앞 창 안에 놓인 한국어 문장 — 표지로 읽히면 지적을 놓친다
COMMON = [
    "git checkout 한 뒤 W5 가 떴다.",
    "explanation 을 붙인 §3 을 본다.",
    "filesystem 경로는 §4.2 에 있다.",
    "planned 작업은 v8.3 부터다.",
    "sampled 값은 V1 이다.",
    "pre-commit check 뒤 W5 가 떴다.",
]


def ko_mark_drift() -> list[str]:
    """낱말표 ko «지칭어 표지» 갈래와 `check_docs` 상수의 차이 — 두 벌을 시험이 묶는다(DD-RM-94)."""
    out: list[str] = []
    ko = SW.table("ko")
    for name, _pat, marks, _want in REF_CLASSES:
        key = C.REF_MARK_NAMES.get(name)
        if key is None:
            out.append(f"이름 대응이 없다: {name}")
        elif list(ko.get(key, [])) != list(marks):
            out.append(f"{key}: 낱말표 {ko.get(key)} · 상수 {list(marks)}")
    if list(ko.get(C.SECTION_MARK_NAME, [])) != list(SECTION_MARKS):
        out.append(f"{C.SECTION_MARK_NAME}: 낱말표 {ko.get(C.SECTION_MARK_NAME)} · 상수 {list(SECTION_MARKS)}")
    return out


class AnswerLanguage(unittest.TestCase):
    """IT-51 — 표지는 언어마다의 낱말을 다 받고, 지적 문장은 표시 언어로, 기록 언어 칸은 판정과 무관하다."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.roots = {}
        for lang in ("ko", "en"):
            root = Path(self.tmp.name) / lang
            root.mkdir()
            (root / ".doccheck.json").write_text(json.dumps({"display_language": lang}), encoding="utf-8")
            self.roots[lang] = root
        DL.unbind()

    def tearDown(self):
        DL.unbind()
        self.tmp.cleanup()

    def _bare(self, lang: str, text: str) -> list[str]:
        DL.bind(self.roots[lang])
        return C.measure(text)["bare_refs"]

    def test_both_languages_accept_both_markers(self):
        """SR-230 검증 — 두 project 모두 한국어 표지 · 영어 표지 · 섞어 쓴 답변은 0 · 표지 없음만 걸린다."""
        for lang in ("ko", "en"):
            with self.subTest(display=lang):
                self.assertEqual([], self._bare(lang, KO_MARK))
                self.assertEqual([], self._bare(lang, EN_MARK))
                self.assertEqual([], self._bare(lang, MIXED))
                self.assertEqual(2, len(self._bare(lang, NO_MARK_EN)))

    def test_findings_follow_display_language(self):
        """지적 문장은 그 project 의 표시 언어 · 예시 표지는 그 언어의 낱말이다."""
        DL.bind(self.roots["ko"])
        feedback, _ = C.judge(C.measure("W5 가 운다."), C.Thresholds())
        self.assertIn("표지 없는 지칭어", feedback[0])
        self.assertIn("검사 W2", feedback[0])
        DL.bind(self.roots["en"])
        feedback, _ = C.judge(C.measure("W5 fires."), C.Thresholds())
        self.assertIn("without a marker", feedback[0])
        self.assertIn("check code W2", feedback[0])
        self.assertTrue(feedback[0].startswith("[R1]"), "검사 코드는 언어와 무관한 이름 그대로다")

    def test_lang_field_does_not_change_judgment(self):
        """기록 줄의 언어 칸은 ko · en · mixed 이고 지적은 언어 칸과 무관하게 같다."""
        DL.bind(self.roots["ko"])
        ko, en = C.measure(NO_MARK_KO), C.measure(NO_MARK_EN)
        mixed = C.measure(MIXED)
        self.assertEqual(("ko", "en", "mixed"), (ko["lang"], en["lang"], mixed["lang"]))
        self.assertEqual(len(ko["bare_refs"]), len(en["bare_refs"]))
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "a.jsonl"
            for m in (ko, en, mixed):
                C.write_log(str(log), m, *C.judge(m, C.Thresholds()))
            rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(["ko", "en", "mixed"], [r["lang"] for r in rows])
        self.assertEqual(rows[0]["codes"], rows[1]["codes"])

    def test_common_english_words_do_not_act_as_markers(self):
        """흔한 영어 낱말을 다른 뜻으로 놓은 한국어 문장에서 지칭어 표지 지적이 그대로 난다."""
        for text in COMMON:
            with self.subTest(text=text):
                self.assertEqual(1, len(self._bare("ko", text)), "흔한 낱말이 표지로 읽혔다")

    def test_korean_marker_words_match_check_docs_constants(self):
        """두 벌(낱말표 ko 갈래 · `check_docs` 상수)이 같다 — 다르게 두면 시험이 짚는다."""
        self.assertEqual([], ko_mark_drift())
        with tempfile.TemporaryDirectory() as d:
            for p in SW.VOCAB_DIR.glob("*.json"):
                shutil.copy(p, Path(d) / p.name)
            ko = json.loads((Path(d) / "ko.json").read_text(encoding="utf-8"))
            ko["mark.ref.hook"] = ["hook"]
            (Path(d) / "ko.json").write_text(json.dumps(ko, ensure_ascii=False), encoding="utf-8")
            SW.use_vocab_dir(Path(d))
            try:
                self.assertTrue(any("mark.ref.hook" in x for x in ko_mark_drift()))
            finally:
                SW.use_vocab_dir(SW.VOCAB_DIR)
