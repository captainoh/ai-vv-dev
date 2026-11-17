# -*- coding: utf-8 -*-
"""`OCD` 를 «진입 파일 + 조각» 으로 읽는다 — `DD-RM-87` (2026-11-17 · Phase 296).

🔴 판정선은 «같은 답» 이다 — 같은 시나리오를 한 파일과 «진입 파일 + 조각» 에 각각 심고
   시나리오 정의 · 알려진 ID · `검사 D25` · 사슬 집계의 `OCD` 단이 같은지 본다.
   나눈 쪽이 틀려도 오류는 나지 않는다 — **빈 답** 을 낸다. 그래서 값을 대조한다.

도우미는 층 이름과 `type` 을 받는 한 짝이다 — `SyRS` 쪽(`DD-RM-58`)도 그것을 부른다.

조각 셋은 각자 다른 갈래를 잰다
  · `010` — 시나리오 둘 · 그중 하나는 철회(취소선)
  · `020` — 받는 요구가 없는 시나리오 — `검사 D25` 가 짚을 것
  · `099` — `type: ocd` 가 아닌 파일 — 시나리오 제목이 있어도 읽지 않는다
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import gen_traceability as G  # noqa: E402
from helpers import move_impl_tables  # noqa: E402


def _fm(entry: str = "") -> str:
    head = "---\ntype: ocd\n" + (f"entrypoint: {entry}\n" if entry else "")
    return head + "updated: 2026-11-17\nstatus: draft\n---\n"


HEAD = """
# OCD

| 항목 | 내용 |
|------|------|
| **상위** | 없다 — 사슬의 꼭대기다 |

## 3. 운용 시나리오
"""

MAP = """
| 시나리오 | 파일 |
|---|---|
| OC-0001 · OC-0003 | [묶음 가](000_OCD_x/010_a.md) |
| OC-0002 | [묶음 나](000_OCD_x/020_b.md) |
"""

SA = """
### OC-0001 · 첫 흐름

1. 사람이 한다.
"""

SC = """
### ~~OC-0003~~ · 없어진 흐름

1. 철회했다.
"""

SB = """
### OC-0002 · 받는 요구가 없는 흐름

1. AI 가 한다.
"""

TAIL = """
## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""

NOT_OCD = """---
type: reference
updated: 2026-11-17
status: draft
---

### OC-0009 · 시나리오 제목처럼 생겼다
"""

SYRS = """---
type: syrs
entrypoint: file
updated: 2026-11-17
status: draft
implements: [OC-0001]
---

# SyRS

| 항목 | 내용 |
|------|------|
| **상위** | OCD |

## 0.1 어느 요구가 어느 시나리오를 이행하나

| 시나리오 | 이 요구들이 이행한다 |
|---|---|
| OC-0001 첫 흐름 | SR-01 |

## 1. 기능 요구

### SR-01 · 무엇을 한다

**요구**: 한다.

**검증**: 본다.
"""


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(text.encode("utf-8"))


def _one(tmp: Path) -> Path:
    """한 파일 `OCD` — 지금 꼴이다."""
    docs = tmp / "one" / "documents"
    _write(docs / "OCD" / "000_OCD_x.md", _fm("file") + HEAD + SA + SC + SB + TAIL)
    _write(docs / "SyRS" / "000_SyRS_x.md", SYRS)
    move_impl_tables(docs)
    return docs


def _split(tmp: Path) -> Path:
    """«진입 파일 + 조각» — 같은 시나리오를 나눠 담았다."""
    docs = tmp / "split" / "documents"
    _write(docs / "OCD" / "000_OCD_x.md", _fm("directory") + HEAD + MAP + TAIL)
    piece = docs / "OCD" / "000_OCD_x"
    _write(piece / "010_a.md", _fm() + "\n## 3.1 운용 시나리오 — 묶음 가\n" + SA + SC)
    _write(piece / "020_b.md", _fm() + "\n## 3.2 운용 시나리오 — 묶음 나\n" + SB)
    _write(piece / "099_note.md", NOT_OCD)
    _write(docs / "SyRS" / "000_SyRS_x.md", SYRS)
    move_impl_tables(docs)
    return docs


