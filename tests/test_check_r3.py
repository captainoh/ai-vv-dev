# -*- coding: utf-8 -*-
"""`검사 R3` — 소스의 절 참조가 죽은 절을 가리킨다 (체계 §4.3.1 · SyRS SR-60).

🔴 표기를 바꾸지 않고 «낡으면 알린다» 로 지킨다. 소스에서 절 번호를 지우면 안 읽힌다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SPEC = "# 체계\n\n## 4.3 SSOT\n\n#### 4.3.1 Tag\n"
ENTRY = ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
         "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |\n")


def _setup(tmp: Path, src: str, sub: str = "scripts") -> list:
    sysdir = tmp / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.replace("\n", chr(10)).encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.replace("\n", chr(10)).encode("utf-8"))
    d = tmp / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(src.replace("\n", chr(10)).encode("utf-8"))
    C._ref_targets.cache_clear()
    C._section_index.cache_clear()
    return C.check_source_refs(tmp)


def test_dead_reference(tmp_path):
    """본 시험 — 없는 절을 가리키면 알린다."""
    f = _setup(tmp_path, "# 규격은 체계 §4.3.9 가 갖는다\n")
    assert [x.code for x in f] == ["R3"]


def test_live_reference(tmp_path):
    """대조군 — 살아 있는 절에는 침묵한다."""
    assert _setup(tmp_path, "# 규격은 체계 §4.3.1 이 갖는다\n") == []


def test_tests_dir_is_excluded(tmp_path):
    """대조군 — `tests/` 는 제외한다(SR-60)."""
    assert _setup(tmp_path, "# 체계 §4.3.9\n", sub="tests") == []


def test_other_axis_is_silent(tmp_path):
    """대조군 — 축이 documents 가 아니면 재지 않는다(세 번 뜨지 않게)."""
    sysdir = tmp_path / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.replace("\n", chr(10)).encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.replace("\n", chr(10)).encode("utf-8"))
    d = tmp_path / "scripts"
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes("# 체계 §4.3.9".encode("utf-8"))
    C._ref_targets.cache_clear()
    assert C.check_source_refs(tmp_path, docs="skills") == []
