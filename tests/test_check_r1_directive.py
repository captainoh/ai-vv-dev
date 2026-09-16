# -*- coding: utf-8 -*-
"""`검사 R1`·`D51` 이 «예시로 표시한 자리» 를 뺀다 (체계 §5.6 예외 8 · Q-267).

🔴 규칙을 가르치는 문서에는 «일부러 틀린 예» 가 있다. 그 줄은 박제라 문장을 고칠 수 없어,
   표시를 못 읽으면 그 자리가 영영 운다 — 이 시험이 그 자리를 잠근다.
🔴 **대조군을 함께 둔다** — 침묵만 재면 «과잉 침묵» 을 못 본다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import check_docs as cd  # noqa: E402

NL = chr(10)
FM = ("---" + NL + "type: reference" + NL + "updated: 2026-09-16" + NL
      + "status: reviewed" + NL + "---" + NL + NL + "# 글" + NL + NL)
BAD = "**「설계 §2」는 통하지 않는다**고 명시한다"     # 규칙이 드는 «나쁜 예»
MARK = "<!--tag:no_check,fixed-->"


def _repo(tmp_path: Path, body: str) -> Path:
    docs = tmp_path / "documents"
    docs.mkdir(parents=True)
    (docs / "a.md").write_bytes((FM + body + NL).encode("utf-8"))
    (tmp_path / ".doccheck.json").write_bytes(
        (json.dumps({"doc_system_version": "v8.223"}, ensure_ascii=False) + NL).encode("utf-8"))
    return docs


def _r1(tmp_path: Path, body: str) -> list:
    docs = _repo(tmp_path, body)
    doc = cd.load(docs / "a.md", docs.parent)
    return cd.check_references(doc, docs.parent)


# ── 울어야 하는 자리 — 대조군을 «먼저» 잠근다 ────────────────────────────────

def test_표시가_없으면_여전히_운다(tmp_path):
    """대조군 — 같은 문장에 표시만 없으면 그대로 짚인다."""
    out = _r1(tmp_path, BAD)
    assert [f.code for f in out] == ["R1"]
    assert "§2" in out[0].message


def test_홀로_선_줄은_다음_줄을_덮지_않는다(tmp_path):
    """블록 지시는 «아직 열지 않았다» — 그 줄에만 걸리고 다음 블록으로 번지지 않는다."""
    out = _r1(tmp_path, MARK + NL + NL + BAD)
    assert [f.code for f in out] == ["R1"]


# ── 침묵해야 하는 자리 — 자리마다 ────────────────────────────────────────────

def test_줄_끝_표시는_그_줄을_끈다(tmp_path):
    """자리 1 — 앞에 내용이 있고 뒤가 비었으면 줄 전체다."""
    assert _r1(tmp_path, BAD + "  " + MARK) == []


def test_줄_가운데_표시도_줄_전체다(tmp_path):
    """자리 5(미정의) — 역호환이 먼저라 줄 전체로 받는다."""
    assert _r1(tmp_path, "앞 " + MARK + " " + BAD) == []


def test_인접_표시는_그_토큰만_끈다(tmp_path):
    """자리 3 — 별명에 붙으면 그 토큰만이다. 같은 줄의 다른 지칭어는 살아 있다."""
    out = _r1(tmp_path, "[설계 §2]" + MARK + " 인데 §9 는 그대로다")
    assert [f.code for f in out] == ["R1"]
    assert "§9" in out[0].message and "§2" not in out[0].message


# ── 짝 검사 — 같은 순회라 함께 빠진다 ───────────────────────────────────────

def _gap(tmp_path: Path, body: str) -> list:
    docs = _repo(tmp_path, body)
    return cd.check_ref_mark_gap(docs.parent, docs)


def test_D51_대조군은_후보를_낸다(tmp_path):
    body = NL.join("난이도 E%d 를 올린다" % i for i in range(1, 5))
    assert len(_gap(tmp_path, body)) == 1


def test_D51_도_표시한_줄을_안_센다(tmp_path):
    body = NL.join("난이도 E%d 를 올린다  %s" % (i, MARK) for i in range(1, 5))
    assert _gap(tmp_path, body) == []
