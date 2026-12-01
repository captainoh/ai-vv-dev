# -*- coding: utf-8 -*-
"""시험 폴더의 주석 · 문서 문자열에도 `검사 R3` 가 선다 (Q-262 · 2026-09-15 · SDD §20.4.1 · SyRS SR-60).

🔴 시험 폴더에서는 문자열이 곧 시험 자료다 — 소스 폴더와 거꾸로 «주석 · 문서 문자열만» 읽는다.
   자리를 가르지 않으면 일부러 넣은 시험 자료가 전부 오탐이 된다(2026-09-15 실측 126 건).
🔴 `검사 D52` 는 시험 폴더에서 조용하다 — 시험 주석에는 숨은번호를 요구하지 않는다(SR-118).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

SPEC = "# 체계\n\n## 4.3 SSOT <!--t111111111111-->\n\n#### 4.3.1 Tag <!--t222222222222-->\n"
ENTRY = ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
         "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |\n")


def _put(root: Path, rel: str, text: str) -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))
    return p


def _repo(tmp: Path, config: dict | None = None) -> Path:
    _put(tmp, "documents/documentation_system/04b_reference.md", SPEC)
    _put(tmp, "documents/documentation_system/README.md", ENTRY)
    _put(tmp, "documents/Tag_external.md", "")   # 캐시가 있을 때의 판정을 잰다(Q-373 — 없으면 보류)
    if config is not None:
        _put(tmp, ".doccheck.json", json.dumps(config))
    for fn in vars(C).values():
        if callable(getattr(fn, "cache_clear", None)):
            fn.cache_clear()
    return tmp


def _r3(root: Path) -> list:
    for fn in vars(C).values():
        if callable(getattr(fn, "cache_clear", None)):
            fn.cache_clear()
    return [(f.path, f.line) for f in C.check_source_refs(root) if f.code == "R3"]


# ── 주석 · 문서 문자열 — 운다 ─────────────────────────────────────────
def test_dead_ref_in_test_comment_is_r3(tmp_path):
    """재현 — 시험 파일 주석의 없는 절."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", "# 규격은 체계 §4.3.9 가 갖는다\nX = 1\n")
    assert _r3(root) == [("tests/test_x.py", 1)]


def test_dead_ref_in_test_docstring_is_r3(tmp_path):
    """재현 — 시험 함수 문서 문자열의 없는 절."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", 'def test_a():\n    """체계 §4.3.9 를 따른다."""\n')
    assert _r3(root) == [("tests/test_x.py", 2)]


def test_unresolved_key_in_test_comment_is_r3(tmp_path):
    """재현 — 시험 주석의 숨은번호가 어디서도 안 풀린다."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", "# [DD-XX-01]<!--r999999999999-->\nX = 1\n")
    assert _r3(root) == [("tests/test_x.py", 1)]


def test_stale_visible_number_in_test_comment_is_r3(tmp_path):
    """재현 — 시험 주석의 보이는 번호가 닻의 지금 번호와 다르다."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", "# [체계 §4.2]<!--r222222222222--> 를 따른다\nX = 1\n")
    assert _r3(root) == [("tests/test_x.py", 1)]


def test_dart_test_folder_is_read_by_default(tmp_path):
    """재현 — 기본 시험 폴더에 `test`(Dart) 가 든다."""
    root = _repo(tmp_path)
    _put(root, "test/foo_test.dart", "// 규격은 체계 §4.3.9 가 갖는다\nvoid main() {}\n")
    assert _r3(root) == [("test/foo_test.dart", 1)]


def test_test_dirs_config_overrides_the_default(tmp_path):
    """재현 — 설정 `test_dirs` 가 기본을 덮는다. 목록에 없는 기본 폴더는 읽지 않는다."""
    root = _repo(tmp_path, {"test_dirs": ["spec"]})
    _put(root, "spec/x_spec.py", "# 체계 §4.3.9\nX = 1\n")
    _put(root, "tests/test_y.py", "# 체계 §4.3.9\nY = 1\n")
    assert _r3(root) == [("spec/x_spec.py", 1)]


# ── 시험 자료 · D52 · 가르지 못하는 파일 — 조용하다 ───────────────────
def test_dead_ref_in_test_fixture_string_is_silent(tmp_path):
    """대조군 — 시험 자료 문자열의 없는 절은 일부러 넣은 것이다."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", 'SRC = "# 규격은 체계 §4.3.9 가 갖는다"\n')
    assert _r3(root) == []


def test_unresolved_key_in_test_fixture_string_is_silent(tmp_path):
    """대조군 — 시험 자료 문자열의 가짜 숨은번호."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", 'SRC = "# [DD-XX-01]<!--r999999999999-->"\n')
    assert _r3(root) == []


def test_d52_stays_silent_in_test_folder(tmp_path):
    """대조군 — 시험 주석에는 숨은번호를 요구하지 않는다(SR-118)."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", "# 규격은 체계 §4.3.1 이 갖는다\nX = 1\n")
    assert [f.code for f in C.check_source_section_keys(root)] == []


def test_unparsable_test_file_is_silent(tmp_path):
    """대조군 — 주석 판별기가 실패한 파일은 자리를 못 가르므로 조용하다."""
    root = _repo(tmp_path)
    _put(root, "tests/test_bad.py", "def (:\n# 체계 §4.3.9\n")
    assert _r3(root) == []


def test_live_ref_in_test_comment_is_silent(tmp_path):
    """대조군 — 살아 있는 절은 조용하다."""
    root = _repo(tmp_path)
    _put(root, "tests/test_x.py", "# 규격은 체계 §4.3.1 이 갖는다\nX = 1\n")
    assert _r3(root) == []


# ── 같은 목록을 `R4` · `R6` 도 읽는다 ─────────────────────────────────
def test_symbols_in_dart_style_test_folder_are_declared(tmp_path):
    """재현 — `R4` 선언 수집이 기본 시험 폴더 `test` 도 거둔다."""
    root = _repo(tmp_path)
    _put(root, "scripts/tool.py", "def run():\n    return 0\n")
    _put(root, "test/helpers.py", "def _helper_in_test():\n    return 1\n")
    assert "_helper_in_test" in C._declared_symbols(root)


def test_test_folder_alone_does_not_open_r4(tmp_path):
    """대조군 — 소스 폴더에 소스가 없으면 시험 helper 만으로 `R4` 판정을 열지 않는다.

    2026-09-15 구현 중 `triangle_game`(소스 폴더 설정 없음 · `test/` 있음)에서 R4 가 0 → 330 이 됐다.
    """
    root = _repo(tmp_path)
    _put(root, "test/helpers.py", "def _helper_in_test():\n    return 1\n")
    assert C._declared_symbols(root) == set()


def test_test_folder_is_not_counted_out_of_list(tmp_path):
    """재현 — `R6` 가 기본 시험 폴더 `test` 를 목록 밖 소스로 세지 않는다."""
    root = _repo(tmp_path)
    for i in range(12):
        _put(root, f"test/t{i}_test.dart", "void main() {}\n")
    assert C.check_src_coverage(root) == []


def test_configured_test_folder_is_not_counted_out_of_list(tmp_path):
    """재현 — 설정한 시험 폴더도 `R6` 가 세지 않는다."""
    root = _repo(tmp_path, {"test_dirs": ["spec"]})
    for i in range(12):
        _put(root, f"spec/t{i}_spec.py", "X = 1\n")
    assert C.check_src_coverage(root) == []
