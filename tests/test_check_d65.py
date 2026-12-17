# -*- coding: utf-8 -*-
"""`검사 D65` — 세션이 저절로 읽는 파일 (`Q-378` Phase B).

설계: [DD-RM-76]<!--r718028165068-->. 요구: [SR-203]<!--r263556561443-->.
요구의 검증 칸을 그대로 짝으로 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _w(p: Path, lines: list[str]) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(LF.join(lines).encode("utf-8"))
    return p


def _adopted(tmp: Path) -> Path:
    _w(tmp / ".doccheck.json", ["{}"])
    _w(tmp / "documents" / "README.md", ["# 지도"])
    return tmp


def _d65(root: Path) -> list:
    return [f for f in C.check_root_instruction(root) if f.code == "D65"]


def test_D65_파일이_없으면_뜬다(tmp_path: Path):
    got = _d65(_adopted(tmp_path))
    assert len(got) == 1 and got[0].path == "CLAUDE.md"


def test_D65_파일이_있으면_침묵한다(tmp_path: Path):
    root = _adopted(tmp_path)
    _w(root / "CLAUDE.md", ["# 지침", "", "[지도](documents/README.md)"])
    assert _d65(root) == []


def test_D65_없는_문서를_가리키면_그_줄이_뜬다(tmp_path: Path):
    root = _adopted(tmp_path)
    _w(root / "CLAUDE.md", ["# 지침", "", "[없음](documents/Guide/none.md)"])
    got = _d65(root)
    assert len(got) == 1 and got[0].line == 3 and "none.md" in got[0].message


def test_D65_풀리지_않는_열쇠가_뜬다(tmp_path: Path):
    """밖 캐시 파일이 있어야(비어 있어도) 번호마다 운다 — 없으면 보류다(`Q-627` · DD-RM-76)."""
    root = _adopted(tmp_path)
    _w(root / "documents" / "Tag_external.md", ["| 별명 | 번호 |", "|---|---|"])
    _w(root / "CLAUDE.md", ["# 지침", "", "[어느 절]<!--r999999999999--> 을 본다"])
    got = _d65(root)
    assert len(got) == 1 and "r999999999999" in got[0].message


def test_D65_펜스_인라인코드_바깥주소는_보지_않는다(tmp_path: Path):
    root = _adopted(tmp_path)
    _w(root / "CLAUDE.md", ["# 지침", "", "```", "[x](nope.md)", "```",
                             "`[y](nope.md)`", "[z](https://example.com/a.md)", "[w](#here)"])
    assert _d65(root) == []


def test_D65_채택하지_않은_저장소는_침묵한다(tmp_path: Path):
    assert _d65(tmp_path) == []


def test_D65_다른_축에서는_침묵한다(tmp_path: Path):
    root = _adopted(tmp_path)
    assert C.check_root_instruction(root, "skills") == []
