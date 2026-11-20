"""Codex hook 선언 변환기 — 산출물의 «꼴» 을 잠근다.

🔴 **이 시험이 막는 것은 조용한 침묵이다** — 변환기가 원본의 `timeout` 을 버려
   표면 검토 hook 이 Codex 기본값 600초에 끊겼다(대기열 `Q-454` · SDD §18.5.2).
   변환은 오류 없이 끝나므로 산출물을 읽어야만 보인다.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys

import pytest

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402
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
        # 해석기 이름만 다를 수 있다 — POSIX 칸은 장치에서 고른 이름 · Windows 칸은 python([DD-RM-85]<!--r679743071955-->)
        rest = oh["command"].split(" ", 1)[1]
        assert oh["commandWindows"] == "cmd.exe /c python " + rest


# ── 해석기 이름 — 배포하는 장치에서 고른다([DD-RM-85]<!--r679743071955--> · 대기열 `Q-325`) ──

def _fake_python(bin_dir: Path, name: str, ok: bool) -> None:
    """판 확인에 ok 로 답하는 가짜 해석기 — Windows 는 `.cmd`, 그 밖은 sh 스크립트."""
    import os
    import stat
    if os.name == "nt":
        (bin_dir / f"{name}.cmd").write_text(f"@exit /b {0 if ok else 1}\r\n", encoding="ascii")
    else:
        p = bin_dir / name
        p.write_text(f"#!/bin/sh\nexit {0 if ok else 1}\n", encoding="utf-8", newline="\n")
        p.chmod(p.stat().st_mode | stat.S_IXUSR)


def build_with(tmp_path: Path, command: str, fakes: dict) -> dict:
    """원본 한 줄짜리 선언과 가짜 PATH 로 변환기를 돌린다."""
    import os
    src = tmp_path / "hooks"
    src.mkdir()
    (src / "hooks.json").write_text(json.dumps({"hooks": {"Stop": [{"hooks": [
        {"type": "command", "command": command}]}]}}), encoding="utf-8")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, ok in fakes.items():
        _fake_python(bin_dir, name, ok)
    env = dict(os.environ)
    env["PATH"] = str(bin_dir)
    out = tmp_path / "out"
    r = subprocess.run(
        [PWSH, "-NoProfile", "-NonInteractive", "-File", str(HANDLER),
         "-Src", str(src), "-Dest", str(out), "-RepoRoot", "/repo"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    assert r.returncode == 0, r.stderr
    return json.loads((out / "hooks.json").read_text(encoding="utf-8"))["hooks"]["Stop"][0]["hooks"][0]


LAUNCHER = 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" "${CLAUDE_PLUGIN_ROOT}/hooks/x.py" --mode stop'


def test_실행기를_벗기고_POSIX_칸은_장치에서_고른_이름이다(tmp_path):
    """python 이 판 확인에 실패하고 python3 가 돌면 POSIX 칸은 python3 — 생성물에 sh 를 남기지 않는다."""
    h = build_with(tmp_path, LAUNCHER, {"python": False, "python3": True})
    assert h["command"] == "python3 /repo/hooks/x.py --mode stop", h
    assert "run_python.sh" not in json.dumps(h)


def test_Windows_칸은_python_그대로다(tmp_path):
    """cmd.exe 는 실행기를 못 돌린다 — Windows 칸의 이름은 고르지 않는다."""
    h = build_with(tmp_path, LAUNCHER, {"python": False, "python3": True})
    assert h["commandWindows"] == "cmd.exe /c python /repo/hooks/x.py --mode stop", h


def test_python_이_돌면_python_을_고른다(tmp_path):
    h = build_with(tmp_path, LAUNCHER, {"python": True, "python3": True})
    assert h["command"].startswith("python /repo/"), h


def test_하나도_못_찾으면_python_을_두고_멈추지_않는다(tmp_path):
    h = build_with(tmp_path, LAUNCHER, {})
    assert h["command"].startswith("python /repo/"), h


def test_옛_꼴_python_명령도_고른_이름으로_바뀐다(tmp_path):
    h = build_with(tmp_path, 'python "${CLAUDE_PLUGIN_ROOT}/hooks/x.py"', {"python3": True})
    assert h["command"] == "python3 /repo/hooks/x.py", h


def test_저장소_경로에_공백이_있으면_쓰지_않고_멈춘다(tmp_path):
    """공백 든 저장소 경로는 인자가 갈린 깨진 선언이 된다 — 쓰지 않고 멈추고, 있던 생성물은 덮지 않는다(대기열 Q-502 · SDD §18.5)."""
    out = tmp_path / "out"
    out.mkdir()
    before = '{"sentinel": true}\n'
    (out / "hooks.json").write_text(before, encoding="utf-8", newline="\n")
    q = lambda p: "'" + str(p).replace("'", "''") + "'"
    # 🔴 오류 줄을 UTF-8 로 받으려면 -Command 로 출력 인코딩을 먼저 맞춘다(-File 은 장치 코드 페이지로 낸다)
    r = subprocess.run(
        [PWSH, "-NoProfile", "-NonInteractive", "-Command",
         f"[Console]::OutputEncoding = [Text.Encoding]::UTF8; & {q(HANDLER)} -Src {q(ROOT / 'hooks')} "
         f"-Dest {q(out)} -RepoRoot {q(tmp_path / 'a b' / 'repo')}"],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode != 0, r.stdout + r.stderr
    # 이름으로 단언한다 — 인자 없이 부른 어댑터는 영어로 낸다(DD-TM-14)
    assert MA.message_head("adapter.repo_path_space", "en") in r.stdout + r.stderr, r.stdout + r.stderr
    assert (out / "hooks.json").read_text(encoding="utf-8") == before
