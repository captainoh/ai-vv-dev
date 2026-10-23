# -*- coding: utf-8 -*-
"""이행 구간의 커밋 위임이 «세 자리에 다 적혀» 있는가 (v8.204 · 2026-09-10).

🔴 이 시험이 지키는 것.

  세 자리가 갈리지 않는다 — skill(전문) · `OCD`(운용) · 전역 규칙(포인터)이
                            같은 말을 해야 한다. 한쪽만 고치면 **어느 것이 참인지 모른다.**

  전문은 «한 곳» 이다   — 전역·작업공간 규칙은 «포인터» 만 갖는다(SSOT).
                          지킬 것 다섯을 두 곳에 적으면 갈라진다.

  «권고» 라고 적혀 있다 — 범위 표지를 강제로 적으면 **지키는 장치가 없는데 있는 것처럼** 읽힌다.

  `push` 는 빠져 있다   — 위임은 커밋까지다. 되돌릴 수 없는 것을 함께 넘기지 않는다.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

REPO = Path(__file__).resolve().parent.parent
SKILL = (REPO / "skills" / "doc-edition" / "SKILL.md").read_text(encoding="utf-8")
OCD = (REPO / "documents" / "OCD" / "000_OCD_ai_agent_skills.md").read_text(encoding="utf-8")
COMMON = (REPO / "directives" / "common.md").read_text(encoding="utf-8")
TEMPLATE = (REPO / "profiles" / "workspace"
            / "CLAUDE.template.md").read_text(encoding="utf-8")


class TestSkillHoldsTheFullRule(unittest.TestCase):
    """전문은 skill 이 갖는다 — 지킬 것 다섯이 여기 있어야 한다."""

    def test_section_exists(self):
        self.assertIn("7.1", SKILL)
        self.assertIn("AI 가» 커밋한다", SKILL)

    def test_push_is_excluded(self):
        """🔴 위임은 커밋까지다."""
        self.assertIn("`push` 는 하지 않는다", SKILL)

    def test_one_commit_per_edition_survives(self):
        """위임해도 단위는 판 하나다 — SR-94 가 그것을 요구한다."""
        self.assertIn("판마다** 커밋한다", SKILL)
        self.assertIn("한 판이 한 커밋이다", SKILL)

    def test_discloses_the_delegation(self):
        """밝히지 않으면 WP-3.11 이 조용히 밀려난다."""
        self.assertIn("위임받았음을 밝힌다", SKILL)

    def test_user_can_turn_it_off(self):
        """사용자 지시가 언제나 이긴다."""
        self.assertIn("종전대로", SKILL)

    def test_independent_of_edition_count(self):
        """🔴 판 하나여도 AI 가 한다 — 조건을 달면 그 판정이 또 기억할 일이 된다."""
        self.assertIn("판 수와 무관", SKILL)


class TestScopeMarkIsAdvisory(unittest.TestCase):
    """🔴 «권고» 라고 적혀 있어야 한다 — 기계가 범위를 가르지 못한다."""

    def test_says_advisory_not_enforced(self):
        self.assertIn("권고", SKILL)
        self.assertIn("강제가 아니다", SKILL)

    def test_explains_why_machines_cannot(self):
        """왜 강제할 수 없는지 — 근거가 없으면 다음 사람이 강제로 바꾼다."""
        for token in ("permissions", "PreToolUse"):
            self.assertIn(token, SKILL, token)

    def test_names_the_boundary(self):
        """표지가 «무엇인지» 는 적혀 있다 — 권고여도 자리는 있다."""
        self.assertIn("--next", SKILL)
        self.assertIn("--done", SKILL)


class TestOcdMatchesTheSkill(unittest.TestCase):
    """운용이 작업공간 기본값을 따르는가 — 층이 갈리면 어느 것이 참인지 모른다 (2026-10-23)."""

    def test_flow_nine_no_longer_says_only_a_person(self):
        self.assertNotIn("9. 사람이 **그 버전 하나만** 커밋한다", OCD)

    def test_flow_nine_follows_the_default(self):
        """🔴 흐름 자체를 본다 — 옛 문구는 변경이력이 인용해 남아 있어 그것으로는 못 잰다."""
        self.assertIn("9. AI 가 **그 버전 하나만** 커밋한다", OCD)

    def test_push_once_after_the_run(self):
        """push 는 구간을 다 밟은 «뒤» 한 번이다 — 판마다 하면 실패한 판이 원격에 남는다."""
        self.assertIn("12. AI 가 원격을 먼저 확인하고 push 한다", OCD)
        self.assertIn("판마다 push 하면", OCD)

    def test_deviation_covers_absent_human(self):
        """사람이 자리를 비우는 실패 — 검사가 판단을 대신하지 않는다."""
        self.assertIn("자리를 비우면", OCD)


class TestRuleSourcesHoldOnlyPointers(unittest.TestCase):
    """🔴 전역·작업공간 규칙은 «포인터» 만 갖는다 (SSOT)."""

    def test_both_sources_mention_the_exception(self):
        for name, text in (("common.md", COMMON), ("CLAUDE.template.md", TEMPLATE)):
            self.assertIn("규격버전 이행", text, name)
            self.assertIn("doc-edition", text, name)

    def test_neither_copies_the_five_duties(self):
        """지킬 것 다섯을 베끼면 갈라진다 — 표 자체가 없어야 한다."""
        for name, text in (("common.md", COMMON), ("CLAUDE.template.md", TEMPLATE)):
            self.assertNotIn("판 수와 무관", text, name)
            self.assertNotIn("AI 가 지킬 것", text, name)

    def test_exception_is_not_widened(self):
        """그 구간 «밖» 은 종전 그대로임을 밝혔나."""
        self.assertIn("넓히지 않는다", TEMPLATE)

    def test_original_rule_still_stands(self):
        """WP-3.11 자체는 남는다 — 예외가 규칙을 지우지 않는다."""
        self.assertIn("사용자가 직접", COMMON)


class TestRequirementUntouched(unittest.TestCase):
    """🔴 SR-94 는 «단위» 만 정한다 — 위임이 그것을 깨지 않는다."""

    def test_sr94_does_not_name_the_actor(self):
        # 🔴 정의 소제목을 찾는다 — 조각을 이어 읽으면 진입 파일의 인용이 먼저 걸린다
        syrs = "\n".join(f.read_text(encoding="utf-8") for f in helpers.syrs_files(REPO))
        i = syrs.index("#### SR-94 ")
        body = syrs[i:i + 1200]
        self.assertIn("버전 하나를 단위로", body)
        self.assertNotIn("사람이 커밋", body)


if __name__ == "__main__":
    unittest.main()
