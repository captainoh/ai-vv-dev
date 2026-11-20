# -*- coding: utf-8 -*-
"""`검사 D53` · `D54` — 추적 ID 의 정의처에는 닻, 인용한 제목에는 참조 Tag (SyRS SR-122 · SR-123 · SDD §13.13).

`검사 D10` 이 이행 선언 표의 «없는 설계 이름» 을 함께 말하는지도 여기서 본다(SDD §10.8).
기계는 알리고 붙일 표기를 보여 줄 뿐 문서를 고치지 않는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

LF = chr(10)
SR17 = "223344556677"
DD04 = "334455667788"
DD05 = "445566778899"


def _fm(kind: str, status: str = "reviewed", extra: str = "") -> str:
    return LF.join(("---", f"type: {kind}", "updated: 2026-09-15", f"status: {status}") +
                   ((extra,) if extra else ()) + ("---", ""))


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
    """정의처 둘 — 인용이 붙일 번호를 찾는 자리."""
    _write(root, "SyRS/000_SyRS_x.md",
           _fm("syrs") + f"# 요구\n\n#### SR-17 · 무엇을 한다 [SR-17]<!--t{SR17}-->\n\n**요구**: 한다.\n")
    _write(root, "SDD/010_SDD_y.md",
           _fm("sdd") + f"# 설계\n\n## 3. 재시도 (DD-RM-04) [DD-RM-04]<!--t{DD04}-->\n")


def _codes(root: Path, rel: str, code: str) -> list:
    _clear()
    doc = C.load(root / "documents" / rel, root)
    return [f for f in C.check_trace_id_headings(doc, root) if f.code == code]


# ── D53 — 정의처의 닻 ───────────────────────────────────────────────────

def test_design_item_heading_without_anchor_is_d53(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "SDD/020_SDD_z.md", _fm("sdd") + "# 설계\n\n## 1. 범주 (DD-ZZ-01)\n")
    f = _codes(tmp_path, "SDD/020_SDD_z.md", "D53")
    assert len(f) == 1 and "DD-ZZ-01" in f[0].message


def test_anchored_definition_is_quiet(tmp_path):
    _seed(tmp_path)
    assert _codes(tmp_path, "SDD/010_SDD_y.md", "D53") == []
    assert _codes(tmp_path, "SyRS/000_SyRS_x.md", "D53") == []


def test_withdrawn_requirement_heading_needs_an_anchor_too(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "SyRS/000_SyRS_x.md",
           _fm("syrs") + "# 요구\n\n#### ~~SR-35~~ · 옛 요구\n\n**요구**: ~~철회~~.\n")
    f = _codes(tmp_path, "SyRS/000_SyRS_x.md", "D53")
    assert len(f) == 1 and "SR-35" in f[0].message


def test_definition_anchor_alias_must_be_the_id(tmp_path):
    """닻은 있어도 별명이 ID 가 아니면 D53 — 인용의 참조 Tag 가 동기화에 이름으로 되돌아간다."""
    _seed(tmp_path)
    _write(tmp_path, "SDD/010_SDD_y.md",
           _fm("sdd") + f"# 설계\n\n## 3. 재시도 (DD-RM-04) [재시도상한]<!--t{DD04}-->\n")
    f = _codes(tmp_path, "SDD/010_SDD_y.md", "D53")
    assert len(f) == 1 and f[0].name == "D53.trace_id_anchor_alias_mismatch"
    assert "DD-RM-04" in f[0].message and "재시도상한" in f[0].message   # 별명은 문서의 값이다
    assert f[0].note == MA.rendered("D53.trace_id_anchor_alias_mismatch_fix", tid="DD-RM-04")


# ── D54 — 인용의 참조 Tag ─────────────────────────────────────────────

def test_co_notation_in_design_heading_is_a_citation(tmp_path):
    """`(SR-17 · DD-RM-04)` 의 `SR-17` 은 인용이다 — 붙일 표기를 그대로 보인다."""
    _seed(tmp_path)
    _write(tmp_path, "SDD/010_SDD_y.md",
           _fm("sdd") + f"# 설계\n\n## 3. 재시도 (SR-17 · DD-RM-04) [DD-RM-04]<!--t{DD04}-->\n")
    f = _codes(tmp_path, "SDD/010_SDD_y.md", "D54")
    assert len(f) == 1 and f"[SR-17]<!--r{SR17}-->" in f[0].message
    assert _codes(tmp_path, "SDD/010_SDD_y.md", "D53") == []


def test_frozen_document_citation_is_not_quiet(tmp_path):
    """박제 문서도 본다 — 옛 꼴이 본보기로 남으면 따라 쓴다(2026-09-15 사용자 결정)."""
    _seed(tmp_path)
    _write(tmp_path, "Works/a/walkthrough.md",
           _fm("walkthrough", "closed") + "# 결과\n\n## DD-RM-04 을 고쳤다\n")
    f = _codes(tmp_path, "Works/a/walkthrough.md", "D54")
    assert len(f) == 1 and f"[DD-RM-04]<!--r{DD04}-->" in f[0].message


def test_keyed_citation_is_quiet(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "Works/a/work_plan.md",
           _fm("work_plan", "draft") + f"# 계획\n\n## [SR-17]<!--r{SR17}--> 을 고친다\n")
    assert _codes(tmp_path, "Works/a/work_plan.md", "D54") == []


def test_citation_in_definition_series_but_not_head_is_a_citation(tmp_path):
    """요구 제목 «머리» 가 아닌 자리의 `SR-` 는 같은 계열이어도 인용이다."""
    _seed(tmp_path)
    _write(tmp_path, "SyRS/000_SyRS_x.md",
           _fm("syrs") + f"# 요구\n\n#### SR-17 · SR-99 의 위반을 알린다 [SR-17]<!--t{SR17}-->\n")
    f = _codes(tmp_path, "SyRS/000_SyRS_x.md", "D54")
    assert len(f) == 1 and "SR-99" in f[0].message
    assert "<!--r" not in f[0].message          # 정의처 닻이 없는 ID 는 번호를 지어내지 않는다


def test_code_fence_and_no_check_are_quiet(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "Works/a/work_plan.md",
           _fm("work_plan", "draft") + "# 계획\n\n```markdown\n## 4. 재시도 (DD-SYNC-02)\n## SR-17 인용\n```\n\n"
           "## SR-17 을 예로 든다 <!--tag:no_check-->\n")
    assert _codes(tmp_path, "Works/a/work_plan.md", "D54") == []
    assert _codes(tmp_path, "Works/a/work_plan.md", "D53") == []


def test_band_range_heading_is_quiet(tmp_path):
    """번호 구간은 대역이다 — 항목을 가리키지 않는다. 취소선 `~~` 는 구간이 아니다."""
    _seed(tmp_path)
    _write(tmp_path, "SyRS/000_SyRS_x.md",
           _fm("syrs") + "# 요구\n\n### 1.1 대국 (`SR-0001`~`0019`)\n\n## SR-10 ~ SR-12 는 미충족\n\n"
           f"#### SR-17 · 무엇을 한다 [SR-17]<!--t{SR17}-->\n")
    assert _codes(tmp_path, "SyRS/000_SyRS_x.md", "D54") == []
    _write(tmp_path, "Works/a/walkthrough.md", _fm("walkthrough", "closed") + "# 결과\n\n## ~~SR-17~~ 을 걷었다\n")
    f = _codes(tmp_path, "Works/a/walkthrough.md", "D54")
    assert len(f) == 1 and f"[SR-17]<!--r{SR17}-->" in f[0].message


def test_body_citation_is_out_of_scope(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "Works/a/work_plan.md", _fm("work_plan", "draft") + "# 계획\n\n본문의 SR-17 은 보지 않는다.\n")
    assert _codes(tmp_path, "Works/a/work_plan.md", "D54") == []


# ── 걷힌 ID — 정의 제목이 어디에도 없다 (Q-260) ─────────────────────────

def test_citation_of_removed_id_suggests_the_withdrawal_form(tmp_path):
    """정의 제목이 걷힌 ID 는 닻을 심을 제목이 없다 — 알림이 «철회 꼴로 되살린다» 를 권한다."""
    _seed(tmp_path)
    _write(tmp_path, "Works/a/walkthrough.md",
           _fm("walkthrough", "closed") + "# 결과\n\n## DD-ZZ-05 는 남은 것이었다\n")
    f = _codes(tmp_path, "Works/a/walkthrough.md", "D54")
    assert len(f) == 1 and "DD-ZZ-05" in f[0].message and "<!--r" not in f[0].message
    assert MA.rendered("D54.fix_missing") in f[0].note


def test_withdrawn_design_item_keeps_anchor_and_citation_gets_number(tmp_path):
    """철회 꼴 설계 항목 — 정의는 조용하고 인용은 번호를 받는다(대조군 · 이 저장소 DD-DS-05 의 꼴)."""
    _seed(tmp_path)
    _write(tmp_path, "SDD/010_SDD_y.md",
           _fm("sdd") + f"# 설계\n\n## 3. 재시도 (DD-RM-04) [DD-RM-04]<!--t{DD04}-->\n\n"
           f"## 5. ~~옛 재시도~~ — 철회 (DD-RM-05) [DD-RM-05]<!--t{DD05}-->\n")
    assert _codes(tmp_path, "SDD/010_SDD_y.md", "D53") == []
    _write(tmp_path, "Works/a/walkthrough.md",
           _fm("walkthrough", "closed") + "# 결과\n\n## DD-RM-05 는 남은 것이었다\n")
    f = _codes(tmp_path, "Works/a/walkthrough.md", "D54")
    assert len(f) == 1 and f"[DD-RM-05]<!--r{DD05}-->" in f[0].message
    assert MA.rendered("D54.fix_missing") not in f[0].note                 # 번호를 찾았으면 까닭 셋을 적지 않는다


def test_merged_design_item_does_not_read_successor_as_definition(tmp_path):
    """합친 꼴 — 괄호에 옛 ID 와 뒤를 이은 ID 의 참조 Tag. 뒤를 이은 ID 는 정의로도 인용 누락으로도 안 읽는다."""
    _seed(tmp_path)
    _write(tmp_path, "SDD/000_SDD_top.md",
           _fm("sdd") + "# 지도\n\n"
           f"### 4.1 재시도 — 합침 (~~DD-TOP-05~~ → [DD-RM-04]<!--r{DD04}-->) [DD-TOP-05]<!--t{DD05}-->\n")
    assert _codes(tmp_path, "SDD/000_SDD_top.md", "D53") == []
    assert _codes(tmp_path, "SDD/000_SDD_top.md", "D54") == []


# ── D10 — 없는 설계 이름을 말한다 ──────────────────────────────────────

def test_d10_names_unknown_design_in_declaration(tmp_path):
    _seed(tmp_path)
    _write(tmp_path, "SDD/010_SDD_y.md",
           _fm("sdd", extra="implements: [SR-17]") + f"# 설계\n\n## 3. 재시도 (DD-RM-04) [DD-RM-04]<!--t{DD04}-->\n")
    _write(tmp_path, "Traceability.md",
           _fm("traceability") + "# 집계\n\n## 4. 이행 선언\n\n### 4.2 요구 → 설계\n\n"
           "| 요구 | 어느 설계 | 절 | 이행물 |\n|---|---|---|---|\n| SR-17 | `SDD_y` | §3 | 재시도 |\n")
    _clear()
    doc = C.load(tmp_path / "documents" / "SDD/010_SDD_y.md", tmp_path)
    f = [x for x in C.check_chain(doc, tmp_path, "documents") if x.code == "D10"]
    assert len(f) == 1 and "SDD_y" in f[0].message
