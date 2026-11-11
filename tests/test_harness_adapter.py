# -*- coding: utf-8 -*-
"""harness 어댑터 — 되먹임 사상과 판정 상태 (`SDD` §18).

🔴 **되먹임이 이 모듈의 본체다** — 이벤트 이름이 아니다.
   Claude 는 `exit 2` + stderr, Codex 는 **stdout JSON** 이고,
   **Codex 는 «말하지 않을 때도» 유효 JSON 을 내야 한다**(2026-09-11 실측).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))

import harness as H  # noqa: E402


# ── which ──────────────────────────────────────────────────────────

def test_환경변수가_이긴다(monkeypatch):
    monkeypatch.setenv("AGENT_HARNESS", "codex")
    monkeypatch.setenv("CLAUDE_PLUGIN_ROOT", "x")
    assert H.which({}) == H.CODEX


def test_claude_환경을_알아본다(monkeypatch):
    monkeypatch.delenv("AGENT_HARNESS", raising=False)
    monkeypatch.setenv("CLAUDE_PROJECT_DIR", "x")
    assert H.which({}) == H.CLAUDE


def test_전사_자리로_가른다(monkeypatch):
    monkeypatch.delenv("AGENT_HARNESS", raising=False)
    monkeypatch.delenv("CLAUDE_PLUGIN_ROOT", raising=False)
    monkeypatch.delenv("CLAUDE_PROJECT_DIR", raising=False)
    assert H.which({"transcript_path": r"C:\Users\x\.codex\sessions\a.jsonl"}) == H.CODEX
    assert H.which({"transcript_path": "/home/x/.claude/projects/a.jsonl"}) == H.CLAUDE


def test_모르면_모른다고_한다(monkeypatch):
    for k in ("AGENT_HARNESS", "CLAUDE_PLUGIN_ROOT", "CLAUDE_PROJECT_DIR"):
        monkeypatch.delenv(k, raising=False)
    assert H.which({}) == H.UNKNOWN


# ── feedback ───────────────────────────────────────────────────────

def test_claude_는_막을_때_stderr_와_2(capsys):
    code = H.feedback("문서를 검토하라", block=True, harness=H.CLAUDE)
    cap = capsys.readouterr()
    assert code == 2
    assert "문서를 검토하라" in cap.err
    assert cap.out == ""


def test_claude_는_알림일_때_stdout_과_0(capsys):
    code = H.feedback("알림", block=False, harness=H.CLAUDE)
    cap = capsys.readouterr()
    assert code == 0 and "알림" in cap.out and cap.err == ""


def test_codex_는_말할_때도_stdout_json(capsys):
    code = H.feedback("문서를 검토하라", block=True, harness=H.CODEX)
    cap = capsys.readouterr()
    assert code == 0                      # 🔴 Codex 는 종료코드로 막지 않는다
    assert json.loads(cap.out)["systemMessage"] == "문서를 검토하라"
    assert cap.err == ""


def test_codex_는_말하지_않을_때도_유효_json(capsys):
    """🔴 이 시험이 이 모듈의 존재 이유다 — 안 내면 hook 이 «실패» 한다."""
    code = H.silent(harness=H.CODEX)
    cap = capsys.readouterr()
    assert code == 0
    assert json.loads(cap.out) == {}      # 빈 출력이 아니라 «빈 객체» 여야 한다


def test_codex_는_block_이_아니어도_할_말이_있으면_낸다(capsys):
    """🔴 `block` 은 Claude 의 «종료코드» 축이다 — Codex 에서는 말할 것이 있으면 낸다.

    감시가 «꺼졌다» 는 알림이 그 자리다 — 삼키면 조용히 꺼진 것과 구별되지 않는다.
    """
    code = H.feedback("전사를 못 읽는다", block=False, harness=H.CODEX)
    cap = capsys.readouterr()
    assert code == 0
    assert json.loads(cap.out)["systemMessage"] == "전사를 못 읽는다"


def test_claude_는_말하지_않을_때_아무것도_안_낸다(capsys):
    H.silent(harness=H.CLAUDE)
    cap = capsys.readouterr()
    assert cap.out == "" and cap.err == ""


# ── edits — «없다» 와 «못 읽었다» 를 가른다 ──────────────────────────

def test_claude_는_읽는다():
    paths, state = H.edits(Path("x.jsonl"), harness=H.CLAUDE,
                           claude_reader=lambda p, **kw: ["a.md", "b.py"])
    assert paths == ["a.md", "b.py"] and state == H.OK


def test_없는_파일은_빈_목록이되_상태는_ok():
    """읽을 수 없는 파일은 «편집이 없었다» 로 본다 — Claude 갈래와 같은 관용이다."""
    paths, state = H.edits(Path("없는파일.jsonl"), harness=H.CODEX)
    assert paths == [] and state == H.OK


def test_모르는_harness_도_상태로_알린다():
    paths, state = H.edits(Path("x.jsonl"), harness=H.UNKNOWN)
    assert state == H.UNSUPPORTED


# ── Codex 전사 갈래 (2026-09-11 실물 표본에서 온 꼴) ─────────────────

def _codex_line(payload: dict) -> str:
    return json.dumps({"timestamp": "t", "ordinal": 0,
                       "type": "response_item", "payload": payload}, ensure_ascii=False)


PATCH = ("*** Begin Patch\n"
         "*** Update File: note.md\n@@\n-한 줄.\n+두 줄.\n"
         "*** Add File: hello.txt\n+sample\n"
         "*** End Patch\n")


def test_codex_는_apply_patch_에서_경로를_뽑는다(tmp_path):
    f = tmp_path / "rollout.jsonl"
    f.write_text("\n".join([
        _codex_line({"type": "message", "role": "user", "content": "x"}),
        _codex_line({"type": "custom_tool_call", "name": "apply_patch", "input": PATCH}),
    ]), encoding="utf-8")
    paths, state = H.edits(f, harness=H.CODEX)
    assert state == H.OK
    assert paths == ["note.md", "hello.txt"]


def test_codex_는_셸_명령에서_짐작하지_않는다(tmp_path):
    """🔴 `exec_command` 안의 경로를 뽑으면 정밀도가 낮아 엉뚱한 환기를 낸다."""
    f = tmp_path / "rollout.jsonl"
    f.write_text(_codex_line({
        "type": "function_call", "name": "exec_command",
        "arguments": json.dumps({"cmd": "Set-Content .\a.md 'x'"})}), encoding="utf-8")
    paths, state = H.edits(f, harness=H.CODEX)
    assert paths == [] and state == H.OK      # «없다» 이지 «못 읽었다» 가 아니다


def test_codex_도_사용자_턴_경계를_지킨다(tmp_path):
    f = tmp_path / "rollout.jsonl"
    f.write_text("\n".join([
        _codex_line({"type": "custom_tool_call", "name": "apply_patch",
                     "input": "*** Begin Patch\n*** Update File: old.md\n*** End Patch\n"}),
        _codex_line({"type": "message", "role": "user", "content": "새 턴"}),
        _codex_line({"type": "custom_tool_call", "name": "apply_patch", "input": PATCH}),
    ]), encoding="utf-8")
    # 경계를 «안» 쓰면 앞 턴 것도 남는다 — H4 가 세션 전체를 볼 때의 꼴이다
    assert H.edits(f, harness=H.CODEX)[0] == ["old.md", "note.md", "hello.txt"]
    # 🔴 경계를 쓰면 마지막 사용자 발언 «뒤» 만 남는다 — H3 발화의 범위다
    assert H.edits(f, harness=H.CODEX, since_last_user=True)[0] == ["note.md", "hello.txt"]


def test_삭제도_편집이다(tmp_path):
    f = tmp_path / "rollout.jsonl"
    f.write_text(_codex_line({
        "type": "custom_tool_call", "name": "apply_patch",
        "input": "*** Begin Patch\n*** Delete File: gone.md\n*** End Patch\n"}), encoding="utf-8")
    assert H.edits(f, harness=H.CODEX)[0] == ["gone.md"]


# ── B′ — 자리를 나누지 않고 «필드» 로 가른다 (`SDD` §18.6) ───────────

def test_로그_레코드에_harness_가_적힌다(tmp_path):
    """🔴 자리를 나누면 조회할 곳이 둘이 된다 — 가르는 것은 필드다."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import check_answer as CA

    log = tmp_path / "metrics.jsonl"
    m = {"lines": 10, "bold_per10": 1.0, "overflow_pct": 0.0,
         "max_cols": 3, "bare_refs": []}
    CA.write_log(str(log), m, [], [], harness="codex")
    rec = json.loads(log.read_text(encoding="utf-8").strip())
    assert rec["harness"] == "codex"


