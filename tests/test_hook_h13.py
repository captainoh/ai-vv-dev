# -*- coding: utf-8 -*-
"""H13 — 작업 단위를 열고 `doc-work` 를 밟았나 (SR-248 · DD-RM-95 · IT-20).

🔴 `H7` 과 같은 «세션 · 개수» 판정이다 — «턴» · «순서» 를 쓰지 않는다.
🔴 연 단위는 «작업 폴더 · Phase 파일» 로 묶어 센다 — 문서 셋을 한꺼번에 써도 폴더 하나는 단위 하나다
   (2026-11-27 · `H7` 이 문서로 세어 헛 발화했다 · 대기열 Q-530).
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from helpers import skill_turn, tool_result_turn, user_turn, write_transcript

import harness
import session_close_notice as H

WORKS = "documents/Works/new_thing"
PHASE = "documents/Implementation/u/f/feature_task/phase_07.md"


def notice(*rels: str, cwd: str | None = None) -> dict:
    """새 문서 알림 — 실물처럼 여러 문서가 한 덩어리에 담길 수 있다."""
    text = "\n".join(f"{harness.MARK_NEW_DOC} {r} — 새 문서다. **배치와 양식을 확인하라.**" for r in rels)
    turn = tool_result_turn(text)
    if cwd:
        turn["cwd"] = cwd
    return turn


WORK = skill_turn("ai-vv-dev:doc-work")


class _Base(unittest.TestCase):

    @contextlib.contextmanager
    def transcript(self, *entries):
        with TemporaryDirectory() as td:
            yield write_transcript(Path(td), *entries)

    def stop(self, tp: Path):
        g = {"docs": [], "handoff": [], "other": []}
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            rc = H.mode_stop(g, {}, [], tp)
        return rc, buf.getvalue()


class TestUnfollowedWorkStart(_Base):

    def test_opened_without_doc_work_is_recalled(self):
        with self.transcript(user_turn(), notice(PHASE)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [PHASE])

    def test_doc_work_call_clears(self):
        with self.transcript(user_turn(), WORK, notice(PHASE)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [])

    def test_order_does_not_matter(self):
        """skill 을 먼저 부르고 단위를 연 정석을 벌하지 않는다 — 순서를 쓰지 않는다."""
        with self.transcript(user_turn(), notice(PHASE), user_turn("다음"), WORK) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [])

    def test_more_units_than_calls_leaves_the_later(self):
        p2 = PHASE.replace("07", "08")
        with self.transcript(user_turn(), WORK, notice(PHASE), notice(p2)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [p2])

    def test_folder_docs_written_together_are_one_unit(self):
        """작업 폴더의 문서 셋을 한꺼번에 써도 단위 하나 — 호출 하나로 덮인다."""
        rels = [f"{WORKS}/work_plan.md", f"{WORKS}/work_task.md", f"{WORKS}/walkthrough.md"]
        with self.transcript(user_turn(), WORK, notice(*rels)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [])
        with self.transcript(user_turn(), notice(*rels)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [WORKS])

    def test_other_skill_does_not_clear(self):
        with self.transcript(user_turn(), skill_turn("ai-vv-dev:doc-place"), notice(PHASE)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [PHASE])

    def test_written_name_is_not_a_call(self):
        """skill 이름을 «적은» 것은 호출이 아니다 — 도구 이름까지 본다."""
        said = {"type": "assistant", "message": {"role": "assistant", "content": [
            {"type": "text", "text": "ai-vv-dev:doc-work 를 부를 것이다"}]}}
        with self.transcript(user_turn(), said, notice(PHASE)) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [PHASE])

    def test_non_unit_doc_is_ignored(self):
        with self.transcript(user_turn(), notice("documents/Guide/x.md")) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [])

    def test_planned_phase_is_not_counted(self):
        """같은 세션의 계획서가 «변경 대상» 에 적은 Phase 는 그 계획 몫이다(사람 «권고대로»)."""
        with TemporaryDirectory() as td:
            cwd = Path(td)
            plan = cwd / WORKS / "work_plan.md"
            plan.parent.mkdir(parents=True)
            plan.write_text(f"| **변경 대상** | `{PHASE}` |\n", encoding="utf-8")
            (cwd / PHASE).parent.mkdir(parents=True)
            (cwd / PHASE).write_text("x", encoding="utf-8")
            tp = write_transcript(cwd, user_turn(), WORK,
                                  notice(f"{WORKS}/work_plan.md", cwd=str(cwd)), notice(PHASE, cwd=str(cwd)))
            self.assertEqual(H.unfollowed_work_start(tp), [])


class TestStop(_Base):

    def test_recalls_once_and_independent_of_h3(self):
        """문서만 고친 세션(H3 문턱 아래)에서도 돌고, 한 번 말한 뒤 되풀이하지 않는다."""
        with self.transcript(user_turn(), notice(PHASE)) as tp:
            rc, err = self.stop(tp)
            self.assertIn(harness.MARK_H13, err)
        said = tool_result_turn(f"{harness.MARK_H13} 작업 단위를 열고 `doc-work` 를 부르지 않았다 — {PHASE}")
        said["type"] = "attachment"
        with self.transcript(user_turn(), notice(PHASE), said) as tp:
            self.assertEqual(H.unfollowed_work_start(tp), [])


if __name__ == "__main__":
    unittest.main()
