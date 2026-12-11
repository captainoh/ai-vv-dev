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


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def _market_repo(tmp_path: Path) -> Path:
    """`MRS` · `OCD` · `Traceability.md` 4.0 선언을 «지금 규격» 꼴로 심는다 (`v8.208` · Q-310).

    🔴 요구 한 건은 «소제목 절 + 절 닻» 이다 — 표 행이 아니다(체계 §4.1).
       종전 fixture 가 옛 표 꼴로 고정돼, 실물이 전부 0 으로 집계되는 동안 이 시험은 통과했다.
    """
    docs = tmp_path / "documents"
    _write(docs / "MRS" / "000_MRS_demo.md",
           "---\ntype: mrs\nupdated: 2026-10-21\nstatus: reviewed\nentrypoint: file\n---\n\n"
           "# 시장 요구\n\n## 2. 요구 항목\n\n"
           "### MRS-0001 · 무엇을 판다 [MRS-0001]<!--t100000000001-->\n\n본문\n\n"
           "### MRS-0002 · 누구에게 판다 [MRS-0002]<!--t100000000002-->\n\n본문\n\n"
           "### MRS-0003 · 다국어 ~~(철회)~~ [MRS-0003]<!--t100000000003-->\n\n본문\n\n"
           "## 3. 재료\n\n| 요구 | 인용 |\n|---|---|\n| MRS-0009 | 다른 데서 옮겨 온 인용 |\n")
    _write(docs / "OCD" / "000_OCD_demo.md",
           "---\ntype: ocd\nupdated: 2026-10-21\nstatus: reviewed\nentrypoint: file\n"
           "implements: [MRS-0001, MRS-0002]\n---\n\n# 운용\n\n"
           "### OC-0001 · 흐름 [OC-0001]<!--t100000000011-->\n\n본문\n")
    _write(docs / "Traceability.md",
           SEED.replace("## 변경이력",
                        "## 4. 이행 선언\n\n### 4.0 시장 요구 → 운용\n\n"
                        "| 시장 요구 | 이 운용들이 이행한다 |\n|---|---|\n"
                        "| [MRS-0001]<!--r100000000001--> | [OC-0001]<!--r100000000011--> |\n"
                        "| `MRS-0002` | 🔴 **운용이 없다** — 다른 흐름 안에 붙는다 |\n\n"
                        "## 변경이력"))
    return docs


def test_mrs_stage_appears_when_the_file_exists(tmp_path: Path) -> None:
    """V6 — 🔴 `MRS` 진입점을 두면 **한 단이 얹힌다**. 코드를 고치지 않는다.

    사슬을 조건부 절이 아니라 «데이터» 로 두었는지를 재는 자리다.
    🔴 꼴은 «소제목 절» 이다(`v8.208`) — 옛 표 꼴로 두었다가 실물 0 을 놓쳤다(Q-310).
    """
    docs = tmp_path / "documents"
    _write(docs / "MRS" / "MRS.md",
           "---\ntype: mrs\nupdated: 2026-10-21\nstatus: reviewed\nentrypoint: file\n---\n\n"
           "# 시장 요구\n\n### MRS-0001 · 무엇을 판다 [MRS-0001]<!--t100000000001-->\n\n본문\n")

    data = G.collect(tmp_path, docs)
    assert data["items"].get("MRS") == ["MRS-0001"]
    stage, _ = G.tables(data)
    assert "| MRS | 1 |" in stage


def test_mrs_items_come_from_definition_headings_only(tmp_path: Path) -> None:
    """🔴 항목은 «정의 제목» 에서만 — 철회한 것과 표에 «인용» 된 것은 항목이 아니다 (Q-310)."""
    data = G.collect(tmp_path, _market_repo(tmp_path))
    assert data["items"].get("MRS") == ["MRS-0001", "MRS-0002"]


def test_mrs_taken_comes_from_the_market_declaration(tmp_path: Path) -> None:
    """🔴 «받은 쪽» 은 `Traceability.md` 4.0 선언이다 — 운용이 «없다» 고 적은 행은 끊김이다 (Q-310).

    종전에는 `SyRS` 진입점의 표 첫 칸에서 거두어, `OCD` 가 사이에 든 뒤의 사슬을 못 읽었다.
    """
    data = G.collect(tmp_path, _market_repo(tmp_path))
    assert data["taken"].get("MRS") == {"MRS-0001"}
    stage, broken = G.tables(data)
    assert "| MRS | 2 | 1 | 1 |" in stage
    assert "`MRS-0002`" in broken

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


