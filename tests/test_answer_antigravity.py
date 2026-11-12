# -*- coding: utf-8 -*-
"""답변 측정(`hook H5`)이 Antigravity 에서 침묵하지 않는가 — 설계 DD-RM-03 «다른 harness» · 대기열 Q-403.

2026-11-13 코드 읽기에서 그 harness 의 답변 측정이 세 자리에서 오류 없이 침묵했다.

| # | 자리 | 그 harness 가 주는 것 |
|---|---|---|
| 1 | 루트(표지 문) | `cwd` 키가 없고 `workspacePaths` 를 준다 · hook 은 설정 파일 폴더에서 돈다 |
| 2 | 대화 기록 경로 | `transcriptPath`(camelCase) |
| 3 | 마지막 턴 | 전사가 `USER_INPUT` · `PLANNER_RESPONSE` 줄이다(snake_case) |

payload · 전사의 꼴은 실측(Reference «stdin» 행 · 2026-09-11 `agy 1.2.1` · 2026-11-12 전사)에 있는 키만 쓴다 — 지어내지 않는다.
🔴 hook 을 «프로세스로» 부른다 — 실제 harness 가 부르는 꼴이다(`test_hook_marker_gate` 와 같은 까닭).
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

from helpers import REPO

import check_answer as C

HAS_GIT = shutil.which("git") is not None

ANSWER = "짧은 답이다.\n근거를 한 줄 적는다."


def _agy_transcript(path: Path, answer: str) -> Path:
    """그 harness 의 전사 꼴 — 사용자 입력 한 줄 · 도구만 부른 응답 · 도구 결과 · 글이 있는 응답."""
    rows = [
        {"step_index": 0, "source": "USER_EXPLICIT", "type": "USER_INPUT", "status": "DONE",
         "content": "<USER_REQUEST>\n앞 질문\n</USER_REQUEST>"},
        {"step_index": 1, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
         "content": "앞 턴의 답이다 — 세면 안 된다."},
        {"step_index": 2, "source": "USER_EXPLICIT", "type": "USER_INPUT", "status": "DONE",
         "content": "<USER_REQUEST>\n질문\n</USER_REQUEST>"},
        {"step_index": 3, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
         "tool_calls": [{"name": "view_file", "args": {"AbsolutePath": "x.md"}}]},
        {"step_index": 4, "source": "MODEL", "type": "GENERIC", "status": "DONE",
         "content": "도구 결과 — 답이 아니다."},
        {"step_index": 5, "source": "MODEL", "type": "PLANNER_RESPONSE", "status": "DONE",
         "content": answer},
    ]
    path.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8"))
    return path


class ReadsTheAgyTranscript(unittest.TestCase):
    """3 — 마지막 턴을 그 harness 의 전사에서 읽는다."""

    def test_last_turn_is_the_planner_text_after_the_last_user_input(self):
        with tempfile.TemporaryDirectory() as td:
            t = _agy_transcript(Path(td) / "transcript_full.jsonl", ANSWER)
            self.assertEqual(ANSWER, C.last_turn_text(t),
                             "앞 턴 · 도구 결과가 섞였거나, 그 harness 의 답을 못 읽었다")


class PayloadFromTheSharedModule(unittest.TestCase):
    """1 · 2 — 루트와 대화 기록 경로를 공용 모듈에서 얻는다."""

    def test_root_comes_from_workspace_paths(self):
        self.assertEqual("C:/ws/proj",
                         C.payload_root({"conversationId": "c", "workspacePaths": ["C:/ws/proj"]}))

    def test_transcript_path_reads_the_camel_case_key(self):
        self.assertEqual("C:/t.jsonl",
                         C.payload_transcript({"conversationId": "c", "transcriptPath": "C:/t.jsonl"}))

    def test_claude_payload_is_unchanged(self):
        """🔴 짝 — Claude 꼴은 종전 그대로다."""
        p = {"cwd": "C:/ws/proj", "transcript_path": "C:/t.jsonl"}
        self.assertEqual("C:/ws/proj", C.payload_root(p))
        self.assertEqual("C:/t.jsonl", C.payload_transcript(p))


@unittest.skipUnless(HAS_GIT, "git 이 없다")
class AgyStopLeavesARecord(unittest.TestCase):
    """세 자리를 함께 — 설정 파일 폴더에서 `--root` 없이 불려도 기록이 남는다."""

    def test_record_lands_with_harness_antigravity(self):
        with tempfile.TemporaryDirectory() as td:
            base = Path(td).resolve()
            proj = base / "proj"
            (proj / "documents").mkdir(parents=True)
            (proj / ".doccheck.json").write_text("{}\n", encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(proj)], check=True)
            config = base / "config"            # hook 이 도는 폴더 — 설정 파일 자리다(문 밖)
            config.mkdir()
            tp = _agy_transcript(base / "transcript_full.jsonl", ANSWER)
            payload = {"conversationId": "c1", "workspacePaths": [str(proj)],
                       "transcriptPath": str(tp), "modelName": "m",
                       "terminationReason": "NO_TOOL_CALL", "fullyIdle": True, "executionNum": 0}
            env = {k: v for k, v in os.environ.items() if k != "CLAUDE_PROJECT_DIR"}
            env["ANTIGRAVITY_CONVERSATION_ID"] = "c1"
            r = subprocess.run([sys.executable, str(REPO / "scripts" / "check_answer.py"), "--quiet"],
                               input=json.dumps(payload), capture_output=True, text=True,
                               encoding="utf-8", cwd=str(config), env=env, timeout=120)
            self.assertEqual(0, r.returncode, r.stderr)
            log = base / ".answer_metrics.jsonl"
            self.assertTrue(log.is_file(), f"기록이 안 남았다 — 침묵했다 · stderr: {r.stderr}")
            row = json.loads(log.read_text(encoding="utf-8").splitlines()[-1])
            self.assertEqual("antigravity", row.get("harness"))
            self.assertEqual(2, row.get("lines"), "앞 턴이나 도구 결과까지 쟀다")


if __name__ == "__main__":
    unittest.main()
