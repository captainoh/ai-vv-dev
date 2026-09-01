# -*- coding: utf-8 -*-
"""치환 도구가 파일을 CRLF 로 되쓰지 않는가 — 회귀 시험.

같은 결함이 **세 번** 났다 — 부트스트랩 중복 주입(2026-08-05) ·
거짓 STALE(2026-08-06) · 기준선 CRLF(2026-08-09).
경위: documents/Works/crlf_write_fix/walkthrough.md

🔴 재는 것은 «결과» 가 아니라 «원인» 이다.
   출력 파일의 줄끝을 재면 파일을 만드는 경로마다 시험이 필요한데,
   `write_text(` 를 금지하면 **앞으로 쓸 코드까지** 함께 막힌다.

🔴 `tests/` 는 대상 밖이다 — fixture 는 임시 저장소에만 쓰고 버려진다.

🔴 **다섯째가 2026-09-01 에 났고, 그물이 「낱말 하나」였던 것이 원인이다** (`Q-181`).
   `write_text(` 는 0건인데 `open(…, "a")` 가 같은 결과를 냈다 — 요구 `SR-18` 은 초록이었다.
   그래서 아래 두 검출기를 «따로» 둔다: 낱말 축과 **형태 축**이다.
"""
from __future__ import annotations

import ast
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


# ── 형태 축 — 텍스트 «쓰기» open 은 newline= 을 갖는다 (Q-181 · 2026-09-01) ──
#   🔴 낱말이 아니라 «그 결과를 내는 형태» 를 잰다.
#      `write_text(` 만 막으면 `open(…, "a")` 가 그물 밖에 남는다 — 실제로 남았다.
def _mode_of(call: ast.Call) -> str | None:
    """`open(...)` 이 어느 모드로 열리나 — 못 찾으면 읽기 모드다."""
    if isinstance(call.func, ast.Name):
        pos = call.args[1:2]          # open(경로, 모드)
    else:
        pos = call.args[0:1]          # 경로.open(모드)
    for a in pos:
        if isinstance(a, ast.Constant) and isinstance(a.value, str):
            return a.value
    for kw in call.keywords:
        if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
            return str(kw.value.value)
    return None


def _unsafe_lines(src: str) -> list[int]:
    """줄끝을 바꿀 수 있는 `open` 호출의 줄 번호."""
    out: list[int] = []
    for node in ast.walk(ast.parse(src)):
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        named = ((isinstance(f, ast.Name) and f.id == "open")
                 or (isinstance(f, ast.Attribute) and f.attr == "open"))
        if not named:
            continue
        mode = _mode_of(node)
        if not mode or "b" in mode:          # 읽기 · 바이너리는 대상이 아니다
            continue
        if not any(c in mode for c in "aw"):
            continue
        if any(kw.arg == "newline" for kw in node.keywords):
            continue
        out.append(node.lineno)
    return out


def _text_write_offenders(dirs: tuple[str, ...], root: Path = REPO) -> list[str]:
    out: list[str] = []
    for d in dirs:
        base = root / d
        if not base.is_dir():
            continue
        for f in sorted(base.rglob("*.py")):
            if "__pycache__" in f.parts:
                continue
            for line in _unsafe_lines(f.read_text(encoding="utf-8")):
                out.append(f"{f.relative_to(root).as_posix()}:{line}")
    return out


def test_no_text_write_without_newline():
    """`scripts/`·`hooks/` 의 텍스트 쓰기는 모두 `newline=` 을 갖는다."""
    bad = _text_write_offenders(SCAN)
    assert not bad, (
        "텍스트 모드 쓰기는 Windows 에서 LF 를 CRLF 로 바꾼다 — "
        'newline="" 을 더한다: ' + ", ".join(bad)
    )


def test_form_detector_catches_the_real_shape():
    """🔴 실물이 걸리는가 — 2026-09-01 에 그물 밖이던 바로 그 형태다."""
    assert _unsafe_lines('with f.open("a", encoding="utf-8") as fh:\n    pass\n') == [1]


def test_form_detector_catches_builtin_write():
    assert _unsafe_lines('open(p, "w", encoding="utf-8")\n') == [1]


def test_form_detector_accepts_newline_argument():
    assert _unsafe_lines('f.open("a", encoding="utf-8", newline="")\n') == []


def test_form_detector_ignores_reads():
    """🔴 읽기는 대상이 아니다 — universal newlines 는 읽을 때 오히려 옳다."""
    assert _unsafe_lines('open(p, encoding="utf-8")\nf.open("r")\n') == []


def test_form_detector_ignores_binary():
    assert _unsafe_lines('open(p, "wb")\nf.open("ab")\n') == []
