# -*- coding: utf-8 -*-
"""`검사 D22`·`R2` — 평문 절 참조 판독기 (체계 §5.3.1 · SDD §19 · DD-RM-49).

🔴 2026-09-13 에 뼈대가 바뀌었다 — 종전에는 «닻이 있을 때만 운다» 였다.
   이제 **닻 없는 절**과 **자기 절 참조**도 운다([SR-115]). 닻은 `--mint` 로 받아 심을 수 있고,
   자기 절은 문서 «안» 에서 번호가 바뀌면 틀린다. 아래 두 시험이 «뒤집힌» 것은 규칙이 바뀐 결과다.
🔴 새 뼈대는 «못 풀면 침묵» 이다 — 풀리지 않는 이름 뒤 `§N` 을 자기 절로 넘기면 틀린 알림이 된다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

# 닻이 있는 절과 «없는» 절을 한 파일에 둔다
SPEC = (
    "## 4.3.1 살아 있는 절 [체계 §4.3.1]<!--t813540782699-->\n"
    "## 4.9 닻이 없는 절\n"
)
ENTRY = (
    "| 절 | 무엇 | 파일 |\n"
    "|---|---|---|\n"
    "| §4 | 가리킴 | [04b_reference.md](04b_reference.md) |\n"
)
# 🔴 대응표에 절 번호를 «정확히» 올리면 그 번호는 «그 파일 전체» 로 읽혀 판정되지 않는다
#    (체계 §5.3.1 의 대응표 규칙) — 그래서 `§4` 한 줄로 두고 하위 절을 판정하게 한다.
FM = "type: work_plan\nstatus: draft"


def _write(root: Path, rel: str, body: str, fm: str = FM) -> Path:
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    head = f"---\n{fm}\nupdated: 2026-08-25\n---\n\n# 문서\n\n" if fm else ""
    f.write_bytes((head + body).encode("utf-8"))
    return f


def _repo(tmp: Path, extra: dict | None = None) -> None:
    sysdir = tmp / "documents" / "documentation_system"
    sysdir.mkdir(parents=True, exist_ok=True)
    (sysdir / "04b_reference.md").write_bytes(SPEC.encode("utf-8"))
    (sysdir / "README.md").write_bytes(ENTRY.encode("utf-8"))
    for rel, (body, fm) in (extra or {}).items():
        _write(tmp, rel, body, fm)
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchored_nums, C._label_tail,
               C._node_folders, C._doc_type):
        fn.cache_clear()
    C._ENTRY_CACHE.clear()


def _codes(tmp: Path, body: str, fm: str = FM, extra: dict | None = None) -> list:
    _repo(tmp, extra)
    f = _write(tmp, "documents/a.md", body, fm)
    return C.check_body_section_keys(C.load(f, tmp), tmp)


def _r2(tmp: Path, body: str, extra: dict | None = None) -> list:
    _repo(tmp, extra)
    f = _write(tmp, "documents/a.md", body)
    return [x.code for x in C.check_section_refs(C.load(f, tmp), tmp)]


B_DOC = {"documents/b.md": ("## 2. 남의 절 [b절]<!--t222222222222-->\n", FM)}


# ── 표지 뒤 ──────────────────────────────────────────────────────────

def test_live_section_with_an_anchor_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "판정은 체계 §4.3.1 이 갖는다.\n")
    assert len(out) == 1 and out[0].code == "D22", out
    assert out[0].name == "D22.no_key"
    assert out[0].note == MA.rendered("D22.attach_key")


def test_section_without_an_anchor_is_caught_with_its_own_todo(tmp_path: Path) -> None:
    """🔴 뒤집힌 시험 — 닻이 없어도 운다. 할 일이 «닻부터 심기» 로 갈릴 뿐이다."""
    out = _codes(tmp_path, "판정은 체계 §4.9 가 갖는다.\n")
    assert len(out) == 1 and out[0].name == "D22.no_key_section_no_anchor", out
    assert "--mint" in out[0].note


def test_dead_section_is_silent(tmp_path: Path) -> None:
    """없는 절은 `R2` 의 몫이다 — 두 번 울지 않는다."""
    assert _codes(tmp_path, "판정은 체계 §4.3.9 가 갖는다.\n") == []


def test_existing_key_passes(tmp_path: Path) -> None:
    assert _codes(tmp_path, "판정은 [체계 §4.3.1]<!--r813540782699--> 이 갖는다.\n") == []


# ── 자기 절 ──────────────────────────────────────────────────────────

def test_self_section_reference_is_caught(tmp_path: Path) -> None:
    """🔴 뒤집힌 시험 — 자기 절도 운다. 문서 «안» 에서 번호가 바뀌면 틀린다."""
    out = _codes(tmp_path, "## 1. 머리\n\n앞은 이 문서 §1 이 갖는다.\n")
    assert len(out) == 1 and "이 문서 §1" in out[0].message, out


def test_bare_self_reference_with_an_anchor_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "## 1. 머리 [머리]<!--t111111111111-->\n\n앞은 §1 이 갖는다.\n")
    assert len(out) == 1 and out[0].name == "D22.no_key", out
    assert out[0].note == MA.rendered("D22.attach_key")


def test_keyed_self_reference_passes(tmp_path: Path) -> None:
    body = "## 1. 머리 [머리]<!--t111111111111-->\n\n앞은 [§1]<!--r111111111111--> 이 갖는다.\n"
    assert _codes(tmp_path, body) == []


def test_split_document_shares_one_number_space(tmp_path: Path) -> None:
    """절 노드 조각은 진입점과 조각 전부가 «자기» 다 — 옆 조각의 절도 자기 절이다."""
    extra = {
        "documents/S.md": ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
                           "| §1 | 하나 | [p1](S/p1.md) |\n| §2 | 둘 | [p2](S/p2.md) |\n",
                           "type: sdd\nstatus: draft\nentrypoint: directory"),
        "documents/S/p1.md": ("## 1. 하나 [s1]<!--t444444444444-->\n", "type: sdd\nstatus: draft"),
    }
    _repo(tmp_path, extra)
    f = _write(tmp_path, "documents/S/p2.md", "## 2. 둘\n\n앞은 §1 이 갖는다.\n", "type: sdd\nstatus: draft")
    doc = C.load(f, tmp_path)
    assert [x.code for x in C.check_body_section_keys(doc, tmp_path)] == ["D22"]
    assert C.check_section_refs(doc, tmp_path) == []


# ── 파일 링크 · 파일 이름 뒤 ─────────────────────────────────────────

def test_number_after_a_file_link_is_caught(tmp_path: Path) -> None:
    out = _codes(tmp_path, "[b](b.md) §2 를 본다.\n", extra=B_DOC)
    assert [x.code for x in out] == ["D22"], out


def test_file_key_on_the_link_does_not_key_the_section(tmp_path: Path) -> None:
    """링크의 숨은번호는 «파일» 의 것이다 — 그 뒤 `§N` 은 여전히 평문이다."""
    out = _codes(tmp_path, "[b](b.md)<!--r555555555555--> §2 를 본다.\n", extra=B_DOC)
    assert [x.code for x in out] == ["D22"], out


def test_number_after_a_file_name_is_caught(tmp_path: Path) -> None:
    assert len(_codes(tmp_path, "`b.md` §2 를 본다.\n", extra=B_DOC)) == 1
    assert len(_codes(tmp_path, "b §2 를 본다.\n", extra=B_DOC)) == 1


def test_unresolved_name_is_silent_and_not_taken_as_self(tmp_path: Path) -> None:
    """🔴 뼈대 — 풀리지 않는 이름 뒤 `§N` 을 자기 절로 넘기지 않는다."""
    assert _codes(tmp_path, "## 13. 자기 절\n\nSDD_tag_tool §13 을 본다.\n") == []


def test_name_of_many_files_is_silent(tmp_path: Path) -> None:
    extra = {"documents/x/walkthrough.md": ("## 2. 가\n", FM),
             "documents/y/walkthrough.md": ("## 2. 나\n", FM)}
    assert _codes(tmp_path, "## 2. 자기\n\nwalkthrough §2 를 본다.\n", extra=extra) == []


# ── 종류 표지 ────────────────────────────────────────────────────────

def test_kind_marker_of_its_own_type_is_self(tmp_path: Path) -> None:
    assert len(_codes(tmp_path, "## 3. 차례\n\n계획서 §3 이 정한다.\n")) == 1


def test_kind_marker_of_another_type_is_silent(tmp_path: Path) -> None:
    """설계가 여럿이면 기계는 `SDD §3` 이 어느 설계인지 모른다."""
    assert _codes(tmp_path, "## 3. 차례\n\nSDD §3 이 정한다.\n") == []


def test_following_number_takes_the_previous_reference(tmp_path: Path) -> None:
    out = _codes(tmp_path, "체계 §4.3.1 · §4.9 를 본다.\n")
    assert sorted(x.name for x in out) == ["D22.no_key", "D22.no_key_section_no_anchor"], out


# ── 조용한 자리 ──────────────────────────────────────────────────────

def test_heading_line_is_silent(tmp_path: Path) -> None:
    assert _codes(tmp_path, "## 1. 머리\n\n### §1 을 되짚는 제목\n") == []


def test_code_fence_and_changelog_are_silent(tmp_path: Path) -> None:
    body = "```\n체계 §4.3.1\n```\n\n## 변경이력\n\n- 체계 §4.3.1 을 고쳤다.\n"
    assert _codes(tmp_path, body) == []


def test_no_check_line_is_silent(tmp_path: Path) -> None:
    assert _codes(tmp_path, "예시는 체계 §4.3.1 처럼 적는다. <!--tag:no_check-->\n") == []


def test_record_row_is_left_to_d16(tmp_path: Path) -> None:
    assert _codes(tmp_path, "| **변경 대상** | 체계 §4.3.1 |\n") == []


def test_frozen_document_is_silent(tmp_path: Path) -> None:
    """박제는 「손댈 때 함께」다 (체계 §6.4)."""
    body = "판정은 체계 §4.3.1 이 갖는다.\n"
    assert _codes(tmp_path, body, fm="type: walkthrough\nstatus: closed") == []


def test_generated_index_is_silent(tmp_path: Path) -> None:
    """생성물은 손으로 고치는 자리가 아니다."""
    body = "| 별명 | 절 |\n|---|---|\n| 체계 §4.3.1 | 살아 있는 절 |\n"
    assert _codes(tmp_path, body, fm="type: tag_index\nstatus: reviewed") == []


def test_backticked_reference_is_ignored(tmp_path: Path) -> None:
    assert _codes(tmp_path, "예시는 `체계 §4.3.1` 처럼 적는다.\n") == []


# ── R2 — 같은 판독기로 «없는 절» ─────────────────────────────────────

def test_r2_reads_a_dead_number_after_a_file_link(tmp_path: Path) -> None:
    assert "R2" in _r2(tmp_path, "[b](b.md) §9 를 본다.\n", extra=B_DOC)


def test_r2_reads_a_dead_number_after_a_file_name(tmp_path: Path) -> None:
    assert "R2" in _r2(tmp_path, "`b.md` §9 를 본다.\n", extra=B_DOC)


def test_r2_reads_a_dead_self_number(tmp_path: Path) -> None:
    assert "R2" in _r2(tmp_path, "## 1. 머리\n\n§7 을 본다.\n")


def test_r2_is_silent_where_it_cannot_judge(tmp_path: Path) -> None:
    """번호 제목이 없는 문서 · 못 푼 이름 — 판정하지 않는다."""
    assert _r2(tmp_path, "§7 을 본다.\n") == []
    assert _r2(tmp_path, "## 1. 머리\n\nSDD_tag_tool §99 를 본다.\n") == []


# ── 표본 판정(단계 E · 2026-09-13)이 드러낸 결함 여섯 ─────────────────

SPLIT = {
    "documents/S.md": ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
                       "| §1 | 하나 | [p1](S/p1.md) |\n| §2 | 둘 | [p2](S/p2.md) |\n",
                       "type: sdd\nstatus: draft\nentrypoint: directory"),
    "documents/S/p1.md": ("## 1. 하나 [s1]<!--t444444444444-->\n", "type: sdd\nstatus: draft"),
    "documents/S/p2.md": ("## 2. 둘\n", "type: sdd\nstatus: draft"),
}


def test_file_outside_the_root_is_not_judged(tmp_path: Path) -> None:
    """이 루트 밖은 판정할 수 없다 — 규격 저장소를 상대경로로 가리킨 옛 작업 문서가 실측에서 «없는 절» 로 짚혔다."""
    root = tmp_path / "r"
    out = tmp_path / "outside.md"
    out.write_bytes("## 2. 밖\n".encode("utf-8"))
    assert _r2(root, "[밖](../../outside.md) §9 를 본다.\n") == []
    assert _codes(root, "[밖](../../outside.md) §2 를 본다.\n") == []


def test_section_of_a_generated_document_is_not_asked_for_a_key(tmp_path: Path) -> None:
    """생성물의 닻은 다음 생성에 지워진다 — 붙이라고 하지 않는다. 없는 절은 여전히 짚는다."""
    gen = {"documents/metrics.md": ("## 5. 목록\n", "type: metrics\nstatus: reviewed")}
    assert _codes(tmp_path, "[m](metrics.md) §5 를 본다.\n", extra=gen) == []
    assert "R2" in _r2(tmp_path, "[m](metrics.md) §9 를 본다.\n", extra=gen)


def test_bold_after_a_link_still_reads_as_the_link(tmp_path: Path) -> None:
    """`--> **§2**` 처럼 공백과 볼드가 끼어도 링크 꼴이다 — 종전에는 자기 절로 넘겼다."""
    out = _codes(tmp_path, "## 2. 자기\n\n[b](b.md)<!--r555555555555--> **§2** 를 본다.\n", extra=B_DOC)
    assert [x.message for x in out if "b.md §2" in x.message], out


def test_dead_number_after_a_kind_marker_is_not_judged(tmp_path: Path) -> None:
    """남의 설계를 가리킨 `SDD §N`·상위 `계획서 §N` 이 흔하다 — 없으면 판정 불가다."""
    assert _r2(tmp_path, "## 3. 차례\n\n계획서 §9 가 정한다.\n") == []


def test_table_cell_holding_only_a_number_is_not_judged(tmp_path: Path) -> None:
    """칸 전체가 절 번호뿐이면 열 머리가 표지다 — 이행 선언 표의 「절」 칸이 그렇다."""
    body = ("## 1. 자기\n\n| 요구 | 설계 | 절 |\n|---|---|---|\n"
            "| SR-1 | SDD_Core | §9.9 |\n| SR-2 | SDD_Core | **§1** |\n")
    assert _r2(tmp_path, body) == []
    assert _codes(tmp_path, body) == []


def test_link_to_an_entrypoint_reads_the_whole_design(tmp_path: Path) -> None:
    """진입점을 가리키면 «그 설계» 다 — 조각을 가리키면 그 조각만 본다."""
    assert [x.code for x in _codes(tmp_path, "[S](S.md) §1 을 본다.\n", extra=SPLIT)] == ["D22"]
    assert _r2(tmp_path, "[S](S.md) §1 을 본다.\n", extra=SPLIT) == []
    assert "R2" in _r2(tmp_path, "[p2](S/p2.md) §1 을 본다.\n", extra=SPLIT)


# ── 재표본 판정이 드러낸 결함 넷 ─────────────────────────────────────

def test_name_starting_with_a_dot_is_a_name(tmp_path: Path) -> None:
    """`./b.md` · `../x/b.md` 처럼 점으로 시작해도 이름이다 — 종전에는 자기 절로 넘겼다."""
    assert "R2" in _r2(tmp_path, "## 1. 자기\n\n`./b.md` §9 를 본다.\n", extra=B_DOC)


def test_parenthesis_right_after_a_name_is_still_the_name(tmp_path: Path) -> None:
    """`b.md`(§9) — 이름 바로 뒤 여는 괄호는 끝을 끊지 않는다."""
    assert "R2" in _r2(tmp_path, "## 1. 자기\n\n`b.md`(§9) 를 본다.\n", extra=B_DOC)


def test_following_number_survives_a_parenthetical(tmp_path: Path) -> None:
    """`§1(범주 D) · §2` — 괄호 설명이 끼어도 둘째는 앞 참조를 따른다."""
    body = "## 2. 자기 절 [a2]<!--t666666666666-->\n\n[S](S.md) §1(범주 D) · §2 를 본다.\n"
    out = _codes(tmp_path, body, extra=SPLIT)
    assert [x.message for x in out if "S.md §2" in x.message], out


def test_table_cell_with_a_number_and_an_id_is_not_judged(tmp_path: Path) -> None:
    """`**§2.1**(`DD-MT-02`)` 도 «번호뿐» 인 칸이다 — 이행 선언 표가 그 꼴이다."""
    body = "## 1. 자기\n\n| 요구 | 설계 | 절 |\n|---|---|---|\n| SR-1 | SDD_Core | **§9.9**(`DD-X-01`) |\n"
    assert _r2(tmp_path, body) == []


def test_number_following_a_keyed_reference_takes_its_label(tmp_path: Path) -> None:
    """`[체계 §4.3.1]<!--r…-->·§4.9` — 열쇠 붙은 참조도 앞 참조가 된다. 종전에는 자기 절로 넘겼다."""
    body = "## 4.9 자기 절 [a49]<!--t777777777777-->\n\n[체계 §4.3.1]<!--r813540782699-->·§4.9 를 본다.\n"
    out = _codes(tmp_path, body)
    assert [x.message for x in out if "체계 §4.9" in x.message and x.name == "D22.no_key_section_no_anchor"], out


def test_long_path_name_is_shown_by_its_file_name(tmp_path: Path) -> None:
    """알림에는 파일 이름만 보인다 — 긴 경로가 절 번호를 잘라 먹었다."""
    out = _codes(tmp_path, "`./b.md` §2 를 본다.\n", extra=B_DOC)
    assert out and "b.md §2" in out[0].message and "./" not in out[0].message, out


def test_name_without_its_number_prefix_resolves(tmp_path: Path) -> None:
    """`SDD_Quiz §2` 는 `020_SDD_Quiz.md` 다 — 숫자 접두를 뗀 이름도 하나로 풀리면 이름이다(사용자 결정)."""
    extra = {"documents/SDD/020_SDD_Quiz.md": ("## 2. 퀴즈\n", "type: sdd\nstatus: draft")}
    assert "R2" in _r2(tmp_path, "## 1. 자기\n\nSDD_Quiz §9 를 본다.\n", extra=extra)
    assert len(_codes(tmp_path, "SDD_Quiz §2 를 본다.\n", extra=extra)) == 1


def test_prefix_stripped_name_that_collides_is_silent(tmp_path: Path) -> None:
    """떼고 나서 둘이 겹치면 «여럿» 이다 — 판정하지 않는다."""
    extra = {"documents/SDD/020_SDD_Quiz.md": ("## 2. 가\n", "type: sdd\nstatus: draft"),
             "documents/SDD/030_SDD_Quiz.md": ("## 2. 나\n", "type: sdd\nstatus: draft")}
    assert _r2(tmp_path, "## 1. 자기\n\nSDD_Quiz §9 를 본다.\n", extra=extra) == []
