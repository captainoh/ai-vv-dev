"""사슬 문서의 머리글 검사 — `검사 L2` 확장과 `검사 D12` 의 «빈 칸» (체계 §5.1.1).

🔴 규격은 있었고 «재는 자리» 가 없었다 — 사슬 문서 8건을 아무 검사도 안 봤다.
"""
import sys
import tempfile
import json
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
entrypoint: file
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
                    HEAD.format(t="ocd", rows="| **하위** | [SyRS](../SyRS/000_SyRS_ai_agent_skills.md) |"))
        got = [f for f in check_docs.check_upstream(doc) if f.code == "L2"]
        self.assertEqual(len(got), 1, got)

    def test_chain_doc_with_upstream_is_clean(self):
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md",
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


class TestPlanUpstream(unittest.TestCase):
    """시험 계획(`test`)도 `검사 L2` 가 잰다 (체계 v8.264 · 2026-10-28).

    시험 계획은 `verifies` 로 요구를 받는 사슬 문서다 — 되돌아갈 `상위` 가 머리글에 있어야 한다.
    시험 결과(`test_result`)는 박제라 재지 않고, `D21` 은 시험에 걸지 않는다(담을 하위가 없다).
    """
    PLAN = "documents/Integration_Test/Integration_Test.md"

    def _l2(self, t: str, rows: str, rel: str = PLAN):
        doc = _load(rel, HEAD.format(t=t, rows=rows))
        return [f for f in check_docs.check_upstream(doc) if f.code == "L2"]

    def test_시험_계획에_상위가_없으면_잡는다(self):
        self.assertEqual(len(self._l2("test", "| **무엇을 시험하나** | 접점 |")), 1)

    def test_시험_계획에_상위가_있으면_조용하다(self):
        self.assertEqual(self._l2("test", "| **상위** | [SyRS](../SyRS/SyRS.md) |"), [])

    def test_시험_결과는_재지_않는다(self):
        self.assertEqual(self._l2("test_result", "| **환경** | Windows |",
                                  "documents/Integration_Test/results/2026-10-28.md"), [])

    def test_D21_은_시험_계획에_걸지_않는다(self):
        doc = _load(self.PLAN, HEAD2.format(
            t="test",
            rows="| **하위** | [A](a.md)<br>[B](b.md) |",
            body="본문"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])


PHASE = """---
type: phase
updated: 2026-08-30
status: {st}
---

# Phase 1 — 제목

| 항목 | 내용 |
|------|------|
{rows}
"""
PHASE_REL = "documents/Implementation/U/F/feature_task/phase_01.md"


class PhaseUpstream(unittest.TestCase):
    """`phase` 도 `검사 L2` 가 잰다 (체계 v8.160 · 2026-08-30).

    🔴 `v8.158` 은 「`검사 L2` 가 이미 잰다」로 적었으나 그때는 «한 건도» 보지 않았다.
       그 거짓 전제가 규격·시험·대기열 셋으로 번졌다 — 이 묶음이 되돌아오는 것을 막는다.
    """

    def _l2(self, st: str, rows: str):
        doc = _load(PHASE_REL, PHASE.format(st=st, rows=rows))
        return [f for f in check_docs.check_upstream(doc) if f.code == "L2"]

    def test_살아_있는_phase_에_둘_다_없으면_잡는다(self):
        self.assertEqual(len(self._l2("draft", "| **계기** | 무엇 |")), 1)

    def test_상위가_있으면_조용하다(self):
        self.assertEqual(self._l2("draft", "| **상위** | [계획서](../feature_plan.md) |"), [])

    def test_변경_대상이_있어도_조용하다(self):
        """셋 중 하나면 된다 — `검사 D12` 의 AND 로는 못 받는 자리다."""
        self.assertEqual(self._l2("draft", "| **변경 대상** | `check_docs.py` |"), [])

    def test_박제는_건너뛴다(self):
        """실물 361건 중 348건이 박제였다(2026-08-30 스냅샷) — 재면 소급이 되어 체계 §6.4 와 어긋난다."""
        self.assertEqual(self._l2("closed", "| **계기** | 무엇 |"), [])


