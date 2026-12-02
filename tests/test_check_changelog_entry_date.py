# -*- coding: utf-8 -*-
"""`검사 W17` — 변경이력 항목이 날짜로 시작하지 않는다 (`Q-548`).

설계: [DD-RM-96]<!--r361789063150--> · 규격 [체계 §5.1]<!--r682374265893-->.
요구: [SR-251]<!--r467803936984--> — 검증 칸을 그대로 짝으로 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _doc(tmp: Path, rel: str, typ: str, body: list[str], status: str = "draft",
         extra: list[str] | None = None) -> Path:
    text = LF.join(["---", f"type: {typ}", "updated: 2026-12-02", f"status: {status}",
                    *(extra or []), "---", "", "# 제목", "", *body]) + LF
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _w17(tmp: Path, p: Path) -> list:
    return [x for x in C.check_changelog_entry_date(C.load(p, tmp)) if x.code == "W17"]


SECTION = ["본문", "", "## 변경이력", ""]
GLOSS = ["", "## 용어 요약표", "", "| 용어 | 뜻 |", "|---|---|"]


# ── 뜬다 ──────────────────────────────────────────────────────────────────

def test_W17_날짜_없는_항목에서_뜬다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "- **2026-12-02** — 새것.", "", "- 날짜 없이 쓴 항목.", "", "- **2026-12-01** — 옛것."] + GLOSS)
    got = _w17(tmp_path, p)
    assert len(got) == 1 and got[0].name == "W17.entry_without_date"
    assert got[0].line == 15          # frontmatter 5 · 빈 줄 · 제목 · 빈 줄 · 본문 · 빈 줄 · 구역 제목 · 빈 줄 · 날짜 항목 · 빈 줄


def test_W17_문서마다_한_번_모아_알린다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "- **2026-12-02** — 새것.", "- 하나.", "- 둘."] + GLOSS)
    got = _w17(tmp_path, p)
    assert len(got) == 1 and "2" in got[0].message


def test_W17_날짜_없는_작은_제목에서_뜬다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "### 2026-12-02 — 새것", "", "- 바꿨다.", "", "### 그 뒤", "", "- 또."] + GLOSS)
    assert len(_w17(tmp_path, p)) == 1


def test_W17_변경이력_파일_본문을_본다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SyRS/CHANGELOG.md", "changelog", [
        "| 항목 | 내용 |", "|---|---|", "| **진입점** | x |", "", "---", "",
        "- **2026-12-02** — 새것.", "", "- 날짜 없음."] + GLOSS)
    assert len(_w17(tmp_path, p)) == 1


# ── 침묵한다 ──────────────────────────────────────────────────────────────

def test_W17_날짜로_시작한_항목은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "- **2026-12-02 (2차)** — 새것.", "  이어지는 줄.", "  - 안쪽 목록.", "",
        "- 2026-12-01 — 볼드 없이."] + GLOSS)
    assert _w17(tmp_path, p) == []


def test_W17_날짜_제목_아래_항목은_그_날짜를_받는다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/CHANGELOG.md", "changelog", [
        "## 2026-12-02 — 새것", "", "- 바꿨다.", "- 또 바꿨다.", "",
        "### 바뀐 파일", "", "- a.md", "",
        "## 2026-12-01 — 옛것", "", "- 옛 항목."] + GLOSS)
    assert _w17(tmp_path, p) == []


def test_W17_첫_날짜_항목_앞의_안내_줄은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/documentation_system/README.md", "reference", SECTION + [
        "이 문서는 변경이력을 갖지 않는다.", "", "- 체계 판 이력은 Changelog 에 있다.",
        "- 색인은 CHANGELOG.md 다."] + GLOSS)
    assert _w17(tmp_path, p) == []


def test_W17_박제_문서는_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/Works/x/work_plan.md", "work_plan", SECTION + [
        "- **2026-12-02** — 닫음.", "- 날짜 없음."] + GLOSS, status="closed")
    assert _w17(tmp_path, p) == []


def test_W17_생성물은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/x.md", "reference", SECTION + [
        "- **2026-12-02** — 새것.", "- 날짜 없음."] + GLOSS, extra=["generated_by: scripts/gen_x.py"])
    assert _w17(tmp_path, p) == []


def test_W17_코드_펜스_안은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "- **2026-12-02** — 새것.", "", "```text", "- 날짜 없음", "```"] + GLOSS)
    assert _w17(tmp_path, p) == []


def test_W17_변경이력_밖의_목록은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd",
             ["- 본문 목록.", "", "## 변경이력", "", "- **2026-12-02** — 새것."] + GLOSS)
    assert _w17(tmp_path, p) == []


# ── 편집 순간 · 등재 ───────────────────────────────────────────────────────

def test_W17_편집_순간과_일괄_검사가_같다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", SECTION + [
        "- **2026-12-02** — 새것.", "- 날짜 없음."] + GLOSS)
    th = C.Thresholds()
    one = [(x.code, x.message) for x in C.run_one(tmp_path, p, th) if x.code == "W17"]
    allr = [(x.code, x.message) for x in C.run(tmp_path, "documents", th) if x.code == "W17"]
    assert one and one == allr


def test_W17_코드가_등재됐다():
    assert "W17" in C.CODE_DESC
    assert "W17" in C.UNIVERSAL_CODES
    assert "W17" in C.CODE_ORDER
    assert C.CODE_SINCE["W17"]
