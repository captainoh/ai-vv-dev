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


def test_codex_는_아직_못_읽는다고_알린다():
    """🔴 빈 목록만 돌려주면 「편집이 없었다」로 읽혀 조용히 틀린다."""
    paths, state = H.edits(Path("x.jsonl"), harness=H.CODEX)
    assert paths == [] and state == H.UNSUPPORTED


def test_모르는_harness_도_상태로_알린다():
    paths, state = H.edits(Path("x.jsonl"), harness=H.UNKNOWN)
    assert state == H.UNSUPPORTED
