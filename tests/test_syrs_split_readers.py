# -*- coding: utf-8 -*-
"""SyRS 를 «진입 파일 + 조각» 으로 읽는다 — `DD-RM-58` (2026-10-22 · Phase 255).

🔴 판정선은 «같은 답» 이다 — 같은 요구를 한 파일과 «진입 파일 + 조각» 에 각각 심고
   정의처 · 살아 있는 요구 · `boundary` · 끊김 판정 · 사슬 집계가 같은지 본다.
   나눈 쪽이 틀려도 오류는 나지 않는다 — **빈 답** 을 낸다. 그래서 값을 대조한다.

조각 넷은 각자 다른 갈래를 잰다
  · `010` — 절 제목이 있는 요구 표
  · `011` — 절 제목이 «없는» 조각(요구 묶음만 받았다) — 첫 제목 앞을 요구 절 안으로 본다
  · `020` — 소제목 꼴 요구 · 철회
  · `030` — `boundary` 절
  · `099` — `type: syrs` 가 아닌 파일 — 요구 표가 있어도 읽지 않는다
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_traceability as G  # noqa: E402
from helpers import move_impl_tables  # noqa: E402


def _fm(entry: str = "") -> str:
    head = "---\ntype: syrs\n" + (f"entrypoint: {entry}\n" if entry else "")
    tail = "implements: [OC-0001]\n" if entry else ""
    return head + "updated: 2026-10-22\nstatus: draft\n" + tail + "---\n"


HEAD = """
# SyRS

| 항목 | 내용 |
|------|------|
| **상위** | OCD |

## 0.1 어느 요구가 어느 시나리오를 이행하나

| 시나리오 | 이 요구들이 이행한다 |
|---|---|
| OC-0001 첫 흐름 | SR-01 · SR-02 · SR-05 |
"""

S1A = """
## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 |
| ~~**SR-03**~~ | 철회했다 | — |
"""

S1B = """
| ID | 요구 | 검증 |
|---|---|---|
| **SR-02** | 다른 것을 한다 | 관찰 |
"""

S2 = """
## 2. 품질 요구

### SR-05 · 빠르게 한다

내용.

### ~~SR-06~~ · 철회한 소제목 요구
"""

S3 = """
## 3. `boundary` — 하지 않는 것

| ID | 하지 않는 것 | 왜 |
|---|---|---|
| **SR-90** | 안 한다 | 범위 밖 — SR-02 와 다르다 |
"""

TAIL = """
## 4. 충족 현황

| 요구 | 상태 |
|---|---|
| SR-01 | 충족 |
| SR-77 | 인용일 뿐 |

## 변경이력

- 없음

## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""

# 진입 파일의 대응표 — 절 제목 없이 둔다. 진입 파일의 첫 제목 앞은 «절 밖» 이다
MAP = """
| § | 파일 |
|---|---|
| §1 | [기능](000_SyRS_x/010_func.md) |
| §2 | [품질](000_SyRS_x/020_quality.md) |
| §3 | [하지 않는 것](000_SyRS_x/030_boundary.md) |
"""

NOT_SYRS = """---
type: reference
updated: 2026-10-22
status: draft
---

| ID | 요구 | 검증 |
|---|---|---|
| **SR-99** | 요구 표처럼 생겼다 | — |
"""

OCD = """---
type: ocd
entrypoint: file
updated: 2026-10-22
status: draft
---

# OCD

## 2. 운용 시나리오

### OC-0001 · 첫 흐름

### OC-0002 · 받는 요구가 없는 흐름
"""

SDD = """---
type: sdd
updated: 2026-10-22
status: draft
implements: [SR-01]
---

# 설계

| 항목 | 내용 |
|------|------|
| **상위** | SyRS |

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 | 이행물 |
|---|---|---|
| SR-01 | **§2** | 무엇 |

## 2. 본체 (DD-XX-01)
"""


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def _common(docs: Path) -> None:
    _write(docs / "OCD" / "000_OCD_x.md", OCD)
    _write(docs / "SDD" / "x_design.md", SDD)


def _one(tmp: Path) -> Path:
    """한 파일 SyRS — 지금 꼴이다."""
    docs = tmp / "one" / "documents"
    _write(docs / "SyRS" / "000_SyRS_x.md", _fm("file") + HEAD + S1A + S1B + S2 + S3 + TAIL)
    _common(docs)
    move_impl_tables(docs)
    return docs


def _split(tmp: Path) -> Path:
    """«진입 파일 + 조각» — 같은 요구를 나눠 담았다."""
    docs = tmp / "split" / "documents"
    _write(docs / "SyRS" / "000_SyRS_x.md", _fm("directory") + HEAD + MAP + TAIL)
    piece = docs / "SyRS" / "000_SyRS_x"
    _write(piece / "010_func.md", _fm() + S1A)
    _write(piece / "011_func_more.md", _fm() + S1B)
    _write(piece / "020_quality.md", _fm() + S2)
    _write(piece / "030_boundary.md", _fm() + S3)
    _write(piece / "099_note.md", NOT_SYRS)
    _common(docs)
    move_impl_tables(docs)
    return docs


