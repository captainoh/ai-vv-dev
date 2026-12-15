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
    (root / "documents").mkdir(parents=True, exist_ok=True)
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


MOD_UNIT = "backend/documents/Works/x/work_task.md"
MOD_PHASE = "backend/documents/Implementation/F/feature_task/phase_01.md"
PHASE_CLOSED = CLOSED.replace("work_task", "phase")


def _absorbed(r: TempRepo, module_task: bool = True) -> Path:
    """맨 위(`.git` 폴더) + 흡수한 module `backend/documents/` — 판정 루트를 준다(hook 이 고르는 그대로)."""
    (r.root / ".git").mkdir()
    _task(r.root)
    if module_task:
        _task(r.root / "backend")
        return r.root / "backend"
    (r.root / "backend" / "documents").mkdir(parents=True)
    return r.root


def _entry_at(root: Path, line: str) -> None:
    d = root / "documents" / "Project_Task" / "completed_001_030"
    d.mkdir(parents=True, exist_ok=True)
    (d / "entry_y.md").write_text(line, encoding="utf-8")


class TestAbsorbedModule(unittest.TestCase):
    """흡수한 module 의 닫힘 — 품은 상위가 정본이다 (SR-272 · DD-RM-106 · IT-14)."""

    # ── module 에 제 Project_Task 가 있을 때 ──────────────────────────
    def test_top_in_progress_silences(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _task(r.root, running="| 일 | 진행 | [x](../backend/documents/Works/x/work_task.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    def test_top_registered_silences(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _entry_at(r.root, "| **경위** | [x](../../../backend/documents/Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    def test_neither_place_reports(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            self.assertEqual(H.unregistered_closures(root, [p]), ["Works/x/work_task.md"])

    def test_module_own_records_still_silence(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _task(root, running="| 일 | 진행 | [x](Works/x/work_task.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])
            _task(root, entry="| **경위** | [x](../../Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    # ── 같은 이름 두 방향 ────────────────────────────────────────────
    def test_top_same_name_does_not_cover_module(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _task(r.root, running="| 일 | 진행 | [x](Works/x/work_task.md) |\n")
            _entry_at(r.root, "| **경위** | [x](../../Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), ["Works/x/work_task.md"])

    def test_module_link_does_not_cover_top_same_name(self):
        with TempRepo() as r:
            _absorbed(r)
            p = _write(r.root, "documents/Works/x/work_task.md", CLOSED)
            _task(r.root, running="| 일 | 진행 | [x](../backend/documents/Works/x/work_task.md) |\n")
            _entry_at(r.root, "| **경위** | [x](../../../backend/documents/Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(r.root, [p]), ["Works/x/work_task.md"])

    # ── module 에 제 Project_Task 가 없을 때(흡수 상태 (2)) ─────────
    def test_no_module_task_top_same_name_reports(self):
        with TempRepo() as r:
            root = _absorbed(r, module_task=False)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _entry_at(r.root, "| **경위** | [x](../../Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [MOD_UNIT])

    def test_no_module_task_module_folder_registered_silences(self):
        with TempRepo() as r:
            root = _absorbed(r, module_task=False)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _entry_at(r.root, "| **경위** | [x](../../../backend/documents/Works/x/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    # ── 상위 조건 ───────────────────────────────────────────────────
    def _feature(self, r: TempRepo, head: str) -> str:
        _write(r.root, "backend/documents/Implementation/F/feature_task.md", "# F\n")
        return _write(r.root, MOD_PHASE, PHASE_CLOSED + head)

    def test_one_level_feature_in_progress_silences(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **상위** | [F](../feature_plan.md) |\n")
            _task(r.root, running="| 일 | 진행 | [F](../backend/documents/Implementation/F/feature_task.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    def test_other_phase_of_same_feature_registered_does_not_silence(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **상위** | [F](../feature_plan.md) |\n")
            _entry_at(r.root, "| **경위** | [p](../../../backend/documents/Implementation/F/feature_task/phase_02.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]),
                             ["Implementation/F/feature_task/phase_01.md"])

    def test_registered_coordination_silences(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **조율** | [c](../../../Works/coord/work_plan.md) |\n")
            _entry_at(r.root, "| **경위** | [c](../../../backend/documents/Works/coord/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    def test_same_name_coordination_at_top_reports(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **조율** | [c](../../../Works/coord/work_plan.md) |\n")
            _entry_at(r.root, "| **경위** | [c](../../Works/coord/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]),
                             ["Implementation/F/feature_task/phase_01.md"])

    def test_coordination_in_progress_silences(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **조율** | [c](../../../Works/coord/work_plan.md) |\n")
            _task(r.root, running="| 일 | 진행 | [c](../backend/documents/Works/coord/work_task.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    def test_readme_and_task_links_are_not_parents(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = self._feature(r, "| **상위** | [r](../../../Works/README.md) · [t](../../../Project_Task.md) |\n")
            _task(r.root, running="| 일 | 진행 | [o](../backend/documents/Works/other/work_task.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]),
                             ["Implementation/F/feature_task/phase_01.md"])

    def test_other_document_of_same_folder_does_not_silence(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _task(r.root, running="| 일 | 진행 | [x](../backend/documents/Works/x/work_plan.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), ["Works/x/work_task.md"])

    # ── git 경계 ────────────────────────────────────────────────────
    def test_module_with_own_git_ignores_top(self):
        for make in (lambda q: q.mkdir(), lambda q: q.write_text("gitdir: x\n", encoding="utf-8")):
            with TempRepo() as r:
                root = _absorbed(r)
                make(root / ".git")
                p = _write(r.root, MOD_UNIT, CLOSED)
                _entry_at(r.root, "| **경위** | [x](../../../backend/documents/Works/x/walkthrough.md) |\n")
                self.assertEqual(H.unregistered_closures(root, [p]), ["Works/x/work_task.md"])

    # ── 경로 꼴 ─────────────────────────────────────────────────────
    def test_relative_path_from_module_cwd(self):
        import os
        with TempRepo() as r:
            root = _absorbed(r)
            _write(r.root, MOD_UNIT, CLOSED)
            _entry_at(r.root, "| **경위** | [x](../../../backend/documents/Works/x/walkthrough.md) |\n")
            old = os.getcwd()
            try:
                os.chdir(root)
                self.assertEqual(H.unregistered_closures(root, ["documents/Works/x/work_task.md"]), [])
            finally:
                os.chdir(old)

    @unittest.skipUnless(__import__("sys").platform in ("win32", "darwin"), "대소문자를 구별하지 않는 파일 시스템만")
    def test_case_differences_judge_the_same(self):
        with TempRepo() as r:
            root = _absorbed(r)
            p = _write(r.root, MOD_UNIT, CLOSED)
            _entry_at(r.root, "| **경위** | [x](../../../BACKEND/documents/Works/X/walkthrough.md) |\n")
            self.assertEqual(H.unregistered_closures(root, [p]), [])

    # ── 지름길 ──────────────────────────────────────────────────────
    def test_no_absorption_never_resolves(self):
        from unittest import mock
        with TempRepo() as r:
            p = _write(r.root, UNIT, CLOSED)
            _task(r.root, running="| 일 | 진행 | [o](Works/other/work_task.md) |\n")
            with mock.patch.object(H.ER, "norm", side_effect=AssertionError("norm")):
                self.assertEqual(H.unregistered_closures(r.root, [p]), ["Works/gone/work_task.md"])


if __name__ == "__main__":
    unittest.main()
