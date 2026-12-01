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


def test_tests_dir_fixture_string_is_excluded(tmp_path):
    """대조군 — 시험 자료 문자열은 제외한다(SR-60).

    2026-09-15 전에는 `tests/` 를 통째로 뺐다 — 주석은 이제 읽는다(Q-262 · `test_check_r3_test_dirs.py`).
    """
    assert _setup(tmp_path, 'SRC = "# 체계 §4.3.9"\n', sub="tests") == []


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
    cache = tmp / "documents" / "Tag_external.md"
    if not cache.exists():
        cache.write_bytes(b"")      # 캐시가 있을 때의 판정을 잰다(Q-373 — 없으면 보류)
    d = tmp / "scripts"
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(src.encode("utf-8"))
    # 🔴 루트를 열쇠로 한 캐시를 «전부» 비운다 — 한 시험이 같은 루트를 두 번 부르며 파일을 더한다
    for fn in vars(C).values():
        if callable(getattr(fn, "cache_clear", None)):
            fn.cache_clear()
    return C.check_source_refs(tmp)


def test_keyed_ref_with_stale_visible_number(tmp_path):
    """절이 이사했는데 보이는 번호가 옛 번호면 알린다 — 지금 번호를 함께."""
    f = _setup_anchored(tmp_path, "# [체계 §4.2]<!--r222222222222--> 를 따른다\n")
    assert [x.code for x in f] == ["R3"]
    assert "4.3.1" in f[0].message


def test_keyed_ref_with_current_number_is_silent(tmp_path):
    assert _setup_anchored(tmp_path, "# [체계 §4.3.1]<!--r222222222222--> 를 따른다\n") == []


# ── 숨은번호가 «어디서도» 안 풀리면 알린다 (Q-261 · 2026-09-15 · SDD §20.3.1) ─────────
#    종전(2026-09-14)에는 이 루트에서 못 푼 번호를 «밖의 것일 수 있다» 로 넘겼다.
#    밖은 규격 사전과 밖 캐시로 풀 수 있으므로, 셋 다 못 풀면 잘못 친 번호다(SR-60).
SPEC_NUM = "813540782699"      # 규격 저장소 사전에 실재하는 번호 — 체계 §5.3.1


def _setup_keyed(tmp: Path, src: str, sub: str = "scripts") -> list:
    _setup_anchored(tmp, "")
    d = tmp / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(src.encode("utf-8"))
    return C.check_source_refs(tmp)


def test_keyed_ref_resolving_nowhere_is_r3(tmp_path):
    """재현 — 이 루트 · 규격 사전 · 밖 캐시 어디에도 없는 번호는 알린다. 번호를 함께 보인다."""
    f = _setup_keyed(tmp_path, "# [체계 §9.9]<!--r999999999999--> 를 따른다\n")
    assert [x.code for x in f] == ["R3"]
    assert "r999999999999" in f[0].message


def test_design_name_key_without_section_mark_is_read(tmp_path):
    """재현 — `§` 가 없는 줄(설계 이름만 가리킨 줄)도 읽는다. 종전에는 파일째 건너뛰었다."""
    f = _setup_keyed(tmp_path, "# 설계: [DD-XX-01]<!--r999999999999-->\n")
    assert [x.code for x in f] == ["R3"]


def test_new_line_only_mode_catches_it_too(tmp_path):
    """재현 — 쓰는 순간 되먹임(`only`)도 같은 함수라 새로 쓴 줄에서 받는다."""
    _setup_keyed(tmp_path, "# 첫 줄\n# [DD-XX-01]<!--r999999999999-->\n")
    f = tmp_path / "scripts" / "tool.py"
    assert [x.code for x in C.source_file_refs(tmp_path, f, only={2})] == ["R3"]
    assert C.source_file_refs(tmp_path, f, only={1}) == []


def test_key_resolving_in_spec_dictionary_is_silent(tmp_path):
    """대조군 — 규격 저장소 사전에서 풀리면 살아 있다."""
    assert _setup_keyed(tmp_path, f"# [체계 §5.3.1]<!--r{SPEC_NUM}--> 를 따른다\n") == []


def test_no_outside_cache_defers_r3(tmp_path):
    """밖 캐시 «파일» 이 없으면 어디서도 안 풀린 숨은번호를 세지 않고 보류로 돌린다(Q-373 · SDD_tag_tool §11.5)."""
    _setup_anchored(tmp_path, "# [체계 §9.9]<!--r999999999999--> 를 따른다\n")
    (tmp_path / "documents" / "Tag_external.md").unlink()
    for fn in vars(C).values():
        if callable(getattr(fn, "cache_clear", None)):
            fn.cache_clear()
    f = C.check_source_refs(tmp_path)
    assert [x.name for x in f] == ["R3.pending_no_cache"]
    assert C.split_pending(f)[0] == []


def test_key_resolving_in_external_cache_is_silent(tmp_path):
    """대조군 — 이 루트의 밖 캐시에서 풀리면 살아 있다."""
    _setup_anchored(tmp_path, "")
    (tmp_path / "documents" / "Tag_external.md").write_bytes(
        "| 별명 | 번호 |\n|---|---|\n| 밖 §1 | `888888888888` |\n".encode("utf-8"))
    assert _setup_keyed(tmp_path, "# [밖 §1]<!--r888888888888--> 를 따른다\n") == []


def test_key_to_file_anchor_is_silent(tmp_path):
    """대조군 — 파일 닻(frontmatter `tag:`)도 이 루트의 닻이다."""
    _setup_anchored(tmp_path, "")
    (tmp_path / "documents" / "x.md").write_bytes(
        "---\ntype: reference\ntag: t333333333333\n---\n\n# X\n".encode("utf-8"))
    assert _setup_keyed(tmp_path, "# 설계: x.md<!--r333333333333-->\n") == []


def test_key_inside_backticks_is_silent(tmp_path):
    """대조군 — 백틱 안은 예시다."""
    assert _setup_keyed(tmp_path, "# 꼴: `[체계 §9.9]<!--r999999999999-->`\n") == []


def test_key_on_no_check_line_is_silent(tmp_path):
    """대조군 — 사람이 «가리킴이 아니다» 로 판정한 줄."""
    assert _setup_keyed(tmp_path, "# [체계 §9.9]<!--r999999999999--> <!--tag:no_check-->\n") == []


def test_key_in_tests_dir_fixture_string_is_silent(tmp_path):
    """대조군 — 시험 자료 문자열의 가짜 숨은번호는 제외한다(SR-60 · 주석은 Q-262 이후 읽는다)."""
    assert _setup_keyed(tmp_path, 'SRC = "# [DD-XX-01]<!--r999999999999-->"\n', sub="tests") == []


def test_root_without_anchor_spots_is_silent(tmp_path):
    """대조군 — 닻 자리가 하나도 없으면 «없다» 가 아니라 «안 보인다» 다(SR-65)."""
    d = tmp_path / "scripts"
    d.mkdir(parents=True)
    (d / "tool.py").write_bytes("# [DD-XX-01]<!--r999999999999-->\n".encode("utf-8"))
    assert C.check_source_refs(tmp_path) == []


def test_stale_visible_number_still_alerts_once(tmp_path):
    """대조군 — 닻을 찾은 번호는 «낡은 번호» 한 번만 운다. 안 풀림과 겹치지 않는다."""
    f = _setup_keyed(tmp_path, "# [체계 §4.2]<!--r222222222222--> 를 따른다\n")
    assert [x.code for x in f] == ["R3"]
    assert f[0].name == "R3.stale_visible_number"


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
