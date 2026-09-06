# -*- coding: utf-8 -*-
"""사슬 집계 생성기 — 표 본문만 갈아 끼우고 «없는 단» 은 내지 않는다 (v8.152).

🔴 `MRS` 는 실물이 «없다» — 도구형에는 그 층이 없기 때문이다(체계 §2.1).
   그래서 「확장 가능하다」는 fixture 로만 잴 수 있다. 안 재면 미검증 주장이다.
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import gen_traceability as G  # noqa: E402

SEED = """---
type: traceability
updated: 2026-08-28
status: reviewed
---

# 사슬 집계

| 항목 | 내용 |
|------|------|
| **성격** | 지금 상태다 |

## 1. 단별 현황

| 단 | 항목 | 이어짐 | 끊김 |
|---|---:|---:|---:|

## 2. 끊긴 자리

| 항목 | 어디서 멎나 |
|---|---|

## 3. 판단

사람이 쓰는 자리다 — 생성기가 건드리면 안 된다.

## 변경이력

- **2026-08-28** — 신설.
"""


def test_splice_keeps_the_seed(tmp_path: Path) -> None:
    """V2 — 씨앗과 판단 구역이 그대로 남는다."""
    out = G.splice(SEED, G.HEAD_STAGE, G.HEAD_STAGE + "| OCD | 3 | 3 | 0 |\n")
    assert "사람이 쓰는 자리다" in out
    assert "| **성격** | 지금 상태다 |" in out
    assert "| OCD | 3 | 3 | 0 |" in out


def test_splice_is_idempotent() -> None:
    """V1 — 같은 표를 두 번 끼워도 결과가 같다."""
    t = G.HEAD_STAGE + "| OCD | 3 | 3 | 0 |\n"
    once = G.splice(SEED, G.HEAD_STAGE, t)
    assert G.splice(once, G.HEAD_STAGE, t) == once


def test_splice_refuses_when_the_seed_marker_is_gone() -> None:
    """🔴 표 머리를 못 찾으면 «통째로 다시 쓰지» 않고 선다."""
    import pytest
    with pytest.raises(SystemExit):
        G.splice("# 표지가 없다\n", G.HEAD_STAGE, G.HEAD_STAGE)


def test_last_stage_is_not_counted_as_broken() -> None:
    """🔴 마지막 단은 받을 아래가 없다 — 0 도 전부도 거짓이다."""
    data = {"items": {"Test": ["IT-01", "IT-02"]}, "taken": {}}
    stage, broken = G.tables(data)
    assert "| Test | 2 | — | — |" in stage
    assert "끊긴 자리가 없다" in broken


def test_absent_stage_yields_no_row() -> None:
    """V5 — `MRS/` 가 없으면 그 단을 «아예 안 낸다». 빈칸으로 두지 않는다."""
    data = {"items": {"OCD": ["OC-0001"]}, "taken": {"OCD": {"OC-0001"}}}
    stage, _ = G.tables(data)
    assert "MRS" not in stage
    assert "| OCD | 1 | 1 | 0 |" in stage


def test_mrs_stage_appears_when_the_file_exists(tmp_path: Path) -> None:
    """V6 — 🔴 `MRS.md` 를 두면 **한 단이 얹힌다**. 코드를 고치지 않는다.

    사슬을 조건부 절이 아니라 «데이터» 로 두었는지를 재는 자리다.
    """
    docs = tmp_path / "documents"
    (docs / "MRS").mkdir(parents=True)
    (docs / "MRS" / "MRS.md").write_bytes(
        ("---\ntype: mrs\nupdated: 2026-08-28\nstatus: reviewed\nentrypoint: file\n---\n\n"
         "# 시장 요구\n\n| ID | 요구 | 검증 |\n|---|---|---|\n"
         "| **MRS-0001** | 무엇을 판다 | 관찰 가능한 것 |\n").encode("utf-8"))

    data = G.collect(tmp_path, docs)
    assert data["items"].get("MRS") == ["MRS-0001"]
    stage, _ = G.tables(data)
    assert "| MRS | 1 |" in stage

def test_withdrawn_design_item_is_not_counted(tmp_path: Path) -> None:
    """🔴 철회된 설계 항목은 «끊김» 이 아니다 (Q-152 · 2026-08-28).

    `검사 D25` 가 침묵시키는 자리와 같은 규칙이다. 규칙을 두 벌로 두면
    「끊김」의 뜻이 자리마다 갈린다 — 실제로 갈려 있었다(`DD-DS-05`).
    """
    import sys as _s
    _s.path.insert(0, str(REPO / "scripts"))
    import check_docs as C

    docs = tmp_path / "documents"
    (docs / "SDD").mkdir(parents=True)
    (docs / "SDD" / "x_design.md").write_bytes(
        ("---\ntype: sdd\nupdated: 2026-08-28\nstatus: reviewed\n---\n\n"
         "# 설계\n\n"
         "## 1. 사는 것 (DD-XX-01)\n\n본문\n\n"
         "## 2. ~~걷은 것~~ — **철회** (DD-XX-02)\n\n본문\n").encode("utf-8"))

    live = C.live_design_ids(tmp_path, docs)
    assert live == {"DD-XX-01"}
    assert "DD-XX-02" in C._known_ids(tmp_path, docs)["DD-"]   # D27 은 여전히 «실재» 로 본다
