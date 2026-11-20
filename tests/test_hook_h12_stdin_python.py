# -*- coding: utf-8 -*-
"""hook H12 — 표준 입력으로 python 에 코드를 넘기는 셸 명령을 돌기 전에 막는가 — 시험 IT-40 · 설계 DD-RM-70 · 요구 SR-196.

판정 함수(`judge`)를 표본으로 재고, 같은 표본을 `Bash` · `PowerShell` 도구 입력으로 꾸민 합성 입력으로
hook 을 «프로세스로» 부른다 — 표지 있는 폴더 · 없는 폴더 · 하위 에이전트 표지를 단 입력에서 답이 같아야 한다.

🔴 판정 중 예외면 막지 않는다 — 깨진 입력에서 종료 0 · 출력 0 바이트.
🔴 `bash -c "python -"` 은 놓침으로 받는다(설계 §3.16) — 지나가는 쪽 표본에 둔다.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import REPO

sys.path.insert(0, str(REPO / "hooks"))
import stdin_python_guard as G  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402

HOOK = REPO / "hooks" / "stdin_python_guard.py"

BLOCK = [
    "python -",
    "python -I -",
    "python -X utf8 -",
    "python3 -",
    "py -3 -",
    "python",
    "python - <<'EOF'\nprint(1)\nEOF",
    "python <<'EOF'\nprint(1)\nEOF",
    "python 2>&1 <<EOF\nprint(1)\nEOF",
    "python < a.py",
    "cat a.txt | python",
    "conda run -n env python -",
    "VAR=1 python -",
    "env X=1 python -",
    "cd x && python -",
    ".venv/Scripts/python.exe -",
    'python <<< "print(1)"',
    "@'\nprint(1)\n'@ | python -",
    # 2026-11-12 실측에서 드러난 꼴 — 낱자 따옴표 · 중첩 큰따옴표 뒤의 조각
    "cut -d\\' -f4 f; python -",
    'echo "x $(git -C "$A" status)"; python -X utf8 - <<\'PY\'\nPY',
]

PASS = [
    'python -c "print(1)"',
    "python -m pytest -q",
    "python s.py",
    "python -I s.py",
    "python --version",
    "which python",
    'git commit -m "python - 금지"',
    'grep "python -" f.md',
    "cat > f.md <<'EOF'\npython -\nEOF",
    'bash -c "python -"',                        # 놓침으로 받는다
    "python -X utf8 s.py",
    "python s.py 2>&1 | tail -3",
    "py -3.11 s.py",
    "Get-Command python",
    # 2026-11-12 실측 거짓 막힘 — PowerShell 변수 대입
    "$py='C:\\x\\python.exe'; & $py s.py",
]


class JudgeTest(unittest.TestCase):
    def test_block_samples(self) -> None:
        for cmd in BLOCK:
            with self.subTest(cmd=cmd):
                self.assertTrue(G.judge(cmd), cmd)

    def test_pass_samples(self) -> None:
        for cmd in PASS:
            with self.subTest(cmd=cmd):
                self.assertIsNone(G.judge(cmd), cmd)


class HookProcessTest(unittest.TestCase):
    """실제 harness 가 부르는 꼴 — 표준 입력에 JSON 을 넣고 종료 코드와 출력을 본다."""

    def _run(self, cwd: Path, payload: object) -> subprocess.CompletedProcess:
        env = dict(os.environ, AGENT_HARNESS="claude", PYTHONIOENCODING="utf-8")
        data = payload if isinstance(payload, str) else json.dumps(payload)
        return subprocess.run([sys.executable, str(HOOK)], input=data, capture_output=True,
                              text=True, encoding="utf-8", cwd=str(cwd), env=env, timeout=30)

    def _payload(self, tool: str, cmd: str, cwd: Path, agent: bool) -> dict:
        p = {"hook_event_name": "PreToolUse", "tool_name": tool,
             "tool_input": {"command": cmd}, "cwd": str(cwd)}
        if agent:
            p.update(agent_id="a-test", agent_type="general-purpose")
        return p

    def test_same_answer_everywhere(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            marked, bare = base / "marked", base / "bare"
            marked.mkdir()
            bare.mkdir()
            (marked / ".doccheck.json").write_text("{}\n", encoding="utf-8")
            before = {str(p) for p in base.rglob("*")}
            for where in (marked, bare):
                for tool in ("Bash", "PowerShell"):
                    for agent in (False, True):
                        for cmd in BLOCK:
                            with self.subTest(where=where.name, tool=tool, agent=agent, cmd=cmd):
                                r = self._run(where, self._payload(tool, cmd, where, agent))
                                self.assertEqual(r.returncode, 2)
                                self.assertTrue(MA.has_parts(r.stderr, "H12.blocked"), r.stderr)
                        for cmd in PASS:
                            with self.subTest(where=where.name, tool=tool, agent=agent, cmd=cmd):
                                r = self._run(where, self._payload(tool, cmd, where, agent))
                                self.assertEqual(r.returncode, 0)
                                self.assertEqual(r.stdout, "")
                                self.assertEqual(r.stderr, "")
            self.assertEqual({str(p) for p in base.rglob("*")}, before)   # 파일을 만들지 않는다

    def test_other_tools_silent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            r = self._run(Path(td), {"tool_name": "Write", "tool_input": {"command": "python -"}})
            self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))

    def test_broken_input_does_not_block(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            for data in ("{not json", json.dumps({"tool_name": "Bash", "tool_input": None})):
                with self.subTest(data=data):
                    r = self._run(Path(td), data)
                    self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))


if __name__ == "__main__":
    unittest.main()
