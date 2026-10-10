# -*- coding: utf-8 -*-
"""`sweep_candidates.py` 회귀 시험 — 주석·문서 정합성 스윕의 후보 추출기 (doc_checker Phase 249).

셈법은 2회차 분석의 «세는 규칙» 그대로다 — 회차 사이에 셈법이 바뀌면 결과를 견줄 수 없다.

🔴 가장 위험한 것은 «거짓 0» 이다 — 갈래 1 은 사전의 «절» 칸이 번호가 아니면 비교를 못 한다.
   그 수를 «건너뜀» 으로 따로 세는지 짝으로 잰다.
"""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

import helpers  # noqa: F401  — `scripts/` 를 sys.path 에 넣는다
import sweep_candidates as S

DICT = (
    "| 별명 | 번호 | 문서명 | Tail_Nickname | auto | 파일 | 절 | 참조 |\n"
    "|---|---|---|---|---|---|---|---|\n"
    "| 체계 §4.13.2 | `263143846134` | 체계 |  | 자동 | [a](a.md) | 4.13.2 완료 구역은 … | 60 |\n"
    "| SR-78 | `562298125501` | SR-78 |  | 수동 | [b](b.md) | SR-78 · 흡수된 … | 19 |\n"
    "| phase_247 | `109324729036` |  |  | 수동 | [c](c.md) | (파일) | 4 |\n"
    "| 옛판 | `111111111111` | 옛 | 수동 | [d](d.md) | 2.3 옛 절 | 1 |\n"          # 7열(꼬리 없음)
)


class TestSections(unittest.TestCase):
    def test_reads_leading_number_of_section_cell(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "documents").mkdir()
            (Path(td) / "documents/Tag.md").write_text(DICT, encoding="utf-8")
            got = S.read_sections(Path(td))
            self.assertEqual("4.13.2", got["263143846134"])
            self.assertIsNone(got["562298125501"], "번호가 아닌 절 칸을 번호로 읽었다")
            self.assertIsNone(got["109324729036"])
            self.assertEqual("2.3", got["111111111111"], "7열 옛 판의 절 칸을 못 읽었다")


class TestWrongKeys(unittest.TestCase):
    SECTIONS = {"263143846134": "4.13.2", "562298125501": None}

    def test_matching_number_is_quiet(self):
        found, compared, skipped = S.wrong_keys("# [체계 §4.13.2]<!--r263143846134-->\n", self.SECTIONS)
        self.assertEqual(([], 1, 0), (found, compared, skipped))

    def test_mismatching_number_is_a_candidate(self):
        found, compared, _ = S.wrong_keys("x\n# see [체계 §4.13.1]<!--r263143846134-->\n", self.SECTIONS)
        self.assertEqual(1, compared)
        self.assertEqual([(2, "체계 §4.13.1", "4.13.1", "4.13.2")], found)

    def test_unreadable_section_is_skipped_not_passed(self):
        """🔴 거짓 0 을 막는다 — 비교를 못 한 것은 «건너뜀» 으로 센다."""
        found, compared, skipped = S.wrong_keys("# [SR §3]<!--r562298125501-->\n", self.SECTIONS)
        self.assertEqual(([], 0, 1), (found, compared, skipped))

    def test_unknown_anchor_is_skipped(self):
        _, compared, skipped = S.wrong_keys("# [체계 §1]<!--r999999999999-->\n", self.SECTIONS)
        self.assertEqual((0, 1), (compared, skipped))

    def test_label_without_section_number_is_not_counted(self):
        self.assertEqual(([], 0, 0), S.wrong_keys("# [SR-78]<!--r562298125501-->\n", self.SECTIONS))


class TestRetiredWords(unittest.TestCase):
    WORDS = [("진입점은 \\**사람이 쓴다", "v8.245 — 표의 행은 생성기가 쓴다")]

    def test_finds_old_wording(self):
        text = "a\n진입점은 **사람이 쓴다** — 옛 설명\n"
        self.assertEqual([(2, "v8.245 — 표의 행은 생성기가 쓴다", "진입점은 **사람이 쓴다** — 옛 설명")],
                         S.retired_words(text, self.WORDS))

    def test_quiet_without_old_wording(self):
        self.assertEqual([], S.retired_words("진입점의 표는 생성기가 쓴다\n", self.WORDS))

    def test_word_file_format(self):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "w.tsv"
            f.write_text("# 주석은 건너뛴다\n\n\\bD30\\b\tv8.246 — D30 은퇴\n", encoding="utf-8")
            self.assertEqual([("\\bD30\\b", "v8.246 — D30 은퇴")], S.read_words(f))


class TestUndatedNumbers(unittest.TestCase):
    def test_now_with_count_is_a_candidate(self):
        self.assertEqual(1, len(S.undated_numbers([(5, "지금 3건이 남았다")])))
        self.assertEqual(1, len(S.undated_numbers([(5, "이제 2회 돈다")])))

    def test_dated_line_is_quiet(self):
        self.assertEqual([], S.undated_numbers([(5, "지금 3건이 남았다(2026-10-10)")]))

    def test_without_number_is_quiet(self):
        self.assertEqual([], S.undated_numbers([(5, "현재 상태를 본다")]))

    def test_number_beyond_thirty_chars_is_quiet(self):
        self.assertEqual([], S.undated_numbers([(5, "지금" + "가" * 31 + " 3건")]))

    def test_unit_outside_rule_is_quiet(self):
        """셈법 그대로 — 2회차 단위 목록 밖(`자` · `분`)은 세지 않는다."""
        self.assertEqual([], S.undated_numbers([(5, "지금 3분 걸린다")]))


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout.strip()


class TestOnRepo(unittest.TestCase):
    """«기준 커밋 뒤 더해진 줄» 만 보는지 — 임시 git 저장소에서 잰다."""

    def test_only_added_lines_and_only_scope_dirs(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            git(root, "init", "-q")
            git(root, "config", "user.email", "t@example.com")
            git(root, "config", "user.name", "t")
            (root / "scripts").mkdir()
            (root / "elsewhere").mkdir()
            (root / "documents").mkdir()
            (root / "documents/Tag.md").write_text(DICT, encoding="utf-8")
            (root / "scripts/a.py").write_text("# 지금 5건 — 옛 줄\n", encoding="utf-8")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "base")
            base = git(root, "rev-parse", "HEAD")
            (root / "scripts/a.py").write_text(
                "# 지금 5건 — 옛 줄\n# 현재 7곳 — 새 줄\n# [체계 §4.13.1]<!--r263143846134-->\n",
                encoding="utf-8")
            (root / "elsewhere/b.py").write_text("# 지금 9건\n", encoding="utf-8")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "next")
            got = S.run(root, base, ["scripts"], [])
            self.assertEqual(["scripts/a.py"], got["files"])
            self.assertEqual([("scripts/a.py", 2)], [(f, n) for f, n, _ in got["undated"]],
                             "옛 줄이나 범위 밖 파일을 셌다")
            self.assertEqual([("scripts/a.py", 3)], [(f, n) for f, n, *_ in got["wrong_keys"]])


if __name__ == "__main__":
    unittest.main()
