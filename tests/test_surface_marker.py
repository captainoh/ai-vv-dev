# -*- coding: utf-8 -*-
"""표면 표시가 «읽는 화면에 없는 글자» 로 다뤄지는가 (2026-08-25).

`<!--surface:...-->` 는 렌더에서 사라진다. Tag 닻과 같은 성질이므로
폭 계산에서 빼지 않으면 **사람이 보는 줄은 그대로인데 검사만 운다**.

🔴 반대쪽도 지킨다 — 아무 주석이나 빼지 않는다.
   `<!--tag:no_check,fixed-->` 같은 지시자는 다른 층이 읽으므로 이 규칙과 섞지 않는다.
"""

from __future__ import annotations

import unittest

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

from check_docs import strip_tags


class TestSurfaceMarkerHidden(unittest.TestCase):
    def test_surface_marker_stripped(self):
        line = "- [ ] 검증 열이 빈 요구가 없나<!--surface:Y2|표면|절-->"
        self.assertEqual(strip_tags(line), "- [ ] 검증 열이 빈 요구가 없나")

    def test_tag_anchor_still_stripped(self):
        line = "[별명]<!--r123456789012-->"
        self.assertEqual(strip_tags(line), "[별명]")

    def test_other_comment_kept(self):
        """지시자는 빼지 않는다 — 다른 층이 읽는다."""
        line = "값<!--tag:no_check,fixed-->"
        self.assertIn("tag:no_check,fixed", strip_tags(line))


if __name__ == "__main__":
    unittest.main()
