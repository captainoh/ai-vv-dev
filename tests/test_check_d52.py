# -*- coding: utf-8 -*-
"""`검사 D52` — 소스 «주석 · 문서 문자열» 의 절 참조에 숨은번호가 없다 (SyRS SR-118 · SDD §20).

기계는 알리고 붙일 번호를 보여 줄 뿐 소스를 고치지 않는다.
출력 문자열 · 백틱 예시 · 시험 · 가르지 못한 파일은 조용하다.
"""
from __future__ import annotations

import re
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
    assert "<!--r" not in f[0].message and f[0].name == "D52.source_ref_section_no_anchor"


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


def test_module_docstring_not_read_as_help_is_caught(tmp_path):
    """Q-258 계획 5 표 2 — `__doc__` 를 안 읽는 모듈의 문서 문자열은 주석과 같은 자리다(대조군)."""
    src = '"""도구.\n\n설계: 체계 §4.3.1\n"""\nimport argparse\nap = argparse.ArgumentParser(description="도구")\n'
    assert [x.line for x in _run(tmp_path, src)] == [3]


def test_powershell_block_without_help_keyword_is_caught(tmp_path):
    """Q-258 계획 5 표 4 — 도움말 표지가 없는 `<# #>` 블록은 그대로 읽는다(대조군)."""
    src = "<#\n  메모: 체계 §4.3.1\n#>\n"
    assert [x.line for x in _run(tmp_path, src, name="tool.ps1")] == [2]


def test_frozen_section_suggests_file_anchor_form(tmp_path):
    """Q-258 계획 5 표 5 — 박제 문서의 절에는 닻을 새로 심지 않는다. 파일 닻 꼴을 권한다."""
    old = tmp_path / "documents" / "Works" / "old_issue"
    old.mkdir(parents=True)
    (old / "work_plan.md").write_bytes(LF.join((
        "---", "type: work_plan", "updated: 2026-09-01", "status: closed", "tag: t333333333333", "---", "",
        "# 옛 계획", "", "## 3. 방안", "", "대조형이다.", "",
    )).encode("utf-8"))
    f = _run(tmp_path, "# 대조형으로 간다(work_plan.md §3)\n")
    assert len(f) == 1
    assert "<!--r333333333333-->" in f[0].message
    assert "--mint" not in f[0].note


# ── 조용하다 ───────────────────────────────────────────────────────────

def test_output_string_is_silent(tmp_path):
    """계획 5 표 5 — 화면에 찍히는 문자열에는 숨은번호를 넣지 않는다."""
    assert _run(tmp_path, 'print("체계 §4.3.1 을 보라")\n') == []


def test_module_docstring_read_as_help_is_silent(tmp_path):
    """Q-258 계획 5 표 1 — `description=__doc__` 면 모듈 문서 문자열은 `--help` 화면에 찍힌다."""
    src = '"""도구.\n\n설계: 체계 §4.3.1\n"""\nimport argparse\nap = argparse.ArgumentParser(description=__doc__)\n'
    assert _run(tmp_path, src) == []


def test_powershell_help_block_is_silent(tmp_path):
    """Q-258 계획 5 표 3 — `.SYNOPSIS` 가 든 블록은 `Get-Help` 가 화면에 찍는다. 블록 밖 주석은 읽는다."""
    src = "<#\n.SYNOPSIS\n  체계 §4.3.1 을 따른다\n#>\n# 체계 §4.3.1\n"
    assert [x.line for x in _run(tmp_path, src, name="tool.ps1")] == [5]


def test_kind_section_in_backticks_and_excluded_line_are_silent(tmp_path):
    """Q-258 계획 5 표 6 — 종류의 절은 번호까지 백틱 · 이중 백틱 예시는 제외 표시(대조군)."""
    src = "# `§2` 예정 표의 첫 칸\n# ``​`doc-work`​ §2.7`` 꼴 <!--tag:no_check,fixed-->\n"
    assert _run(tmp_path, src) == []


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


# ── 꼬리 붙은 번호(`§4.3-A`) — 한 토큰으로 읽되 절 번호로 받지 않는다 (Q-346 · 감시 설계 DD-RM-49 · DD-RM-52) ──
#    🔴 대조군을 함께 둔다 — 꼬리를 버리고 `§4.3` 의 숨은번호를 권하던 옛 판독이 돌아오지 않는지 본다.

