# -*- coding: utf-8 -*-
"""hook `H11` — 닫은 시점에 «완료 등재가 따라왔나» (SR-47 · SDD §3.13 · 2026-08-30).

🔴 이 층이 메우는 자리는 «뺐는데 넣지 않은 것» 이다.
   `검사 W11` 은 §1 에 «남아» 있는데 닫힌 것을 잡고, `hook H8` 은 문턱이
   «`Project_Task` 를 고쳤나» 라 **등재를 안 하면 애초에 돌지 않는다.**
   둘 사이에 뚫린 자리에서 작업이 조용히 사라진다.

🔴 침묵 쪽이 더 중요하다 — 마감을 제대로 밟은 세션에서 울면 그 줄은 곧 무시된다(체계 §5.6.3).
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path

from helpers import TempRepo

import session_close_notice as H


UNIT = "documents/Works/gone/work_task.md"
PHASE = "documents/Implementation/A/B/feature_task/phase_07.md"

CLOSED = "---\ntype: work_task\nupdated: 2026-08-30\nstatus: closed\n---\n\n# 진척\n"
DRAFT = CLOSED.replace("closed", "draft")
RUNNING = "## 1. 진행 중\n\n| 작업 | 상태 | 링크 |\n|---|---|---|\n"


def _write(root: Path, rel: str, body: str) -> str:
    """저장소 안에 파일을 하나 두고 «절대경로» 를 준다 — hook 이 받는 형식이다."""
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body, encoding="utf-8")
    return str(p).replace("\\", "/")


def _task(root: Path, running: str = "", entry: str = "") -> None:
    (root / "documents").mkdir(exist_ok=True)
    (root / "documents" / "Project_Task.md").write_text(
        RUNNING + running + "\n## 3. 완료\n", encoding="utf-8")
    if entry:
        d = root / "documents" / "Project_Task" / "completed_001_030"
        d.mkdir(parents=True, exist_ok=True)
        (d / "entry_x.md").write_text(entry, encoding="utf-8")


class TestUnregisteredClosures(unittest.TestCase):

    def test_closed_but_never_registered_is_reported(self):
        """🔴 이 Phase 의 본체 — 뺐는데 넣지 않았다."""
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            _task(r.root)
            self.assertEqual(H.unregistered_closures(r.root, [p]),
                             ["Works/gone/work_task.md"])

    def test_registered_by_folder_is_silent(self):
        """`Works/` 의 경위 링크는 `walkthrough.md` 를 건다 — «폴더» 로 맞춘다."""
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            _task(r.root, entry="| **경위** | [x](../../Works/gone/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_still_in_progress_is_silent(self):
        """§1 에 «남아» 있으면 `검사 W11` 의 몫이다 — 겹쳐 울지 않는다."""
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            _task(r.root, running="| 그것 | 진행 | [x](Works/gone/work_task.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_draft_unit_is_silent(self):
        """닫지 않았으면 마감이 아니다."""
        with TempRepo() as r:
            p = _write(r.root, UNIT, DRAFT)
            _task(r.root)
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_non_closing_unit_is_silent(self):
        """닫히는 단위가 아닌 문서는 대상이 아니다."""
        with TempRepo() as r:
            p = _write(r.root, "documents/Works/gone/work_plan.md", CLOSED)
            _task(r.root)
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_phase_matches_by_file_not_folder(self):
        """🔴 Phase 는 «파일» 로 맞춘다 — 폴더로 맞추면 남의 등재를 자기 것으로 오인한다."""
        with TempRepo() as r:
            p = _write(r.root, PHASE, CLOSED.replace("work_task", "phase"))
            _task(r.root, entry="| **경위** | [x](../../Implementation/A/B/feature_task/phase_99.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]),
                             ["Implementation/A/B/feature_task/phase_07.md"])

    def test_phase_of_a_running_coordination_issue_is_silent(self):
        """🔴 2026-08-30 실오탐 — 조율형은 §1 에 «조율형 work_task» 하나만 건다.

        개별 Phase 는 걸지 않고 등재도 작업 «전체» 가 끝날 때 하므로,
        그 사이 닫힌 Phase 를 「사라졌다」로 보면 조율형마다 오탐이 쏟아진다.
        """
        with TempRepo() as r:
            body = (CLOSED.replace("work_task", "phase")
                    + "| **경위** | 조율형 [x](../../../../Works/coord/work_plan.md) |")
            p = _write(r.root, PHASE, body)
            _task(r.root, running="| 그것 | 진행 | [x](Works/coord/work_task.md) |")
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_parent_not_running_still_reports(self):
        """상위가 §1 에 «없으면» 그대로 잡는다 — 면제가 너무 넓어지지 않는다."""
        with TempRepo() as r:
            body = (CLOSED.replace("work_task", "phase")
                    + "| **경위** | 조율형 [x](../../../../Works/other/work_plan.md) |")
            p = _write(r.root, PHASE, body)
            _task(r.root, running="| 딴것 | 진행 | [x](Works/unrelated/work_task.md) |")
            self.assertEqual(H.unregistered_closures(r.root, [p]),
                             ["Implementation/A/B/feature_task/phase_07.md"])

    def test_phase_of_a_registered_coordination_issue_is_silent(self):
        """🔴 2026-09-14 실오탐 — 조율형을 «닫는 순간» 진행 중 면제가 풀린다.

        조율형 마감 항목은 walkthrough 를 걸고 Phase 는 걸지 않는다(체계 §4.8.8).
        상위가 완료 아카이브에 있으면 그 아래 닫힌 Phase 도 등재된 것이다.
        """
        with TempRepo() as r:
            body = (CLOSED.replace("work_task", "phase")
                    + "| **조율** | [x](../../../../Works/coord/work_plan.md) |")
            p = _write(r.root, PHASE, body)
            _task(r.root, entry="| **경위** | [coord](../../Works/coord/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])

    def test_other_registered_coordination_does_not_cover(self):
        """등재된 것이 «다른» 조율형이면 그대로 잡는다 — 이름으로 맞춘다."""
        with TempRepo() as r:
            body = (CLOSED.replace("work_task", "phase")
                    + "| **조율** | [x](../../../../Works/coord/work_plan.md) |")
            p = _write(r.root, PHASE, body)
            _task(r.root, entry="| **경위** | [y](../../Works/other/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]),
                             ["Implementation/A/B/feature_task/phase_07.md"])

    def test_non_works_parent_link_does_not_cover(self):
        """🔴 상위는 `Works/` 폴더로만 친다 — Feature 진입점 같은 링크로 남의 등재를 제 것으로 삼지 않는다."""
        with TempRepo() as r:
            body = (CLOSED.replace("work_task", "phase")
                    + "| **상위** | [plan](../feature_plan.md) · [B](../../B/feature_plan.md) |")
            p = _write(r.root, PHASE, body)
            _task(r.root, entry="| **경위** | [z](../../Implementation/A/B/feature_task/phase_99.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]),
                             ["Implementation/A/B/feature_task/phase_07.md"])

    def test_same_path_twice_reports_once(self):
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            _task(r.root)
            self.assertEqual(len(H.unregistered_closures(r.root, [p, p])), 1)

    def test_missing_entry_point_does_not_judge(self):
        """진입점이 없으면 판정하지 않는다 — 다른 저장소일 수 있다."""
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            self.assertEqual(H.unregistered_closures(r.root, [p]), [])


class TestNoRefire(unittest.TestCase):
    """🔴 세션 범위라 `stop_hook_active` 로는 못 막는다 — 스스로 막아야 한다."""

    def _transcript(self, root: Path, *entries: str) -> Path:
        f = root / "t.jsonl"
        f.write_text("\n".join(entries) + "\n", encoding="utf-8")
        return f

    def test_our_own_output_stops_the_refire(self):
        import json
        with TempRepo() as r:
            said = json.dumps({"type": "attachment", "content": H.H11_HEAD + " — x"},
                              ensure_ascii=False)
            t = self._transcript(r.root, said)
            self.assertTrue(H._said_before(t, H.H11_HEAD))

    def test_writing_the_marker_is_not_saying_it(self):
        """이 코드를 «편집하는» 세션에서 판정이 스스로 꺼지면 안 된다."""
        import json
        with TempRepo() as r:
            writing = json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "Edit",
                 "input": {"new_string": H.H11_HEAD}}]}}, ensure_ascii=False)
            t = self._transcript(r.root, writing)
            self.assertFalse(H._said_before(t, H.H11_HEAD))


if __name__ == "__main__":
    unittest.main()
