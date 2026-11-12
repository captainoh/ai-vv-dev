# -*- coding: utf-8 -*-
"""손으로 부른 표면 검사기도 hook 과 «같은 설정» 을 읽는다 (`Q-411`).

설계: 감시 설계 `§3.11` 설정 절([DD-RM-17]<!--r286005509756-->) · 문서 도구 설계 [DD-SK-11]<!--r341076145645-->.
종전에는 설정을 hook 만 읽어 `--cmd` 없이 부른 검사기가 늘 «검토자가 설정되지 않았다» 로 건너뛰었다
(2026-11-12 측정 — 그 길로 검토가 돈 회차가 0 이었다).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_surface as S  # noqa: E402


def _main(monkeypatch, root: Path, *extra: str) -> tuple[int, dict]:
    """`main()` 이 `run_one` 에 넘기는 검토자 명령을 잡는다 — 검토자를 부르지 않는다."""
    got: dict = {}

    def fake(root_, rel, cmd, timeout, dry, log=None, **k):
        got.update(cmd=cmd, log_arg=k.get("log_arg"))
        return 0

    monkeypatch.setattr(S, "run_one", fake)
    monkeypatch.setattr(sys, "argv",
                        ["check_surface.py", "--root", str(root), "--file", "x.md", "--no-log", *extra])
    return S.main(), got


def _config(root: Path, text: str) -> None:
    (root / ".surface_check.json").write_text(text, encoding="utf-8")


def test_reads_reviewer_from_the_repo_setting(monkeypatch, tmp_path: Path) -> None:
    """`--cmd` 가 없으면 그 저장소의 설정에서 `cmd` · `log_file_arg` 를 얻는다."""
    _config(tmp_path, json.dumps({"cmd": "reviewer --x", "log_file_arg": "--log-file"}))
    rc, got = _main(monkeypatch, tmp_path)
    assert rc == 0
    assert got == {"cmd": "reviewer --x", "log_arg": "--log-file"}


def test_no_setting_still_skips_as_before(monkeypatch, tmp_path: Path) -> None:
    """설정이 없으면 검토자 명령도 없다 — 검사기가 «설정되지 않았다» 를 찍고 건너뛴다([SR-45])."""
    rc, got = _main(monkeypatch, tmp_path)
    assert rc == 0
    assert got["cmd"] is None


def test_broken_setting_is_reported_not_treated_as_none(monkeypatch, tmp_path: Path, capsys) -> None:
    """깨진 설정은 «없음» 이 아니다 — 알리고 검토로 가지 않는다(hook 과 같은 선)."""
    _config(tmp_path, '{"cmd": "C:\\bad\\path"}')
    rc, got = _main(monkeypatch, tmp_path)
    assert rc == 2
    assert got == {}
    assert ".surface_check.json" in capsys.readouterr().out


def test_given_cmd_wins_over_the_setting(monkeypatch, tmp_path: Path) -> None:
    """`--cmd` 를 주면 그것이 이긴다 — 시험 · 다른 검토자."""
    _config(tmp_path, json.dumps({"cmd": "from-setting", "log_file_arg": "--log-file"}))
    rc, got = _main(monkeypatch, tmp_path, "--cmd", "given")
    assert rc == 0
    assert got["cmd"] == "given"
