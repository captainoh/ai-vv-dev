# -*- coding: utf-8 -*-
"""변경이력 구역을 «여는» 제목 — 문서 제목(`#`)은 구역을 열지 않는다 (`Q-549`).

설계: SDD_RM `검사 W14` 표 «변경이력» 행 · [DD-RM-96]<!--r361789063150--> 가 그 행을 가리킨다.
같은 판정을 두 도구가 따로 짓는다 — `check_docs`(`CHANGELOG_HEADING` · `CHANGELOG_HEAD`)와
`surface_candidates.live_lines`. 둘 다 여기서 본다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import surface_candidates as S  # noqa: E402

LF = chr(10)


def _text(title: str, body: list[str], typ: str = "work_task") -> str:
    return LF.join(["---", f"type: {typ}", "updated: 2026-12-03", "status: draft", "---", "",
                    title, "", *body]) + LF


def _doc(tmp: Path, title: str, body: list[str], typ: str = "work_task") -> C.Doc:
    p = tmp / "documents" / "Works" / "x" / f"{typ}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(_text(title, body, typ), encoding="utf-8")
    return C.load(p, tmp)


def _in_log(doc: C.Doc, needle: str) -> bool:
    i = next(n for n, l in enumerate(doc.lines) if needle in l)
    return doc.in_changelog[i]


HEAD = ["| 항목 | 내용 |", "|---|---|", "| **현재 단계** | x |", ""]


# ── check_docs — 구역 판정(`Doc.in_changelog`) ───────────────────────────

def test_H1_제목은_구역을_열지_않는다(tmp_path: Path):
    doc = _doc(tmp_path, "# 변경이력 두 벌 정리 — 진척", HEAD + ["본문 줄이다."])
    assert not _in_log(doc, "본문 줄이다.")


def test_둘째_단계_제목은_구역을_연다(tmp_path: Path):
    doc = _doc(tmp_path, "# 제목", HEAD + ["본문.", "", "## 변경이력", "", "- **2026-12-03** — 항목."])
    assert _in_log(doc, "— 항목.")
    assert not _in_log(doc, "본문.")


def test_구역_안에서_H1_을_만나면_닫힌다(tmp_path: Path):
    doc = _doc(tmp_path, "# 제목", HEAD + ["## 변경이력", "", "- 항목.", "", "# 다른 제목", "", "뒤 본문."])
    assert _in_log(doc, "- 항목.")
    assert not _in_log(doc, "뒤 본문.")


# ── check_docs — `검사 W14` ─────────────────────────────────────────────

def test_W14_H1_만_있으면_구역이_없다고_운다(tmp_path: Path):
    doc = _doc(tmp_path, "# 변경이력 두 벌 정리 — 진척", HEAD + ["본문."])
    names = [f.name for f in C.check_zones(doc)]
    assert "W14.missing_changelog" in names


def test_W14_둘째_단계_구역이_있으면_침묵한다(tmp_path: Path):
    doc = _doc(tmp_path, "# 변경이력 두 벌 정리 — 진척", HEAD + ["본문.", "", "## 변경이력", "", "- x."])
    names = [f.name for f in C.check_zones(doc)]
    assert "W14.missing_changelog" not in names


# ── check_docs — `D19` 의 구역 머리(`CHANGELOG_HEAD`) ──────────────────────

def test_D19_구역_머리는_H1_에서_멈추지_않는다():
    assert not C.CHANGELOG_HEAD.match("# 변경이력 두 벌 정리")
    assert C.CHANGELOG_HEAD.match("## 변경이력")


# ── surface_candidates.live_lines ───────────────────────────────────────

def _live(text: str) -> set[str]:
    return {l.strip() for _, l in S.live_lines(text)}


def test_표면_H1_제목_아래_본문은_묻는다():
    got = _live(_text("# 변경이력 두 벌 정리 — 계획", ["본문 줄이다."], "work_plan"))
    assert "본문 줄이다." in got


def test_표면_둘째_단계_구역은_뺀다():
    got = _live(_text("# 제목", ["본문.", "", "## 변경이력", "", "- 항목."], "sdd"))
    assert "본문." in got and "- 항목." not in got