# ── 생성 구간 — Tag 도구가 «뺄» 자리를 이 생성기가 낸다 ([SDD_tag_tool §3.6] · Q-315) ──────
#   🔴 경계를 두 곳에 적지 않는다 — `splice()` 가 갈아 끼우는 줄과 «같은» 줄이어야 한다.
#      Tag 도구가 따로 경계를 적으면 표 머리가 바뀔 때 한쪽만 바뀌어 서로 덮는다.

def _filled() -> str:
    once = G.splice(SEED, G.HEAD_STAGE, G.HEAD_STAGE + "| OCD | 3 | 3 | 0 |\n")
    return G.splice(once, G.HEAD_BROKEN,
                    G.HEAD_BROKEN + "| `SR-01` | SyRS — 아래가 받지 않았다 |\n")


def test_generated_lines_are_exactly_the_spliced_tables() -> None:
    """구간은 표 머리 둘과 그 아래 행뿐이다 — 머리글 표 · 판단 구역은 들지 않는다."""
    text = _filled()
    lines = text.split("\n")
    got = {lines[i] for i in G.generated_lines(text)}
    assert got == {"| 단 | 항목 | 이어짐 | 끊김 |", "|---|---:|---:|---:|", "| OCD | 3 | 3 | 0 |",
                   "| 항목 | 어디서 멎나 |", "|---|---|",
                   "| `SR-01` | SyRS — 아래가 받지 않았다 |"}


def test_lines_outside_the_span_survive_a_regeneration() -> None:
    """구간 밖은 다시 생성해도 그대로다 — Tag 도구가 거기 고친 것이 살아남는다."""
    once = _filled()
    keep = [l for i, l in enumerate(once.split("\n")) if i not in G.generated_lines(once)]
    twice = G.splice(once, G.HEAD_STAGE,
                     G.HEAD_STAGE + "| OCD | 4 | 2 | 2 |\n| SyRS | 1 | 1 | 0 |\n")
    assert [l for i, l in enumerate(twice.split("\n"))
            if i not in G.generated_lines(twice)] == keep


def test_generated_lines_is_empty_without_the_seed_heads() -> None:
    """표 머리가 없으면 «구간 없음» 이다 — 막는 것은 생성기 자신의 몫이다(`splice()` 가 선다)."""
    assert G.generated_lines("# 표지가 없다\n") == set()


# ── 문서 언어 표 머리 (DD-RM-91 «생성기가 쓰고 다시 찾는 표 머리» · Q-590) ──

import struct_words as SW  # noqa: E402


def test_en_root_replaces_the_korean_head_with_the_english_one() -> None:
    """en 루트 — 한국어 씨앗 머리를 찾아 영어 머리로 갈아 끼우고, 다시 돌려도 표는 하나다."""
    SW.bind("en")
    try:
        once = G.splice(SEED, G.HEAD_STAGE, G.head_stage() + "| OCD | 1 | — | — |\n")
        twice = G.splice(once, G.HEAD_STAGE, G.head_stage() + "| OCD | 2 | — | — |\n")
    finally:
        SW.bind(SW.BASE_LANGUAGE)
    assert "| Stage | Items | Linked | Broken |" in once
    assert "| 단 | 항목 | 이어짐 | 끊김 |" not in once
    assert twice.count("| Stage | Items | Linked | Broken |") == 1
    assert "| OCD | 2 |" in twice and "| OCD | 1 |" not in twice


def test_generated_lines_finds_a_head_in_any_language() -> None:
    """다른 언어로 묶인 채 읽어도 구간을 찾는다 — `gen_tags` 가 여러 루트를 한 묶음으로 읽는다."""
    SW.bind("en")
    try:
        en_text = G.splice(SEED, G.HEAD_STAGE, G.head_stage() + "| OCD | 1 | — | — |\n")
    finally:
        SW.bind(SW.BASE_LANGUAGE)
    lines = en_text.split("\n")
    assert "| Stage | Items | Linked | Broken |" in {lines[i] for i in G.generated_lines(en_text)}


def test_ko_root_writes_the_korean_head_unchanged() -> None:
    """한국어 루트는 종전과 같은 글자를 쓴다."""
    SW.bind("ko")
    assert G.head_stage() == G.HEAD_STAGE and G.head_broken() == G.HEAD_BROKEN
