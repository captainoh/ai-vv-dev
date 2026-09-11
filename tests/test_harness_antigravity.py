"""Antigravity 갈래 — `SDD` §18 의 어댑터가 그 harness 를 받나.

🔴 **여기서 잠그는 것은 «계약» 이다** — 2026-09-11 실측에서 나온 네 가지다.
   (1) `PostToolUse` 에서 말하면 도구가 깨진다 → 그 자리에서는 `{}` 만
   (2) `Stop` 은 `decision: continue` 로 말한다
   (3) 전사는 **snake_case**, payload 는 **camelCase**
   (4) 재발화 방어는 `executionNum` 이다
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

NL = chr(10)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "hooks"))
import harness  # noqa: E402

AGY = harness.ANTIGRAVITY


def _out(capsys) -> dict:
    return json.loads(capsys.readouterr().out or "{}")


# ── 어느 harness 인가 ────────────────────────────────────────────────

def test_camelcase_payload_는_antigravity_다():
    assert harness.which({"transcriptPath": "x", "conversationId": "c"}) == AGY


def test_snake_case_payload_는_antigravity_가_아니다():
    assert harness.which({"transcript_path": "/home/u/.claude/x.jsonl"}) == harness.CLAUDE


def test_환경변수로도_가른다(monkeypatch):
    monkeypatch.setenv("ANTIGRAVITY_CONVERSATION_ID", "abc")
    monkeypatch.delenv("CLAUDE_PLUGIN_ROOT", raising=False)
    monkeypatch.delenv("CLAUDE_PROJECT_DIR", raising=False)
    assert harness.which({}) == AGY


# ── payload 필드 어댑터 ──────────────────────────────────────────────

def test_전사_경로를_두_표기에서_뽑는다():
    assert harness.transcript_path({"transcriptPath": "a"}) == "a"
    assert harness.transcript_path({"transcript_path": "b"}) == "b"
    assert harness.transcript_path({}) == ""


def test_뿌리는_cwd_가_없으면_workspacePaths_다():
    assert harness.project_root({"workspacePaths": ["W"]}) == "W"
    assert harness.project_root({"cwd": "C", "workspacePaths": ["W"]}) == "C"
    assert harness.project_root({"workspacePaths": []}) == ""


# ── 되먹임 ─────────────────────────────────────────────────────────

def test_posttooluse_에서는_말하지_않는다(capsys):
    """🔴 말하면 «그 도구 호출이 깨진다» — 2026-09-11 실측."""
    code = harness.feedback("무언가", block=True, harness=AGY,
                            payload={"toolCall": {"name": "view_file"}})
    assert code == 0
    assert _out(capsys) == {}


def test_stop_은_continue_로_말한다(capsys):
    code = harness.feedback("검토하라", block=True, harness=AGY,
                            payload={"terminationReason": "NO_TOOL_CALL", "executionNum": 0})
    assert code == 0
    assert _out(capsys) == {"decision": "continue", "reason": "검토하라"}


def test_invocation_은_injectsteps_로_말한다(capsys):
    harness.feedback("환기", harness=AGY, payload={"invocationNum": 0})
    assert _out(capsys) == {"injectSteps": [{"ephemeralMessage": "환기"}]}


def test_할_말이_없으면_빈_객체다(capsys):
    harness.silent(harness=AGY, payload={"terminationReason": "x"})
    assert _out(capsys) == {}


def test_claude_는_그대로다(capsys):
    """🔴 이 시험이 «무영향» 을 잠근다."""
    code = harness.feedback("막는다", block=True, harness=harness.CLAUDE)
    cap = capsys.readouterr()
    assert code == 2 and cap.err.strip() == "막는다" and cap.out == ""


# ── 재발화 방어 ─────────────────────────────────────────────────────

def test_executionnum_이_재진입을_막는다():
    assert harness.reentered({"executionNum": 1, "terminationReason": "x"}, harness=AGY)
    assert not harness.reentered({"executionNum": 0, "terminationReason": "x"}, harness=AGY)


def test_claude_는_stop_hook_active_를_본다():
    assert harness.reentered({"stop_hook_active": True}, harness=harness.CLAUDE)
    assert not harness.reentered({}, harness=harness.CLAUDE)


# ── 전사 ───────────────────────────────────────────────────────────

def _transcript(tmp_path: Path, rows: list[dict]) -> Path:
    f = tmp_path / "transcript_full.jsonl"
    f.write_bytes((NL.join(json.dumps(r, ensure_ascii=False) for r in rows) + NL).encode("utf-8"))
    return f


def test_전사에서_편집_경로를_뽑는다(tmp_path):
    t = _transcript(tmp_path, [
        {"step_index": 0, "type": "USER_INPUT", "source": "USER_EXPLICIT", "content": "x"},
        {"step_index": 1, "type": "PLANNER_RESPONSE", "source": "MODEL",
         "tool_calls": [{"name": "view_file", "args": {"AbsolutePath": "R.md"}}]},
        {"step_index": 2, "type": "PLANNER_RESPONSE", "source": "MODEL",
         "tool_calls": [{"name": "replace_file_content", "args": {"TargetFile": "A.md"}}]},
    ])
    paths, state = harness.edits(t, harness=AGY)
    assert state == harness.OK
    assert paths == ["A.md"]          # 🔴 읽기 도구는 «편집» 이 아니다


def test_마지막_사용자_발언_뒤만_남긴다(tmp_path):
    t = _transcript(tmp_path, [
        {"type": "PLANNER_RESPONSE", "source": "MODEL",
         "tool_calls": [{"name": "write_to_file", "args": {"TargetFile": "OLD.md"}}]},
        {"type": "USER_INPUT", "source": "USER_EXPLICIT", "content": "다시"},
        {"type": "PLANNER_RESPONSE", "source": "MODEL",
         "tool_calls": [{"name": "create_file", "args": {"TargetFile": "NEW.md"}}]},
    ])
    paths, _ = harness.edits(t, harness=AGY, since_last_user=True)
    assert paths == ["NEW.md"]


# ── 도구 경로 ───────────────────────────────────────────────────────

def test_pascalcase_인자에서_경로를_뽑는다():
    p = {"toolCall": {"name": "replace_file_content", "args": {"TargetFile": "X.md"}}}
    assert harness.tool_paths(p, harness=AGY) == ["X.md"]


def test_편집이_아닌_도구는_빈_목록이다():
    p = {"toolCall": {"name": "view_file", "args": {"AbsolutePath": "X.md"}}}
    assert harness.tool_paths(p, harness=AGY) == []


# ── 미루기 ─────────────────────────────────────────────────────────

def test_미룬_것을_꺼내면_비워진다(capsys, monkeypatch, tmp_path):
    monkeypatch.setattr(harness.tempfile, "gettempdir", lambda: str(tmp_path))
    pay = {"conversationId": "c1", "toolCall": {"name": "replace_file_content"}}
    assert harness.defer("첫 줄", payload=pay) == 0
    assert _out(capsys) == {}                     # 🔴 미루는 자리에서는 조용하다
    harness.defer("둘째 줄", payload=pay)
    capsys.readouterr()
    assert harness.drain(pay) == "첫 줄" + NL + "둘째 줄"
    assert harness.drain(pay) == ""               # 두 번 말하지 않는다


def test_대화마다_자리가_다르다(monkeypatch, tmp_path):
    monkeypatch.setattr(harness.tempfile, "gettempdir", lambda: str(tmp_path))
    assert harness.spool({"conversationId": "a"}) != harness.spool({"conversationId": "b"})


def test_이상한_대화id_도_파일이름이_된다(monkeypatch, tmp_path):
    monkeypatch.setattr(harness.tempfile, "gettempdir", lambda: str(tmp_path))
    f = harness.spool({"conversationId": "../../evil id"})
    assert f.parent == tmp_path and ".." not in f.name
