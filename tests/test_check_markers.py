# -*- coding: utf-8 -*-
"""`검사 D17`·`D18` — 마커(체계 §4.3.1 · v8.120).

🔴 마커는 «펜스 안» 의 표기다. 밖의 `Tag[r…]` 는 정의 줄이거나 그것을 설명하는 글이다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

T3 = "```"
NUM = "123456789012"
FM = "---\ntype: work_plan\nupdated: 2026-08-22\nstatus: draft\n---\n\n# 문서\n\n"


def _codes(tmp: Path, body: str, anchors=frozenset({NUM})) -> list:
    docs = tmp / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    f = docs / "work_plan.md"
    f.write_bytes((FM + body).replace("\n", chr(10)).encode("utf-8"))
    doc = C.load(f, tmp)
    return [x.code for x in C.check_markers(doc, anchors)]


def test_missing_definition(tmp_path):
    """본 시험 — 펜스 안 마커에 정의 줄이 없다."""
    body = f"{T3}text\nx Tag[r{NUM}]\n{T3}\n"
    assert "D18" in _codes(tmp_path, body)


def test_unknown_number(tmp_path):
    """본 시험 — 번호가 닻에 없다."""
    body = f"Tag[r{NUM}] = [별명]<!--r{NUM}-->\n\n{T3}text\nx Tag[r{NUM}]\n{T3}\n"
    assert "D17" in _codes(tmp_path, body, anchors=frozenset())


def test_definition_outside_fence(tmp_path):
    """대조군 — 정의 줄이 펜스 밖에 있으면 침묵한다."""
    body = f"**Tag[r{NUM}]** = [별명]<!--r{NUM}-->\n\n{T3}text\nx Tag[r{NUM}]\n{T3}\n"
    assert _codes(tmp_path, body) == []


def test_definition_inside_fence(tmp_path):
    """대조군 — 규격이 정의 줄과 본문을 «한 블록» 에 보여도 통과한다."""
    body = f"{T3}markdown\nTag[r{NUM}] = [별명]<!--r{NUM}-->\n\nx Tag[r{NUM}]\n{T3}\n"
    assert _codes(tmp_path, body) == []


def test_outside_fence_is_not_a_marker(tmp_path):
    """대조군 — 펜스 «밖» 의 Tag[r…] 는 판정 대상이 아니다."""
    body = f"본문에 Tag[r{NUM}] 이 있다 — 정의 줄이 없어도 대상이 아니다.\n"
    assert _codes(tmp_path, body) == []


def test_frozen_doc_is_exempt(tmp_path):
    """대조군 — 박제는 고칠 수 없는 자리라 침묵한다."""
    docs = tmp_path / "documents"
    docs.mkdir(parents=True, exist_ok=True)
    f = docs / "walkthrough.md"
    fm = "---\ntype: walkthrough\nupdated: 2026-08-22\nstatus: reviewed\n---\n\n# 문서\n\n"
    f.write_bytes((fm + f"{T3}text\nx Tag[r{NUM}]\n{T3}\n").replace("\n", chr(10)).encode("utf-8"))
    doc = C.load(f, tmp_path)
    assert C.check_markers(doc, frozenset({NUM})) == []
