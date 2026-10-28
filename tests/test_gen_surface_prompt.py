# -*- coding: utf-8 -*-
"""표면 프롬프트 생성기 (2026-08-25).

🔴 이 시험이 지키는 것은 «넣는 것» 과 «넣지 않는 것» 둘 다이다.

  넣는다     — 갈래가 `표면` 인 항목만. 문서만 봐서 답할 수 있는 것이다.
  안 넣는다  — `행위`(문서에 흔적이 없다) · `외부`(다른 파일이 필요하다) ·
               `존재`(정규식으로 옮길 수 있다 — `예정 118`).

  가드       — 없이 돌리면 검토자가 작업공간 규약을 따라 계획서를 쓰려 한다.
               실측에서 6회 중 4회가 그 자리에서 멈췄다(ADR-0021 §2.4).

  기대값     — 목록의 물음은 「제대로 했나」 꼴이라 `Yes` 의 뜻이 뒤집힌다.
               방향을 프롬프트가 명시하지 않으면 답이 반대로 온다.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from gen_surface_prompt import build, layer_items, numbered, surface_items

ROOT = Path(__file__).resolve().parent.parent


class TestBodyIsCarried(unittest.TestCase):
    """🔴 본문을 «실어» 보낸다 — 읽기 도구를 쓰지 않게 한다 (Phase 23 · 2026-09-01).

    종전에는 *「이 파일을 처음부터 끝까지 읽어라」* 라고만 했다. 그러면 검토자가
    읽기 도구를 써야 하는데 헤드리스에서 그 권한을 물을 수 없어 **자동 거부**된다.
    실측(2026-09-01) `md_to_video` 전수에서 **실호출 4 중 2** 가 그 갈래로 죽었고,
    🔴 **크기와 무관했다** — 56줄짜리가 죽고 149줄짜리가 통과했다.
    """

    SKILL = "doc-sdd"

    def _build(self, body):
        return build(ROOT, "SDD", Path("documents/SDD/x.md"), body=body)

    def test_body_is_embedded(self):
        out = self._build("첫 줄" + chr(10) + "둘째 줄")
        self.assertIn("## 본문", out)
        self.assertIn("첫 줄", out)
        self.assertIn("둘째 줄", out)

    def test_read_instruction_is_dropped(self):
        """🔴 본문을 주면서 «읽어라» 를 남기면 도구를 여전히 부른다."""
        out = self._build("x")
        self.assertNotIn("처음부터 끝까지 읽어라", out)
        self.assertIn("도구를 부르지 마라", out)

    def test_without_body_keeps_old_shape(self):
        """본문을 안 주면 종전 그대로다 — 되돌릴 길을 막지 않는다."""
        out = build(ROOT, "SDD", Path("documents/SDD/x.md"))
        self.assertIn("처음부터 끝까지 읽어라", out)
        self.assertNotIn("## 본문", out)

    def test_line_numbers_are_one_based(self):
        """`LINES` 좌표가 실제 줄 번호와 맞아야 한다."""
        out = numbered("가" + chr(10) + "나" + chr(10) + "다")
        self.assertIn("    1| 가", out)
        self.assertIn("    3| 다", out)


class TestSurfaceItems(unittest.TestCase):
    def test_only_surface_kind(self):
        for skill in ("doc-ocd", "doc-syrs", "doc-sdd"):
            items = surface_items(ROOT / "skills" / skill / "SKILL.md")
            self.assertTrue(items, f"{skill}: 표면 항목이 있어야 한다")
            for ident, scope, _text in items:
                self.assertNotEqual(ident, "없음", f"{skill}: 표면인데 ID 가 없다")
                self.assertIn(scope, ("줄", "절", "문서"))

    def test_common_items_present(self):
        """C1·C2 는 세 층 공통이다."""
        for skill in ("doc-ocd", "doc-syrs", "doc-sdd"):
            ids = {i for i, _, _ in surface_items(ROOT / "skills" / skill / "SKILL.md")}
            self.assertIn("C1", ids, skill)
            self.assertIn("C2", ids, skill)


class TestBuild(unittest.TestCase):
    def setUp(self):
        self.text = build(ROOT, "OCD", "documents/OCD/000_OCD_ai_agent_skills.md")

    def test_guard_present(self):
        self.assertIn("파일을 만들거나 고치지 않는다", self.text)

    def test_direction_stated(self):
        """「제대로 했나」 꼴이므로 방향을 밝혀야 한다."""
        self.assertIn("어긋난 곳이 있으면", self.text)

    def test_excludes_non_surface(self):
        """행위·외부 항목이 프롬프트에 들어오지 않는다."""
        self.assertNotIn("만들 조건이 실제로 섰나", self.text)     # 외부
        self.assertNotIn("등재되어 있나", self.text)               # 외부

    def test_layer_specific_items(self):
        self.assertIn("O1", self.text)
        self.assertNotIn("\nY1 ", self.text)   # SyRS 전용


class TestMrsLayer(unittest.TestCase):
    """`MRS` 는 `doc-ocd` 를 빌리되 공통 물음(`C*`)만 던진다 (체계 v8.264 · 2026-10-28)."""

    def test_only_common_items(self):
        ids = [i for i, _, _ in layer_items(ROOT, "MRS")]
        self.assertTrue(ids)
        self.assertTrue(all(i.startswith("C") for i in ids), ids)

    def test_ocd_still_gets_its_own_items(self):
        """대조군 — 거르기가 빌려 준 층(`OCD`)의 물음을 깎지 않는다."""
        ids = {i for i, _, _ in layer_items(ROOT, "OCD")}
        self.assertIn("O1", ids)
        self.assertEqual(ids, {i for i, _, _ in surface_items(ROOT / "skills" / "doc-ocd" / "SKILL.md")})

    def test_prompt_has_no_ocd_only_items(self):
        text = build(ROOT, "MRS", "documents/MRS/000_MRS_x.md")
        self.assertIn("C1", text)
        self.assertNotIn("\nO1 ", text)


if __name__ == "__main__":
    unittest.main()


def test_guard_forbids_tool_calls():
    """헤드리스에서 도구 권한을 물으면 그 자리에서 죽는다 — 2026-08-25 실측."""
    import gen_surface_prompt as g
    assert "다른 도구를 부르지 않는다" in g.GUARD


def test_format_fixes_the_order_of_evidence():
    """근거를 «몇 개» 가 아니라 «어느 것» 을 드는지 정한다 — 좌표 일치 0.43 의 원인."""
    import gen_surface_prompt as g
    assert "먼저 나오는 순서로" in g.FORMAT
    assert "최대 3개" in g.FORMAT