def _root(docs: Path) -> Path:
    return docs.parent


def _names(docs_list: list) -> list:
    return [d.rel.split("/")[-1] for d in docs_list]


# ── 진입 찾기 ──────────────────────────────────────────────────────

def test_진입_file_선언에서_진입_파일을_찾는다(tmp_path: Path) -> None:
    docs = _one(tmp_path)
    assert C.ocd_entry(_root(docs), docs).rel.endswith("OCD/000_OCD_x.md")


def test_진입_directory_선언에서도_같은_진입_파일을_찾는다(tmp_path: Path) -> None:
    """🔴 층 폴더의 `file` 진입점만 보면 여기서 `None` 이 나온다 — 조용한 꺼짐의 출발점이다."""
    docs = _split(tmp_path)
    assert C.ocd_entry(_root(docs), docs).rel.endswith("OCD/000_OCD_x.md")


def test_OCD_가_없으면_진입도_조각도_없다(tmp_path: Path) -> None:
    docs = tmp_path / "documents"
    _write(docs / "SyRS" / "000_SyRS_x.md", SYRS)
    assert C.ocd_entry(tmp_path, docs) is None
    assert C.ocd_docs(tmp_path, docs) == []


def test_조각은_이름순이고_ocd_가_아닌_파일은_뺀다(tmp_path: Path) -> None:
    docs = _split(tmp_path)
    assert _names(C.ocd_docs(_root(docs), docs)) == ["000_OCD_x.md", "010_a.md", "020_b.md"]


def test_한_파일이면_진입_파일_하나만_돌려준다(tmp_path: Path) -> None:
    docs = _one(tmp_path)
    assert _names(C.ocd_docs(_root(docs), docs)) == ["000_OCD_x.md"]


def test_SyRS_도우미는_같은_한_짝을_부른다(tmp_path: Path) -> None:
    """층 이름과 `type` 을 받는 도우미가 `SyRS` 에도 같은 답을 낸다 — 두 벌이 아니다."""
    docs = _split(tmp_path)
    root = _root(docs)
    assert C.layer_entry(root, docs, "SyRS", "syrs").rel == C.syrs_entry(root, docs).rel
    assert _names(C.layer_docs(root, docs, "SyRS", "syrs")) == _names(C.syrs_docs(root, docs))
    assert _names(C.layer_docs(root, docs, "OCD", "ocd")) == _names(C.ocd_docs(root, docs))


# ── 같은 답 ────────────────────────────────────────────────────────

def test_시나리오_정의가_같다(tmp_path: Path) -> None:
    one, split = _one(tmp_path), _split(tmp_path)
    a = C._scenarios(_root(one), one)
    assert a == ["OC-0001", "OC-0002"]
    assert C._scenarios(_root(split), split) == a


def test_알려진_ID_의_OC_가_같다(tmp_path: Path) -> None:
    one, split = _one(tmp_path), _split(tmp_path)
    a = C._known_ids(_root(one), one)["OC-"]
    assert a == {"OC-0001", "OC-0002"}
    assert C._known_ids(_root(split), split)["OC-"] == a


def _d25_scen(root: Path, docs: Path) -> list:
    return [(f.path, f.message) for f in C.check_chain_gap(root, docs)
            if f.code == "D25" and "시나리오" in f.message]


def test_D25_가_같은_시나리오를_진입_파일에_짚는다(tmp_path: Path) -> None:
    one, split = _one(tmp_path), _split(tmp_path)
    a = _d25_scen(_root(one), one)
    assert len(a) == 1 and "OC-0002" in a[0][1]
    assert a[0][0].endswith("OCD/000_OCD_x.md")
    assert _d25_scen(_root(split), split) == a


def test_사슬_집계의_OCD_단이_같다(tmp_path: Path) -> None:
    one, split = _one(tmp_path), _split(tmp_path)
    a, b = G.collect(_root(one), one), G.collect(_root(split), split)
    assert a["items"]["OCD"] == ["OC-0001", "OC-0002"]
    assert b["items"]["OCD"] == a["items"]["OCD"]
    assert b["taken"].get("OCD") == a["taken"].get("OCD")
