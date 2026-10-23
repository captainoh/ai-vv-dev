# -*- coding: utf-8 -*-
"""파일 닻 — frontmatter 에 심고 · 보존하고 · 링크를 전환한다 (체계 §5.3.1 · ADR-DS-0021).

🔴 세 동작을 «따로» 잰다 — 심기·보존·전환이다.
   묶으면 한쪽이 죽어도 안 보인다. 특히 «보존» 은 두 번 돌려야 드러난다.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import gen_tags as G  # noqa: E402

FM = "---\ntype: reference\nupdated: 2026-08-23\nstatus: draft\n---\n\n# 문서\n\n"


# ── 심기 ─────────────────────────────────────────────────────────────
def test_plants_after_status() -> None:
    out = G.plant_anchor(FM, "t770415503388")
    assert "status: draft\ntag: t770415503388\n" in out


def test_is_idempotent() -> None:
    """🔴 이미 있으면 «번호를 바꾸지 않는다» — 갈리면 참조가 통째로 죽는다."""
    once = G.plant_anchor(FM, "t770415503388")
    assert G.plant_anchor(once, "t111222333444") is None


def test_no_frontmatter_is_skipped() -> None:
    assert G.plant_anchor("# 제목만 있다\n", "t770415503388") is None


def test_falls_back_to_type_when_status_absent() -> None:
    text = "---\ntype: reference\nupdated: 2026-08-23\n---\n\n# 문서\n"
    out = G.plant_anchor(text, "t770415503388")
    assert out is not None and "type: reference\ntag: t770415503388\n" in out


def test_plant_all_skips_module_excerpts(tmp_path: Path) -> None:
    """🔴 발췌 사본은 닻을 갖지 않는다 — 한 번호가 여러 자리를 주면 규격이 깨진다."""
    docs = tmp_path / "documents"
    (docs / "module_task" / "completed_001_030").mkdir(parents=True)
    (docs / "a.md").write_bytes(FM.encode("utf-8"))
    copy = docs / "module_task" / "completed_001_030" / "entry_x.md"
    copy.write_bytes(FM.encode("utf-8"))

    G.plant_all(docs, tmp_path, set())

    assert "tag: t" in (docs / "a.md").read_text(encoding="utf-8")
    assert "tag: t" not in copy.read_text(encoding="utf-8")


# ── 보존 ─────────────────────────────────────────────────────────────
def test_dictionary_header_keeps_its_anchor() -> None:
    """🔴 사전의 머리는 «통짜 템플릿» 이라 그냥 두면 닻이 다음 실행에 사라진다."""
    head = G.HEADER.format(date="2026-08-23", readme="README.md", readme_key="",
                           spec="x.md", tagline="tag: t770415503388\n")
    assert re.search(r"^tag: t770415503388$", head, re.M)
    bare = G.HEADER.format(date="2026-08-23", readme="README.md", readme_key="",
                           spec="x.md", tagline="")
    assert "tag:" not in bare


# ── 전환 ─────────────────────────────────────────────────────────────
def _repo(tmp: Path, body: str) -> tuple[Path, Path]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    src = docs / "a.md"
    src.write_bytes((FM + body).encode("utf-8"))
    tgt = docs / "b.md"
    tgt.write_bytes(
        ("---\ntype: reference\nupdated: 2026-08-23\nstatus: draft\n"
         "tag: t770415503388\n---\n\n# 목적지\n").encode("utf-8"))
    return docs, src


def test_converts_plain_md_link(tmp_path: Path) -> None:
    docs, src = _repo(tmp_path, "자세한 것은 [경위](b.md) 가 갖는다\n")
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "[경위](b.md)<!--r770415503388-->" in src.read_text(encoding="utf-8")


def test_leaves_unanchored_target_alone(tmp_path: Path) -> None:
    """대조군 — 닻이 없는 목적지는 규격상 «바닥» 이다."""
    docs, src = _repo(tmp_path, "밖을 본다 [스킬](../skills/x/SKILL.md) 이다\n")
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "SKILL.md)<!--" not in src.read_text(encoding="utf-8")


def test_asks_when_display_text_says_a_section(tmp_path: Path) -> None:
    """🔴 표시 글자가 절을 말하면 «사람» 이 가른다 — 파일인지 절인지 기계가 모른다."""
    docs, src = _repo(tmp_path, "규격은 [체계 §5.6](b.md) 가 갖는다\n")
    done, ask = G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert not done and ask


def test_skips_record_rows(tmp_path: Path) -> None:
    """🔴 「대상」 기록 행은 그때의 사실이다 — 기계가 손대면 과거가 거짓이 된다."""
    docs, src = _repo(tmp_path, "| **변경 대상** | [체계](b.md) 외 |\n")
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "(b.md)<!--" not in src.read_text(encoding="utf-8")


def test_directive_is_parsed_not_matched_as_a_word(tmp_path: Path) -> None:
    """🔴 «낱말» 이 아니라 «지시» 를 본다 — 본문이 `no_check` 를 설명할 수 있다."""
    docs, src = _repo(tmp_path, "`no_check` 가 끄는 범위는 [경위](b.md) 가 갖는다\n")
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "(b.md)<!--r770415503388-->" in src.read_text(encoding="utf-8")


def test_inline_code_span_is_left_alone(tmp_path: Path) -> None:
    docs, src = _repo(tmp_path, "예시는 `[경위](b.md)` 처럼 적는다\n")
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "`[경위](b.md)`" in src.read_text(encoding="utf-8")

# ── 줄끝 ─────────────────────────────────────────────────────────────
def test_crlf_file_still_yields_its_anchor(tmp_path: Path) -> None:
    """🔴 CRLF 파일을 «통째로 건너뛰지» 않는다 (Q-148 · 2026-08-28).

    2026-08-27 실사고 — frontmatter 판정이 `"---" + LF` 라
    CRLF 파일에서 False 를 내고, Phase 색인의 열쇠가 안 붙었다.
    """
    docs = tmp_path / "documents"
    docs.mkdir()
    body = FM.replace("status: draft\n", "status: draft\ntag: t770415503388\n")
    (docs / "crlf.md").write_bytes(body.replace("\n", "\r\n").encode("utf-8"))

    got = G.anchor_by_file(docs)
    assert got == {(docs / "crlf.md").resolve(): "770415503388"}


def test_mixed_line_endings_still_yield_the_anchor(tmp_path: Path) -> None:
    """실물이 «혼합» 이었다 — 125줄 중 2줄만 CRLF 였다."""
    docs = tmp_path / "documents"
    docs.mkdir()
    body = FM.replace("status: draft\n", "status: draft\ntag: t770415503388\n")
    raw = body.encode("utf-8").replace(b"# \xeb\xac\xb8\xec\x84\x9c", b"# \r\xeb\xac\xb8\xec\x84\x9c")
    (docs / "mixed.md").write_bytes(raw)

    got = G.anchor_by_file(docs)
    assert got == {(docs / "mixed.md").resolve(): "770415503388"}


# ── 생성 색인 — «머리글» 은 사람 구역이다 (2026-09-01) ────────────────────
#   🔴 `검사 D15` 는 2026-08-24 에 파일 단위 면제를 걷었는데 이 도구만 파일 단위였다.
#      실물 1건이 `md_to_video` 에서 손으로 붙여져 있었고, 새 저장소마다 되풀이됐다.
GEN_INDEX = """---
type: works_index
updated: 2026-09-01
status: reviewed
tag: t111111111111
---