class HeaderEmptyCell(unittest.TestCase):
    def test_required_row_with_empty_cell_is_flagged(self):
        doc = _load("documents/SDD/000_SDD_ai_agent_skills.md",
                    HEAD.format(t="sdd", rows="| **상위** | [SyRS](../SyRS/000_SyRS_ai_agent_skills.md) |\n| **형태** |  |"))
        got = [f for f in check_docs.check_header_rows(doc) if f.code == "D12"]
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].name, "D12.empty_head_cell")

    def test_dash_means_not_applicable_and_is_clean(self):
        """🔴 `—` 는 «해당 없음» 을 밝힌 것이라 빈 칸이 아니다."""
        doc = _load("documents/SDD/000_SDD_ai_agent_skills.md",
                    HEAD.format(t="sdd", rows="| **상위** | [SyRS](../SyRS/000_SyRS_ai_agent_skills.md) |\n| **형태** | — |"))
        self.assertEqual([f for f in check_docs.check_header_rows(doc) if f.code == "D12"], [])


class FormValue(unittest.TestCase):
    """진입점 «형태» 칸의 값과 «서술 지도» 열쇠 — 문서 언어로 써도 읽고, 못 읽으면 말한다 (DD-RM-91 · SR-231).

    🔴 결함의 꼴(2026-12-19 Mac 회차): 영어 저장소에서 «사슬형» 을 옮기자 `검사 D10` 이 1 건에서 0 건이 되었다.
    """

    def tearDown(self):
        check_docs.bind_languages(Path(__file__).resolve().parent.parent)

    def _root(self, lang: str) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / ".doccheck.json").write_text(json.dumps({"doc_language": lang}), encoding="utf-8")
        check_docs.bind_languages(root)
        return root

    def _d10(self, lang: str, row: str, fm: str = "") -> list[str]:
        root = self._root(lang)
        path = root / "documents" / "SDD" / "000_SDD_x.md"
        path.parent.mkdir(parents=True)
        path.write_text("---\ntype: sdd\nentrypoint: file\nupdated: 2026-12-19\nstatus: draft\n" + fm + "---\n\n# x\n\n"
                        "<!--tag:head_table-->\n| a | b |\n|---|---|\n" + row + "\n", encoding="utf-8")
        self.path = path
        return [f.name for f in check_docs.check_chain(check_docs.load(path, root)) if f.code == "D10"]

    def test_chain_value_is_read_in_the_document_language(self):
        for lang, row in (("ko", "| **형태** | **사슬형** — 쪼갰다 |"), ("en", "| **Form** | **Chain-type** — split |"),
                          ("en", "| **Form** | 사슬형 (Chain-type) |"), ("en", "| **Form (형태)** | 사슬형 |"),
                          ("ko", "| **형태 (Form)** | 사슬형 |")):
            with self.subTest(lang=lang, row=row):
                self.assertEqual(self._d10(lang, row), ["D10.chain_top_without_implements"])

    def test_map_value_is_quiet_even_when_the_note_names_the_other(self):
        for lang, row in (("ko", "| **형태** | **지도형** — 사슬형이 아니다 |"), ("en", "| **Form** | **Map-type** — not chain-type |")):
            with self.subTest(lang=lang):
                self.assertEqual(self._d10(lang, row), [])

    def test_value_outside_the_table_is_said_to_be_unread(self):
        """뜻을 짐작하지 않고 «읽지 못했다» 고 말한다 — «—» 도 든다. 문구는 그 루트의 두 낱말을 싣는다."""
        for lang, row in (("en", "| **Form** | Chain type |"), ("en", "| **Form** | — |"), ("ko", "| **형태** | 연쇄형 |")):
            with self.subTest(lang=lang, row=row):
                self.assertEqual(self._d10(lang, row), ["D10.form_value_unread"])
        self._d10("en", "| **Form** | Linked |")
        got = check_docs.check_chain(check_docs.load(self.path, self.path.parents[2]))[0]
        self.assertIn("Linked", got.message)
        self.assertIn("Chain-type", got.note)
        self.assertIn("Map-type", got.note)

    def test_empty_cell_missing_row_and_declared_parent_are_quiet(self):
        """빈 칸과 없는 행은 `검사 D12` 의 몫이다 — 한 일을 두 번 말하지 않는다."""
        self.assertEqual(self._d10("en", "| **Form** | |"), [])
        self.assertEqual(self._d10("en", "| **Parent** | x |"), [])
        self.assertNotIn("D10.form_value_unread", self._d10("en", "| **Form** | Linked |", "implements: [SR-01]\n"))

    def test_narrative_map_row_is_read_in_the_document_language(self):
        for lang, key, want in (("ko", "서술 지도", True), ("en", "Narrative Map", True), ("en", "서술 지도", True),
                                ("en", "Narrative Map (서술 지도)", True), ("en", "Story map", False)):
            with self.subTest(lang=lang, key=key):
                self._d10(lang, f"| **{key}** | none |")
                self.assertEqual(check_docs._round_done(str(self.path)), want)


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
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs",
            rows="| **하위** | [A](../SDD/a.md)<br>[B](../SDD/b.md) |",
            body="본문"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].name, "D21.lower_row_many_docs")

    def test_downstream_row_with_one_link_is_clean(self):
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs", rows="| **하위** | [SDD_Top](../SDD/SDD_Top.md) |", body="본문"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])

    def test_canonical_pointer_with_section_number_is_flagged(self):
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="",
            body="정본은 [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md) §3 이다"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].name, "D21.pointer_has_section_number")

    def test_canonical_pointer_without_section_is_clean(self):
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="", body="정본은 [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md) 가 갖는다"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])

    def test_link_and_hidden_key_do_not_push_the_section_out_of_range(self):
        """🔴 심은 결함 — 링크·열쇠가 «창» 을 밀어내 소유 선언이 새던 자리 (Q-202).

        창 14칸은 «읽는 사람이 보는 거리» 를 재려던 값인데 소스 글자를 세고 있었다.
        `_visible()` 이 링크를 표시 텍스트로 접고 열쇠를 걷은 뒤 재야 잡힌다.
        """
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs", rows="",
            body=("설계는 [SDD_rule_monitoring](../SDD/SDD_rule_monitoring.md)"
                  "<!--r141733652089--> §4 가 갖는다")))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)

    def test_unit_suffixed_design_name_is_still_matched(self):
        """🔴 `v8.168` 이 설계를 `SDD_<Unit>` 으로 쪼갠 뒤 이름이 창을 먹었다."""
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs", rows="", body="`SDD_rule_monitoring` §2.3 이 갖는다"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)

    def test_other_cell_of_the_same_row_does_not_pair(self):
        """🔴 심은 오탐 — 한 표 «행» 안의 «다른 칸» 끼리 짝지으면 안 된다.

        실측(2026-09-03): 요구 칸의 「갖는다」와 검증 칸의 인용 `§5.2` 가 붙어
        소유 선언으로 오판됐다. 칸을 가르면 그 짝이 성립하지 않는다.
        """
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs", rows="",
            body="| SR-99 | 목록은 `SDD_x` 가 갖는다 | 근거는 (2026-08-06 · `SDD_x` §5.2) |"))
        self.assertEqual(
            [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])

    def test_same_cell_still_flags(self):
        """🔴 위 시험이 «눈을 멀게» 하지 않았나 — 한 칸 안이면 그대로 잡는다."""
        doc = _load("documents/SyRS/000_SyRS_ai_agent_skills.md", HEAD2.format(
            t="syrs", rows="",
            body="| SR-99 | 목록은 `SDD_x` §5.2 가 갖는다 | 검증 |"))
        got = [f for f in check_docs.check_chain_existence(doc) if f.code == "D21"]
        self.assertEqual(len(got), 1, got)

    def test_plain_section_reference_is_not_a_pointer(self):
        """🔴 정본 선언이 아닌 절 참조는 대상이 아니다 — 그것은 `R2` 의 몫이다."""
        doc = _load("documents/OCD/OCD.md", HEAD2.format(
            t="ocd", rows="", body="규격은 [체계](../documentation_system/041_chain.md) §3.2 이다"))
        self.assertEqual([f for f in check_docs.check_chain_existence(doc) if f.code == "D21"], [])


