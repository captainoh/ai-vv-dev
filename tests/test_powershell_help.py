# -*- coding: utf-8 -*-
"""PowerShell 주석 도움말(`Get-Help`)이 읽히고 영어 · 한국어가 다 든다 — 대기열 Q-520 (2026-11-23).

왜 회귀인가: 블록이 `#requires` 바로 다음 줄에 오면 `Get-Help` 가 블록을 읽지 않고 문법 줄만 찍는다
(pwsh 7 · Windows PowerShell 5.1 둘 다 — 2026-11-23 실험). 블록을 고친 사람이 `Get-Help` 를 돌려 보지 않으면 안 보인다.

길: 한 블록에 영어 문단 먼저 · 한국어 문단 다음(조정자 위임 결정 — Q-520 계획 물음 1 가).
주석 도움말은 알림 사전 밖이다(물음 4 가) — 사전 대조 시험이 아니라 이 시험이 지킨다.

5.1 은 Windows 에 `powershell.exe` 가 있을 때만 본다 — 없으면 그 몫만 건너뛰고 사유를 남긴다.
5.1 에서 스크립트 자체가 구문 분해에 실패하는 파일(BOM 없는 파일의 한국어 — 이 시험 밖의 결함)은 사유를 밝혀 건너뛴다.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = [
    "install/bootstrap_profile.ps1",
    "install/deploy_obsidian_plugin.ps1",
    "install/enable_repo_plugin.ps1",
    "install/install.ps1",
    "install/prepare_spec_worktree.ps1",
    "install/sync_all.ps1",
    "adapters/agent_md_to_codex_toml/handler.ps1",
    "adapters/claude_hooks_to_antigravity/handler.ps1",
    "adapters/claude_hooks_to_codex/handler.ps1",
]
PWSH = shutil.which("pwsh")
PS51 = shutil.which("powershell.exe") or shutil.which("powershell")

# Get-Help 의 개요 · 설명 · 인자 설명을 한 줄씩 낸다 — 판정은 파이썬이 한다(콘솔 인코딩에 흔들리지 않게 UTF-8 로 받는다).
_PROBE = r"""
$OutputEncoding = [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$p = '{path}'
$e = $null
[Management.Automation.Language.Parser]::ParseFile($p, [ref]$null, [ref]$e) | Out-Null
"PARSE`t$($e.Count)"
$h = Get-Help $p -Full -ErrorAction SilentlyContinue
"SYN`t$([string]$h.Synopsis -replace '\s+',' ')"
"DESC`t$((@($h.description) | ForEach-Object { $_.Text }) -join ' ' -replace '\s+',' ')"
"PARAMS`t$(@($h.parameters.parameter | Where-Object { $_.description }).Count)"
"""
_HANGUL = re.compile(r"[가-힣]")
_SYNTAX = re.compile(r"^\S+\.ps1 \[")


def _probe(exe: str, rel: str) -> dict:
    cmd = _PROBE.replace("{path}", str(ROOT / rel).replace("'", "''"))
    r = subprocess.run([exe, "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-Command", cmd],
                       capture_output=True, timeout=120)
    out = r.stdout.decode("utf-8", errors="replace")
    got = {}
    for line in out.splitlines():
        if "\t" in line:
            k, v = line.split("\t", 1)
            got[k.strip()] = v.strip()
    return got


def _requires_7(rel: str) -> bool:
    head = (ROOT / rel).read_text(encoding="utf-8").splitlines()[:3]
    return any(re.match(r"#requires\s+-Version\s+7", l, re.I) for l in head)


def _assert_help(got: dict, rel: str) -> None:
    syn, desc = got.get("SYN", ""), got.get("DESC", "")
    assert syn and not _SYNTAX.match(syn), f"{rel}: Get-Help 가 블록을 안 읽는다(개요가 문법 줄): {syn[:80]}"
    assert re.search(r"[A-Za-z]{4,}", syn), f"{rel}: 개요에 영어 문단이 없다"
    assert _HANGUL.search(syn + desc), f"{rel}: 개요 · 설명에 한국어 문단이 없다"


@pytest.mark.skipif(PWSH is None, reason="pwsh(PowerShell 7)가 없다")
@pytest.mark.parametrize("rel", SCRIPTS)
def test_get_help_reads_block_with_both_languages_pwsh(rel):
    _assert_help(_probe(PWSH, rel), rel)


@pytest.mark.skipif(PS51 is None, reason="Windows PowerShell 5.1(powershell.exe)이 없다 — 5.1 몫만 건너뛴다")
@pytest.mark.parametrize("rel", SCRIPTS)
def test_get_help_reads_block_with_both_languages_ps51(rel):
    if _requires_7(rel):
        pytest.skip(f"{rel} 은 #requires -Version 7 — 5.1 에서 돌지 않는 스크립트다")
    got = _probe(PS51, rel)
    if got.get("PARSE", "0") != "0":
        pytest.skip(f"{rel}: 5.1 이 BOM 없는 파일의 한국어를 ANSI 로 읽어 스크립트 구문 분해가 실패한다"
                    f"(오류 {got.get('PARSE')}) — 이 시험 밖의 결함(Q-520 결과 보고 «남은 것»)")
    syn = got.get("SYN", "")
    assert syn and not _SYNTAX.match(syn), f"{rel}: 5.1 의 Get-Help 가 블록을 안 읽는다: {syn[:80]}"
    assert re.search(r"[A-Za-z]{4,}", syn), f"{rel}: 5.1 에서 영어 개요가 안 읽힌다"


def test_help_block_is_not_glued_to_requires():
    """`#requires` 바로 다음 줄이 `<#` 이면 블록이 안 읽힌다 — PowerShell 없이도 잡는다."""
    bad = []
    for rel in SCRIPTS:
        lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        for i, l in enumerate(lines[:-1]):
            if l.strip().lower().startswith("#requires") and lines[i + 1].startswith("<#"):
                bad.append(rel)
    assert not bad, f"#requires 바로 뒤에 도움말 블록이 붙었다: {bad}"
