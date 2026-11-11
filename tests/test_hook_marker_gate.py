# -*- coding: utf-8 -*-
"""hook 전부가 문서 체계 밖에서 침묵하는가 — 시험 IT-36 · 설계 DD-RM-68 · 요구 SR-194.

표지(`.doccheck.json`)가 없는 임시 폴더에 **일부러** 울 거리를 둔다 —
`documents/SDD/` 아래 미커밋 사슬 문서 · 규격을 어긴 문서 · 문서 아닌 파일의 편집.
표지가 없으면 hook 마다 «종료 0 · 출력 0 바이트 · 새 파일 0» 이어야 하고,
대조로 같은 폴더에 표지를 두면 `H2` · `H3` · `H10` 이 다시 운다 — 문턱이 «늘 침묵» 이 아님을 보인다.

🔴 hook 을 «프로세스로» 부른다 — 실제 harness 가 부르는 꼴이다. 함수로 부르면 진입부의 문턱을 건너뛴다.
🔴 부모 폴더도 본다 — 답변 측정 기록은 «루트의 부모» 에 쌓이던 자리다(2026-11-11 · 작업공간 위 폴더에 생겨 있었다).
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from helpers import REPO, edit_turn, user_turn, write_transcript

HAS_GIT = shutil.which("git") is not None

SDD_BODY = "# 설계\n\n새 줄 하나.\n"            # frontmatter 가 없다 — 체계 안이면 `H2` 가 `F1` 로 운다


def _snapshot(base: Path) -> set[str]:
    """`base` 아래 전부 — 부모까지 보려고 한 단계 위에서 찍는다."""
    return {str(p.relative_to(base)) for p in base.rglob("*")}


class _Workspace:
    """`base/proj` — `base` 가 부모 자리다. 다른 프로세스가 끼어들지 않게 자기 임시 폴더를 쓴다."""

    def __init__(self, marked: bool) -> None:
        self._td = tempfile.TemporaryDirectory()
        self.base = Path(self._td.name)
        self.proj = self.base / "proj"
        (self.proj / "documents" / "SDD").mkdir(parents=True)
        (self.proj / "documents" / "SDD" / "000_SDD_x.md").write_text(SDD_BODY, encoding="utf-8")
        (self.proj / "src").mkdir()
        (self.proj / "src" / "app.py").write_text("x = 1\n", encoding="utf-8")
        if HAS_GIT:
            subprocess.run(["git", "init", "-q", str(self.proj)], check=True)
            # 🔴 올려 둔다 — 안 올린 폴더는 `git status` 에 폴더 한 줄로만 나와 사슬 문서가 안 보인다
            subprocess.run(["git", "-C", str(self.proj), "add", "documents"], check=True)
        if marked:
            (self.proj / ".doccheck.json").write_text("{}\n", encoding="utf-8")
        # 🔴 기록의 경로는 «상대» 로 둔다 — `H3` 는 시스템 임시 폴더 아래 경로를 작업 산출물이 아니라고 센다
        self.tp = write_transcript(self.base, user_turn(),
                                   edit_turn("src/app.py", "documents/SDD/000_SDD_x.md"))

    def close(self) -> None:
        self._td.cleanup()

    def run(self, script: str, payload: dict, *args: str) -> subprocess.CompletedProcess:
        env = dict(os.environ)
        env["CLAUDE_PROJECT_DIR"] = str(self.proj)
        return subprocess.run([sys.executable, str(REPO / script), *args],
                              input=json.dumps(payload), capture_output=True, text=True,
                              encoding="utf-8", cwd=str(self.proj), env=env, timeout=120)


def _hooks(ws: _Workspace) -> list[tuple[str, str, dict, tuple]]:
    """(이름, 스크립트, 입력, 인자) — `hooks/hooks.json` 의 선언과 같은 부름이다."""
    md = str(ws.proj / "documents" / "SDD" / "000_SDD_x.md")
    stop = {"hook_event_name": "Stop", "transcript_path": str(ws.tp), "cwd": str(ws.proj)}
    return [
        ("H1", "hooks/session_handoff_notice.py",
         {"hook_event_name": "SessionStart", "source": "startup", "cwd": str(ws.proj)}, ()),
        ("H2", "hooks/doc_check_notice.py",
         {"hook_event_name": "PostToolUse", "tool_name": "Edit", "tool_input": {"file_path": md},
          "transcript_path": str(ws.tp), "cwd": str(ws.proj)}, ()),
        ("H3", "hooks/session_close_notice.py", stop, ("--mode", "stop")),
        ("H4", "hooks/session_close_notice.py",
         {**stop, "hook_event_name": "SessionEnd"}, ("--mode", "end")),
        ("H5", "scripts/check_answer.py", stop,
         ("--quiet", "--root", str(ws.proj), "--log", str(ws.base / ".answer_metrics.jsonl"))),
        ("H10", "hooks/surface_check_notice.py", stop, ()),
    ]


@unittest.skipUnless(HAS_GIT, "git 이 없다")
class TestOutsideIsSilent(unittest.TestCase):
    """표지가 없으면 hook 마다 종료 0 · 출력 0 바이트 · 새 파일 0."""

    def test_every_hook_is_silent_without_the_marker(self):
        ws = _Workspace(marked=False)
        try:
            for name, script, payload, args in _hooks(ws):
                with self.subTest(hook=name):
                    before = _snapshot(ws.base)
                    r = ws.run(script, payload, *args)
                    self.assertEqual(r.returncode, 0, r.stderr)
                    self.assertEqual(r.stdout, "", f"{name} 의 표준 출력")
                    self.assertEqual(r.stderr, "", f"{name} 의 오류 출력")
                    self.assertEqual(_snapshot(ws.base) - before, set(), f"{name} 가 파일을 남겼다")
        finally:
            ws.close()


@unittest.skipUnless(HAS_GIT, "git 이 없다")
class TestInsideStillSpeaks(unittest.TestCase):
    """대조 — 같은 자리에 표지를 두면 다시 운다. 문턱이 «늘 침묵» 이 되지 않았다."""

    def setUp(self):
        self.ws = _Workspace(marked=True)
        self.hooks = {name: (script, payload, args) for name, script, payload, args in _hooks(self.ws)}

    def tearDown(self):
        self.ws.close()

    def _speaks(self, name: str) -> str:
        script, payload, args = self.hooks[name]
        r = self.ws.run(script, payload, *args)
        return (r.stdout + r.stderr).strip()

    def test_h2_speaks_on_a_bad_document(self):
        self.assertIn("F1", self._speaks("H2"))

    def test_h3_speaks_on_a_non_document_edit(self):
        self.assertIn("[H3]", self._speaks("H3"))

    def test_h10_speaks_without_a_reviewer(self):
        self.assertIn("[표면]", self._speaks("H10"))


if __name__ == "__main__":
    unittest.main()