TAIL_SPEC = LF.join((
    "# 체계", "",
    "## 4.3 SSOT <!--t111111111111-->", "",
    "### 4.3-A 꼬리 절 [꼬리절]<!--t333333333333-->", "",
    "### 4.3-B 닻 없는 꼬리 절", "",
    "#### 4.3.1 Tag <!--t222222222222-->", "",
))


def _run_tail(tmp: Path, src: str, sub: str = "scripts") -> list:
    sysdir = tmp / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(TAIL_SPEC.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    d = tmp / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / "tool.py").write_bytes(src.replace("\n", LF).encode("utf-8"))
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchor_files,
               C._tail_heads, C._heading_anchors, C._anchor_heads):
        fn.cache_clear()
    return [f for f in C.check_source_section_keys(tmp) + C.check_source_refs(tmp)
            if f.code in ("D52", "R3")]


def test_tail_ref_shows_the_tail_heading_key(tmp_path):
    """꼬리 제목의 이름표 닻을 권한다 — `§4.3` 의 닻(111…)을 권하지 않는다."""
    f = _run_tail(tmp_path, "# 체계 §4.3-A 를 따른다\n")
    assert [x.code for x in f] == ["D52"]
    assert "§4.3-A" in f[0].message and "<!--r333333333333-->" in f[0].message
    assert "111111111111" not in f[0].message


def test_tail_heading_without_anchor_asks_for_name_tag(tmp_path):
    """꼬리 제목에 닻이 없으면 이름표 닻을 심고 토큰 뒤에 붙이라 한다."""
    f = _run_tail(tmp_path, "# 체계 §4.3-B 를 따른다\n")
    assert [x.code for x in f] == ["D52"]
    assert f[0].name == "D52.source_ref_heading_no_anchor_suffixed" and "<!--r" not in f[0].message


def test_key_after_whole_token_is_quiet(tmp_path):
    """숨은번호를 토큰 «전체 뒤» 에 붙이면 열쇠 붙은 참조다 — `D52` · `R3` 둘 다 조용하다."""
    assert _run_tail(tmp_path, "# 체계 §4.3-A<!--r333333333333--> 를 따른다\n") == []


def test_alias_bracket_form_is_quiet(tmp_path):
    """별명 대괄호 꼴도 열쇠 붙은 참조다."""
    assert _run_tail(tmp_path, "# [체계 §4.3-A]<!--r333333333333--> 를 따른다\n") == []


def test_missing_tail_heading_is_dead(tmp_path):
    """그 꼬리 제목이 없으면 `R3` 가 «없는 절» 로 운다 — 종전에는 `§4.3` 이 살아 있어 지나갔다."""
    f = _run_tail(tmp_path, "# 체계 §4.3-Z 를 따른다\n")
    assert [x.code for x in f] == ["R3"]
    assert "§4.3-Z" in f[0].message


def test_plain_number_still_reads_as_before(tmp_path):
    """대조군 — 꼬리 없는 번호는 종전대로 그 절의 닻을 권한다."""
    f = _run_tail(tmp_path, "# 체계 §4.3.1 을 따른다\n")
    assert [x.code for x in f] == ["D52"]
    assert "<!--r222222222222-->" in f[0].message


def test_letter_glued_number_reads_as_before():
    """대조군 — 줄표 없이 글자가 붙은 번호(`§4.3a` · `§12b`)는 옛 판독과 같다.

    미리보기를 번호 뒤에 두었을 때 `§4.3a` 가 `§4` 로 물러나고 `§12b` 는 안 읽혔다(2026-11-17 검토).
    """
    old = re.compile(r"§(\d+(?:\.\d+)*)")
    for s in ("§4.3a 를", "§12b 참고", "§4.3. 끝", "§3-5 범위", "§4.3-A 꼬리"):
        got = [m.group(1) for m in C.PLAIN_SEC.finditer(s)]
        assert got == old.findall(s), s
    assert ["".join(m.groups()) for m in C.PLAIN_SEC.finditer("§4.3-A의")] == ["4.3-A"]


def test_number_range_is_not_a_tail(tmp_path):
    """대조군 — `§4.3-5` 는 범위로도 읽혀 꼬리로 받지 않는다(숫자 꼬리)."""
    f = _run_tail(tmp_path, "# 체계 §4.3-5 를 따른다\n")
    assert all("§4.3-5" not in x.message for x in f)
