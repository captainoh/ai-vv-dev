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

import re
import unittest
from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from gen_surface_prompt import surface_items
from surface_candidates import live_lines as _lines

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


class TestCandidateWordsAgree(unittest.TestCase):
    """후보 «재료» 도 §7 과 같은 말을 한다 (2026-08-28 · Q-160).

    🔴 물음과 규칙만 맞춰 놓으면 «기계» 가 딴말을 한다.
       §7 은 과거 서술을 「낡지 않는다」로 못 박았는데 `TIME` 이 그 낱말을 물면,
       검토자가 옳게 넘긴 줄이 계속 후보로 남아 「후보 밖」 신호가 흐려진다.
    """

    PAST = ("종전에는", "이전에는", "한때")

    def test_time_has_no_past_words(self):
        from surface_candidates import TIME
        for w in self.PAST:
            self.assertIsNone(TIME.search(w), f"과거 낱말이 후보 재료에 있다: {w}")

    def test_time_still_catches_present(self):
        """대조군 — 좁히다가 «현재» 까지 잃지 않았다."""
        from surface_candidates import TIME
        for w in ("지금", "현재", "아직", "이제", "최근", "여전히", "2026-08-28"):
            self.assertIsNotNone(TIME.search(w), w)

    def test_seed_line_is_a_candidate(self):
        """`Q-160` 을 연 실물 — 「여전히」«만»으로 후보가 되는 줄이 있다.

        🔴 「여전히 가 든 줄 중 하나라도 후보면 통과」로 쓰면 안 된다 —
           그런 줄은 `MEASURE_NUM` 같은 «다른 재료» 로도 후보가 되어
           낱말을 도로 빼도 **초록으로 남는다.** 실제로 그렇게 짰다가 안 물렸다.
           그래서 «다른 재료가 하나도 없는» 줄을 골라 그것을 본다.
        """
        from surface_candidates import (candidates, TIME, MEASURE_NUM,
                                        FRACTION, QUEUE, HEADDATE)
        # 🔴 파일마다 잰다 — SyRS 는 «진입 파일 + 조각» 이다(2026-10-22). 줄 번호는 그 파일 것이다
        only_all, hit = [], []
        for f in helpers.syrs_files(ROOT):
            t = f.read_text(encoding="utf-8")
            only = [n for n, l in _lines(t)
                    if "여전히" in l
                    and not (MEASURE_NUM.search(l) or FRACTION.search(l)
                             or QUEUE.search(l) or HEADDATE.match(l.strip()))
                    and not any(w in l for w in ("지금", "현재", "아직", "이제", "최근"))
                    and not re.search(r"20\d\d-\d\d-\d\d", l)]   # 🔴 날짜도 TIME 이 문다
            only_all += [(f.name, n) for n in only]
            hit += set(only) & set(candidates(t, "SyRS").get("C2", []))
        self.assertTrue(only_all, "실물이 사라졌다 — 문서가 바뀌었으면 이 시험을 다시 정한다")
        self.assertTrue(hit, f"「여전히」만 든 줄이 후보 밖이다: {only_all}")


if __name__ == "__main__":
    unittest.main()
