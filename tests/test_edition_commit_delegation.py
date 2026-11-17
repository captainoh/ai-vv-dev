# -*- coding: utf-8 -*-
"""Git 작업의 기본값이 «여러 자리에서 같은 말» 을 하는가 (2026-10-23 · 종전 v8.204 의 이행 구간 위임).

🔴 이 시험이 지키는 것.

  기본값이 갈리지 않는다 — 작업 원칙(전문) · 전역 지침(요약) · 저장소 규칙 · skill · `OCD` 가
                            «Git 작업은 AI 가 한다 · 사슬 문서는 사람이 검토한 뒤» 를 같이 말해야 한다.
                            한쪽만 고치면 **어느 것이 참인지 모른다.**

  옛 예외가 남지 않는다 — 2026-09-10 의 «이행 구간만 AI 가 커밋 · push 는 안 함» 은 기본값에 흡수됐다.
                            남겨 두면 «그 밖은 사람이 한다» 로 읽힌다.

  판 단위는 그대로다   — 기본값이 바뀌어도 «한 판이 한 커밋» 은 남는다(SR-94).

  되돌릴 수 없는 것은 묻는다 — force push · `reset --hard` 같은 명령은 기본값이 바뀌어도 사람이 본다.

파일 이름은 종전 그대로 둔다 — 다른 문서가 이 이름으로 가리킨다.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

REPO = Path(__file__).resolve().parent.parent


def _read(*parts: str) -> str:
    return REPO.joinpath(*parts).read_text(encoding="utf-8")


def _read_ocd() -> str:
    """`OCD` 를 이루는 문서들 — 진입 파일 + 나뉘었으면 짝 폴더의 조각([DD-RM-87]<!--r448901216770-->).

    🔴 진입 파일 하나만 읽으면 시나리오가 조각으로 간 뒤 이 시험이 문장을 못 찾는다.
    """
    import check_docs as C  # noqa: PLC0415 — `helpers` 가 경로를 넣은 뒤에 부른다
    docs = REPO / "documents"
    return "\n".join("\n".join(d.lines) for d in C.ocd_docs(REPO, docs))


SKILL = _read("skills", "doc-edition", "SKILL.md")
OCD = _read_ocd()
COMMON = _read("directives", "common.md")
CODEX = _read("directives", "codex.partial.md")
TEMPLATE = _read("profiles", "workspace", "CLAUDE.template.md")
REPO_RULES = _read("CLAUDE.md")
GUIDE = _read("documents", "Guide", "invocation_map.md")
STEP = _read("scripts", "edition_step.py")


def _section(text: str, head: str) -> str:
    """`head` 로 시작하는 소제목부터 같은 깊이 이상의 다음 소제목 앞까지."""
    i = text.index(head)
    depth = len(head) - len(head.lstrip("#"))
    m = re.compile(r"^#{1,%d} " % depth, re.M).search(text, i + len(head))
    return text[i:m.start() if m else len(text)]


SKILL_71 = _section(SKILL, "### 7.1 ")


class TestSkillKeepsOnlyTheUnit(unittest.TestCase):
    """skill 은 «판마다 한 커밋» 규율만 남긴다 — 누가 하나는 작업 원칙이 정한다."""

    def test_one_commit_per_edition_survives(self):
        """SR-94 가 요구하는 단위다 — 기본값과 무관하게 남는다."""
        self.assertIn("판마다** 커밋한다", SKILL_71)
        self.assertIn("한 판이 한 커밋이다", SKILL)

    def test_points_to_the_default(self):
        self.assertIn("작업공간 기본값", SKILL_71)
        self.assertIn("WP-3.11", SKILL_71)

    def test_push_once_after_the_run(self):
        """🔴 판마다 push 하지 않는다 — 도중에 실패한 판이 원격에 남는다."""
        self.assertIn("구간을 다 밟은 «뒤» 한 번", SKILL_71)

    def test_user_can_take_it_back(self):
        self.assertIn("커밋은 내가 한다", SKILL_71)

    def test_delegation_is_gone(self):
        """옛 위임 문구가 남으면 «그 밖은 사람이 한다» 로 읽힌다."""
        self.assertNotIn("위임", SKILL_71)
        self.assertNotIn("`push` 는 하지 않는다", SKILL)

    def test_checklist_follows(self):
        """§11 점검표도 같은 말을 한다 — 표만 남으면 거기서 옛 규칙이 산다."""
        self.assertNotIn("`push` 를 하지 않았나", SKILL)
        self.assertNotIn("위임받았음을 밝혔나", SKILL)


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


class TestRuleSourcesSayTheDefault(unittest.TestCase):
    """작업 원칙(전문)과 전역 지침(요약)이 같은 기본값을 말한다."""

    SOURCES = (("common.md", COMMON), ("CLAUDE.template.md", TEMPLATE))

    def test_ai_does_git(self):
        for name, text in self.SOURCES:
            self.assertIn("AI 가 한다", text, name)

    def test_chain_docs_wait_for_review(self):
        for name, text in self.SOURCES:
            self.assertIn("사슬 문서", text, name)
            self.assertIn("검토한 뒤", text, name)

    def test_destructive_commands_ask(self):
        """🔴 되돌릴 수 없는 명령은 기본값이 바뀌어도 사람이 본다 (결정 2)."""
        for name, text in self.SOURCES:
            self.assertIn("force push", text, name)

    def test_commit_discipline(self):
        """원격 먼저 · 검사와 커밋을 한 명령에 묶지 않는다 (결정 6) — 2026-10-23 에 두 번 물렸다."""
        for name, text in self.SOURCES:
            self.assertIn("fetch", text, name)
            self.assertIn("한 명령에 묶지 않는다", text, name)

    def test_message_form_survives(self):
        """메시지 형식은 누가 치든 남는다 — 되돌릴 지점을 찾는 수단이다."""
        for name, text in self.SOURCES:
            self.assertIn("<Scope>", text, name)

    def test_user_instruction_wins(self):
        for name, text in self.SOURCES:
            self.assertIn("사용자가 달리 지시하면", text, name)

    def test_old_rule_is_gone(self):
        self.assertNotIn("사용자가 직접", COMMON)
        self.assertNotIn("실행은 사용자", TEMPLATE)

    def test_old_exception_is_absorbed(self):
        """«예외가 하나 있다» 가 남으면 그 밖이 사람 몫으로 읽힌다."""
        for name, text in self.SOURCES:
            self.assertNotIn("예외가 하나 있다", text, name)

    def test_summary_points_to_the_full_text(self):
        """전역 지침은 요약이다 — 전문은 작업 원칙이 갖는다(SSOT)."""
        self.assertIn("WP-3.11", COMMON)


class TestOtherPlacesFollow(unittest.TestCase):
    """기본값을 다시 적던 자리 — 한 곳이라도 남으면 거기서 옛 규칙이 산다."""

    def test_codex_fragment(self):
        self.assertNotIn("커밋·푸시는 사용자가 직접", CODEX)

    def test_repo_rules(self):
        self.assertNotIn("Git 커밋·푸시는 사용자가 직접 한다", REPO_RULES)

    def test_guide(self):
        self.assertNotIn("AI 는 메시지 권고안만", GUIDE)

    def test_edition_step_comment(self):
        self.assertNotIn("커밋은 사람이다", STEP)


class TestRequirementUntouched(unittest.TestCase):
    """🔴 SR-94 는 «단위» 만 정한다 — 누가 커밋하나는 요구가 아니다."""

    def test_sr94_does_not_name_the_actor(self):
        # 🔴 정의 소제목을 찾는다 — 조각을 이어 읽으면 진입 파일의 인용이 먼저 걸린다
        syrs = "\n".join(f.read_text(encoding="utf-8") for f in helpers.syrs_files(REPO))
        i = syrs.index("#### SR-94 ")
        body = syrs[i:i + 1200]
        self.assertIn("버전 하나를 단위로", body)
        self.assertNotIn("사람이 커밋", body)


if __name__ == "__main__":
    unittest.main()
