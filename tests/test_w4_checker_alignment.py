# -*- coding: utf-8 -*-
"""검사기를 규범에 맞춘 묶음 `W4` 의 문서 검사기 몫 — `D36` · `W6` · `W3` · `D12` (2026-11-12).

설계: 감시 설계 `§13.12`(D36 — 사람의 답 «4 (가)») · `§5`(W6 — 대기열 `Q-371`) ·
`§2.4`(W3 · D12) · 규격 `051_checks.md` 의 `W3` · `W6` 행.
🔴 셋(D36 · W6 · D12)은 고치기 전 코드에서 실패한다 · W3 는 코드가 이미 따르는 것을 못 박는다.
"""
from __future__ import annotations

from pathlib import Path

import helpers  # noqa: F401 — `scripts/` 를 sys.path 에 넣는다

import check_docs as C

NL = chr(10)


def _doc(root: Path, rel: str, body: str, *, type_: str = "reference", status: str = "reviewed") -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(("---" + NL + f"type: {type_}" + NL + "updated: 2026-11-12" + NL
                   + f"status: {status}" + NL + "---" + NL + NL + "# 글" + NL + NL + body).encode("utf-8"))
    return p


# ── D36 — `no_check` 와 인라인 코드 안은 세지 않는다 ─────────────────────

TWO = "[가]<!--t111111111111-->[나]<!--t222222222222-->"


def _d36(tmp_path: Path, line: str) -> list:
    docs = tmp_path / "documents"
    _doc(tmp_path, "documents/a.md", line + NL)
    return C.check_multi_anchor(tmp_path, docs)


def test_d36_still_flags_a_plain_line(tmp_path):
    assert len(_d36(tmp_path, "두 닻 " + TWO)) == 1


def test_d36_skips_inline_code(tmp_path):
    """규칙을 설명하는 본보기는 다중 닻이 아니다 — 코드 펜스를 빼는 것과 같은 까닭이다."""
    assert _d36(tmp_path, "본보기 `" + TWO + "` 이다") == []


def test_d36_skips_no_check_line(tmp_path):
    assert _d36(tmp_path, "본보기 " + TWO + " <!--tag:no_check-->") == []


# ── W6 — 표 행은 «넘친 줄» 로 세지 않는다 · 센 줄에는 남긴다 ───────────────

def test_w6_table_rows_do_not_overflow(tmp_path):
    wide = "| " + "가" * 80 + " | " + "나" * 80 + " |"
    body = NL.join(["| 머리 | 칸 |", "|---|---|"] + [wide] * 8 + ["짧은 줄."] * 4) + NL
    doc = C.load(_doc(tmp_path, "documents/t.md", body), tmp_path)
    m = C.metrics_of(doc)
    assert m["overflow_pct"] == 0
    assert m["lines"] >= 14                       # 표 행은 센 줄(분모)에 남는다


def test_w6_prose_still_overflows(tmp_path):
    body = NL.join(["가" * 120] * 8 + ["짧은 줄."] * 2) + NL
    doc = C.load(_doc(tmp_path, "documents/p.md", body), tmp_path)
    assert C.metrics_of(doc)["overflow_pct"] > 50


# ── W3 — 이름 셋 · Phase 밖의 골격은 사슬 밖이어도 알린다 ─────────────────

def _w3(tmp_path: Path, rel: str, type_: str) -> list:
    doc = C.load(_doc(tmp_path, rel, "비었다." + NL, type_=type_, status="skeleton"), tmp_path)
    return [f for f in C.check_frontmatter(doc) if f.code == "W3"]


def test_w3_reports_module_task_skeleton(tmp_path):
    """`module_task.md` 의 골격은 `검사 D2` 가 안 잡는다 — 알릴 장치가 이것뿐이다."""
    assert _w3(tmp_path, "documents/module_task.md", "module_task")


def test_w3_exempts_work_folder_progress(tmp_path):
    assert _w3(tmp_path, "documents/Works/x/work_task.md", "work_task") == []


# ── D12 — 빈 칸 처방의 근거는 설계 항목이다 ──────────────────────────────

def test_d12_empty_cell_note_cites_the_design_item():
    """규격 `§5.1.1` 에는 «`—` 로 밝힌다» 가 없다 — 처방은 판정 절차를 가진 설계 항목을 가리킨다."""
    # 지적 문장은 표시 언어 사전에 산다(DD-RM-89) — 기준 언어 사전의 문장을 본다
    import display_language as DL
    src = "\n".join(DL.catalog(DL.DEFAULT_LANGUAGE).values())
    assert "해당 없음이면 `—` 로 밝힌다 (체계 §5.1.1)" not in src
    assert "해당 없음이면 `—` 로 밝힌다 (DD-RM-14" in src
