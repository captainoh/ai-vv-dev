"""사슬 문서의 머리글 검사 — `검사 L2` 확장과 `검사 D12` 의 «빈 칸» (체계 §4.1.1).

🔴 규격은 있었고 «재는 자리» 가 없었다 — 사슬 문서 8건을 아무 검사도 안 봤다.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_docs


def _load(rel: str, text: str):
    d = tempfile.mkdtemp()
    root = Path(d)
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return check_docs.load(p, root)


HEAD = """---
type: {t}
updated: 2026-08-25
status: draft
---

# 제목

| 항목 | 내용 |
|------|------|
{rows}
"""


class ChainUpstream(unittest.TestCase):
    def test_chain_doc_without_upstream_is_flagged(self):
        doc = _load("documents/OCD/OCD.md",
                    HEAD.format(t="ocd", rows="| **하위** | [SyRS](../SyRS/SyRS.md) |"))
        got = [f for f in check_docs.check_upstream(doc) if f.code == "L2"]
        self.assertEqual(len(got), 1, got)

    def test_chain_doc_with_upstream_is_clean(self):
        doc = _load("documents/SyRS/SyRS.md",
                    HEAD.format(t="syrs", rows="| **상위** | [OCD](../OCD/OCD.md) |"))
        self.assertEqual([f for f in check_docs.check_upstream(doc) if f.code == "L2"], [])

    def test_chain_doc_that_says_there_is_none_is_clean(self):
        """도구형 꼭대기는 «없다» 고 밝히는 것이 규격을 지킨 것이다."""
        doc = _load("documents/OCD/OCD.md",
                    HEAD.format(t="ocd", rows="| **상위** | 없다 — 이 문서가 사슬의 꼭대기다 |"))
        self.assertEqual([f for f in check_docs.check_upstream(doc) if f.code == "L2"], [])

    def test_rule_file_piece_is_not_a_chain_entry(self):
        """폴더가 된 설계 조각은 `rule_file` 이라 이 검사의 대상이 아니다."""
        doc = _load("documents/SDD/rule_monitoring/02_overview.md",
                    HEAD.format(t="rule_file", rows="| **진입점** | [설계](../x.md) |"))
        self.assertEqual([f for f in check_docs.check_upstream(doc) if f.code == "L2"], [])


class HeaderEmptyCell(unittest.TestCase):
    def test_required_row_with_empty_cell_is_flagged(self):
        doc = _load("documents/SDD/SDD_Top.md",
                    HEAD.format(t="sdd_top", rows="| **상위** | [SyRS](../SyRS/SyRS.md) |\n| **형태** |  |"))
        got = [f for f in check_docs.check_header_rows(doc) if f.code == "D12"]
        self.assertEqual(len(got), 1, got)
        self.assertIn("비었다", got[0].message)

    def test_dash_means_not_applicable_and_is_clean(self):
        """🔴 `—` 는 «해당 없음» 을 밝힌 것이라 빈 칸이 아니다."""
        doc = _load("documents/SDD/SDD_Top.md",
                    HEAD.format(t="sdd_top", rows="| **상위** | [SyRS](../SyRS/SyRS.md) |\n| **형태** | — |"))
        self.assertEqual([f for f in check_docs.check_header_rows(doc) if f.code == "D12"], [])


if __name__ == "__main__":
    unittest.main()


HEAD2 = """---
type: {t}
updated: 2026-08-25
status: draft
---

# 제목

| 항목 | 내용 |
|------|------|
| **상위** | [OCD](../OCD/OCD.md) |
{rows}

## 본문

{body}
"""


class ChainExistence(unittest.TestCase):
    def test_downstream_row_with_many_links_is_flagged(self):
        doc = _load("documents/SyRS/SyRS.md", HEAD2.format(
            t="syrs",
            rows="| **하위** | [A](../SDD/a.md)<br>[B](../SDD/b.md) |",
            body="본문"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)
        self.assertIn("하위", got[0].message)

    def test_downstream_row_with_one_link_is_clean(self):
        doc = _load("documents/SyRS/SyRS.md", HEAD2.format(
            t="syrs", rows="| **하위** | [SDD_Top](../SDD/SDD_Top.md) |", body="본문"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])

    def test_canonical_pointer_with_section_number_is_flagged(self):
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="",
            body="정본은 [`SyRS`](../SyRS/SyRS.md) §3 이다"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)
        self.assertIn("정본", got[0].message)

    def test_canonical_pointer_without_section_is_clean(self):
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="", body="정본은 [`SyRS`](../SyRS/SyRS.md) 가 갖는다"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])

    def test_plain_section_reference_is_not_a_pointer(self):
        """🔴 정본 선언이 아닌 절 참조는 대상이 아니다 — 그것은 `R2` 의 몫이다."""
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="", body="규격은 [체계](../documentation_system/03a_chain.md) §3.2 이다"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])
