# -*- coding: utf-8 -*-
"""`검사 W18` — Feature 계획서 변경이력에 Phase 줄이 새로 쓰였다 (`Q-597`).

설계: [DD-RM-105]<!--r930071486202--> · 규격 [체계 §5.1]<!--r682374265893-->.
요구: [SR-266]<!--r349123054243--> — 검증 칸을 그대로 짝으로 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)
AFTER = "2026-12-13"     # 기준일 다음 날
PLAN = "documents/Implementation/u/f/feature_plan.md"


def _doc(tmp: Path, rel: str, typ: str, body: list[str], status: str = "draft",
         extra: list[str] | None = None) -> Path:
    text = LF.join(["---", f"type: {typ}", "updated: 2026-12-13", f"status: {status}",
                    *(extra or []), "---", "", "# 제목", "", *body]) + LF
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _w18(tmp: Path, p: Path) -> list:
    return [x for x in C.check_feature_plan_phase_line(C.load(p, tmp)) if x.code == "W18"]


SECTION = ["본문", "", "## 변경이력", ""]
GLOSS = ["", "## 용어 요약표", "", "| 용어 | 뜻 |", "|---|---|"]


def _line(day: str, tail: str = " — 닫음.") -> str:
    return f"- **{day}** — [Phase 3](feature_task/phase_03.md){tail}"


# ── 뜬다 ──────────────────────────────────────────────────────────────────

def test_W18_기준일_뒤_Phase_줄에서_뜬다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [_line(AFTER)] + GLOSS)
    got = _w18(tmp_path, p)
    assert len(got) == 1 and got[0].name == "W18.phase_line"
    assert got[0].line == 13          # frontmatter 5 · 빈 줄 · 제목 · 빈 줄 · 본문 · 빈 줄 · 구역 제목 · 빈 줄
    assert AFTER in got[0].message


def test_W18_항목마다_하나씩_알린다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [_line(AFTER), _line("2026-12-14")] + GLOSS)
    assert len(_w18(tmp_path, p)) == 2


def test_W18_섞인_항목도_뜬다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [
        _line(AFTER, " — 닫음. implements 에 DD-RM-1 을 더했다.")] + GLOSS)
    assert len(_w18(tmp_path, p)) == 1


def test_W18_볼드_없는_날짜와_점_슬래시_링크도_뜬다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [
        f"- {AFTER} — [Phase 3](./feature_task/phase_03.md) 닫음."] + GLOSS)
    assert len(_w18(tmp_path, p)) == 1


def test_W18_짝_CHANGELOG_본문을_본다(tmp_path: Path):
    _doc(tmp_path, PLAN, "feature_plan", ["본문"] + GLOSS)
    p = _doc(tmp_path, "documents/Implementation/u/f/CHANGELOG.md", "changelog",
             ["| 항목 | 내용 |", "|---|---|", "", _line(AFTER)] + GLOSS)
    assert len(_w18(tmp_path, p)) == 1


# ── 침묵한다 ──────────────────────────────────────────────────────────────

def test_W18_기준일_당일과_앞은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [
        _line(C.PHASE_LINE_SINCE), _line("2026-11-21")] + GLOSS)
    assert _w18(tmp_path, p) == []


def test_W18_머리_뒤에서_Phase_를_가리키는_고침은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [
        f"- **{AFTER}** — implements 에 DD-RM-1 을 더했다([Phase 3](feature_task/phase_03.md) 몫)."] + GLOSS)
    assert _w18(tmp_path, p) == []


def test_W18_짝이_아닌_CHANGELOG_는_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/SyRS/CHANGELOG.md", "changelog", [_line(AFTER)] + GLOSS)
    assert _w18(tmp_path, p) == []


def test_W18_Feature_계획서가_아니면_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, "documents/Works/x/work_plan.md", "work_plan", SECTION + [_line(AFTER)] + GLOSS)
    assert _w18(tmp_path, p) == []


def test_W18_박제_문서는_침묵한다(tmp_path: Path, monkeypatch):
    # Feature 계획서는 `status: closed` 여도 갱신형이라(체계 §4.5) 박제가 되는 길이 없다 —
    # 지킴 갈래만 직접 잰다.
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [_line(AFTER)] + GLOSS)
    monkeypatch.setattr(C.Doc, "lifecycle", property(lambda self: C.FROZEN))
    assert _w18(tmp_path, p) == []


def test_W18_생성물은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [_line(AFTER)] + GLOSS,
             extra=["generated_by: scripts/gen_x.py"])
    assert _w18(tmp_path, p) == []


def test_W18_코드_펜스_안은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + ["```text", _line(AFTER), "```"] + GLOSS)
    assert _w18(tmp_path, p) == []


def test_W18_변경이력_밖은_침묵한다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", [_line(AFTER), "", "## 변경이력", ""] + GLOSS)
    assert _w18(tmp_path, p) == []


# ── 편집 순간 · 등재 ───────────────────────────────────────────────────────

def test_W18_편집_순간과_일괄_검사가_같다(tmp_path: Path):
    p = _doc(tmp_path, PLAN, "feature_plan", SECTION + [_line(AFTER)] + GLOSS)
    th = C.Thresholds()
    one = [(x.code, x.message) for x in C.run_one(tmp_path, p, th) if x.code == "W18"]
    allr = [(x.code, x.message) for x in C.run(tmp_path, "documents", th) if x.code == "W18"]
    assert one and one == allr


def test_W18_코드가_등재됐다():
    assert "W18" in C.CODE_DESC
    assert "W18" in C.CODE_ORDER
    assert C.CODE_SINCE["W18"] == "v8.345"