def test_harness_를_모르면_unknown_이다(tmp_path):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import check_answer as CA

    log = tmp_path / "metrics.jsonl"
    m = {"lines": 1, "bold_per10": 0.0, "overflow_pct": 0.0,
         "max_cols": 0, "bare_refs": []}
    CA.write_log(str(log), m, [], [])
    assert json.loads(log.read_text(encoding="utf-8").strip())["harness"] == "unknown"


# ── harness 변수에 기대지 않는다 (`SDD` §18.5) ───────────────────────

def test_root_를_안_주면_payload_의_cwd_를_쓴다(tmp_path, monkeypatch, capsys):
    """🔴 `${CLAUDE_PROJECT_DIR}` 의 짝이 Codex 에는 «없다».

    배포 시점에는 어느 저장소에서 돌지도 모른다 — 그래서 «받아서» 쓴다.
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
    import check_answer as CA

    tr = tmp_path / "t.jsonl"
    tr.write_text(json.dumps({"type": "user", "message": {"content": "q"}}) + "\n"
                  + json.dumps({"type": "assistant",
                                "message": {"content": [{"type": "text", "text": "답"}]}}) + "\n",
                  encoding="utf-8")
    proj = tmp_path / "repo"
    proj.mkdir()
    (proj / ".doccheck.json").write_text("{}\n", encoding="utf-8")   # 문서 체계 표지 — 없으면 침묵한다(DD-RM-68)
    payload = {"transcript_path": str(tr), "cwd": str(proj)}
    monkeypatch.setattr(sys, "argv", ["check_answer.py", "--quiet"])
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    monkeypatch.setattr(sys.stdin, "read", lambda: json.dumps(payload))

    CA.main()
    # 🔴 `--log` 를 안 줘도 «cwd 의 부모» 에 쌓인다 — 작업공간 가정 그대로다
    assert (tmp_path / ".answer_metrics.jsonl").is_file()


# ── PostToolUse 의 «도구 이름·경로» (`SDD` §18.5.2) ──────────────────

def test_claude_는_file_path_하나를_준다():
    got = H.tool_paths({"tool_name": "Write", "tool_input": {"file_path": "a.md"}},
                       harness=H.CLAUDE)
    assert got == ["a.md"]


def test_codex_는_apply_patch_에서_여럿을_준다():
    """🔴 Claude 이름을 그대로 두면 Codex 에서 «조용히» 침묵한다 — 그런 도구가 없다."""
    got = H.tool_paths({"tool_name": "apply_patch",
                        "tool_input": {"input": PATCH}}, harness=H.CODEX)
    assert got == ["note.md", "hello.txt"]


def test_codex_의_셸은_대상이_아니다():
    got = H.tool_paths({"tool_name": "shell_command", "tool_input": {"cmd": "x"}},
                       harness=H.CODEX)
    assert got == []


def test_claude_의_편집_아닌_도구는_대상이_아니다():
    got = H.tool_paths({"tool_name": "Bash", "tool_input": {"command": "ls"}},
                       harness=H.CLAUDE)
    assert got == []
