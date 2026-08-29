# -*- coding: utf-8 -*-
"""`--print-config` — 실효 설정을 «자리·출처» 와 함께 찍는다 (SR-72 · SDD §5.3 · DD-RM-20).

이 시험이 지키는 것은 넷이다.

  · 세 단(**인자 · 설정 파일 · 코드 기본값**)이 출처 열에서 «갈리는가»
  · 설정 파일의 **자리와 유무**가 함께 나오는가 — 없으면 「없음」이라고 적는가
  · 키 **일곱이 전수** 나오는가 — 하나 빠지면 그 값은 조정할 수 있는 줄 모른다
  · 🔴 **디스크에 아무것도 쓰지 않는가** — 이것이 통합안을 버린 자리다(SDD §5.3)

🔴 마지막 하나가 이 기능의 «경계» 다. 값을 파일로 심으면 그 저장소가 심은 날 값에
   고정되어 코드 기본값이 바뀌어도 따라오지 않는다(작업 원칙 WP-21).
"""
from __future__ import annotations

import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

KEYS = ("bold_per10", "overflow_pct", "table_cols", "min_lines",
        "task_item_chars", "anchor_home", "anchor_extra")

NO_CLI = {"bold_per10": None, "overflow_pct": None, "table_cols": None, "min_lines": None}


def _run(root: Path, cli: dict | None = None) -> str:
    buf = io.StringIO()
    with redirect_stdout(buf):
        rc = C.print_config(root, dict(cli or NO_CLI))
    assert rc == 0
    return buf.getvalue()


def _row(out: str, key: str) -> tuple[str, str]:
    """그 키 줄을 «값 · 출처» 로 가른다.

    🔴 `split()` 으로 «마지막 칸» 을 집지 않는다 — 출처가 「코드 기본값」처럼
       공백을 품어 「기본값」만 잡힌다(이 시험이 처음에 그렇게 틀렸다).
       칸은 두 칸 이상의 공백으로 갈린다.
    """
    for line in out.splitlines():
        if line.startswith("  " + key):
            cells = re.split(r"\s{2,}", line.strip())
            assert len(cells) == 3, f"칸이 셋이 아니다: {cells}"
            return cells[1], cells[2]
    raise AssertionError(f"{key} 줄이 없다")


def _origin(out: str, key: str) -> str:
    return _row(out, key)[1]


def _cfg(root: Path, data: dict) -> None:
    (root / C.CONFIG_NAME).write_bytes(
        json.dumps(data, ensure_ascii=False).encode("utf-8"))


# ── 자리와 유무 ──────────────────────────────────────────────────

def test_파일이_없으면_없음이라고_적는다(tmp_path: Path) -> None:
    out = _run(tmp_path)
    assert str(tmp_path / C.CONFIG_NAME) in out, "자리가 안 나온다"
    assert "없음" in out
    assert "오류가 아니다" in out, "없는 것을 결함으로 읽히게 두지 않는다"


def test_파일이_있으면_있음이라고_적는다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    out = _run(tmp_path)
    assert str(tmp_path / C.CONFIG_NAME) in out
    assert "상태  있음" in out


# ── 출처 세 단 ───────────────────────────────────────────────────

def test_기본값만이면_전부_코드_기본값이다(tmp_path: Path) -> None:
    out = _run(tmp_path)
    assert all(_origin(out, k) == C.ORIGIN_DEFAULT for k in KEYS)


def test_파일이_준_키만_출처가_갈린다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4, "anchor_home": "docs"})
    out = _run(tmp_path)
    assert _origin(out, "table_cols") == C.ORIGIN_FILE
    assert _origin(out, "anchor_home") == C.ORIGIN_FILE
    # 🔴 «주지 않은» 키까지 파일 출처가 되면 그 화면은 거짓말이 된다
    assert _origin(out, "bold_per10") == C.ORIGIN_DEFAULT
    assert _origin(out, "anchor_extra") == C.ORIGIN_DEFAULT


def test_인자가_파일을_이긴다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    val, origin = _row(_run(tmp_path, {**NO_CLI, "table_cols": 9}), "table_cols")
    assert origin == C.ORIGIN_CLI
    assert val == "9", "인자가 이겼는데 파일 값이 찍혔다"


def test_값도_실제로_병합된_것이_나온다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    assert _row(_run(tmp_path), "table_cols") == ("4", C.ORIGIN_FILE)


# ── 전수 ─────────────────────────────────────────────────────────

def test_키_일곱이_전수_나온다(tmp_path: Path) -> None:
    out = _run(tmp_path)
    missing = [k for k in KEYS if f"  {k}" not in out]
    assert not missing, f"빠진 키: {missing}"


def test_origin_은_값_필드가_아니다(tmp_path: Path) -> None:
    """설정 파일이 `origin` 이라는 이름을 주더라도 값으로 받지 않는다."""
    assert "origin" not in C.Thresholds.value_fields()
    _cfg(tmp_path, {"origin": {"table_cols": "거짓"}})
    assert _origin(_run(tmp_path), "table_cols") == C.ORIGIN_DEFAULT


# ── 🔴 경계 — 쓰지 않는다 ────────────────────────────────────────

def test_디스크에_아무것도_쓰지_않는다(tmp_path: Path) -> None:
    before = sorted(p.name for p in tmp_path.iterdir())
    _run(tmp_path)
    assert sorted(p.name for p in tmp_path.iterdir()) == before


def test_있는_설정을_고치지_않는다(tmp_path: Path) -> None:
    _cfg(tmp_path, {"table_cols": 4})
    raw = (tmp_path / C.CONFIG_NAME).read_bytes()
    _run(tmp_path)
    assert (tmp_path / C.CONFIG_NAME).read_bytes() == raw


# ── 깨진 설정 ────────────────────────────────────────────────────

def test_깨진_설정에도_돈다(tmp_path: Path) -> None:
    (tmp_path / C.CONFIG_NAME).write_bytes("{ 이건 JSON 이 아니다".encode("utf-8"))
    out = _run(tmp_path)
    assert "상태  있음" in out, "파일은 실재하므로 «있음» 이다"
    assert _origin(out, "table_cols") == C.ORIGIN_DEFAULT, "못 읽었으면 기본값으로 떨어진다"
