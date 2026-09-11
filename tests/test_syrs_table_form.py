# -*- coding: utf-8 -*-
"""`검사 D50` — 요구를 «표 행» 으로 적었다 (체계 `v8.207`).

🔴 `검사 D48` 과 «축이 다르다» — 저쪽은 「옮긴 자리에 항목이 갖춰졌나」를 묻고
   이쪽은 「옮겼나」를 묻는다. 한 검사로 묶으면 표 꼴에서 D48 이 침묵하는 규칙과 부딪힌다.

함께 재는 것 둘
  · **`§5` 는 대상이 아니다** — 충족 현황에도 첫 칸이 `SR-` 인 표가 있다
  · **작성예시**(`검사 D49`)가 같은 판정기를 빌려 쓰는가
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402


def _doc(body: str, typ: str = "syrs") -> C.Doc:
    lines = body.splitlines()
    return C.Doc(path=Path("x.md"), rel="x.md", lines=lines,
                 in_fence=[False] * len(lines), frontmatter={"type": typ})


TABLE = """
# SyRS

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 조건 |
| **SR-02** | 다른 것을 한다 | 관찰 조건 |

## 5. 충족 현황

| ID | 상태 | 근거 |
|---|---|---|
| SR-01 | 되고 있다 | 시험 결과 |
"""

FLAT = """
# SyRS

## 1. 기능 요구

### SR-01 · 무엇을 한다 [SR-01]<!--t1-->

**요구**: 무엇을 한다.

**검증**: 2회 연속 실행 시 변경 0건.

## 5. 충족 현황

| ID | 상태 | 근거 |
|---|---|---|
| SR-01 | 되고 있다 | 시험 결과 |
"""


def test_표_행을_짚는다():
    got = C.check_req_table_form(_doc(TABLE))
    assert [g.code for g in got] == ["D50", "D50"]
    assert "SR-01" in got[0].message


def test_평면_꼴에는_침묵한다():
    assert C.check_req_table_form(_doc(FLAT)) == []


def test_충족_현황은_대상이_아니다():
    """🔴 `§5` 를 물면 옮긴 저장소가 «영구히» 오류를 낸다 — 오탐이 아니라 봉쇄다."""
    got = C.check_req_table_form(_doc(FLAT))
    assert not [g for g in got if g.line > FLAT.splitlines().index("## 5. 충족 현황")]


def test_syrs_가_아니면_안_돈다():
    assert C.check_req_table_form(_doc(TABLE, typ="sdd")) == []


def test_철회도_대상이다():
    body = TABLE.replace("| **SR-02** |", "| ~~**SR-02**~~ |")
    assert len(C.check_req_table_form(_doc(body))) == 2


# ── 작성예시(`검사 D49`)가 같은 판정기를 빌린다 ──────────────────────

EXAMPLE_DOC = """# 본보기

````markdown
---
type: syrs
updated: 2026-09-11
status: draft
---

# SyRS

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 조건 |
````
"""


def test_작성예시가_표_꼴이면_D49_로_잡힌다():
    got = C._example_blocks_judged(EXAMPLE_DOC, "documents/x/templates.md")
    assert [g.code for g in got] == ["D49"]
    assert "D50" in got[0].message


def test_작성예시가_평면_꼴이면_조용하다():
    body = EXAMPLE_DOC.replace(
        "| ID | 요구 | 검증 |\n|---|---|---|\n| **SR-01** | 무엇을 한다 | 관찰 조건 |",
        "### SR-01 · 무엇을 한다 [SR-01]<!--t1-->\n\n"
        "**요구**: 무엇을 한다.\n\n**검증**: 2회 연속 실행 시 변경 0건.")
    assert C._example_blocks_judged(body, "documents/x/templates.md") == []
