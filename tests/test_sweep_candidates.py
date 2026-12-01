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


class TestPlaces(unittest.TestCase):
    def test_reads_file_and_section_cell(self):
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "documents").mkdir()
            (Path(td) / "documents/Tag.md").write_text(DICT, encoding="utf-8")
            got = S.read_places(Path(td))
            real = Path(td).resolve()   # 사전의 파일 칸은 실경로로 푼다 — macOS 임시 폴더는 링크다(2026-11-30 Mac 회차)
            self.assertEqual((real / "documents/c.md", "(파일)"), got["109324729036"])
            self.assertEqual((real / "documents/d.md", "2.3 옛 절"), got["111111111111"],
                             "7열 옛 판의 파일 칸을 못 읽었다")


class TestWidenedKeys(unittest.TestCase):
    """4회차(Phase 268) — 옛 셈법이 건너뛴 «파일 닻» 과 번호 없는 소절을 맞댄다."""

    FILE_DOC = "# §18 — 장\n\n## 18.1 절\n\n```text\n# 9.9 코드 안의 제목\n```\n"
    SUB_DOC = "## 5. 장\n\n### 5.2 절\n\n#### 번호 없는 소절 [DD-X]<!--t222222222222-->\n"
    SECTIONS = {"333333333333": None, "222222222222": None, "444444444444": None,
                "263143846134": "4.13.2"}

    def setUp(self):
        self.td = tempfile.TemporaryDirectory()
        d = Path(self.td.name)
        (d / "a.md").write_text(self.FILE_DOC, encoding="utf-8")
        (d / "b.md").write_text(self.SUB_DOC, encoding="utf-8")
        self.places = {"333333333333": (d / "a.md", "(파일)"),
                       "222222222222": (d / "b.md", "번호 없는 소절 [DD-X]"),
                       "444444444444": (d / "없다.md", "(파일)")}

    def tearDown(self):
        self.td.cleanup()

    def widen(self, text):
        return S.widened_keys(text, self.SECTIONS, self.places)

    def test_file_anchor_with_that_section_is_quiet(self):
        self.assertEqual(([], 1, 0), self.widen("# [A §18.1]<!--r333333333333-->\n"))

    def test_section_sign_heading_counts(self):
        """`# §18 — 장` 의 앞머리는 18 이다 — 나뉜 문서의 조각 꼴."""
        self.assertEqual(([], 1, 0), self.widen("# [SDD_RM §18]<!--r333333333333-->\n"))

    def test_file_anchor_without_that_section_is_a_candidate(self):
        found, compared, skipped = self.widen("x\n# [A §4]<!--r333333333333-->\n")
        self.assertEqual((1, 0), (compared, skipped))
        self.assertEqual([(2, "A §4", "4")], [f[:3] for f in found])

    def test_heading_inside_code_block_is_not_a_section(self):
        found, _, _ = self.widen("# [A §9.9]<!--r333333333333-->\n")
        self.assertEqual(1, len(found), "코드 블록 안의 `#` 줄을 제목으로 읽었다")

    def test_unnumbered_subsection_takes_nearest_numbered_heading_above(self):
        self.assertEqual(([], 1, 0), self.widen("# [SDD_RM §5.2]<!--r222222222222-->\n"))

    def test_enclosing_number_is_compared_exactly_like_the_old_rule(self):
        """옛 셈법처럼 번호가 «같아야» 한다 — 바깥 장 번호(`§5`)는 후보로 낸다."""
        found, compared, _ = self.widen("# [SDD_RM §5]<!--r222222222222-->\n")
        self.assertEqual(1, compared)
        self.assertEqual([(1, "SDD_RM §5", "5", "5.2")], found)

    def test_missing_file_stays_skipped(self):
        """🔴 거짓 0 을 막는다 — 넓혀도 못 맞대면 «남은 건너뜀» 이다."""
        self.assertEqual(([], 0, 1), self.widen("# [A §1]<!--r444444444444-->\n"))

    def test_unknown_anchor_stays_skipped(self):
        self.assertEqual(([], 0, 1), self.widen("# [A §1]<!--r999999999999-->\n"))

    def test_anchor_the_old_rule_compared_is_left_alone(self):
        self.assertEqual(([], 0, 0), self.widen("# [체계 §4.13.1]<!--r263143846134-->\n"))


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

    def test_old_counts_stay_and_widened_counts_are_apart(self):
        """회차 사이를 견주려면 옛 «비교 · 건너뜀» 이 그대로여야 한다 — 넓힌 맞댐은 따로 센다."""
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            git(root, "init", "-q")
            git(root, "config", "user.email", "t@example.com")
            git(root, "config", "user.name", "t")
            (root / "scripts").mkdir()
            (root / "documents").mkdir()
            (root / "documents/Tag.md").write_text(DICT, encoding="utf-8")
            (root / "documents/c.md").write_text("# 제목\n\n## 2. 장\n", encoding="utf-8")
            (root / "scripts/a.py").write_text("x = 1\n", encoding="utf-8")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "base")
            base = git(root, "rev-parse", "HEAD")
            (root / "scripts/a.py").write_text(
                "# [p §2]<!--r109324729036-->\n# [p §3]<!--r109324729036-->\n"
                "# [SR §1]<!--r562298125501-->\n", encoding="utf-8")
            git(root, "add", "-A")
            git(root, "commit", "-q", "-m", "next")
            got = S.run(root, base, ["scripts"], [])
            self.assertEqual((0, 3), (got["compared"], got["skipped"]), "옛 셈법의 수가 바뀌었다")
            self.assertEqual((2, 1), (got["widened"], got["left"]))
            self.assertEqual([("scripts/a.py", 2)], [(f, n) for f, n, *_ in got["wrong_keys"]])


if __name__ == "__main__":
    unittest.main()
