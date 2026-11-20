# -*- coding: utf-8 -*-
"""절 참조 판독기와 태그 도구가 «옳은 표기» 를 틀리게 읽는 여섯 자리 (Q-251).

`Q-249` 정정에서 규격대로 쓴 표기를 검사가 위반으로 세거나 도구가 어색하게 다시 썼다.
판독 도구가 검사기의 판독 규칙을 빌려 썼기 때문에 드러났다 — 도구의 오판이 곧 검사기의 오판이었다.

🔴 «대조군» 을 함께 둔다 — 넓힌 면제가 진짜 누락까지 삼키지 않는지 본다.
   면제만 재면 «무조건 조용한» 구현도 통과한다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_answer as A  # noqa: E402
import check_docs as C  # noqa: E402
import gen_tags as G  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 문장은 «이름» 으로 단언한다

NL = chr(10)
GEN = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
FM = "type: work_plan\nstatus: draft"

# 체계 문서 하나 — 대응표에 `§4` 한 줄만 올려 하위 절을 판정하게 한다(test_check_d22 와 같다)
SPEC = "## 4.3.1 살아 있는 절 [체계 §4.3.1]<!--t813540782699-->\n"
ENTRY = ("| 절 | 무엇 | 파일 |\n|---|---|---|\n"
         "| §4 | 가리킴 | [04b_reference.md](04b_reference.md) |\n")
# `SyRS` 는 `SyRS/*SyRS*.md` 가 하나일 때 풀린다 — 절 둘에 닻을 심는다
SYRS = ("# SyRS\n\n## 1. 범위 [SyRS §1]<!--t111111111111-->\n\n"
        "## 3. 요구 [SyRS §3]<!--t333333333333-->\n")


def _write(root: Path, rel: str, body: str, fm: str | None = FM) -> Path:
    f = root / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    head = f"---\n{fm}\nupdated: 2026-09-14\n---\n\n# 문서\n\n" if fm else ""
    f.write_bytes((head + body).encode("utf-8"))
    return f


def _clear() -> None:
    for fn in (C._ref_targets, C._section_index, C._name_index, C._anchored_nums, C._label_tail,
               C._node_folders, C._doc_type):
        fn.cache_clear()
    C._ENTRY_CACHE.clear()


def _repo(tmp: Path) -> None:
    _write(tmp, "documents/documentation_system/04b_reference.md", SPEC, None)
    _write(tmp, "documents/documentation_system/README.md", ENTRY, None)
    _write(tmp, "documents/SyRS/000_SyRS_x.md", SYRS, None)
    _clear()


def _doc(tmp: Path, body: str, fm: str = FM, rel: str = "documents/a.md") -> C.Doc:
    _repo(tmp)
    f = _write(tmp, rel, body, fm)
    return C.load(f, tmp)


def _r1(tmp: Path, body: str) -> list[str]:
    return [x.message for x in C.check_references(_doc(tmp, body), tmp) if x.code == "R1"]


def _r2(tmp: Path, body: str, fm: str = FM) -> list[str]:
    return [x.message for x in C.check_section_refs(_doc(tmp, body, fm), tmp)]


def _d22(tmp: Path, body: str, rel: str = "documents/a.md") -> list[str]:
    return [x.message for x in C.check_body_section_keys(_doc(tmp, body, rel=rel), tmp)]


def _run(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


# ── 1. `R1` — 열쇠 붙은 별명 «안» 은 읽지 않는다 ──────────────────────────

def test_r1_is_silent_inside_a_keyed_alias(tmp_path: Path) -> None:
    """앞머리가 문서를 밝히고 사전이 그 글자를 유지한다 — 표지 사전에 없는 앞머리여도 된다."""
    assert _r1(tmp_path, "절차는 [doc-work §2.7]<!--r123456789012--> 이 갖는다.\n") == []


def test_r1_is_silent_inside_a_pathed_keyed_alias(tmp_path: Path) -> None:
    body = "절차는 [doc-work §2.7](../skills/doc-work/SKILL.md)<!--r123456789012--> 이 갖는다.\n"
    assert _r1(tmp_path, body) == []


def test_r1_is_silent_on_a_label_that_starts_with_an_identifier(tmp_path: Path) -> None:
    """이름표 닻의 별명이 식별자 꼴로 시작해도 지칭어가 아니다 — `H3코드환기`."""
    assert _r1(tmp_path, "환기는 [H3코드환기]<!--r123456789012--> 가 낸다.\n") == []


def test_r1_still_catches_the_same_words_without_a_key(tmp_path: Path) -> None:
    """대조군 — 열쇠가 없으면 여전히 운다. 면제는 «열쇠» 에 걸린다."""
    out = _r1(tmp_path, "절차는 doc-work §2.7 이 갖고 환기는 H3 가 낸다.\n")
    assert len(out) == 1 and "§2.7" in out[0] and "H3" in out[0], out


def test_r1_marks_inside_an_alias_still_cover_the_next_number(tmp_path: Path) -> None:
    """대조군 — 별명 안의 표지는 «읽는 쪽» 에는 남는다. `[체계 §5.2]<!--r…-->·§4.4` 의 둘째."""
    assert _r1(tmp_path, "형식은 [체계 §5.2]<!--r123456789012-->·§4.4 가 갖는다.\n") == []


def test_answer_check_is_silent_inside_keyed_aliases() -> None:
    """답변도 같다 — 작업 원칙 `WP-29` 가 문서와 답변을 한 규칙으로 말한다(C 에서 넓힌 범위)."""
    for text in ("절차는 [doc-work §2.7]<!--r123456789012--> 이 갖는다.",
                 "절차는 [doc-work §2.7](../skills/doc-work/SKILL.md)<!--r123456789012--> 이 갖는다.",
                 "환기는 [H3코드환기]<!--r123456789012--> 가 낸다."):
        assert A.measure(text)["bare_refs"] == [], text


def test_answer_check_does_not_let_a_hidden_number_eat_the_mark_distance() -> None:
    """숨은번호는 화면에 없다 — `[체계 §5.2]<!--r…-->·§4.4` 의 둘째가 표지를 잃으면 안 된다."""
    assert A.measure("형식은 [체계 §5.2]<!--r123456789012-->·§4.4 가 갖는다.")["bare_refs"] == []


def test_answer_check_still_catches_the_same_words_without_a_key() -> None:
    """대조군 — 답변에서도 열쇠가 없으면 운다."""
    got = A.measure("절차는 doc-work §2.7 이 갖고 환기는 H3 가 낸다.")["bare_refs"]
    assert len(got) == 2, got


# ── 2. `D15` — 앞머리 빈 자기 절 별명은 겹침으로 세지 않는다 ─────────────────

def _tags(tmp: Path, files: dict[str, str]) -> list[C.Finding]:
    docs = tmp / "documents"
    for rel, body in files.items():
        _write(tmp, f"documents/{rel}", body, "type: reference\nstatus: draft")
    return C.check_tags(tmp, docs)


def test_d15_does_not_count_empty_prefix_aliases_as_overlap(tmp_path: Path) -> None:
    """`[§1]` 은 «그 문서의» 1절이다 — 문서마다 다른 번호를 가리키는 것이 정상이다(`SR-117`)."""
    out = _tags(tmp_path, {
        "a.md": "## 1. 가 [a절]<!--t111111111111-->\n\n앞은 [§1]<!--r111111111111--> 이다.\n",
        "b.md": "## 1. 나 [b절]<!--t222222222222-->\n\n앞은 [§1]<!--r222222222222--> 이다.\n",
    })
    assert not [f for f in out if "`§1`" in f.message], [f.message for f in out]


def test_d15_still_notices_a_real_alias_overlap(tmp_path: Path) -> None:
    """대조군 — 앞머리가 있는 같은 별명이 번호 둘을 가리키면 여전히 알린다."""
    out = _tags(tmp_path, {
        "a.md": "## 1. 가 [같은이름]<!--t111111111111-->\n",
        "b.md": "## 1. 나 [같은이름]<!--t222222222222-->\n",
    })
    assert [f for f in out if "`같은이름`" in f.message], [f.message for f in out]


# ── 3. `--sync-refs` — `skills/` 의 경로에 `documents/../` 가 남지 않는다 ─────────

def test_sync_refs_normalizes_a_path_between_skills(tmp_path: Path) -> None:
    # `skills/` 는 보충 닻 자리로 «선언해야» 사전에 든다 — 이 저장소의 `.doccheck.json` 과 같다
    (tmp_path / ".doccheck.json").write_bytes(b'{"anchor_extra": ["profiles", "skills"]}')
    _write(tmp_path, "documents/documentation_system/03b.md",
           "## 3.7.3 작업 문서 3종 [구성]<!--t478213905566-->\n", None)
    a = _write(tmp_path, "skills/a/SKILL.md", "# a\n\n## 1. 가 [a §1]<!--t555555555555-->\n", None)
    b = _write(tmp_path, "skills/b/SKILL.md",
               "# b\n\n절차는 [a §1](../a/SKILL.md)<!--r555555555555--> 이 갖는다.\n", None)
    r = _run(tmp_path, "--sync-refs")
    assert r.returncode == 0, r.stderr
    got = b.read_text(encoding="utf-8")
    assert "documents/.." not in got, got
    path = got.split("](", 1)[1].split(")", 1)[0]
    assert (b.parent / path).resolve() == a.resolve(), got


# ── 4. 열쇠 뒤에 이어진 번호 — 앞 참조의 절로 읽는다 ─────────────────────────

def test_number_after_a_bare_key_follows_the_label(tmp_path: Path) -> None:
    """`SyRS §1<!--r…-->~§3` 의 `§3` 은 `SyRS` 의 3절이다 — 자기 절로 넘기면 열쇠 누락이 조용하다."""
    out = _d22(tmp_path, "요구는 SyRS §1<!--r111111111111-->~§3 이 갖는다.\n")
    assert len(out) == 1 and "SyRS §3" in out[0], out


def test_number_after_a_keyed_alias_follows_the_key(tmp_path: Path) -> None:
    """앞머리가 표지 사전에 없어도 열쇠가 문서를 밝힌다 — `[SyRS_x §1]<!--r…-->~§3`."""
    out = _d22(tmp_path, "요구는 [SyRS_x §1]<!--r111111111111-->~§3 이 갖는다.\n")
    assert len(out) == 1 and "§3" in out[0], out


def test_keyed_numbers_on_both_sides_are_quiet(tmp_path: Path) -> None:
    """대조군 — 번호마다 열쇠가 붙은 규격 꼴은 조용하다."""
    body = "요구는 [SyRS §1]<!--r111111111111-->~[SyRS §3]<!--r333333333333--> 이 갖는다.\n"
    assert _d22(tmp_path, body) == []


def test_fixed_form_with_an_unlisted_prefix_is_quiet(tmp_path: Path) -> None:
    """대조군 — «고친 뒤» 꼴은 앞머리가 표지 사전에 없어도 조용하다(`[앞머리 §절번호]<!--r번호-->` 둘)."""
    body = "요구는 [SyRS_x §1]<!--r111111111111-->~[SyRS_x §3]<!--r333333333333--> 이 갖는다.\n"
    assert _d22(tmp_path, body) == []


def test_record_row_continuation_is_not_asked_for_a_key(tmp_path: Path) -> None:
    """대조군 — 「변경 대상」 기록 행의 뒤 번호에는 이번에 열쇠를 요구하지 않는다(2026-09-14 결정)."""
    doc = _doc(tmp_path, "| **변경 대상** | SyRS §1<!--r111111111111-->~§3 |\n")
    got = [x.code for x in C.check_body_section_keys(doc, tmp_path)]
    got += [x.code for x in C.check_record_row_keys(doc, tmp_path)]
    assert got == [], got


def _syrs_repo(tmp: Path, body: str, row: str) -> Path:
    _write(tmp, "documents/SyRS/000_SyRS_x.md",
           "# SyRS\n\n## 1. 범위 [범위]<!--t478213905566-->\n", None)
    _write(tmp, "documents/a.md", body, None)
    _write(tmp, "documents/Works/w/work_plan.md", row, None)
    _run(tmp)
    d = tmp / "documents" / "Tag.md"
    txt = d.read_text(encoding="utf-8")
    hit = [x for x in txt.split(NL) if x.startswith("| 범위 |")]
    assert hit, txt
    parts = hit[0].split("|")
    parts[3], parts[5] = " SyRS ", " 자동 "      # 문서명 · auto (v8.194 여덟 열)
    d.write_bytes(txt.replace(hit[0], "|".join(parts)).encode("utf-8"))
    _run(tmp)
    return tmp


def test_sync_refs_moves_a_bare_key_after_any_mark_into_the_alias(tmp_path: Path) -> None:
    """`체계` 밖 표지 뒤 맨 열쇠 꼴도 별명 꼴로 옮긴다 — 맨 열쇠 꼴은 기록 행에만 허용된다."""
    row = "| **변경 대상** | SyRS §1<!--r478213905566--> |\n"
    root = _syrs_repo(tmp_path, "# 문서\n\n요구는 SyRS §1<!--r478213905566--> 이 갖는다.\n", row)
    r = _run(root, "--sync-refs")
    assert r.returncode == 0, r.stderr
    got = (root / "documents" / "a.md").read_text(encoding="utf-8")
    assert "요구는 [SyRS §1]<!--r478213905566--> 이" in got, got


def test_sync_refs_leaves_a_record_row_bare_key_alone(tmp_path: Path) -> None:
    """대조군 — 기록 행은 «그때의 사실» 이라 옮기지 않는다."""
    row = "| **변경 대상** | SyRS §1<!--r478213905566--> |\n"
    root = _syrs_repo(tmp_path, "# 문서\n", row)
    _run(root, "--sync-refs")
    got = (root / "documents" / "Works" / "w" / "work_plan.md").read_text(encoding="utf-8")
    assert got == row, got


# ── 5. `R2` — 생성물은 판정하지 않는다 ───────────────────────────────────

TAG_ROW = "## 1. 목록\n\n| 별명 | 번호 |\n|---|---|\n| 출력 스타일 §0.1 | 364128576846 |\n"


def test_r2_is_silent_in_a_generated_index(tmp_path: Path) -> None:
    """사전은 생성물이다 — 손으로 고칠 자리가 아니고, 별명 글자는 참조가 아니다(`D22` 와 같은 면제)."""
    assert _r2(tmp_path, TAG_ROW, "type: tag_index\nstatus: draft") == []


def test_r2_still_reads_the_same_line_in_a_living_document(tmp_path: Path) -> None:
    """대조군 — 같은 줄이 갱신형 문서에 있으면 운다."""
    assert _r2(tmp_path, TAG_ROW) != []


# ── 6. 제목 번호 — 번호 뒤에 점·공백이 올 때만 절이다 ──────────────────────

def test_step_heading_is_not_a_section(tmp_path: Path) -> None:
    """`### 2단계` 는 절 2 가 아니다 — 절로 읽으면 없는 `§2` 가 산 것처럼 보인다."""
    assert _r2(tmp_path, "## 1. 머리\n\n### 2단계\n\n§2 를 본다.\n") != []


def test_dash_numbered_heading_is_not_a_section(tmp_path: Path) -> None:
    """`### 1-1.` 은 절 1 이 아니다 — 줄표 번호 절은 이름표 닻으로 가리킨다."""
    assert _r2(tmp_path, "## 3. 셋\n\n### 1-1. 세부\n\n§1 을 본다.\n") != []


def test_dotted_and_spaced_headings_are_still_sections(tmp_path: Path) -> None:
    """대조군 — `## 2.` · `## 4.3 제목` · 끝에 번호만 있는 제목은 여전히 절이다."""
    body = "## 2. 둘\n\n## 4.3 넷셋\n\n## 5\n\n§2 · §4.3 · §5 를 본다.\n"
    assert _r2(tmp_path, body) == []


def test_alias_generator_does_not_read_a_step_heading_as_a_section() -> None:
    """생성기도 같은 규칙이다 — `2단계` 에 `§2` 를 붙이면 검사와 갈라진다."""
    anchors = [{"docname": "체계", "tail": "", "is_file": False, "auto": G.AUTO_ON,
                "section": sec, "file": "x.md", "alias": ""}
               for sec in ("2단계 준비", "1-1. 세부", "4.3 넷셋")]
    G.make_aliases(anchors, [])
    assert [a["alias"] for a in anchors] == ["체계", "체계", "체계 §4.3"]


# ── 꼬리 붙은 번호(`§4.3-A`) — 문서 쪽 `R2` · `D22` (Q-346 · 감시 설계 DD-RM-49 «꼬리 붙은 번호» 소절) ──
#    🔴 종전에는 꼬리를 버리고 `§4.3` 으로 읽어 — 없는 꼬리 절이 지나갔고 · 다른 절의 열쇠를 요구했다.

TAIL_SPEC = ("## 4.3 SSOT [체계 §4.3]<!--t444444444444-->\n\n"
             "### 4.3-A 꼬리 절 [꼬리절]<!--t555555555555-->\n\n"
             "### 4.3-B 닻 없는 꼬리 절\n")


def _tail_doc(tmp: Path, body: str) -> C.Doc:
    _repo(tmp)
    _write(tmp, "documents/documentation_system/04b_reference.md", SPEC + "\n" + TAIL_SPEC, None)
    for fn in (C._tail_heads, C._section_index, C._anchored_nums):
        fn.cache_clear()
    return C.load(_write(tmp, "documents/a.md", body), tmp)


def test_tail_ref_missing_heading_is_r2(tmp_path: Path) -> None:
    """없는 꼬리 절은 `R2` 가 운다 — 꼬리를 버리면 `§4.3` 이 살아 있어 지나갔다."""
    doc = _tail_doc(tmp_path, "체계 §4.3-Z 를 본다.\n")
    got = [x.message for x in C.check_section_refs(doc, tmp_path)]
    assert len(got) == 1 and "§4.3-Z" in got[0]


def test_tail_ref_live_heading_is_not_r2(tmp_path: Path) -> None:
    """대조군 — 있는 꼬리 절은 `R2` 가 조용하다."""
    doc = _tail_doc(tmp_path, "체계 §4.3-A 를 본다.\n")
    assert C.check_section_refs(doc, tmp_path) == []


def test_tail_ref_without_key_is_d22_as_tail(tmp_path: Path) -> None:
    """닻 있는 꼬리 절 — `D22` 가 그 토큰으로 운다(`§4.3` 으로 줄이지 않는다)."""
    doc = _tail_doc(tmp_path, "체계 §4.3-A 를 본다.\n")
    got = C.check_body_section_keys(doc, tmp_path)
    assert len(got) == 1 and "§4.3-A" in got[0].message and got[0].name == "D22.no_key"


def test_tail_heading_without_anchor_asks_for_name_tag_d22(tmp_path: Path) -> None:
    """닻 없는 꼬리 제목 — 이름표 닻을 심고 토큰 뒤에 붙이라 한다."""
    doc = _tail_doc(tmp_path, "체계 §4.3-B 를 본다.\n")
    got = C.check_body_section_keys(doc, tmp_path)
    assert len(got) == 1 and got[0].name == "D22.no_key_heading_tail_anchor"
    assert got[0].note == MA.rendered("D22.plant_label_anchor")


def test_tail_ref_with_key_after_token_is_quiet(tmp_path: Path) -> None:
    """숨은번호를 토큰 뒤에 붙이면 `R2` · `D22` 둘 다 조용하다."""
    doc = _tail_doc(tmp_path, "체계 §4.3-A<!--r555555555555--> 를 본다.\n")
    assert C.check_section_refs(doc, tmp_path) == []
    assert C.check_body_section_keys(doc, tmp_path) == []
