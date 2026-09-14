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
    C._name_index.cache_clear()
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


# ── 문서 쪽 판독기와 같은 꼴을 읽는다 (Q-255 · 2026-09-14) ─────────────────────
#    `R3` 는 표지 «바로 뒤» 번호만 읽어, 뒤 번호와 파일 이름 꼴의 죽은 절을 놓쳤다.
#    실측: 이 저장소 소스에서 죽은 참조 9건을 전부 놓쳤다 — 대개 `(체계 §5.6.1 · §3.13.3)` 의 뒤 번호.

def test_dead_trailing_number(tmp_path):
    """재현 — 산 참조 뒤에 이어진 번호가 죽었으면 알린다."""
    f = _setup(tmp_path, "# 규격 (체계 §4.3.1 · §4.3.9)\n")
    assert [x.code for x in f] == ["R3"]
    assert "4.3.9" in f[0].message


def test_dead_after_file_name(tmp_path):
    """재현 — 파일 이름 뒤에 적은 번호가 죽었으면 알린다."""
    f = _setup(tmp_path, "# 규칙: 04b_reference.md §4.3.9 머리글\n")
    assert [x.code for x in f] == ["R3"]


def test_dead_trailing_number_in_docstring(tmp_path):
    """재현 — 문서 문자열 안이어도 같다. 죽은 번호는 자리와 무관하게 틀린 글이다."""
    f = _setup(tmp_path, 'def f():\n    """W3 골격 예외 (체계 §4.3.1 · §4.3.9)."""\n')
    assert [x.code for x in f] == ["R3"]


def test_number_inside_backticks_is_silent(tmp_path):
    """재현 — 번호까지 백틱 안이면 예시다. 문서 쪽 판독기와 같은 선이다."""
    assert _setup(tmp_path, "# 예: `체계 §4.3.9` 꼴은 옛 번호다\n") == []


def test_live_trailing_number(tmp_path):
    """대조군 — 이어진 번호가 살아 있으면 침묵한다."""
    assert _setup(tmp_path, "# 규격 (체계 §4.3 · §4.3.1)\n") == []


def test_kind_label_and_bare_number_are_silent(tmp_path):
    """대조군 — 어느 문서인지 못 정하는 꼴은 «죽었다» 를 판정하지 않는다."""
    assert _setup(tmp_path, "# SDD §4.3.9 · 표지 없는 (§4.3.9)\n") == []


def test_dead_ref_inside_output_string(tmp_path):
    """자리를 가리지 않는다 — 출력 문자열 안의 죽은 번호도 틀린 글이다 (SDD §20.2)."""
    f = _setup(tmp_path, 'print("규격은 체계 §4.3.9 를 보라")\n')
    assert [x.code for x in f] == ["R3"]


# ── 숨은번호가 붙었으면 «보이는 번호» 를 닻과 견준다 (Q-255 · 2026-09-14) ──────────
#    문서는 `--sync-refs` 가 보이는 번호를 따라 고치지만 소스는 기계가 고치지 않는다(SR-60).
SPEC_ANCH = "# 체계\n\n## 4.3 SSOT <!--t111111111111-->\n\n#### 4.3.1 Tag <!--t222222222222-->\n"


def _setup_anchored(tmp: Path, src: str) -> list:
    sysdir = tmp / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC_ANCH.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    d = tmp / "scripts"
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(src.encode("utf-8"))
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchor_files):
        fn.cache_clear()
    return C.check_source_refs(tmp)


def test_keyed_ref_with_stale_visible_number(tmp_path):
    """절이 이사했는데 보이는 번호가 옛 번호면 알린다 — 지금 번호를 함께."""
    f = _setup_anchored(tmp_path, "# [체계 §4.2]<!--r222222222222--> 를 따른다\n")
    assert [x.code for x in f] == ["R3"]
    assert "4.3.1" in f[0].message


def test_keyed_ref_with_current_number_is_silent(tmp_path):
    assert _setup_anchored(tmp_path, "# [체계 §4.3.1]<!--r222222222222--> 를 따른다\n") == []


def test_keyed_ref_to_unknown_anchor_is_silent(tmp_path):
    """이 루트에서 못 푼 숨은번호 — 밖의 것일 수 있어 판정하지 않는다."""
    assert _setup_anchored(tmp_path, "# [체계 §9.9]<!--r999999999999--> 를 따른다\n") == []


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
