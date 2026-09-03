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
    """`H4` — «활성 파일을 썼나» 로 가른다 (v8.169).

    🔴 근거가 «파일명 날짜» 에서 «어느 파일인가» 로 바뀌었다 — 활성 이름이
       `session_handoff.md` 로 고정돼 날짜가 사라졌다.
    🔴 «새로 썼나»/«고쳤나» 구별은 «잃었다» — 그 몫은 `hook H1` 의 나이 환기와
       요구 SR-48·`검사 W15` 가 받는다. 아래 시험이 그 손실을 박제한다.
    """

    ACTIVE = "documents/session_handoff/session_handoff.md"
    DONE = "documents/session_handoff/done/2026-07-14_topic.md"

    def test_active_file_counts(self):
        self.assertTrue(H4.handoff_is_new([self.ACTIVE], TODAY))

    def test_done_move_alone_is_not_new(self):
        """🔴 옛것을 치우기만 한 것은 «쓴 것» 이 아니다."""
        self.assertFalse(H4.handoff_is_new([self.DONE], TODAY))

    def test_close_then_write_counts(self):
        """제대로 닫고 새로 쓴 형태 — 둘 다 편집된다."""
        self.assertTrue(H4.handoff_is_new([self.DONE, self.ACTIVE], TODAY))

    def test_other_docs_are_not_handoff(self):
        self.assertFalse(H4.handoff_is_new(["documents/Project_Task.md"], TODAY))

    def test_backslash_path(self):
        """🔴 Windows 경로도 같은 판정이어야 한다."""
        win = self.ACTIVE.replace("/", chr(92))
        self.assertTrue(H4.handoff_is_new([win], TODAY))

    def test_editing_is_indistinguishable_from_writing(self):
        """🔴 «잃은 것» 을 박제한다 — 이 시험이 깨지면 구별이 돌아온 것이다."""
        first = H4.handoff_is_new([self.ACTIVE], TODAY)
        again = H4.handoff_is_new([self.ACTIVE], OLD)
        self.assertEqual(first, again)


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
