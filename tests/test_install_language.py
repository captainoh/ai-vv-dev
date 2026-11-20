# -*- coding: utf-8 -*-
"""설치 안내의 언어 — 인자 없으면 영어 · `-Language ko` 면 한국어 · 모르는 값이면 영어로 알림.

설계: documents/SDD/010_SDD_deploy/030_deployer.md (DD-TM-14)
요구: SR-226(project 밖 설치 안내는 설치 때 고른 언어로, 고르지 않으면 영어)
시험 계획: IT-48(설치 안내의 언어)

🔴 바꾸지 않는 실행(-DryRun)만 돌린다 — 배포기 · 적용기는 실제 전역 경로를 건드린다.
🔴 문장을 손으로 적지 않는다 — 사전에서 이름으로 꺼낸 문장과 견준다(DD-RM-90).
🔴 도구가 없으면 건너뛴다(PowerShell · powershell-yaml · sh) — 없는 것을 실패로 알리면 빨간 상태가 정상이 된다.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
INSTALL = ROOT / "install"
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import display_language as DL  # noqa: E402
import message_assert as MA  # noqa: E402

PWSH = shutil.which("pwsh")
SH = shutil.which("sh") or shutil.which("bash")
if SH and "system32" in SH.lower():      # WSL 의 셸은 Windows 경로를 못 읽는다
    SH = None
HANGUL = re.compile(r"[가-힣]")
AVAILABLE = ", ".join(DL.available())


def _has_yaml() -> bool:
    if PWSH is None:
        return False
    r = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-Command",
                        "if (Get-Module -ListAvailable -Name powershell-yaml) { 'yes' }"],
                       capture_output=True, text=True)
    return "yes" in r.stdout


needs_pwsh = pytest.mark.skipif(PWSH is None, reason="PowerShell 이 없다")
needs_yaml = pytest.mark.skipif(not _has_yaml(), reason="PowerShell 또는 powershell-yaml 이 없다")


def _q(p) -> str:
    return "'" + str(p).replace("'", "''") + "'"


def _ps(script: Path, *args: str) -> str:
    """UTF-8 로 출력을 받는다 — -File 은 장치 코드 페이지로 낸다."""
    cmd = f"[Console]::OutputEncoding = [Text.Encoding]::UTF8; & {_q(script)} {' '.join(args)}"
    r = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-Command", cmd],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(ROOT))
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout + r.stderr


def _first_line(out: str) -> str:
    return next(line for line in out.splitlines() if line.strip())


@needs_yaml
def test_인자가_없으면_영어이고_첫머리에_고르는_법():
    out = _ps(INSTALL / "install.ps1", "-DryRun")
    assert _first_line(out) == MA.rendered("setup.language_hint", "en", available=AVAILABLE)
    assert MA.rendered("install.manifest_load", "en", path=ROOT / "manifest.yaml") in out
    assert not HANGUL.search(out), "인자 없이 돌린 안내에 한국어가 섞였다"


@needs_yaml
def test_한국어를_고르면_같은_안내가_한국어():
    out = _ps(INSTALL / "install.ps1", "-DryRun", "-Language", "ko")
    assert MA.rendered("install.manifest_load", "ko", path=ROOT / "manifest.yaml") in out
    assert MA.message_head("setup.language_hint", "en") not in out, "고른 뒤에는 고르는 법을 다시 알리지 않는다"


@needs_yaml
def test_모르는_값이면_영어로_내고_알린다():
    out = _ps(INSTALL / "install.ps1", "-DryRun", "-Language", "xx")
    assert _first_line(out) == MA.rendered("setup.unknown_language", "en", value="xx", available=AVAILABLE)
    assert MA.rendered("install.manifest_load", "en", path=ROOT / "manifest.yaml") in out


@needs_yaml
def test_동기화는_고르는_법을_한_번만_알린다():
    """동기화는 고른 언어를 배포기에 넘긴다 — 배포기를 부를 때마다 첫머리 안내가 되풀이되지 않는다."""
    out = _ps(INSTALL / "sync_all.ps1", "-DryRun")
    assert out.count(MA.message_head("setup.language_hint", "en")) == 1
    assert MA.rendered("sync.head_deploy", "en") in out


@needs_pwsh
def test_적용기도_인자가_없으면_영어(tmp_path):
    out = _ps(INSTALL / "bootstrap_profile.ps1", "-WorkspaceRoot", _q(tmp_path), "-DryRun", "-SkipMcp")
    assert _first_line(out) == MA.rendered("setup.language_hint", "en", available=AVAILABLE)
    assert MA.rendered("bootstrap.dryrun", "en") in out


@pytest.mark.skipif(SH is None, reason="sh 가 없다")
def test_macos_linux_진입은_영어_몇_줄이고_배포하지_않는다():
    r = subprocess.run([SH, (INSTALL / "install.sh").as_posix()], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = r.stdout + r.stderr
    assert r.returncode != 0, "진입 몇 줄은 배포하지 않았다는 것을 종료 코드로도 알린다"
    assert "install.ps1" in out and "-Language" in out
    assert not HANGUL.search(out), "진입 몇 줄은 늘 영어다"
    assert len([line for line in out.splitlines() if line.strip()]) <= 6, "진입 몇 줄이 자랐다 — 늘리지 않는다(DD-TM-14)"
