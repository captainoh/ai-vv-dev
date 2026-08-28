# -*- coding: utf-8 -*-
"""표면 항목 `C2` 의 물음과 §7 의 «가르는 기준» 이 어긋나지 않는다 (2026-08-28 · Q-159).

🔴 이 시험이 막는 것은 «한쪽만 고치는 것» 이다.
   물음은 `SKILL.md` 의 점검 목록에 있고 그 근거는 같은 파일 §7 에 있다.
   한쪽만 고치면 검토자가 규칙보다 앞서거나 뒤처지는데, **아무 검사도 울지 않는다.**

🔴 종전 물음이 «판별력» 을 잃은 경위가 근거다.
   *「시간이 지나면 낡는 내용이 남지 않았나」* 는 로그 80회차·전수 3판에서
   **한 번도 「아니오」를 내지 않았다**(실측: `Analysis/surface_c2_target.md`).
   이 저장소가 그렇게 쓰기로 정했기 때문이다 — 물음이 규약과 어긋나 있었다.

세는 규칙은 `documents/Works/surface_c2_target/count_c2_target.py` 가 갖는다.
"""

from __future__ import annotations

import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from gen_surface_prompt import surface_items

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ("doc-ocd", "doc-syrs", "doc-sdd")
CRITERION = "가르는 것은 «언제인지를 밝혔나» 다"
CLOSER = "밝히는 것이 지우는 것보다 싸다"


def _criterion_block(skill: str) -> str:
    """기준 문장부터 그 구획의 «닫는 줄» 까지.

    🔴 `body.index(CRITERION):` 로 «뒤 전부» 를 보면 안 된다 —
       「낡지 않는다」 같은 낱말이 파일 다른 곳에 있어 **조건이 저절로 찬다.**
       실제로 그렇게 짰다가 판정 하나를 지워도 통과했다(2026-08-28).
    """
    body = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
    i = body.index(CRITERION)
    j = body.index(CLOSER, i)
    return body[i:j]


def _c2(skill: str) -> str:
    for ident, _scope, text in surface_items(ROOT / "skills" / skill / "SKILL.md"):
        if ident == "C2":
            return text
    raise AssertionError(f"{skill}: C2 가 없다")


class TestC2Wording(unittest.TestCase):
    def test_same_across_layers(self):
        """세 층의 `C2` 물음이 «글자까지» 같다."""
        texts = {s: _c2(s) for s in SKILLS}
        self.assertEqual(len(set(texts.values())), 1, texts)

    def test_asks_for_the_time_marker(self):
        """물음이 «언제» 를 묻는다 — 「낡을 것이 있나」로 되돌아가지 않는다."""
        text = _c2("doc-ocd")
        self.assertIn("언제", text)
        self.assertNotIn("시간이 지나면 낡는 내용", text)


class TestSectionSevenAgrees(unittest.TestCase):
    def test_criterion_present_in_every_skill(self):
        """§7 이 «같은» 기준을 말한다 — 물음만 고치면 규칙과 갈라진다."""
        for skill in SKILLS:
            body = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(CRITERION, body, skill)

    def test_criterion_names_the_three_cases(self):
        """세 «경우» 가 다 있다 — 하나가 빠지면 다시 가를 수 없다.

        🔴 판정 낱말(「낡지 않는다」)로 세지 «않는다» — 두 행에 함께 나와
           하나를 지워도 조건이 찬다. 실제로 그렇게 짰다가 안 물렸다(2026-08-28).
           **왼쪽 칸**, 곧 «어떤 경우인가» 로 센다.
        """
        for skill in SKILLS:
            block = _criterion_block(skill)
            self.assertIn("밝혔다", block, skill)                    # 시점을 적었다
            self.assertIn("**현재**를 말하는데 안 밝혔다", block, skill)
            self.assertIn("**과거**를 말한다", block, skill)

    def test_block_is_bounded(self):
        """구획이 파일 끝까지 번지지 않는다 — 넓으면 저절로 통과한다."""
        for skill in SKILLS:
            self.assertLess(len(_criterion_block(skill)), 900, skill)


if __name__ == "__main__":
    unittest.main()
