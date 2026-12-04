# -*- coding: utf-8 -*-
"""`검사 D72` — 사슬 문서 본문의 추적 ID 는 참조 Tag 로 (SyRS SR-259 · SDD §13.14 · DD-RM-102).

함께 본다 — `gen_tags.py --suggest-refs` 의 추적 ID 후보와 `--apply-refs` 의 «고른 행만 적용»(SDD_DS §3.8 · DD-DS-11).
검사기는 알리고 붙일 표기를 보일 뿐 문서를 고치지 않는다.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)
GEN = Path(__file__).resolve().parent.parent / "scripts" / "gen_tags.py"
SR17 = "223344556677"
DD04 = "334455667788"


def _fm(kind: str, status: str = "reviewed") -> str:
    return LF.join(("---", f"type: {kind}", "updated: 2026-12-04", f"status: {status}", "---", ""))


def _write(root: Path, rel: str, text: str) -> Path:
    p = root / "documents" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.replace("\n", LF).encode("utf-8"))
    return p


def _clear():
    for name in ("_anchor_files", "_id_anchor_numbers", "_ref_targets", "_section_index", "_name_index"):
        fn = getattr(C, name, None)
        if fn is not None and hasattr(fn, "cache_clear"):
            fn.cache_clear()


def _seed(root: Path) -> None:
    """정의처 둘 — 알림이 붙일 번호를 찾는 자리."""
    _write(root, "SyRS/000_SyRS_x.md",
           _fm("syrs") + f"# 요구\n\n#### SR-17 · 무엇을 한다 [SR-17]<!--t{SR17}-->\n\n**요구**: 한다.\n")
    _write(root, "SDD/010_SDD_y.md",
           _fm("sdd") + f"# 설계\n\n## 3. 재시도 (DD-RM-04) [DD-RM-04]<!--t{DD04}-->\n\n본문.\n")


def _d72(root: Path, rel: str) -> list:
    _clear()
    doc = C.load(root / "documents" / rel, root)
    return [f for f in C.check_trace_id_body(doc, root) if f.code == "D72"]


def _body(root: Path, kind: str, body: str, rel: str = "SDD/020_SDD_z.md") -> str:
    _seed(root)
    _write(root, rel, _fm(kind) + "# 설계\n\n## 1. 무엇 (DD-ZZ-01) [DD-ZZ-01]<!--t556677889900-->\n\n" + body)
    return rel


# ── D72 — 짚는 자리 ──────────────────────────────────────────────────────

def test_bare_id_in_chain_body_is_d72_with_the_tag_to_attach(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-17 을 받는다.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and f[0].line == 10
    assert f"[SR-17]<!--r{SR17}-->" in f[0].message


def test_backticked_id_is_d72_too(tmp_path):
    rel = _body(tmp_path, "sdd", "설계 `DD-RM-04` 와 같다.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and f"[DD-RM-04]<!--r{DD04}-->" in f[0].message


def test_reference_tag_is_quiet(tmp_path):
    rel = _body(tmp_path, "sdd", f"요구 [SR-17]<!--r{SR17}--> 을 받는다.\n")
    assert _d72(tmp_path, rel) == []


def test_every_chain_type_is_read(tmp_path):
    for kind, rel in (("ocd", "OCD/a.md"), ("syrs", "SyRS/b.md"), ("test", "Integration_Test/c.md"),
                      ("mrs", "MRS/d.md")):
        _seed(tmp_path)
        _write(tmp_path, rel, _fm(kind) + "# 문서\n\n본문이 SR-17 을 가리킨다.\n")
        assert len(_d72(tmp_path, rel)) == 1, kind


def test_non_chain_document_is_quiet(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "Works/w/work_plan.md", _fm("work_plan", "draft") + "# 계획\n\nSR-17 을 고친다.\n")
    assert _d72(tmp_path, "Works/w/work_plan.md") == []


def test_one_finding_per_line_lists_each_id(tmp_path):
    rel = _body(tmp_path, "sdd", "SR-17 · `DD-RM-04` 둘.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1
    assert f"[SR-17]<!--r{SR17}-->" in f[0].message and f"[DD-RM-04]<!--r{DD04}-->" in f[0].message


def test_missing_number_names_the_three_reasons(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-99 를 받는다.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and "SR-99" in f[0].message and "D53" in f[0].note


# ── D72 — 조용한 자리 아홉 (SDD §13.14.1) ────────────────────────────────

def test_code_fence_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "```\nSR-17\n```\n")) == []


def test_heading_is_left_to_d54(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "### 1.1 SR-17 을 받는 절\n")) == []


def test_number_band_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "대역 `SR-10` ~ `SR-12` 와 SR-0001~0019.\n")) == []


def test_no_check_line_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "본보기 SR-17  <!--tag:no_check-->\n")) == []


def test_changelog_section_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "## 변경이력\n\n- **2026-12-04** — SR-17 을 더했다.\n")) == []


def test_human_quote_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "사람의 말 «SR-17 을 Tag 로 해라» 를 받았다.\n")) == []


def test_id_followed_by_its_own_tag_is_quiet(tmp_path):
    body = f"SR-17[SR-17]<!--r{SR17}--> · **DD-RM-04**[DD-RM-04]<!--r{DD04}-->\n"
    assert _d72(tmp_path, _body(tmp_path, "sdd", body)) == []


def test_own_definition_id_inside_its_section_is_quiet(tmp_path):
    assert _d72(tmp_path, _body(tmp_path, "sdd", "이 항목 DD-ZZ-01 은 스스로를 가리킨다.\n")) == []


def test_own_definition_rule_ends_at_the_next_heading(tmp_path):
    body = "## 2. 다음 (DD-ZZ-02) [DD-ZZ-02]<!--t556677889911-->\n\nDD-ZZ-01 을 가리킨다.\n"
    assert len(_d72(tmp_path, _body(tmp_path, "sdd", body))) == 1


# ── 등재 ─────────────────────────────────────────────────────────────────

def test_d72_is_registered_for_chain_types_and_gated_at_v8_336():
    assert C._code_types()["D72"] == frozenset(C.CHAIN_TYPES)
    assert C.CODE_SINCE["D72"] == "v8.336"


# ── gen_tags — 후보와 고른 행만 적용 (DD-DS-11) ──────────────────────────

def _gen(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(GEN), "--root", str(root), *args],
                          capture_output=True, text=True, encoding="utf-8")


def test_suggest_refs_lists_trace_id_candidates_without_writing(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-17 · 설계 `DD-RM-04` · 없는 SR-99.\n")
    before = (tmp_path / "documents" / rel).read_text(encoding="utf-8")
    r = _gen(tmp_path, "--suggest-refs")
    rows = [ln.split("\t") for ln in r.stdout.splitlines() if ln.startswith("documents/SDD/020")
            or ln.startswith("SDD/020")]
    got = {(row[2], row[3]) for row in rows}
    assert ("SR-17", f"[SR-17]<!--r{SR17}-->") in got
    assert ("`DD-RM-04`", f"[DD-RM-04]<!--r{DD04}-->") in got
    assert not any(b == "SR-99" for b, _ in got), "번호를 못 찾은 ID 는 후보로 내지 않는다"
    assert "SR-99" in r.stderr, "못 찾은 까닭을 알린다"
    assert (tmp_path / "documents" / rel).read_text(encoding="utf-8") == before


def _rows(r: subprocess.CompletedProcess) -> list[str]:
    return [ln for ln in r.stdout.splitlines() if "\t" in ln and "020_SDD_z" in ln]


def test_apply_refs_applies_only_kept_rows(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-17 · 설계 `DD-RM-04`.\n")
    rows = _rows(_gen(tmp_path, "--suggest-refs"))
    kept = [r for r in rows if "\tSR-17\t" in r]
    tsv = tmp_path / "kept.tsv"
    tsv.write_text("\n".join(kept) + "\n", encoding="utf-8")
    r = _gen(tmp_path, "--apply-refs", str(tsv))
    assert r.returncode == 0, r.stderr
    text = (tmp_path / "documents" / rel).read_text(encoding="utf-8")
    assert f"요구 [SR-17]<!--r{SR17}--> · 설계 `DD-RM-04`." in text


def test_apply_refs_skips_a_row_whose_line_changed(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-17 을 받는다.\n")
    rows = _rows(_gen(tmp_path, "--suggest-refs"))
    tsv = tmp_path / "kept.tsv"
    tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    p = tmp_path / "documents" / rel
    p.write_bytes(p.read_bytes().replace("SR-17".encode(), b"SR-18"))
    r = _gen(tmp_path, "--apply-refs", str(tsv))
    assert r.returncode != 0
    assert "SR-18" in p.read_text(encoding="utf-8") and "<!--r" + SR17 not in p.read_text(encoding="utf-8")


def test_apply_refs_handles_the_same_id_twice_in_a_line(tmp_path):
    rel = _body(tmp_path, "sdd", "SR-17 과 다시 SR-17.\n")
    rows = _rows(_gen(tmp_path, "--suggest-refs"))
    assert len(rows) == 2
    tsv = tmp_path / "kept.tsv"
    tsv.write_text("\n".join(rows) + "\n", encoding="utf-8")
    assert _gen(tmp_path, "--apply-refs", str(tsv)).returncode == 0
    text = (tmp_path / "documents" / rel).read_text(encoding="utf-8")
    assert text.count(f"[SR-17]<!--r{SR17}-->") == 2 and "[[" not in text


# ── 링크 표시 글자 안의 ID — 처방은 링크 «뒤» · 후보 밖 (SDD §13.14 · Q-562) ──────

def _tag_in_link_text(line: str) -> bool:
    """`검사 D15` 의 «링크 표시 글자 안 Tag» 와 같은 판정 — 같은 함수를 쓴다."""
    bare = C.strip_code_spans(line)
    return any(C.TAG_OK.search(bare[a:b]) for a, b in C.link_text_spans(line))


def test_id_inside_link_text_is_d72_with_the_after_link_prescription(tmp_path):
    rel = _body(tmp_path, "test", "- [회귀 20회차 · `SR-17` 실제 기기](r.md) 결과.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and f[0].line == 10
    assert f"[SR-17]<!--r{SR17}-->" in f[0].message
    assert C.DL.t("D72.fix_link_text", v1="SR-17") in f[0].note


def test_id_outside_link_text_keeps_the_plain_prescription(tmp_path):
    rel = _body(tmp_path, "sdd", "요구 SR-17 · [결과](r.md).\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and C.DL.t("D72.fix_link_text", v1="SR-17") not in f[0].note


def test_same_id_tag_right_after_the_link_is_quiet(tmp_path):
    # 경로 괄호 · 그 링크의 열쇠 · 빈칸만 건넌다 — 두 검사가 함께 조용한 꼴
    for tail in (f" [SR-17]<!--r{SR17}-->", f"<!--r{SR17}--> [SR-17]<!--r{SR17}-->",
                 f"[SR-17]<!--r{SR17}-->"):
        line = f"- [회귀 · `SR-17` 실제 기기](r.md){tail} 결과.\n"
        rel = _body(tmp_path, "test", line)
        assert _d72(tmp_path, rel) == [], tail
        assert not _tag_in_link_text(line)


def test_other_id_tag_after_the_link_does_not_quiet_it(tmp_path):
    rel = _body(tmp_path, "test", f"- [회귀 · `SR-17` 실제 기기](r.md) [DD-RM-04]<!--r{DD04}-->.\n")
    f = _d72(tmp_path, rel)
    assert len(f) == 1 and "SR-17" in f[0].message


def test_a_word_between_the_link_and_the_tag_is_not_right_after(tmp_path):
    # «바로 뒤» 는 빈칸까지다 — 줄표 · 낱말이 끼면 그 Tag 가 링크 안의 ID 를 받는다고 기계가 가르지 않는다
    for sep in (" — ", " 및 "):
        rel = _body(tmp_path, "test", f"- [회귀 · `SR-17`](r.md){sep}[SR-17]<!--r{SR17}-->.\n")
        assert len(_d72(tmp_path, rel)) == 1, sep


def test_link_text_without_an_id_is_quiet_like_the_test_plan_index(tmp_path):
    # 이 저장소 시험 계획 §3 결과 색인의 꼴 — 표시 글자에 ID 가 없고 ID 는 링크 뒤 Tag 다
    rel = _body(tmp_path, "test", f"| 2026-12-02 | 통과 | [결과](r.md)<!--r{SR17}--> — [SR-17]<!--r{SR17}-->(회차) |\n")
    assert _d72(tmp_path, rel) == []


def test_suggest_refs_does_not_offer_an_id_inside_link_text(tmp_path):
    rel = _body(tmp_path, "test", "- [회귀 · `SR-17` 실제 기기](r.md) · 요구 SR-17.\n",
                rel="Integration_Test/Integration_Test.md")
    r = _gen(tmp_path, "--suggest-refs")
    rows = [ln for ln in r.stdout.splitlines() if "\t" in ln and "Integration_Test.md" in ln]
    assert [row.split("\t")[2] for row in rows] == ["SR-17"], "링크 밖의 ID 만 후보다"
    assert "Integration_Test.md:10 SR-17" in r.stderr, "링크 안의 자리는 까닭만 알린다"


def test_apply_refs_never_puts_a_tag_inside_link_text(tmp_path):
    # 회귀 — 2026-12-04 재현: 후보를 다 적용하면 링크 표시 글자 안에 Tag 가 생겼다(`검사 D15`)
    rel = _body(tmp_path, "test", "- [회귀 20회차 · `SR-17` 실제 기기](r.md) 결과.\n",
                rel="Integration_Test/Integration_Test.md")
    r = _gen(tmp_path, "--suggest-refs")
    tsv = tmp_path / "all.tsv"
    tsv.write_text(r.stdout, encoding="utf-8")
    _gen(tmp_path, "--apply-refs", str(tsv))
    line = (tmp_path / "documents" / rel).read_text(encoding="utf-8").splitlines()[-1]
    assert "`SR-17`" in line and not _tag_in_link_text(line)
