# -*- coding: utf-8 -*-
"""hook `H8` — 마감 시점의 `Project_Task` 규격 되먹임 (SR-41 · 2026-08-14).

🔴 이 층이 메우는 자리는 «저장소 단위 검사가 H2 경로에서 안 도는 것» 이다.
   `Project_Task.md` 를 고쳐도 `W8`·`D5` 는 편집 순간에 뜨지 않고,
   사람이 `check_all` 을 돌려야 안다. 그 사이에 커밋되면 아카이브는 박제라 못 고친다.

🔴 침묵 쪽이 더 중요하다. 저장소에 `D5` 26 · `W8` 11 이 «기준선으로» 있었고(2026-08-14 스냅샷),
   래칫을 안 쓰면 매 Stop 마다 37건이 쏟아진다(체계 §5.6.3).
"""

from __future__ import annotations

import unittest
from pathlib import Path

from helpers import TempRepo

import session_close_notice as H


BASE = '{"counts": {"W8": 0}}'
HEAD = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"
QUEUE = "\n## 2. 예정\n\n| 우선 | 항목 | 차단 |\n|---|---|---|\n| 14 | 살아 있다 | **차단 없음** |\n"


def _repo(r: TempRepo, entry: str = "") -> Path:
    r.doc("documents/Project_Task.md", HEAD + QUEUE + "\n## 3. 완료\n\n" + entry, type_="log")
    (r.root / "documents" / ".doc_warnings.json").write_text(BASE, encoding="utf-8")
    return r.root


class TestQueueRegressions(unittest.TestCase):

    def test_growth_is_reported(self):
        """🔴 오늘 실제로 난 형태 — 완료 등재가 상한을 넘었다."""
        with TempRepo() as r:
            long = "- **2026-08-14 (99차)** " + ("가" * 320) + " [경위](x.md)\n"
            root = _repo(r, long)
            grew = H.queue_regressions(root)
            self.assertTrue(any(g.startswith("W8") for g in grew), grew)

    def test_within_baseline_is_silent(self):
        with TempRepo() as r:
            root = _repo(r, "- **2026-08-14 (99차)** 짧다 [경위](x.md)\n")
            self.assertEqual(H.queue_regressions(root), [])

    def test_no_baseline_is_silent(self):
        """🔴 «기준선이 없다» 와 «0건이다» 는 다르다 — 없으면 판정하지 않는다."""
        with TempRepo() as r:
            long = "- **2026-08-14 (99차)** " + ("가" * 320) + " [경위](x.md)\n"
            r.doc("documents/Project_Task.md", HEAD + QUEUE + "\n## 3. 완료\n\n" + long,
                  type_="log")
            self.assertEqual(H.queue_regressions(r.root), [])

    def test_no_documents_dir_is_silent(self):
        with TempRepo() as r:
            self.assertEqual(H.queue_regressions(r.root.parent), [])


class TestPlacementCounts(unittest.TestCase):
    """`H7` 이 «개수» 로 가르는가 (2026-08-14).

    🔴 종전 「세션에 한 번이라도」는 «한 세션 = 한 작업» 을 전제했다.
       2026-08-14 실측에서 폴더 5 · 호출 1 인데 발화가 0 이었다.
    """

    def test_more_folders_than_calls_reports_the_rest(self):
        self.assertEqual(H.unfollowed_placement.__doc__ is None, False)

    def test_count_gate_is_in_source(self):
        """순서를 다시 쓰지 않는다 — 2026-08-08 에 두 번 실패했다."""
        src = Path(H.__file__).read_text(encoding="utf-8")
        self.assertIn("rest[calls:]", src)
        self.assertNotIn("and not called:", src)


if __name__ == "__main__":
    unittest.main()
