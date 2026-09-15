# -*- coding: utf-8 -*-
"""`IT-06` — merge-block 이 마커 밖을 바이트 그대로 두는가 (요구 SR-03 · SR-04).

병합 구현마다 «같은 사례표» 를 돌린다 — 구현이 여럿이면 한쪽만 고쳐져 갈라진다.
실제로 그랬다: 부트스트랩은 2026-08-05 사고 뒤 마커 인식을 고쳤고 `install.ps1` 은 그대로였다.

🔴 실물 전후 비교로는 못 잡는다 — 결함이 첫 배포에서만 마커 밖을 바꾸고 그 뒤로는 멈춘다.
   여러 번 배포된 전역 파일에서는 전후가 늘 같다. 그래서 «처음 보는 파일» 을 합성해 돌린다.
🔴 스크립트를 통째로 돌리지 않는다 — `install.ps1` 은 실제 배포를 한다.
   PowerShell 파서로 함수만 꺼내 임시 파일에 적용하고, `install.sh` 는 함수 본문만 읽어 부른다.
🔴 도구가 없으면 건너뛴다 — 없는 것을 실패로 알리면 빨간 상태가 정상이 되어 곧 무시된다.

경위: documents/Works/merge_block_preservation/
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
INSTALL_PS1 = ROOT / "install" / "install.ps1"
INSTALL_SH = ROOT / "install" / "install.sh"

LF = chr(10)
CRLF = chr(13) + chr(10)
BEGIN = "# >>> ai_agent_skills >>>"
END = "# <<< ai_agent_skills <<<"
NEW = "new block"

PWSH = shutil.which("pwsh") or shutil.which("powershell")
BASH = shutil.which("bash")
if BASH and "system32" in BASH.lower():      # 🔴 WSL 의 bash 는 Windows 경로를 못 읽는다
    BASH = None

# 🔴 함수만 꺼내 부른다 — 스크립트 본문(실제 배포)은 돌지 않는다.
PS_RUNNER = LF.join((
    "$ErrorActionPreference = 'Stop'",
    "$toks = $null; $errs = $null",
    "$ast = [System.Management.Automation.Language.Parser]::ParseFile($env:MB_SCRIPT, [ref]$toks, [ref]$errs)",
    "$want = @('Invoke-MergeBlock', 'Write-TextExact', 'Write-Plan')",
    "$fns = $ast.FindAll({ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] }, $true)",
    "foreach ($f in $fns) { if ($want -contains $f.Name) { . ([scriptblock]::Create($f.Extent.Text)) } }",
    "$DryRun = $false",
    "Invoke-MergeBlock $env:MB_SRC $env:MB_DEST $env:MB_BEGIN $env:MB_END '' | Out-Null",
))
SH_RUNNER = LF.join((
    "set -e",
    "eval \"$(sed -n '/^merge_block()/,/^}/p' \"$MB_SCRIPT\")\"",
    "plan() { :; }",
    "DRY_RUN=0",
    "merge_block \"$MB_SRC\" \"$MB_DEST\" \"$MB_BEGIN\" \"$MB_END\" \"\"",
))
IMPLS = ("install.ps1", "install.sh")


def _doc(*lines: str, eol: str = LF) -> str:
    return eol.join(lines) + eol


def _marker(mark: str) -> re.Pattern:
    """«줄 전체가 마커인 줄» — 앞뒤 공백·탭·CR 만 허용하고 줄바꿈은 먹지 않는다."""
    return re.compile(r"(?m)^[ \t]*" + re.escape(mark) + r"[ \t\r]*$")


def _split(text: str) -> tuple[str, str, str] | None:
    """(마커 앞, 마커 사이, 마커 뒤). 진짜 마커 쌍이 없으면 None."""
    b = _marker(BEGIN).search(text)
    e = _marker(END).search(text, b.end()) if b else None
    if not (b and e):
        return None
    return text[:b.start()], text[b.end():e.start()], text[e.end():]


def _run(impl: str, tmp_path: Path, dest: Path) -> None:
    src = tmp_path / "block.md"
    src.write_bytes(NEW.encode("utf-8"))
    env = dict(os.environ, MB_BEGIN=BEGIN, MB_END=END)
    if impl == "install.ps1":
        if PWSH is None:
            pytest.skip("PowerShell 이 없다")
        runner = tmp_path / "run.ps1"
        runner.write_bytes(PS_RUNNER.encode("utf-8"))
        env.update(MB_SCRIPT=str(INSTALL_PS1), MB_SRC=str(src), MB_DEST=str(dest))
        cmd = [PWSH, "-NoProfile", "-NonInteractive", "-File", str(runner)]
    else:
        if BASH is None:
            pytest.skip("bash 가 없다")
        runner = tmp_path / "run.sh"
        runner.write_bytes(SH_RUNNER.encode("utf-8"))
        env.update(MB_SCRIPT=INSTALL_SH.as_posix(), MB_SRC=src.as_posix(), MB_DEST=dest.as_posix())
        cmd = [BASH, runner.as_posix()]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stdout + r.stderr


def _read(p: Path) -> str:
    return p.read_bytes().decode("utf-8")


# 마커 쌍이 있는 파일 — 마커 밖 바이트가 같아야 한다
CASES = {
    "끝_마커_뒤_빈_줄": _doc(BEGIN, "old", END, "", "## mine"),
    "시작_마커_앞_빈_줄": _doc("# top", "", "", BEGIN, "old", END),
    "파일_끝_줄바꿈": _doc("# top", BEGIN, "old", END),
    "CRLF_파일": _doc("# top", "", BEGIN, "old", END, "", "## mine", eol=CRLF),
}


@pytest.mark.parametrize("impl", IMPLS)
@pytest.mark.parametrize("case", list(CASES))
def test_마커_밖은_바이트_그대로다(impl, case, tmp_path):
    dest = tmp_path / "dest.md"
    before = CASES[case]
    dest.write_bytes(before.encode("utf-8"))
    _run(impl, tmp_path, dest)
    once = _read(dest)
    got, want = _split(once), _split(before)
    assert got is not None, "병합 뒤 진짜 마커 쌍이 없다"
    assert NEW in got[1], "마커 구간이 새 블록으로 바뀌지 않았다"
    assert (got[0], got[2]) == (want[0], want[2]), (
        f"마커 밖이 바뀌었다 — 앞 {want[0]!r} → {got[0]!r} · 뒤 {want[2]!r} → {got[2]!r}")
    _run(impl, tmp_path, dest)
    assert _read(dest) == once, "2회차에 또 바뀌었다 (SR-04)"


@pytest.mark.parametrize("impl", IMPLS)
def test_끝_마커가_없으면_사용자_줄을_지우지_않는다(impl, tmp_path):
    """🔴 두 번 돌린다 — 첫 실행이 시작 마커를 하나 더 붙이면 둘째 실행이 그 사이를 지운다."""
    dest = tmp_path / "dest.md"
    dest.write_bytes(_doc("# top", BEGIN, "old", "## mine").encode("utf-8"))
    for n in (1, 2):
        _run(impl, tmp_path, dest)
        lines = _read(dest).splitlines()
        for line in ("# top", "## mine"):
            assert line in lines, f"{n}회차에 {line!r} 가 사라졌다"


@pytest.mark.parametrize("impl", IMPLS)
def test_인용문_속_마커는_마커가_아니다(impl, tmp_path):
    quoted = f"규칙: '{BEGIN}' 줄은 고치지 않는다"
    dest = tmp_path / "dest.md"
    dest.write_bytes(_doc("# top", quoted, "## mine").encode("utf-8"))
    _run(impl, tmp_path, dest)
    once = _read(dest)
    lines = once.splitlines()
    for line in ("# top", quoted, "## mine"):
        assert line in lines, f"{line!r} 가 사라졌다"
    assert len(_marker(BEGIN).findall(once)) == 1, "진짜 시작 마커 줄이 하나여야 한다"
    got = _split(once)
    assert got is not None and NEW in got[1], "블록이 들어가지 않았다"
    _run(impl, tmp_path, dest)
    assert _read(dest) == once, "2회차에 또 바뀌었다 (SR-04)"


@pytest.mark.parametrize("impl", IMPLS)
def test_마커가_없는_파일에는_블록을_한_번_넣는다(impl, tmp_path):
    """대조군 — 둘 다 이미 받는다. 어디에 넣는지(앞 · 뒤)는 구현마다 다른 정책이라 묻지 않는다."""
    dest = tmp_path / "dest.md"
    dest.write_bytes(_doc("# top", "## mine").encode("utf-8"))
    _run(impl, tmp_path, dest)
    once = _read(dest)
    lines = once.splitlines()
    for line in ("# top", "## mine"):
        assert line in lines, f"{line!r} 가 사라졌다"
    got = _split(once)
    assert got is not None and NEW in got[1], "블록이 들어가지 않았다"
    _run(impl, tmp_path, dest)
    assert _read(dest) == once, "2회차에 또 바뀌었다 (SR-04)"
