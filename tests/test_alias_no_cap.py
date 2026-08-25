"""별명 길이 상한을 걷는다 — 침묵으로 벌하지 않는다 (예정 113).

🔴 상한은 위반을 «경고» 가 아니라 «수집 제외» 로 벌했다.
   실측(2026-08-25): 31자 이상 399건이 죽은 번호 검사에서 통째로 빠져 있었다.
🔴 상한을 걷을 때 «줄 경계» 를 함께 막아야 한다 — 다섯 곳은 `\n` 을 배제하지 않았다.
"""
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs
import gen_tags
import gen_changelog_index
import gen_work_task_index

DOC = """---
type: reference
updated: 2026-08-25
status: reviewed
---

# 제목

| 항목 | 내용 |
|------|------|
| **성격** | 참고 |

죽은 번호(긴 별명): [{long}](x.md)<!--r999999999902-->
"""


class LongAliasIsCollected(unittest.TestCase):
    def test_dead_number_behind_a_long_alias_is_caught(self):
        d = Path(tempfile.mkdtemp())
        (d / "documents").mkdir()
        (d / "documents" / "x.md").write_bytes(b"# x\n")
        (d / "documents" / "a.md").write_bytes(
            DOC.format(long="가" * 45).encode("utf-8"))
        got = check_docs.check_tags(d, d / "documents")
        self.assertEqual(len(got), 1, got)
        self.assertIn("999999999902", got[0].message)


class NoCapInSources(unittest.TestCase):
    def test_no_regex_still_carries_the_cap(self):
        """🔴 한 곳만 남으면 검사와 생성기가 «다른 별명» 을 본다."""
        bad = []
        for p in (Path(__file__).resolve().parents[1] / "scripts").glob("*.py"):
            for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if "{1,30}" in line:
                    bad.append(f"{p.name}:{i}")
        self.assertEqual(bad, [], bad)


class AliasStopsAtTheLineEnd(unittest.TestCase):
    """상한을 걷어도 표기가 줄을 넘어 삼키면 안 된다."""

    TWO_LINES = "앞 [가\n나](b.md)<!--r123456789012--> 뒤"

    def _patterns(self):
        return [("check_docs.TAG_ALIAS_KEY", check_docs.TAG_ALIAS_KEY),
                ("check_docs.TAG_ALIAS", check_docs.TAG_ALIAS),
                ("gen_tags.TAG_IN_TITLE", gen_tags.TAG_IN_TITLE),
                ("gen_tags.SPAN_KEY", gen_tags.SPAN_KEY),
                ("gen_changelog_index.TAG_IN_TITLE", gen_changelog_index.TAG_IN_TITLE),
                ("gen_work_task_index.TAG_IN_TITLE", gen_work_task_index.TAG_IN_TITLE)]

    def test_no_pattern_spans_a_newline(self):
        for name, rx in self._patterns():
            with self.subTest(name):
                self.assertIsNone(rx.search(self.TWO_LINES), name)

    def test_a_long_alias_on_one_line_still_matches(self):
        one = f"[{'가' * 45}](b.md)<!--r123456789012-->"
        for name, rx in self._patterns():
            with self.subTest(name):
                self.assertIsNotNone(rx.search(one), name)


if __name__ == "__main__":
    unittest.main()