def _both(tmp: Path) -> tuple[Path, Path]:
    return _one(tmp), _split(tmp)


def _root(docs: Path) -> Path:
    return docs.parent


# ── 진입 찾기 (검증 V2) ─────────────────────────────────────────────

def test_진입_file_선언에서_진입_파일을_찾는다(tmp_path: Path) -> None:
    docs = _one(tmp_path)
    assert C.syrs_entry(_root(docs), docs).rel.endswith("SyRS/000_SyRS_x.md")


def test_진입_directory_선언에서도_같은_진입_파일을_찾는다(tmp_path: Path) -> None:
    """🔴 층 폴더의 `file` 진입점만 보면 여기서 `None` 이 나온다 — 조용한 꺼짐의 출발점이다."""
    docs = _split(tmp_path)
    assert C.syrs_entry(_root(docs), docs).rel.endswith("SyRS/000_SyRS_x.md")


def test_SyRS_가_없으면_진입도_조각도_없다(tmp_path: Path) -> None:
    docs = tmp_path / "documents"
    _common(docs)
    assert C.syrs_entry(tmp_path, docs) is None
    assert C.syrs_docs(tmp_path, docs) == []


def test_조각은_이름순이고_syrs_가_아닌_파일은_뺀다(tmp_path: Path) -> None:
    docs = _split(tmp_path)
    names = [d.rel.split("/")[-1] for d in C.syrs_docs(_root(docs), docs)]
    assert names == ["000_SyRS_x.md", "010_func.md", "011_func_more.md",
                     "020_quality.md", "030_boundary.md"]


def test_한_파일이면_진입_파일_하나만_돌려준다(tmp_path: Path) -> None:
    docs = _one(tmp_path)
    assert [d.rel.split("/")[-1] for d in C.syrs_docs(_root(docs), docs)] == ["000_SyRS_x.md"]


# ── 같은 답 (검증 V1) ───────────────────────────────────────────────

def test_정의처가_같다(tmp_path: Path) -> None:
    one, split = _both(tmp_path)
    a = C._known_ids(_root(one), one)["SR-"]
    assert a == {"SR-01", "SR-02", "SR-03", "SR-05", "SR-06", "SR-90", "SR-77"}
    assert C._known_ids(_root(split), split)["SR-"] == a


def test_살아_있는_요구가_같다(tmp_path: Path) -> None:
    """철회 · `§4` 인용은 빠지고, 제목 없는 조각의 요구는 든다."""
    one, split = _both(tmp_path)
    a = C._live_reqs(_root(one), one)
    assert a == ["SR-01", "SR-02", "SR-05", "SR-90"]
    assert C._live_reqs(_root(split), split) == a


def test_boundary_요구가_같다(tmp_path: Path) -> None:
    one, split = _both(tmp_path)
    assert C._boundary_reqs(_root(one), one) == {"SR-90"}
    assert C._boundary_reqs(_root(split), split) == {"SR-90"}


def test_끊김_판정이_같다(tmp_path: Path) -> None:
    """요구 축(`SR-02` · `SR-05`)과 운용 축(`OC-0002`)을 함께 본다 — 진입 파일이 이행표를 잇는다."""
    one, split = _both(tmp_path)

    def found(docs: Path) -> list:
        return sorted((f.path.split("/")[-1], f.message)
                      for f in C.check_chain_gap(_root(docs), docs))

    a = found(one)
    assert any("SR-02 · SR-05" in m for _, m in a)
    assert any("OC-0002" in m for _, m in a)
    assert found(split) == a


def test_변경_계약_패턴이_조각은_잡고_변경이력은_안_잡는다() -> None:
    """공통 계약의 `documents/SyRS/*SyRS*.md` 를 고치지 않는 근거 — `SDD_RM §10.9` «하지 않는 것».

    🔴 `fnmatch` 의 `*` 가 `/` 도 받아 폴더 이름의 `SyRS` 에 걸린다. 그래서 조각 이름에
       `SyRS` 를 넣지 않아도 요구 편집이 잡히고, 변경이력은 층 폴더에 두어 안 걸린다.
    """
    import check_change_contract as K
    pat = ["documents/SyRS/*SyRS*.md"]
    piece = "documents/SyRS/000_SyRS_x/010_func.md"
    assert K._matches(pat, [piece, "documents/SyRS/CHANGELOG.md"]) == [piece]


def test_사슬_집계가_같다(tmp_path: Path) -> None:
    one, split = _both(tmp_path)
    a, b = G.collect(_root(one), one), G.collect(_root(split), split)
    assert a["items"]["SyRS"] == ["SR-01", "SR-02", "SR-05", "SR-90"]
    assert b["items"] == a["items"]
    assert b["taken"] == a["taken"]
