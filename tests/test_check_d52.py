# -*- coding: utf-8 -*-
"""`검사 D52` — 소스 «주석 · 문서 문자열» 의 절 참조에 숨은번호가 없다 (SyRS SR-118 · SDD §20).

기계는 알리고 붙일 번호를 보여 줄 뿐 소스를 고치지 않는다.
출력 문자열 · 백틱 예시 · 시험 · 가르지 못한 파일은 조용하다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)
SPEC = LF.join((
    "# 체계", "",
    "## 4.3 SSOT <!--t111111111111-->", "",
    "#### 4.3.1 Tag <!--t222222222222-->", "",
    "#### 4.3.2 닻 없는 절", "",
))
ENTRY = LF.join((
    "| 절 | 무엇 | 파일 |", "|---|---|---|",
    "| §4.3 | 가리킴 | [04b_reference.md](04b_reference.md) |", "",
))


def _run(tmp: Path, src: str, name: str = "tool.py", sub: str = "scripts",
         docs: str = "documents") -> list:
    sysdir = tmp / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    d = tmp / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_bytes(src.replace("\n", LF).encode("utf-8"))
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchor_files):
        fn.cache_clear()
    return [f for f in C.check_source_section_keys(tmp, docs) if f.code == "D52"]


# ── 알린다 ─────────────────────────────────────────────────────────────

def test_comment_ref_with_anchor_shows_the_key(tmp_path):
    """계획 5 표 4 — 주석의 열쇠 없는 산 참조는 알리고 붙일 숨은번호를 보여 준다."""
    f = _run(tmp_path, "# 규격은 체계 §4.3.1 이 갖는다\n")
    assert len(f) == 1 and f[0].line == 1
    assert "<!--r222222222222-->" in f[0].message


def test_docstring_ref_is_caught(tmp_path):
    """문서 문자열은 주석과 같은 자리다."""
    f = _run(tmp_path, 'def f():\n    """체계 §4.3.1 을 따른다."""\n    return 1\n')
    assert [x.line for x in f] == [2]


def test_section_without_anchor_asks_to_mint(tmp_path):
    """닻 없는 절 — 번호를 제안하지 않고 닻부터 심으라 한다."""
    f = _run(tmp_path, "# 체계 §4.3.2 를 따른다\n")
    assert len(f) == 1
    assert "<!--r" not in f[0].message and "닻" in f[0].message


def test_bare_number_and_kind_label_are_undecided(tmp_path):
    """계획 5 표 7 — 어느 문서인지 모르면 알리되 제안하지 않는다."""
    f = _run(tmp_path, "# 위 §4.3.1 참고\n# SDD §3 을 따른다\n")
    assert [x.line for x in f] == [1, 2]
    assert all("<!--r" not in x.message for x in f)


def test_unresolved_name_is_undecided(tmp_path):
    """이 루트에서 못 푼 이름 뒤 — 사람이 읽어야 정해진다."""
    f = _run(tmp_path, "# guide.md §2 의 절차\n")
    assert len(f) == 1 and "<!--r" not in f[0].message


def test_line_numbers_follow_the_tokenizer(tmp_path):
    """폼 피드가 있어도 줄 번호가 토큰 분해기와 같다 — `splitlines()` 는 거기서도 나눈다."""
    f = _run(tmp_path, "x = 1\n" + chr(12) + "\n# 체계 §4.3.1\n")
    assert [x.line for x in f] == [3]


def test_only_reads_the_given_lines(tmp_path):
    """쓰는 순간 되먹임은 새로 쓴 줄만 넘긴다 — 판독이 줄 안에서 닫혀 결과가 같다."""
    _run(tmp_path, "# 체계 §4.3.1\n# 체계 §4.3.2\n")
    f = C.source_file_keys(tmp_path, tmp_path / "scripts" / "tool.py", only={2})
    assert [x.line for x in f] == [2]


def test_powershell_whole_line_and_block_comments(tmp_path):
    """줄 모양 언어 — `#` 로 시작하는 줄과 `<# … #>` 블록."""
    src = "# 체계 §4.3.1\n<#\n  체계 §4.3.1\n#>\n"
    assert [x.line for x in _run(tmp_path, src, name="tool.ps1")] == [1, 3]


def test_dart_line_comment(tmp_path):
    assert len(_run(tmp_path, "/// 체계 §4.3.1\n", name="tool.dart")) == 1


# ── 조용하다 ───────────────────────────────────────────────────────────

def test_output_string_is_silent(tmp_path):
    """계획 5 표 5 — 화면에 찍히는 문자열에는 숨은번호를 넣지 않는다."""
    assert _run(tmp_path, 'print("체계 §4.3.1 을 보라")\n') == []


def test_multiline_output_string_is_silent(tmp_path):
    """따옴표 셋이어도 문서 문자열이 아니면 출력 문자열이다."""
    assert _run(tmp_path, 'X = """\n체계 §4.3.1\n"""\n') == []


def test_keyed_ref_is_silent(tmp_path):
    assert _run(tmp_path, "# [체계 §4.3.1]<!--r222222222222--> 을 따른다\n") == []


def test_dead_ref_is_silent(tmp_path):
    """없는 절은 `검사 R3` 의 몫이다 — 같은 자리가 두 번 울지 않는다."""
    assert _run(tmp_path, "# 체계 §4.3.9\n") == []


def test_backtick_example_is_silent(tmp_path):
    """계획 5 표 6 — 번호까지 백틱 안이면 예시다."""
    assert _run(tmp_path, "# 예: `체계 §4.3.1` 꼴\n") == []


def test_tests_dir_is_silent(tmp_path):
    """계획 5 표 8 — 시험 자산은 대상 밖이다."""
    assert _run(tmp_path, "# 체계 §4.3.1\n", sub="tests") == []


def test_trailing_comment_in_line_shape_language_is_silent(tmp_path):
    """코드 뒤에 붙은 주석은 문자열 안의 `#` 와 못 갈라 조용하다."""
    assert _run(tmp_path, 'Write-Host "a" # 체계 §4.3.1\n', name="tool.ps1") == []


def test_python_that_does_not_parse_is_silent(tmp_path):
    """가르지 못하면 조용하다 — 틀린 알림보다 낫다."""
    assert _run(tmp_path, "def (:\n# 체계 §4.3.1\n") == []


def test_html_is_not_read(tmp_path):
    """숨은번호의 `-->` 가 감싼 주석을 먼저 닫는다."""
    assert _run(tmp_path, "<!-- 체계 §4.3.1 -->\n", name="page.html") == []


def test_other_axis_is_silent(tmp_path):
    assert _run(tmp_path, "# 체계 §4.3.1\n", docs="skills") == []
