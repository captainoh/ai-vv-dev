# -*- coding: utf-8 -*-
"""적용기가 작업 원칙을 저장소마다 `AGENTS.md` 에 넣는가 (요구 SR-128 · SR-129 · 설계 DD-TM-06).

가짜 작업공간을 만들고 적용기의 함수만 꺼내 부른다 — 스크립트 전체는 실제 전역 경로를 건드린다.

🔴 «추적 중인 `AGENTS.md` 에는 쓰지 않는다» 를 시험으로 묶는다 — 쓰면 그 파일이 커밋 대상이 된다(ADR-0040).
🔴 «git 이 모른다» 를 `.git/info/exclude` 로 확인한다 — 파일이 있어도 `git status` 에 안 떠야 한다.
🔴 도구(PowerShell · git)가 없으면 건너뛴다.

경위: documents/Implementation/deploy/profile_bootstrap/feature_task/phase_15.md
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402
SCRIPT = ROOT / "install" / "bootstrap_profile.ps1"
LIB = ROOT / "install" / "lib" / "merge_block.ps1"
PWSH = shutil.which("pwsh") or shutil.which("powershell")
GIT = shutil.which("git")

BEGIN = "<!-- >>> ai_agent_skills profile >>> -->"
END = "<!-- <<< ai_agent_skills profile <<< -->"
BLOCK = "원칙 블록 본문"
SKEL = "SKELETON-TAIL"
FUNCS = ("Invoke-ProfileMerge,Get-WorkspaceRepos,Test-GitTracked,Add-GitExclude,"
         "Invoke-RepoAgentsMerge,Test-AntigravityDocSize,Write-TextExact,Write-Plan,Write-Skip,Write-Warn")
# 적용기의 실제 값을 읽어 넣는다 — 시험이 따로 값을 지으면 적용기 값이 바뀌어도 모른다(설계 DD-TM-06 곁 «상한 값»)
_AG = re.search(r"^\$AntigravityDocLimit\s*=\s*(\d+)", SCRIPT.read_text(encoding="utf-8"), re.M)
AG_LIMIT = int(_AG.group(1)) if _AG else 24000

pytestmark = pytest.mark.skipif(not (PWSH and GIT), reason="PowerShell 이나 git 이 없다")


def _git(repo: Path, *args: str) -> str:
    return subprocess.run([GIT, "-C", str(repo), *args], capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


def _workspace(tmp_path: Path) -> Path:
    ws = tmp_path / "ws"
    (ws / "plain").mkdir(parents=True)                       # `.git` 이 없다 — 대상이 아니다
    for name in ("fresh", "tracked", "mine"):
        r = ws / name
        r.mkdir()
        _git(r, "init", "-q")
    t = ws / "tracked"
    (t / "AGENTS.md").write_bytes(b"# old principles\n")
    _git(t, "add", "AGENTS.md")
    _git(t, "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-q", "-m", "x")
    (ws / "mine" / "AGENTS.md").write_bytes("# 내 메모\n".encode("utf-8"))   # 추적 안 한 사용자 파일
    return ws


def _apply(ws: Path, tmp_path: Path, block: str = BLOCK, call: str = "repo") -> str:
    src = tmp_path / "block.md"
    src.write_bytes(block.encode("utf-8"))
    body = {
        "repo": "Invoke-RepoAgentsMerge ([string](Get-Content -Raw -Path $env:RA_SRC))",
        "gemini": "Write-Output (\"RESULT=\" + (Test-AntigravityDocSize (Join-Path $env:RA_WS 'GEMINI.md')))",
        "doc": "Invoke-ProfileMerge (Join-Path $env:RA_WS 'CLAUDE.md') "
               "([string](Get-Content -Raw -Path $env:RA_SRC)) 'CLAUDE.md'",
    }[call]
    runner = tmp_path / "run.ps1"
    runner.write_bytes("\n".join((
        "$ErrorActionPreference = 'Stop'",
        # 🔴 안내문이 한글이다 — 콘솔 기본 인코딩(CP949)으로 나가면 시험이 글자를 못 읽는다
        "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8",
        ". $env:RA_LIB",
        ". $env:RA_MSG_LIB",   # 안내 문장을 사전에서 꺼내는 함수 — 꺼낸 함수가 부른다(DD-TM-14)
        "$null = Initialize-MessageLanguage '' -Quiet",
        "$toks = $null; $errs = $null",
        "$ast = [System.Management.Automation.Language.Parser]::ParseFile($env:RA_SCRIPT, [ref]$toks, [ref]$errs)",
        "$want = $env:RA_FUNCS -split ','",
        "$fns = $ast.FindAll({ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] }, $true)",
        "foreach ($f in $fns) { if ($want -contains $f.Name) { . ([scriptblock]::Create($f.Extent.Text)) } }",
        "$DryRun = $false; $WorkspaceRoot = $env:RA_WS",
        "$MarkerBegin = $env:RA_BEGIN; $MarkerEnd = $env:RA_END; $Skeleton = $env:RA_SKEL",
        "$CodexDocLimit = 32768; $RepoAgentsExclude = @('/AGENTS.md', '/AGENTS.md.bak-pre-aiskills_*')",
        f"$AntigravityDocLimit = {AG_LIMIT}",
        body,
    )).encode("utf-8"))
    env = dict(os.environ, RA_LIB=str(LIB), RA_MSG_LIB=str(LIB.parent / "messages.ps1"), RA_SCRIPT=str(SCRIPT), RA_FUNCS=FUNCS, RA_WS=str(ws),
               RA_BEGIN=BEGIN, RA_END=END, RA_SKEL=SKEL, RA_SRC=str(src))
    r = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-File", str(runner)], env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout + r.stderr


def test_추적_안_된_저장소에_구간을_넣고_git_이_모르게_한다(tmp_path):
    ws = _workspace(tmp_path)
    _apply(ws, tmp_path)
    text = (ws / "fresh" / "AGENTS.md").read_text(encoding="utf-8")
    assert BEGIN in text and BLOCK in text and END in text
    assert SKEL not in text, "저장소 AGENTS.md 에 작업공간 뼈대가 붙었다"
    exclude = (ws / "fresh" / ".git" / "info" / "exclude").read_text(encoding="utf-8")
    assert "/AGENTS.md" in exclude.splitlines()
    assert _git(ws / "fresh", "status", "--porcelain") == "", "AGENTS.md 가 git 에 보인다"


def test_추적_중인_AGENTS_md_는_건드리지_않는다(tmp_path):
    ws = _workspace(tmp_path)
    out = _apply(ws, tmp_path)
    assert (ws / "tracked" / "AGENTS.md").read_bytes() == b"# old principles\n"
    assert MA.rendered("bootstrap.agents_tracked", "en", repo="tracked") in out, "건너뛴 사실을 알리지 않았다"
    assert not (ws / "plain" / "AGENTS.md").exists(), "`.git` 없는 폴더에 썼다"


def test_마커_없는_사용자_파일은_보존하고_구간을_위에_얹는다(tmp_path):
    ws = _workspace(tmp_path)
    _apply(ws, tmp_path)
    text = (ws / "mine" / "AGENTS.md").read_text(encoding="utf-8")
    assert text.index(END) < text.index("# 내 메모"), "구간이 사용자 내용보다 앞이어야 한다(잘리면 뒤가 잘린다)"


def test_두_번_돌려도_같다(tmp_path):
    ws = _workspace(tmp_path)
    _apply(ws, tmp_path)
    before = {p: p.read_bytes() for p in ws.rglob("*") if p.is_file() and ".git" not in p.parts}
    ex = ws / "fresh" / ".git" / "info" / "exclude"
    ex_before = ex.read_bytes()
    _apply(ws, tmp_path)
    after = {p: p.read_bytes() for p in ws.rglob("*") if p.is_file() and ".git" not in p.parts}
    assert before == after
    assert ex.read_bytes() == ex_before, "제외 줄이 다시 붙었다"


def test_상한을_넘으면_알린다(tmp_path):
    ws = _workspace(tmp_path)
    out = _apply(ws, tmp_path, block="x" * 33000)
    assert MA.has_parts(out, "bootstrap.agents_too_big", "en") and "fresh/AGENTS.md" in out, out


def test_작업공간_문서의_최초_배치에는_뼈대가_그대로_붙는다(tmp_path):
    """뼈대를 인자로 뺀 뒤에도 기본값이 종전과 같다 — `CLAUDE.md`·`GEMINI.md` 의 동작이 바뀌지 않았다."""
    ws = _workspace(tmp_path)
    _apply(ws, tmp_path, call="doc")
    assert SKEL in (ws / "CLAUDE.md").read_text(encoding="utf-8")


def test_Antigravity_상한을_넘은_작업공간_GEMINI_md_를_알린다(tmp_path):
    """요구 SR-219 · 설계 DD-TM-06 곁 «크기» — 넘으면 알리고 거짓을 돌려준다(`-Validate` 가 그 값으로 실패한다)."""
    ws = _workspace(tmp_path)
    (ws / "GEMINI.md").write_bytes(b"x" * (AG_LIMIT + 1))
    out = _apply(ws, tmp_path, call="gemini")
    assert "RESULT=False" in out, out
    assert MA.has_parts(out, "bootstrap.gemini_too_big", "en"), out


def test_Antigravity_상한_안이면_조용하다(tmp_path):
    ws = _workspace(tmp_path)
    (ws / "GEMINI.md").write_bytes(b"x" * AG_LIMIT)
    out = _apply(ws, tmp_path, call="gemini")
    assert "RESULT=True" in out, out
    assert MA.message_head("bootstrap.gemini_too_big", "en") not in out, out


def test_적용과_검증이_같은_크기_판정을_부른다():
    """주입 뒤 알림과 `-Validate` 실패가 한 함수에서 온다 — 두 자리가 따로 재면 한쪽만 고쳐진다."""
    text = SCRIPT.read_text(encoding="utf-8")
    assert text.count("Test-AntigravityDocSize ") >= 2, "적용 뒤와 -Validate 두 자리에서 불러야 한다"
