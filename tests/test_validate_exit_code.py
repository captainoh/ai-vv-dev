# -*- coding: utf-8 -*-
"""`-Validate` 가 결손을 종료 코드로 내는가 (요구 SR-139 · SR-13 · 설계 DD-TM-02 §13.1 · DD-TM-01 §5).

부르는 쪽(공개본 내보내기 1겹의 «설치 확인» · «적용 확인» · 동기화 3단계)은 출력이 아니라 종료 코드로 가른다.
결손이 있는데 0 이면 결손이 «통과» 로 읽힌다(대기열 Q-479).

🔴 실제 홈을 건드리지 않는다 — 스크립트를 임시 저장소 뿌리에 옮기고 `USERPROFILE` · `HOME` 을 임시 폴더로 돌린다.
   저장소 뿌리의 `local.config.yaml`(장치 설정 · CLI 뿌리를 실제 홈에 둘 수 있다)은 옮기지 않는다.
🔴 부르는 꼴은 내보내기 관문과 같다 — `pwsh -Command "& '<스크립트>' …"`(`scripts/export_public.py` 의 `pwsh_cmd`).
🔴 도구(PowerShell · git)가 없으면 건너뛴다.

경위: documents/Works/validate_exit_code_q479/work_plan.md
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
PWSH = shutil.which("pwsh") or shutil.which("powershell")
GIT = shutil.which("git")

pytestmark = pytest.mark.skipif(not (PWSH and GIT), reason="PowerShell 이나 git 이 없다")


def _skill(root: Path, folder: str, name: str, description: str = "시험용") -> None:
    d = root / "skills" / folder
    d.mkdir(parents=True)
    fm = f"---\nname: {name}\n" + (f"description: {description}\n" if description else "") + "---\n\n# x\n"
    (d / "SKILL.md").write_bytes(fm.encode("utf-8"))


def _repo(tmp_path: Path) -> Path:
    """스크립트와 그 입력만 옮긴 임시 저장소 뿌리 — 장치 설정은 옮기지 않는다."""
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "install", root / "install")
    shutil.copytree(ROOT / "scripts" / "messages", root / "scripts" / "messages")   # 안내 사전(DD-TM-14)
    shutil.copytree(ROOT / "profiles", root / "profiles")
    shutil.copy2(ROOT / "manifest.yaml", root / "manifest.yaml")
    (root / "skills").mkdir()
    return root


def _run(root: Path, home: Path, script: str, *args: str) -> subprocess.CompletedProcess:
    quoted = "'" + str(root / "install" / script).replace("'", "''") + "'"
    cmd = [PWSH, "-NoProfile", "-NonInteractive", "-Command",
           f"[Console]::OutputEncoding = [Text.Encoding]::UTF8; & {quoted} {' '.join(args)}".rstrip()]
    env = dict(os.environ, USERPROFILE=str(home), HOME=str(home))
    return subprocess.run(cmd, cwd=str(root), env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)


def _ws_arg(ws: Path) -> str:
    return "-WorkspaceRoot '" + str(ws).replace("'", "''") + "'"


# ── 배포기 `install.ps1 -Validate` ─────────────────────────────────────────

def test_배포기_결손이_없으면_0(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    r = _run(root, home, "install.ps1", "-Validate")
    assert r.returncode == 0, r.stdout + r.stderr


def test_배포기_중복_이름이면_0_이_아니다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _skill(root, "b", "alpha")
    r = _run(root, home, "install.ps1", "-Validate")
    assert r.returncode != 0, r.stdout + r.stderr
    assert "alpha" in r.stdout + r.stderr          # 결손은 화면에도 보인다


def test_배포기_결손은_끝에서_한_번_다_보인_뒤_낸다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha", description="")     # description 누락
    _skill(root, "b", "beta")
    _skill(root, "c", "beta")                      # 중복 이름
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode != 0, out
    assert "description" in out and "beta" in out  # 첫 결손에서 멈추지 않았다


# ── 배포기 — 미등록 자산 (Q-481 · 설계 DD-TM-01 §5 · 시험 계획 IT-45) ──────────

def _directives(root: Path, *extra: str) -> None:
    """`manifest.yaml` 의 `directives` 규칙이 맡는 파일(원본 + overlay 셋)과 덧붙일 파일."""
    d = root / "directives"
    d.mkdir()
    for name in ("common.md", "claude.partial.md", "gemini.partial.md", "codex.partial.md", *extra):
        (d / name).write_bytes(b"# x\n")


def test_배포기_규칙에_없는_자산_파일은_결손이다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, "stray.md")                  # 어느 규칙의 src · overlay 에도 없다
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode != 0, out
    assert MA.has_parts(out, "install.validate_unregistered", "en") and "stray.md" in out


def test_배포기_none_규칙_아래_파일은_결손이_아니다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    (root / "profiles" / "new_input.md").write_bytes(b"# x\n")   # profiles 는 mode: none
    r = _run(root, home, "install.ps1", "-Validate")
    assert r.returncode == 0, r.stdout + r.stderr


def test_배포기_overlay_파일은_결손이_아니다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root)                              # 원본 하나 + overlay 셋뿐
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert MA.message_head("install.validate_unregistered", "en") not in out


def test_배포기_숨김_속성_파일은_자산으로_세지_않는다(tmp_path):
    """탐색기가 남기는 숨김 파일이 규칙 밖에 있어도 결손이 아니다(대기열 Q-497 · 설계 DD-TM-01 §5)."""
    if os.name != "nt":
        pytest.skip("숨김 속성은 Windows 에만 있다")
    import ctypes
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, "Thumbs.db")
    hidden = 0x2                                   # FILE_ATTRIBUTE_HIDDEN — 셸 명령(attrib)에 기대지 않는다
    assert ctypes.windll.kernel32.SetFileAttributesW(str(root / "directives" / "Thumbs.db"), hidden)
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert MA.message_head("install.validate_unregistered", "en") not in out


def test_배포기_점_이름_파일은_자산으로_세지_않는다(tmp_path):
    """다른 장치에서 옮겨 온 .DS_Store 는 숨김 속성이 없어도 결손이 아니다 — 장치마다 답이 같다(Q-497)."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, ".DS_Store")
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert MA.message_head("install.validate_unregistered", "en") not in out


