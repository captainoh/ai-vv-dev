# -*- coding: utf-8 -*-
"""hook 진입점의 최상위 예외 받기 — `H5` · `H10` · `H12` (Q-480 `B09` · 2026-11-19).

설계: 감시 설계 `020 §2` «어느 hook 이든 스스로 죽을 때는 `exit 0`» ([DD-RM-01]).

🔴 이 시험이 지키는 것.

  판정 밖에서 예외가 나도 hook 은 traceback 없이 `0` 으로 빠진다 — 작업을 멈추지 않는다([SR-27]).
  까닭은 stderr 한 줄로 남긴다 — 조용히 삼키지 않는다.
  예외가 안쪽에서 났다는 것을 보이려고 안쪽 함수 하나를 «예외를 내게» 바꿔 끼운다.
"""
from __future__ import annotations

import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

import helpers  # noqa: F401 — `hooks/` · `scripts/` 를 sys.path 에 넣는다

import check_answer as A          # hook H5
import harness
import stdin_python_guard as G    # hook H12
import surface_check_notice as N  # hook H10
import message_assert as MA  # noqa: E402 — `tests/` 는 helpers 와 같은 자리다


def _call(fn, stdin: str = "{}") -> tuple[int, str, str]:
    out, err = io.StringIO(), io.StringIO()
    with mock.patch.object(sys, "stdin", io.StringIO(stdin)), \
            mock.patch.dict("os.environ", {"AGENT_HARNESS": "claude"}), \
            redirect_stdout(out), redirect_stderr(err):
        code = fn()
    return code, out.getvalue(), err.getvalue()


class TopLevelException(unittest.TestCase):
    def _check(self, code: int, err: str, name: str | None = None) -> None:
        self.assertEqual(code, 0, "스스로 죽을 때는 0 으로 빠진다")
        self.assertNotIn("Traceback", err)
        if name:                                    # 알림을 사전으로 옮긴 hook 은 이름으로 단언한다
            self.assertIn(MA.rendered(name, error="boom"), err, "까닭 한 줄을 남긴다")
        else:
            self.assertIn("넘어간다", err, "까닭 한 줄을 남긴다")
        self.assertIn("boom", err)

    def test_h5_answer_checker(self):
        with mock.patch.object(A, "_run", side_effect=RuntimeError("boom")):
            code, _, err = _call(A.main)
        self._check(code, err)

    def test_h10_surface_hook(self):
        with mock.patch.object(N, "find_root", side_effect=RuntimeError("boom")):
            code, _, err = _call(N.main, json.dumps({"cwd": "."}))
        self._check(code, err, "H10.hook_failed")

    def test_h12_stdin_guard_after_judgement(self):
        """판정이 «막는다» 로 정한 «뒤» 의 예외는 막는다 (Q-493 · 사람 «다) 갈래별» · 2026-11-19).

        🔴 종전(Q-480)에는 `0` 으로 지나갔다 — 이미 막기로 정한 `python -` 이 돌아 셸이 멈춘다.
        """
        payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "python -"}})
        with mock.patch.object(harness, "feedback", side_effect=RuntimeError("boom")):
            code, _, err = _call(G.main, payload)
        self.assertEqual(code, 2, "막기로 정한 뒤의 예외는 막는다")
        self.assertNotIn("Traceback", err)
        self.assertTrue(MA.has_parts(err, "H12.blocked"), err)
        self.assertTrue(MA.has_parts(err, "H12.block_failed"), err)
        self.assertIn("boom", err, "까닭 한 줄을 남긴다")

    def test_h12_blocks_when_harness_cannot_load(self):
        """harness 를 못 읽어도 막는다 — 막는 꼴은 harness 없이 낸다 (Q-493)."""
        payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "python -"}})
        with mock.patch.dict(sys.modules, {"harness": None}):
            code, _, err = _call(G.main, payload)
        self.assertEqual(code, 2)
        self.assertTrue(MA.has_parts(err, "H12.blocked"), err)

    def test_h12_judgement_exception_passes(self):
        """대조군 — 판정 «중» 예외는 지나간다 (Q-493 (ㄱ) · 감시 설계 [DD-RM-70])."""
        payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "python -"}})
        with mock.patch.object(G, "judge", side_effect=RuntimeError("boom")):
            code, _, err = _call(G.main, payload)
        self.assertEqual(code, 0)
        self.assertNotIn("Traceback", err)

    def test_h12_still_blocks_when_nothing_breaks(self):
        """대조군 — 예외가 없으면 막는 동작은 그대로다."""
        payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": "python -"}})
        code, _, err = _call(G.main, payload)
        self.assertEqual(code, 2)
        self.assertIn(MA.rendered("H12.blocked", why=MA.DL.message("H12.why_stdin_dash", "ko", name="python")), err)   # 자리표시 `name` 이 rendered 의 인자와 겹친다


if __name__ == "__main__":
    unittest.main()
