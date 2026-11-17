"""hook 실행기 `hooks/run_python.sh` — 장치에서 python 을 고르는 규범을 잠근다.

설계: [DD-RM-85]<!--r679743071955--> · 요구 [SR-218]<!--r449119878828--> · 대기열 `Q-325`.

🔴 **이 시험이 막는 것은 «이름 하나에 묶인 hook» 이다** — 선언이 `python <경로>` 꼴이라
   `python` 이 없고 `python3` 만 있는 장치(conda 를 뺀 macOS)에서 hook 이 전부 127 로 끝났다
   (2026-10-28 · 2026-11-17 Mac mini 재현). 오류는 세션에 거의 안 보인다.

가짜 `python` · `python3` 를 임시 폴더에 두고 `PATH` 를 그 폴더 하나로 좁혀 고르기만 잰다.
마지막 시험 하나만 이 장치의 진짜 python 으로 hook 하나를 실행기를 거쳐 돌린다.
"""
from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "hooks" / "run_python.sh"

SH = shutil.which("sh")
pytestmark = pytest.mark.skipif(SH is None, reason="POSIX sh 가 없다")


def _fake(bin_dir: Path, name: str, *, check_exit: int = 0) -> None:
    """판 확인(`-c`)에는 check_exit 로 답하고, 실행되면 제 이름 · 인자 · 표준 입력 첫 줄을 찍는다.

    `cat` 같은 밖 명령을 쓰지 않는다 — `PATH` 를 이 폴더 하나로 좁히기 때문이다.
    """
    p = bin_dir / name
    p.write_text(
        "#!/bin/sh\n"
        # 판 확인 쪽도 표준 입력을 한 줄 읽는다 — 확인에 입력을 막지 않으면 payload 가 여기서 사라진다
        f'if [ "$1" = "-c" ]; then IFS= read -r _; exit {check_exit}; fi\n'
        'IFS= read -r line\n'
        f'echo "picked:{name} args:$* stdin:$line"\n',
        encoding="utf-8", newline="\n")
    p.chmod(p.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def _env(bin_dir: Path) -> dict:
    """`PATH` 는 가짜 폴더 하나 · 임시 폴더(`TMPDIR`)는 시험마다 따로 — 장치의 진짜 캐시를 건드리지 않는다."""
    env = {k: v for k, v in os.environ.items() if k.upper() not in ("PATH", "TMPDIR")}
    env["PATH"] = str(bin_dir)
    tmp = bin_dir.parent / "tmp"
    tmp.mkdir(exist_ok=True)
    env["TMPDIR"] = str(tmp)
    return env


def _run(bin_dir: Path, *args: str, stdin: str = "{\"k\":1}\n") -> subprocess.CompletedProcess:
    return subprocess.run([SH, str(RUNNER), *args], input=stdin, env=_env(bin_dir),
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          timeout=60)


def _cache(bin_dir: Path) -> Path:
    return bin_dir.parent / "tmp" / "aas_hook_python.cache"


def _sh_path(bin_dir: Path) -> str:
    """sh 가 보는 `PATH` 값 — Windows 에서는 MSYS 가 `/c/…` 꼴로 바꾼다."""
    return subprocess.run([SH, "-c", 'printf %s "$PATH"'], env=_env(bin_dir),
                          capture_output=True, text=True).stdout


@pytest.fixture
def bin_dir(tmp_path: Path) -> Path:
    d = tmp_path / "bin"
    d.mkdir()
    return d


def test_python_이_있으면_python_을_먼저_고른다(bin_dir):
    """이미 돌던 장치는 같은 python 으로 돈다 — SR-218 둘째 문장."""
    _fake(bin_dir, "python")
    _fake(bin_dir, "python3")
    r = _run(bin_dir, "x.py")
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("picked:python "), r.stdout


def test_python3_만_있어도_돈다(bin_dir):
    """이 묶음의 목적 — conda 를 뺀 macOS 의 꼴."""
    _fake(bin_dir, "python3")
    r = _run(bin_dir, "x.py")
    assert r.returncode == 0, r.stderr
    assert r.stdout.startswith("picked:python3 "), r.stdout


def test_판_확인에_실패한_후보는_건너뛴다(bin_dir):
    """껍데기(스토어 안내 · 명령줄 도구 없는 /usr/bin/python3)와 판 미달을 같은 길로 떨군다."""
    _fake(bin_dir, "python", check_exit=1)
    _fake(bin_dir, "python3")
    r = _run(bin_dir, "x.py")
    assert r.stdout.startswith("picked:python3 "), (r.stdout, r.stderr)


def test_판_확인은_표준_입력을_먹지_않는다(bin_dir):
    """payload(표준 입력)는 고른 해석기가 그대로 받는다."""
    _fake(bin_dir, "python3")
    r = _run(bin_dir, "x.py", stdin="PAYLOAD-LINE\n")
    assert "stdin:PAYLOAD-LINE" in r.stdout, r.stdout


def test_인자를_그대로_넘긴다(bin_dir):
    _fake(bin_dir, "python3")
    r = _run(bin_dir, "some/hook.py", "--mode", "stop")
    assert "args:some/hook.py --mode stop" in r.stdout, r.stdout


def test_하나도_못_찾으면_한_줄을_내고_exit_0(bin_dir):
    """작업을 막지 않는다(SR-27) — exit 2 는 도구를 막거나 턴을 붙잡는다."""
    _fake(bin_dir, "python", check_exit=1)
    r = _run(bin_dir, "x.py")
    assert r.returncode == 0
    assert r.stdout == ""
    assert "python 을 찾지 못했다" in r.stderr
    assert "python3" in r.stderr and "python" in r.stderr   # 무엇을 왜 떨어뜨렸나


def test_고른_이름을_남기고_다음에는_다시_고르지_않는다(bin_dir):
    """판 확인은 python 을 한 번 더 띄운다 — hook 마다 하면 도구 호출마다 늘어난다(2026-11-17 실측)."""
    _fake(bin_dir, "python")
    _run(bin_dir, "x.py")
    assert _cache(bin_dir).read_text(encoding="utf-8").splitlines()[1] == "python"
    _fake(bin_dir, "python", check_exit=1)       # 이제 판 확인에 실패하는 꼴로 바꿔도
    r = _run(bin_dir, "x.py")
    assert r.stdout.startswith("picked:python "), r.stdout   # 남긴 것을 쓴다 — 확인을 안 돌렸다


def test_PATH_가_바뀌면_다시_고른다(bin_dir):
    """남긴 이름이 아직 있어도 다른 `PATH` 에서 고른 것이면 쓰지 않는다 — conda 를 켜고 끈 두 길."""
    _fake(bin_dir, "python", check_exit=1)       # 지금 PATH 에서는 python 이 판 확인에 실패한다
    _fake(bin_dir, "python3")
    _cache(bin_dir).parent.mkdir(exist_ok=True)
    _cache(bin_dir).write_text("/somewhere/else\npython\n", encoding="utf-8", newline="\n")
    r = _run(bin_dir, "x.py")
    assert r.stdout.startswith("picked:python3 "), r.stdout


def test_남긴_이름이_없어졌으면_다시_고른다(bin_dir):
    _fake(bin_dir, "python")
    _fake(bin_dir, "python3")
    _run(bin_dir, "x.py")
    (bin_dir / "python").unlink()
    r = _run(bin_dir, "x.py")
    assert r.stdout.startswith("picked:python3 "), r.stdout


def test_남긴_값이_python_이름이_아니면_믿지_않는다(bin_dir):
    """공유 임시 폴더에 남이 둔 값으로 아무 실행 파일이나 띄우지 않는다."""
    _fake(bin_dir, "python3")
    _fake(bin_dir, "evil")
    _cache(bin_dir).parent.mkdir(exist_ok=True)
    _cache(bin_dir).write_text(f"{_sh_path(bin_dir)}\nevil\n", encoding="utf-8", newline="\n")
    r = _run(bin_dir, "x.py")
    assert r.stdout.startswith("picked:python3 "), r.stdout


def test_진짜_python_으로_hook_하나가_돈다(bin_dir):
    """이 장치의 python 을 `python3` 이름으로만 두고 읽기만 하는 hook 을 돌린다."""
    real = Path(sys.executable)
    w = bin_dir / "python3"
    w.write_text(f'#!/bin/sh\nexec "{real.as_posix()}" "$@"\n', encoding="utf-8", newline="\n")
    w.chmod(w.stat().st_mode | stat.S_IXUSR)
    payload = '{"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"ls"}}\n'
    r = _run(bin_dir, str(ROOT / "hooks" / "stdin_python_guard.py"), stdin=payload)
    assert r.returncode == 0, r.stderr
    assert "찾지 못했다" not in r.stderr
