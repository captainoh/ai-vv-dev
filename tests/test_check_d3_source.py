# -*- coding: utf-8 -*-
"""`검사 D3` — 전수 목록의 정본은 «소스» 다 (Q-141 · 체계 §5.6).

🔴 종전에는 `CODE_ORDER` 가 정본이었다. 그러면 «그 목록에 없는 코드» 는
   이 검사에게 존재하지 않는다 — 2026-08-26 에 `E4` 를 두 자리에만 넣었을 때
   여섯 자리가 빈 채로 조용했다(298차). 이 시험이 그 자리를 지킨다.

🔴 심은 결함으로 잰다. 대조군(지금 저장소)이 조용한지도 함께 본다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def test_source_codes_matches_code_order() -> None:
    """대조군 — 소스가 내는 코드와 `CODE_ORDER` 가 일치해야 한다."""
    assert C.source_codes(ROOT) == set(C.CODE_ORDER)


def test_repo_is_quiet() -> None:
    """대조군 — 지금 저장소에서 `D3` 는 조용해야 한다."""
    assert C.check_code_registry(ROOT) == []


def test_new_code_in_source_only_is_caught(tmp_path: Path, monkeypatch) -> None:
    """소스에만 있고 등재처에 없는 코드는 «모든» 자리에서 잡힌다."""
    monkeypatch.setattr(C, "source_codes", lambda root: set(C.CODE_ORDER) | {"D99"})
    out = C.check_code_registry(ROOT)
    assert out, "새 코드가 소스에만 있는데 조용하다"
    inline = [f.message for f in out if f.name == "D3.missing_codes_in_registry"]
    docs = [f.message for f in out if f.name == "D3.missing_codes_in_label"]
    # 코드 «안» 둘과 문서 등재처가 모두 울어야 한다 — 등재처 이름은 값이라 언어와 무관하다
    assert any("CODE_ORDER" in m for m in inline) and any("CODE_DESC" in m for m in inline)
    assert any("체계 §5.6" in m or "doc-" in m for m in docs)
    assert all("D99" in f.message for f in out)


def test_range_notation_is_expanded(tmp_path: Path) -> None:
    """범위 표기(`D1`~`D6`)를 펼쳐 읽는다 — 없는 번호를 만들어 내지 않는다."""
    universe = {"D1", "D2", "D3", "D4", "D5", "D6", "D8"}
    got = C._codes_in_line("| **D** 대조 | `D1`~`D6`·`D8` | …", universe)
    assert got >= universe
    assert "D7" not in got, "실재하지 않는 번호를 만들어 냈다"


def test_span_is_filtered_by_universe() -> None:
    """정본에 없는 번호는 범위를 펼쳐도 들어오지 않는다."""
    got = C._codes_in_line("`W1`~`W3`", {"W1", "W3"})
    assert got >= {"W1", "W3"}
    assert "W2" not in got


def test_code_types_hole_uses_source(monkeypatch) -> None:
    """`D28` 도 소스를 기준으로 본다 — `CODE_ORDER` 가 빈 코드를 놓치지 않는다."""
    monkeypatch.setattr(C, "source_codes", lambda root: set(C.CODE_ORDER) | {"D98"})
    out = C.check_layer_codes(ROOT)
    assert any("D98" in f.message for f in out), "계열 지도의 구멍을 못 봤다"
