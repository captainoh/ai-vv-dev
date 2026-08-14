# -*- coding: utf-8 -*-
"""hook `H1`·`H4` — handoff 의 «새로 썼나» 와 «오래됐나» (체계 §1.4 v8.47 · 2026-08-14).

🔴 두 층이 같은 결함의 앞뒤다.
   `H4` 는 종료 시점에 «어제 파일을 고친 것» 을 「이미 썼다」로 삼켰고,
   `H1` 은 시작 시점에 «자기 프로젝트 것만» 판정하게 해 남의 것을 영영 열지 않았다.
   그 둘이 겹쳐 한 파일이 완료와 진행 중을 함께 안은 채 닫히지 못했다.

🔴 `H1` 쪽은 «침묵» 이 더 중요하다. 이 hook 의 유일한 근거가
   *"판정하지 않아 오탐이 원리적으로 불가능하다"* 이므로,
   나이를 «덧붙이는» 것이 판정으로 넘어가면 그 근거가 사라진다.
"""

from __future__ import annotations

import unittest
from datetime import date, timedelta

import helpers  # noqa: F401 — hooks/ 를 sys.path 에 넣는다. 아래 import 보다 «먼저» 와야 한다

import session_close_notice as H4
import session_handoff_notice as H1


TODAY = "2026-08-14"
OLD = "2026-07-14"


class TestHandoffIsNew(unittest.TestCase):
    """`H4` — 파일명 날짜로 «새로 썼나» 를 가른다."""

    def test_new_file_today(self):
        paths = [f"session_handoff/{TODAY}_ai-agent-skills_topic.md"]
        self.assertTrue(H4.handoff_is_new(paths, TODAY))

    def test_yesterday_file_edited_is_not_new(self):
        """🔴 오늘 실제로 난 형태 — 어제 파일을 고쳐 놓고 「썼다」로 넘어갔다."""
        paths = [f"session_handoff/{OLD}_ai-agent-skills_topic.md"]
        self.assertFalse(H4.handoff_is_new(paths, TODAY))

    def test_mixed_counts_as_new(self):
        """하나라도 오늘 것이면 새로 쓴 것이다 — 갱신은 그것대로 정상이다."""
        paths = [
            f"session_handoff/{OLD}_a_x.md",
            f"session_handoff/{TODAY}_b_y.md",
        ]
        self.assertTrue(H4.handoff_is_new(paths, TODAY))

    def test_no_date_prefix_is_not_new(self):
        """규격 밖 이름은 «새것으로 치지 않는다» — 모르면 알리는 쪽이 안전하다."""
        paths = ["session_handoff/notes.md"]
        self.assertFalse(H4.handoff_is_new(paths, TODAY))


class TestAgeDays(unittest.TestCase):
    """`H1` — 활성 파일이 며칠 됐나."""

    def setUp(self):
        self.today = date(2026, 8, 14)

    def test_updated_wins_over_filename(self):
        n = H1.age_days({"updated": "2026-08-13"}, f"{OLD}_a_x.md", self.today)
        self.assertEqual(n, 1)

    def test_falls_back_to_filename(self):
        n = H1.age_days({}, f"{OLD}_a_x.md", self.today)
        self.assertEqual(n, 31)

    def test_unreadable_is_none(self):
        """🔴 모르면 «아무 말도 하지 않는다» — 추측이 판정이 되면 안 된다."""
        self.assertIsNone(H1.age_days({}, "notes.md", self.today))

    def test_impossible_date_is_none(self):
        self.assertIsNone(H1.age_days({"updated": "2026-13-45"}, "notes.md", self.today))

    def test_threshold_boundary(self):
        """문턱 그 날은 «넘은 것» 으로 센다 — 경계를 시험이 못 박는다."""
        d = (self.today - timedelta(days=H1.STALE_DAYS)).isoformat()
        self.assertEqual(H1.age_days({"updated": d}, "x.md", self.today), H1.STALE_DAYS)


if __name__ == "__main__":
    unittest.main()