# ── 머리글 창을 frontmatter 뒤부터 센다 (Q-294 · 2026-10-09) ─────────────────────
#   실물: `triangle_game` 의 `SDD/020_SDD_Auth.md` — `source:` 가 길어져 `상위` 행이 41번째 줄로 밀렸다.
#   선례: `Q-226` 이 `검사 D23` 의 ADR 창을 같은 꼴로 고쳤다.
LONG_FM = ("---\ntype: {t}\nentrypoint: file\nupdated: 2026-10-09\nstatus: draft\nsource:\n"
           + "".join(f"  - lib/file_{i}.dart\n" for i in range(40))
           + "---\n\n# 제목\n\n| 항목 | 내용 |\n|------|------|\n{rows}\n")


class HeaderWindowAfterFrontmatter(unittest.TestCase):
    def _l2(self, text: str, rel: str = "documents/SDD/000_SDD_x.md"):
        return [f for f in check_docs.check_upstream(_load(rel, text)) if f.code == "L2"]

    def test_long_frontmatter_does_not_push_upstream_out(self):
        """★ Q-294 원문 — frontmatter 가 40줄을 넘자 머리글 표의 `상위` 를 못 보고 울었다."""
        text = LONG_FM.format(t="sdd", rows="| **상위** | [SyRS](../SyRS/000_SyRS_x.md) |")
        self.assertGreater(text.split("\n").index("| **상위** | [SyRS](../SyRS/000_SyRS_x.md) |"), 40)
        self.assertEqual(self._l2(text), [])

    def test_long_frontmatter_without_upstream_still_flagged(self):
        """창을 옮겨도 «없는 것» 은 그대로 운다."""
        self.assertEqual(len(self._l2(LONG_FM.format(t="sdd", rows="| **하위** | 없다 |"))), 1)

    def test_window_size_is_unchanged_after_frontmatter(self):
        """창을 «넓힌» 것이 아니라 «옮긴» 것이다 — frontmatter 뒤 40줄 너머의 `상위` 는 종전대로 운다."""
        text = (HEAD.format(t="sdd", rows="").split("| 항목")[0]
                + "".join(f"문단 {i}\n" for i in range(45))
                + "| 항목 | 내용 |\n|------|------|\n| **상위** | [SyRS](../SyRS/000_SyRS_x.md) |\n")
        self.assertEqual(len(self._l2(text)), 1)

    def test_window_without_frontmatter_starts_at_first_line(self):
        """frontmatter 가 없으면 종전과 같은 창이다 — `fm_end` 의 기본값 0 이 «둘째 줄부터» 로 읽히지 않는다."""
        doc = _load("documents/Works/x/work_plan.md", "첫 줄\n둘째 줄\n")
        self.assertEqual(check_docs._head_window(doc)[0], "첫 줄")

    def test_form_row_after_long_frontmatter_is_read(self):
        """같은 창을 쓰던 자리 — 사슬형 `SDD_Top` 진입점의 「형태」 행도 frontmatter 뒤에서 찾는다(`검사 D10`)."""
        doc = _load("documents/SDD/000_SDD_x.md", LONG_FM.format(
            t="sdd", rows="| **상위** | [SyRS](../SyRS/000_SyRS_x.md) |\n| **형태** | **사슬형** — 쪼갰다 |"))
        got = [f for f in check_docs.check_chain(doc) if f.code == "D10"]
        self.assertEqual(len(got), 1, got)
        self.assertEqual(got[0].name, "D10.chain_top_without_implements")