# `Works/` issue 색인

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](b.md) |

| issue | 무엇을 했나 | 마감 |
|---|---|---|
| `x` | [고쳤다](b.md) | 2026-09-01 |
"""


NO_TABLE = """---
type: works_index
updated: 2026-09-01
status: reviewed
tag: t111111111111
---

# 색인

[문서 지도](b.md) 하나뿐이다
"""

TARGET = """---
type: reference
updated: 2026-09-01
status: draft
tag: t770415503388
---

# 목적지
"""


def _target(docs: Path) -> None:
    (docs / "b.md").write_bytes(TARGET.encode("utf-8"))


def _gen_repo(tmp: Path) -> tuple[Path, Path]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    src = docs / "README.md"
    src.write_bytes(GEN_INDEX.encode("utf-8"))
    _target(docs)
    return docs, src


def test_generated_index_head_gets_a_key(tmp_path: Path) -> None:
    """머리글 표는 사람이 쓰는 자리다 — 생성기가 덮지 않으므로 열쇠가 산다."""
    docs, src = _gen_repo(tmp_path)
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "[문서 지도](b.md)<!--r770415503388-->" in src.read_text(encoding="utf-8")


def test_generated_index_table_body_is_left_alone(tmp_path: Path) -> None:
    """🔴 대조군 — 생성 표 본문에 붙이면 다음 생성에 지워져 «무한 왕복» 이 된다."""
    docs, src = _gen_repo(tmp_path)
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    out = src.read_text(encoding="utf-8")
    assert "| `x` | [고쳤다](b.md) | 2026-09-01 |" in out


def test_generated_doc_without_a_head_table_is_skipped(tmp_path: Path) -> None:
    """안전한 기본값 — 표가 없으면 판정이 안 서므로 종전대로 통째로 건너뛴다."""
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    src = docs / "README.md"
    src.write_bytes(NO_TABLE.encode("utf-8"))
    _target(docs)
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "(b.md)<!--" not in src.read_text(encoding="utf-8")


# ── 사람 칸을 가진 생성물 — 생성 구간만 뺀다 ([SDD_tag_tool §3.6] · Q-315) ───────────
#   🔴 «첫 표까지» 로 자르면 `Traceability §4` 의 사람 칸이 통째로 빠진다 — 경계는 생성기가 낸다.

import gen_traceability as GT  # noqa: E402

TRACE = ("---\ntype: traceability\nupdated: 2026-10-23\nstatus: reviewed\n"
         "tag: t111111111112\n---\n\n# 사슬 집계\n\n"
         "| 항목 | 내용 |\n|------|------|\n| **성격** | [문서 지도](b.md) |\n\n"
         "## 1. 단별 현황\n\n" + GT.HEAD_STAGE + "| SDD | 1 | 1 | 0 |\n\n"
         "## 2. 끊긴 자리\n\n" + GT.HEAD_BROKEN + "| [고쳤다](b.md) | SDD — 아래가 받지 않았다 |\n\n"
         "## 4. 이행 선언\n\n| 요구 | 어느 설계 |\n|---|---|\n| SR-01 | [경위](b.md) |\n")


def _trace_repo(tmp: Path) -> tuple[Path, Path]:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    src = docs / "Traceability.md"
    src.write_bytes(TRACE.encode("utf-8"))
    _target(docs)
    return docs, src


def test_traceability_human_part_gets_a_key(tmp_path: Path) -> None:
    """`Traceability §4` 는 사람이 쓴다 — 머리글 표 «뒤» 여도 열쇠를 붙인다."""
    docs, src = _trace_repo(tmp_path)
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    out = src.read_text(encoding="utf-8")
    assert "| SR-01 | [경위](b.md)<!--r770415503388--> |" in out, out
    assert "[문서 지도](b.md)<!--r770415503388-->" in out, out


def test_traceability_generated_rows_get_no_key(tmp_path: Path) -> None:
    """🔴 대조군 — 생성 행에 붙이면 다음 생성에 지워져 «무한 왕복» 이 된다."""
    docs, src = _trace_repo(tmp_path)
    G.convert_links(docs, tmp_path, G.anchor_by_file(docs))
    assert "| [고쳤다](b.md) | SDD — 아래가 받지 않았다 |" in src.read_text(encoding="utf-8")