def test_배포기_장치가_남기지_않는_점_이름_파일은_결손이다(tmp_path):
    """규칙 밖 점 이름 자산은 결손이다 — 점 이름 전부를 숨김으로 보면 잊은 등록이 «통과» 로 읽힌다(Q-507 · 설계 DD-TM-01 §5)."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, ".real.md")
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode != 0, out
    assert MA.has_parts(out, "install.validate_unregistered", "en") and ".real.md" in out


def test_배포기_점_이름_폴더_아래_파일은_결손이다(tmp_path):
    """점 이름 «폴더» 아래 규칙 밖 파일도 결손이다(Q-507)."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root)
    (root / "directives" / ".cfg").mkdir()
    (root / "directives" / ".cfg" / "x.json").write_bytes(b"{}\n")
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode != 0, out
    assert MA.has_parts(out, "install.validate_unregistered", "en") and ".cfg/x.json" in out


def test_배포기_AppleDouble_파일은_자산으로_세지_않는다(tmp_path):
    """Finder 가 남기는 `._이름` 곁 파일은 결손이 아니다(Q-507)."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, "._common.md")
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert MA.message_head("install.validate_unregistered", "en") not in out


def test_배포기_속성_없는_Thumbs_db_는_자산으로_세지_않는다(tmp_path):
    """다른 장치로 옮겨 숨김 속성이 사라진 Windows 탐색기 파일도 결손이 아니다 — .DS_Store 의 거울 꼴(Q-507)."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _directives(root, "Thumbs.db", "desktop.ini")
    r = _run(root, home, "install.ps1", "-Validate")
    out = r.stdout + r.stderr
    assert r.returncode == 0, out
    assert MA.message_head("install.validate_unregistered", "en") not in out


# ── 배포기의 CLI 감지 — 설치된 CLI 에만 배포한다(설계 `SDD_deploy` 030 «배포의 규칙» · asset_sync Phase 15) ──

def _codex_on(root: Path) -> None:
    """예시 설정처럼 Codex 를 켠다 — 설치 블록을 따른 사람의 장치 설정이다."""
    (root / "local.config.yaml").write_bytes(b"clis:\n  codex:\n    enabled: true\n")


def test_배포기_감지_폴더가_없는_CLI_는_켜져_있어도_건너뛴다(tmp_path):
    """🔴 2026-11-30 Mac 회차 — `~/.codex` 의 상위(홈)를 보아 늘 «설치됨» 이었다."""
    root, home = _repo(tmp_path), tmp_path / "home"
    home.mkdir()
    _skill(root, "a", "alpha")
    _codex_on(root)
    r = _run(root, home, "install.ps1", "-DryRun")
    out = r.stdout + r.stderr
    assert "CLI 'codex' active" not in out, out
    assert "CLI 'claude' active" not in out, out           # `~/.claude` 도 같은 꼴이었다
    assert not (home / ".codex").exists()


def test_배포기_감지_폴더가_있으면_배포한다(tmp_path):
    root, home = _repo(tmp_path), tmp_path / "home"
    (home / ".codex").mkdir(parents=True)
    (home / ".claude").mkdir()
    _skill(root, "a", "alpha")
    _codex_on(root)
    r = _run(root, home, "install.ps1", "-DryRun")
    out = r.stdout + r.stderr
    assert "CLI 'codex' active" in out, out
    assert "CLI 'claude' active" in out, out


# ── 적용기 `bootstrap_profile.ps1 -Validate` ───────────────────────────────

def test_적용기_적용_전_빈_작업공간이면_0_이_아니다(tmp_path):
    root, home, ws = _repo(tmp_path), tmp_path / "home", tmp_path / "ws"
    home.mkdir()
    ws.mkdir()
    r = _run(root, home, "bootstrap_profile.ps1", _ws_arg(ws), "-Validate")
    assert r.returncode != 0, r.stdout + r.stderr


def test_적용기_적용한_뒤면_0(tmp_path):
    root, home, ws = _repo(tmp_path), tmp_path / "home", tmp_path / "ws"
    home.mkdir()
    ws.mkdir()
    a = _run(root, home, "bootstrap_profile.ps1", _ws_arg(ws), "-SkipMcp")
    assert a.returncode == 0, a.stdout + a.stderr
    r = _run(root, home, "bootstrap_profile.ps1", _ws_arg(ws), "-Validate")
    assert r.returncode == 0, r.stdout + r.stderr


# ── 동기화 `sync_all.ps1` — 실제 배포를 돌리지 않고 꼴만 잰다 ──────────────

def test_동기화는_검증의_종료_코드를_넘겨받는다():
    text = (ROOT / "install" / "sync_all.ps1").read_text(encoding="utf-8")
    m = re.search(r"&\s*\$InstallScript\s+-Validate\b[^\n]*\n(.*)", text, re.S)
    assert m, "3단계의 `& $InstallScript -Validate` 를 못 찾았다"
    after = m.group(1)
    assert "$LASTEXITCODE" in after, "3단계 뒤에 그 종료 코드를 읽어야 한다"
    assert re.search(r"^\s*exit\s+\$", after, re.M), "끝에서 그 값으로 끝나야 한다"
