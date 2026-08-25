# -*- coding: utf-8 -*-
"""표면 후보 규칙 — 4단이 실물로 잡은 결함 둘을 지킨다 (2026-08-25).

🔴 이 시험이 지키는 것은 «넓힌 것» 과 «뒤집은 것» 이다.

  C1  하위층 혼입 — 4단에서 `검사 L2` 인용(L112)을 후보가 못 봤다.
      정규식이 `SR-`·`DD-`·`IT-` 만 보고 «검사 코드» 를 빼먹었기 때문이다.
      좁히면 조용히 놓치고, 넓히면 남의 층까지 잡는다 — 둘 다 지킨다.

  O3  역할 배치 — 물음이 *"역할 절 «밖» 에 있나"* 인데 후보를 «안» 으로 줬다.
      논리가 뒤집혀 있어서 진짜 발견(시나리오 절의 역할 표)이 「후보 밖」으로 떨어졌다.

두 결함 다 «실물을 열어» 찾았다. 규칙만 짜고 수치를 안 봤으면 넷 다 남았다
(1단 둘 · 3단 둘 · 4단 둘 — 여섯 번 같은 모양이었다).
"""

from __future__ import annotations

import unittest

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from surface_candidates import candidates, sections, live_lines


DOC = """---
type: ocd
updated: 2026-08-25
---

# 시험용 문서

| 항목 | 내용 |
|------|------|
| **상위** | 없다 |

## 1. 사용자 역할

| 무엇을 정하나 | 누가 |
|---|---|
| 정책 | 사람 |

## 2. 운용 시나리오

### OC-0001 · 무언가

1. 사람이 한다
2. 지금은 그렇게 돈다

| 무엇을 할 것인가 | 사람 |
|---|---|
| 우선순위 | 사람 |

전제는 [체계 §4.9] · `검사 L2` 가 지킨다.
요구는 [SR-28] 이 갖는다.

## 변경이력

- **2026-08-01** — 지금은 이렇게 되어 있다.
"""


class TestLiveLines(unittest.TestCase):
    def test_frontmatter_excluded(self):
        """frontmatter 는 본문이 아니다 — 1단에서 `updated:` 가 후보로 잡혔다."""
        nums = [n for n, _ in live_lines(DOC)]
        self.assertNotIn(3, nums)          # updated: 줄

    def test_changelog_excluded(self):
        """변경이력의 날짜는 그때의 사실이라 위반이 아니다."""
        text = {n: l for n, l in live_lines(DOC)}
        self.assertFalse(any("2026-08-01" in l for l in text.values()))


class TestC1Widened(unittest.TestCase):
    """C1 — 검사 코드도 하위층 식별자다."""

    def test_catches_check_code(self):
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        hit = [n for n in c["C1"] if "검사 L2" in text[n]]
        self.assertTrue(hit, "`검사 L2` 인용을 C1 후보가 잡아야 한다")

    def test_still_catches_sr_id(self):
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        self.assertTrue([n for n in c["C1"] if "SR-28" in text[n]])

    def test_does_not_catch_own_layer(self):
        """SyRS 에서 `SR-` 은 자기 층이라 하위층 혼입이 아니다."""
        c = candidates(DOC.replace("type: ocd", "type: syrs"), "SyRS")
        text = {n: l for n, l in live_lines(DOC)}
        self.assertFalse([n for n in c["C1"] if "SR-28" in text.get(n, "")])


class TestO3Inverted(unittest.TestCase):
    """O3 — 물음이 「밖」이면 후보도 「밖」이어야 한다."""

    def test_candidate_is_outside_role_section(self):
        c = candidates(DOC, "OCD")
        sec = sections(DOC)
        lo, hi = next(v for k, v in sec.items() if "사용자 역할" in k)
        inside = [n for n in c["O3"] if lo <= n <= hi]
        self.assertFalse(inside, "역할 절 «안» 은 O3 후보가 아니다")

    def test_catches_role_table_in_scenario(self):
        """4단의 진짜 발견 — 시나리오 절 안의 역할 표."""
        c = candidates(DOC, "OCD")
        text = {n: l for n, l in live_lines(DOC)}
        hit = [n for n in c["O3"] if "무엇을 할 것인가" in text[n]]
        self.assertTrue(hit, "시나리오 절의 역할 표를 O3 후보가 잡아야 한다")


if __name__ == "__main__":
    unittest.main()
