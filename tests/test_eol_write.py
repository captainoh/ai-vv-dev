# -*- coding: utf-8 -*-
"""치환 도구가 파일을 CRLF 로 되쓰지 않는가 — 회귀 시험.

같은 결함이 **세 번** 났다 — 부트스트랩 중복 주입(2026-08-05) ·
거짓 STALE(2026-08-06) · 기준선 CRLF(2026-08-09).
경위: documents/Works/crlf_write_fix/walkthrough.md

🔴 재는 것은 «결과» 가 아니라 «원인» 이다.
   출력 파일의 줄끝을 재면 파일을 만드는 경로마다 시험이 필요한데,
   `write_text(` 를 금지하면 **앞으로 쓸 코드까지** 함께 막힌다.

🔴 `tests/` 는 대상 밖이다 — fixture 는 임시 저장소에만 쓰고 버려진다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCAN = ("scripts", "hooks")
BANNED = "write_text("


def _offenders(dirs: tuple[str, ...], root: Path = REPO) -> list[str]:
    """`write_text(` 를 쓰는 «코드» 줄을 모은다. 주석 줄은 세지 않는다."""
    out: list[str] = []
    for d in dirs:
        base = root / d
        if not base.is_dir():
            continue
        for f in sorted(base.rglob("*.py")):
            if "__pycache__" in f.parts:
                continue
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if BANNED in line and not line.lstrip().startswith("#"):
                    out.append(f"{f.relative_to(root).as_posix()}:{i}")
    return out


def test_no_write_text_in_tools():
    """`scripts/`·`hooks/` 어디에도 `write_text(` 가 없다."""
    bad = _offenders(SCAN)
    assert not bad, (
        "write_text( 는 Windows 에서 LF 를 CRLF 로 바꾼다 — "
        "write_bytes(...encode('utf-8')) 를 쓴다: " + ", ".join(bad)
    )


def test_detector_catches_planted(tmp_path: Path):
    """🔴 시험 자신을 확인한다 — 일부러 심은 것을 잡아야 한다.

    이것이 없으면 «검출기가 아무것도 안 해도» 위 시험이 초록이다.
    """
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "planted.py").write_bytes(b'p.write_text("a")\n')
    assert _offenders(("scripts",), root=tmp_path) == ["scripts/planted.py:1"]


def test_detector_ignores_comment(tmp_path: Path):
    """주석으로 적힌 `write_text(` 는 세지 않는다 — 경고 주석이 자기를 걸지 않게."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "scripts" / "noted.py").write_bytes(
        "# write_text( 는 CRLF 로 바꾼다\n".encode("utf-8")
    )
    assert _offenders(("scripts",), root=tmp_path) == []


def test_staleness_baseline_is_lf(tmp_path: Path):
    """`--update` 가 기준선을 LF 로 쓴다 — 원인이 아니라 «결과» 쪽 확인."""
    docs = tmp_path / "documents"
    docs.mkdir()
    (docs / "a.md").write_bytes(
        b"---\ntype: guide\nupdated: 2026-08-09\nstatus: reviewed\n"
        b"source: documents/a.md\n---\n\n# a\n"
    )
    r = subprocess.run(
        [sys.executable, str(REPO / "scripts" / "check_doc_staleness.py"),
         "--root", str(tmp_path), "--update"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0, r.stderr
    base = docs / ".doc_provenance.json"
    assert base.is_file(), "기준선이 만들어지지 않았다"
    assert b"\r\n" not in base.read_bytes(), "기준선이 CRLF 로 쓰였다"
