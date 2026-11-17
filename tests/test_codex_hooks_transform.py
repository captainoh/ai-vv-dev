"""Codex hook 선언 변환기 — 산출물의 «꼴» 을 잠근다.

🔴 **이 시험이 막는 것은 조용한 침묵이다** — 변환기가 원본의 `timeout` 을 버려
   표면 검토 hook 이 Codex 기본값 600초에 끊겼다(대기열 `Q-454` · SDD §18.5.2).
   변환은 오류 없이 끝나므로 산출물을 읽어야만 보인다.
"""
from __future__ import annotations

import json
import shutil
import subprocess

import pytest

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HANDLER = ROOT / "adapters" / "claude_hooks_to_codex" / "handler.ps1"

PWSH = shutil.which("pwsh") or shutil.which("powershell")
pytestmark = pytest.mark.skipif(PWSH is None, reason="PowerShell 이 없다")


@pytest.fixture(scope="module")
def built(tmp_path_factory) -> dict:
    out = tmp_path_factory.mktemp("codex")
    r = subprocess.run(
        [PWSH, "-NoProfile", "-NonInteractive", "-File", str(HANDLER),
         "-Src", str(ROOT / "hooks"), "-Dest", str(out), "-RepoRoot", str(ROOT)],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stderr
    return json.loads((out / "hooks.json").read_text(encoding="utf-8"))


def _source() -> dict:
    return json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))


def _script(cmd: str) -> str:
    """명령에서 부르는 스크립트 파일 이름 — 원본과 산출물을 짝짓는 열쇠."""
    for tok in cmd.replace('"', " ").split():
        if tok.endswith(".py"):
            return Path(tok).name
    return cmd


def _pairs(built: dict):
    """(이벤트, 원본 핸들러, 산출물 핸들러) — 같은 차례로 옮겨진다."""
    src = _source()["hooks"]
    for ev, groups in built["hooks"].items():
        for sg, og in zip(src[ev], groups):
            for sh, oh in zip(sg["hooks"], og["hooks"]):
                assert _script(sh["command"]) == _script(oh["command"]), (ev, sh, oh)
                yield ev, sh, oh


def test_최상위는_description_과_hooks_뿐이다(built):
    """다른 열쇠는 Codex 가 파싱 오류로 거부한다(실측)."""
    assert set(built) == {"description", "hooks"}


def test_원본의_시간_상한을_그대로_옮긴다(built):
    with_t = [(ev, sh, oh) for ev, sh, oh in _pairs(built) if "timeout" in sh]
    assert with_t, "원본에 timeout 을 가진 줄이 없다 — 시험의 전제가 깨졌다"
    for ev, sh, oh in with_t:
        assert oh.get("timeout") == int(sh["timeout"]), (ev, oh)


def test_원본에_없는_줄은_칸을_만들지_않는다(built):
    """그 harness 기본값(600초)에 맡긴다 — SDD §18.5.2."""
    rest = [(ev, oh) for ev, sh, oh in _pairs(built) if "timeout" not in sh]
    assert rest and all("timeout" not in oh for _, oh in rest)


def test_harness_변수를_남기지_않는다(built):
    blob = json.dumps(built, ensure_ascii=False)
    assert "CLAUDE_PLUGIN_ROOT" not in blob
    assert "CLAUDE_PROJECT_DIR" not in blob


def test_command_는_감싸지_않고_commandwindows_만_감싼다(built):
    """`command` 에 cmd.exe 를 붙이면 macOS·Linux 에서 hook 이 조용히 죽는다(2026-09-18)."""
    for _, _, oh in _pairs(built):
        assert not oh["command"].startswith("cmd.exe")
        assert oh["commandWindows"] == "cmd.exe /c " + oh["command"]
