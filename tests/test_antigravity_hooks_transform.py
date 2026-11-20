"""Antigravity hook 선언 변환기 — 산출물의 «꼴» 을 잠근다.

🔴 **이 시험이 막는 것은 2026-09-11 의 실사고다** — PowerShell 변수는 대소문자를
   가리지 «않아서» 지역 변수 `$grouped` 가 배열 `$GROUPED` 를 통째로 덮어썼다.
   그 결과 `PostToolUse` 가 `matcher` 없이 «평면» 으로 나왔는데,
   그 harness 는 그것을 **오류 없이 받고 아무것도 안 건다** — 조용한 침묵이다.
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
HANDLER = ROOT / "adapters" / "claude_hooks_to_antigravity" / "handler.ps1"

PWSH = shutil.which("pwsh") or shutil.which("powershell")
pytestmark = pytest.mark.skipif(PWSH is None, reason="PowerShell 이 없다")


@pytest.fixture(scope="module")
def built(tmp_path_factory) -> dict:
    out = tmp_path_factory.mktemp("agy")
    r = subprocess.run(
        [PWSH, "-NoProfile", "-NonInteractive", "-File", str(HANDLER),
         "-Src", str(ROOT / "hooks"), "-Dest", str(out), "-RepoRoot", str(ROOT)],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode == 0, r.stderr
    return json.loads((out / "hooks.json").read_text(encoding="utf-8"))


def test_최상위는_hook_이름이다(built):
    """🔴 이벤트가 아니다 — Claude·Codex 와 한 단이 다르다."""
    assert "ai-agent-skills" in built
    warn = [k for k in built if "DO-NOT-EDIT" in k]
    assert warn, "경고 표시가 없다"
    # 🔴 경고는 «비활성 hook» 이어야 한다 — 값이 문자열이면 파일 전체가 파싱에 실패한다
    assert built[warn[0]] == {"enabled": False}
    assert all(isinstance(v, dict) for v in built.values()), "값은 전부 hook 명세여야 한다"


def test_명령에_인용부호가_없다(built):
    """🔴 따옴표로 감싼 경로는 그 harness 에서 «조용히 실패» 한다(2026-09-11 실측)."""
    for ev, items in built["ai-agent-skills"].items():
        flat = [h for x in items for h in (x.get("hooks") or [x])]
        for h in flat:
            assert chr(34) not in h["command"], (ev, h["command"])


def test_도구_이벤트는_matcher_묶음이다(built):
    ptu = built["ai-agent-skills"]["PostToolUse"]
    assert isinstance(ptu, list) and set(ptu[0]) == {"matcher", "hooks"}


def test_matcher_가_그_harness_의_편집도구를_가리킨다(built):
    """Claude 이름을 그대로 두면 «아무것도 안 걸리고 오류도 안 난다»."""
    m = built["ai-agent-skills"]["PostToolUse"][0]["matcher"]
    assert "replace_file_content" in m
    assert "Write" not in m and "MultiEdit" not in m


def test_stop_은_평면이다(built):
    """🔴 묶음을 씌우면 그 harness 가 못 읽는다."""
    for ev in ("Stop", "PreInvocation", "PostInvocation"):
        items = built["ai-agent-skills"][ev]
        assert items and all("matcher" not in x for x in items), ev
        assert all(x.get("type") == "command" for x in items), ev


def test_sessionstart_는_preinvocation_으로_간다(built):
    cmds = [x["command"] for x in built["ai-agent-skills"]["PreInvocation"]]
    assert any("session_handoff_notice" in c for c in cmds)


def test_sessionend_는_버려진다(built):
    """자리가 «없다» — 조용히 빠지지 않고 SyRS §4 가 그 사실을 갖는다."""
    assert "SessionEnd" not in built["ai-agent-skills"]


def test_미룬_환기를_꺼내는_자리가_있다(built):
    cmds = [x["command"] for x in built["ai-agent-skills"]["PostInvocation"]]
    assert any("agy_notice_drain" in c for c in cmds)


def test_harness_변수를_남기지_않는다(built):
    """배포 시점에 박는다 — 그 harness 에는 그 변수가 없다(SDD §18.5.1)."""
    blob = json.dumps(built, ensure_ascii=False)
    assert "CLAUDE_PLUGIN_ROOT" not in blob
    assert "CLAUDE_PROJECT_DIR" not in blob


def test_cmd_를_두_번_감싸지_않는다(built):
    """그 harness 가 이미 `cmd /c` 로 감싼다(실측) — 우리가 또 감싸면 깨진다."""
    blob = json.dumps(built, ensure_ascii=False)
    assert "cmd.exe /c" not in blob


def _source_timeouts() -> dict[str, int]:
    """원본 `hooks/hooks.json` 에서 `timeout` 을 가진 줄 — 스크립트 파일 이름 → 초."""
    src = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
    out = {}
    for groups in src["hooks"].values():
        for g in groups:
            for h in g["hooks"]:
                if "timeout" in h:
                    # 스크립트(.py)를 열쇠로 — 앞의 실행기(run_python.sh)가 아니다(DD-RM-85 · `Q-325`)
                    script = next(t for t in h["command"].split('"') if t.endswith(".py"))
                    out[Path(script).name] = int(h["timeout"])
    return out


def test_원본의_시간_상한을_그대로_옮긴다(built):
    """🔴 60 을 박으면 표면 검토 hook 이 60초에 끊긴다 — 대기열 `Q-454` · SDD §18.5.2."""
    want = _source_timeouts()
    assert want, "원본에 timeout 을 가진 줄이 없다 — 시험의 전제가 깨졌다"
    flat = [h for items in built["ai-agent-skills"].values()
            for x in items for h in (x.get("hooks") or [x])]
    for name, secs in want.items():
        got = [h["timeout"] for h in flat if name in h["command"]]
        assert got == [secs], (name, got)


def test_원본에_없는_줄은_60_이다(built):
    """그동안 박아 온 값을 그대로 둔다(조정 쪽 결정 물음 1 (가)) — 그 harness 기본값 30 이 아니다."""
    want = _source_timeouts()
    flat = [h for items in built["ai-agent-skills"].values()
            for x in items for h in (x.get("hooks") or [x])]
    rest = [h for h in flat if not any(n in h["command"] for n in want)]
    assert rest and all(h["timeout"] == 60 for h in rest)


# ── 해석기 이름 — 배포하는 장치에서 고른다([DD-RM-85]<!--r679743071955--> · 대기열 `Q-325`) ──

def _fake_python(bin_dir: Path, name: str, ok: bool) -> None:
    import os
    import stat
    if os.name == "nt":
        (bin_dir / f"{name}.cmd").write_text(f"@exit /b {0 if ok else 1}\r\n", encoding="ascii")
    else:
        p = bin_dir / name
        p.write_text(f"#!/bin/sh\nexit {0 if ok else 1}\n", encoding="utf-8", newline="\n")
        p.chmod(p.stat().st_mode | stat.S_IXUSR)


def _build_with(tmp_path: Path, command: str, fakes: dict) -> dict:
    import os
    src = tmp_path / "hooks"
    src.mkdir()
    (src / "hooks.json").write_text(json.dumps({"hooks": {"Stop": [{"hooks": [
        {"type": "command", "command": command}]}]}}), encoding="utf-8")
    (src / "agy_notice_drain.py").write_text("", encoding="utf-8")   # 꺼내기 줄이 생기게
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, ok in fakes.items():
        _fake_python(bin_dir, name, ok)
    env = dict(os.environ)
    env["PATH"] = str(bin_dir)
    out = tmp_path / "out"
    r = subprocess.run(
        [PWSH, "-NoProfile", "-NonInteractive", "-File", str(HANDLER),
         "-Src", str(src), "-Dest", str(out), "-RepoRoot", str(tmp_path)],
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    assert r.returncode == 0, r.stderr
    return json.loads((out / "hooks.json").read_text(encoding="utf-8"))["ai-agent-skills"]


def test_실행기를_벗기고_장치에서_고른_이름을_박는다(tmp_path):
    """Mac mini 에는 Antigravity 가 있고 python 이 없다(2026-11-17 재기) — 생성물에 sh 를 남기지 않는다."""
    ev = _build_with(tmp_path, 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" "${CLAUDE_PLUGIN_ROOT}/hooks/x.py"',
                     {"python": False, "python3": True})
    cmd = ev["Stop"][0]["command"]
    assert cmd.startswith("python3 ") and cmd.endswith("x.py"), cmd
    assert "run_python.sh" not in json.dumps(ev)


def test_꺼내기_줄도_고른_이름이다(tmp_path):
    ev = _build_with(tmp_path, 'python "${CLAUDE_PLUGIN_ROOT}/hooks/x.py"', {"python3": True})
    drain = [h["command"] for h in ev["PostInvocation"] if "agy_notice_drain" in h["command"]]
    assert drain and drain[0].startswith("python3 "), ev["PostInvocation"]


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
