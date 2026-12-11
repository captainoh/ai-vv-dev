# -*- coding: utf-8 -*-
"""`검사 D62` · `D63` · `D64` — 새로 알리는 검사 셋 (`Q-392` · `Q-384` · 묶음 `W10`) · 같은 자리의 `D73`(`Q-582`).

설계: [DD-RM-73]<!--r429803589467--> · [DD-RM-74]<!--r607084416161--> · [DD-RM-75]<!--r499009739818--> · [DD-RM-104]<!--r489399932377-->.
요구: [SR-200]<!--r590622385998--> · [SR-201]<!--r764669897629--> · [SR-202]<!--r483518776005--> · [SR-265]<!--r949490439210-->.
요구의 검증 칸을 그대로 짝으로 둔다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _w(p: Path, lines: list[str]) -> Path:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(LF.join(lines).encode("utf-8"))
    return p


def _fm(typ: str, extra: list[str] | None = None) -> list[str]:
    return ["---", f"type: {typ}", "updated: 2026-11-13", "status: draft", *(extra or []), "---", ""]


# ── D62 — 나뉜 문서의 지도 ─────────────────────────────────────────────────

def _split(tmp: Path, body: list[str], kids=("010_a.md", "020_b.md", "030_c.md")) -> Path:
    sdd = tmp / "documents" / "SDD"
    entry = _w(sdd / "020_SDD_x.md", _fm("sdd", ["entrypoint: directory"]) + ["# x", "", *body, ""])
    for k in kids:
        _w(sdd / "020_SDD_x" / k, _fm("sdd") + ["# 조각", ""])
    return entry


def _d62(tmp: Path) -> list:
    return [x for x in C.check_entry_maps(tmp, tmp / "documents") if x.code == "D62"]


FULL_TREE = ["```text", "020_SDD_x/", "├─ 010_a.md", "├─ 020_b.md", "└─ 030_c.md", "```"]


def test_D62_지도에서_뺀_조각_하나만_뜬다(tmp_path: Path):
    _split(tmp_path, ["| 절 | 파일 |", "|---|---|", "| §1 | [010_a](020_SDD_x/010_a.md) |",
                      "| §3 | [030_c](020_SDD_x/030_c.md) |"])
    got = _d62(tmp_path)
    assert len(got) == 1 and "020_b.md" in got[0].message


def test_D62_트리_펜스_안에만_있어도_침묵한다(tmp_path: Path):
    _split(tmp_path, FULL_TREE)
    assert _d62(tmp_path) == []


def test_D62_확장자를_뗀_이름도_받는다(tmp_path: Path):
    _split(tmp_path, ["010_a · 020_b · 030_c"])
    assert _d62(tmp_path) == []


def test_D62_변경이력에만_있으면_뜬다(tmp_path: Path):
    _split(tmp_path, ["010_a · 030_c", "", "## 변경이력", "", "- 020_b 를 더했다", ""])
    got = _d62(tmp_path)
    assert len(got) == 1 and "020_b.md" in got[0].message


def test_D62_낱말_경계_밖_부분일치는_이름이_아니다(tmp_path: Path):
    _split(tmp_path, ["010_a · 030_c · 020_bb"])
    got = _d62(tmp_path)
    assert len(got) == 1 and "020_b.md" in got[0].message


def test_D62_하위_폴더와_문서_아닌_파일은_침묵한다(tmp_path: Path):
    entry = _split(tmp_path, FULL_TREE)
    pair = entry.parent / "020_SDD_x"
    _w(pair / "Decisions" / "ADR-1.md", _fm("decision") + ["# d", ""])
    (pair / "pic.png").write_bytes(b"\x89PNG")
    assert _d62(tmp_path) == []


def test_D62_나뉘지_않은_문서는_침묵한다(tmp_path: Path):
    sdd = tmp_path / "documents" / "SDD"
    _w(sdd / "030_SDD_y.md", _fm("sdd") + ["# y", ""])
    _w(sdd / "README.md", _fm("reference", ["entrypoint: file"]) + ["# r", ""])
    _w(sdd / "040_z.md", _fm("sdd") + ["# z", ""])
    assert _d62(tmp_path) == []


# ── D63 — 설계의 Feature 표 ────────────────────────────────────────────────

def _features(tmp: Path, unit: str, names: list[str]) -> None:
    for n in names:
        _w(tmp / "documents" / "Implementation" / unit / n / "feature_task.md", _fm("feature_task") + ["# t", ""])


def _design(tmp: Path, links: list[str], typ: str = "sdd") -> None:
    rows = [f"| [`{l.split('/')[1]}`](../Implementation/{l}/feature_task.md) | x |" for l in links]
    _w(tmp / "documents" / "SDD" / "020_SDD_u.md",
       _fm(typ) + ["# u", "", "| Feature | 무엇 |", "|---|---|", *rows, ""])


def _d63(tmp: Path) -> list:
    return [x for x in C.check_feature_tables(tmp, tmp / "documents") if x.code == "D63"]


def test_D63_하나만_가리키면_빠진_Feature_하나가_뜬다(tmp_path: Path):
    _features(tmp_path, "u", ["f1", "f2"])
    _design(tmp_path, ["u/f1"])
    got = _d63(tmp_path)
    assert len(got) == 1 and "f2" in got[0].message and "f1" not in got[0].message.replace("f2", "")


def test_D63_둘_다_가리키면_침묵한다(tmp_path: Path):
    _features(tmp_path, "u", ["f1", "f2"])
    _design(tmp_path, ["u/f1", "u/f2"])
    assert _d63(tmp_path) == []


def test_D63_하나도_안_가리키는_설계는_침묵한다(tmp_path: Path):
    _features(tmp_path, "u", ["f1", "f2"])
    _design(tmp_path, [])
    assert _d63(tmp_path) == []


def test_D63_설계가_아니면_침묵한다(tmp_path: Path):
    _features(tmp_path, "u", ["f1", "f2"])
    _design(tmp_path, ["u/f1"], typ="reference")
    assert _d63(tmp_path) == []


def test_D63_Unit_마다_따로_맞댄다(tmp_path: Path):
    _features(tmp_path, "u", ["f1"])
    _features(tmp_path, "v", ["g1", "g2"])
    _design(tmp_path, ["u/f1", "v/g1"])
    got = _d63(tmp_path)
    assert len(got) == 1 and "g2" in got[0].message


# ── D64 — SKILL.md 분량 ────────────────────────────────────────────────────

def _skill(tmp: Path, name: str, size: int, sub: str = "SKILL.md") -> Path:
    head = LF.join(["---", f"name: {name}", "description: d", "---", "", "# s", ""]) + LF
    body = head + "x" * max(0, size - len(head.encode("utf-8")))
    p = tmp / "skills" / name / sub
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(body.encode("utf-8"))
    assert len(p.read_bytes()) == size
    return p


def _d64_one(tmp: Path, p: Path, cap: int) -> list:
    doc = C.load(p, tmp)
    return [x for x in C.check_skill_size(doc, C.Thresholds(skill_read_bytes=cap)) if x.code == "D64"]


def test_D64_상한을_넘기면_뜬다(tmp_path: Path):
    p = _skill(tmp_path, "big", 201)
    got = _d64_one(tmp_path, p, 200)
    assert len(got) == 1 and "201" in got[0].message


def test_D64_상한_이하는_침묵한다(tmp_path: Path):
    p = _skill(tmp_path, "ok", 200)
    assert _d64_one(tmp_path, p, 200) == []


def test_D64_곁_문서는_침묵한다(tmp_path: Path):
    p = _skill(tmp_path, "s", 500, sub="references/long.md")
    assert _d64_one(tmp_path, p, 200) == []


def test_D64_skills_밖의_SKILL_md_는_침묵한다(tmp_path: Path):
    p = tmp_path / "documents" / "x" / "SKILL.md"
    _w(p, _fm("reference") + ["# s", "", "x" * 500])
    assert _d64_one(tmp_path, p, 200) == []


def test_D64_기본_상한이_있다():
    assert C.Thresholds().skill_read_bytes > 0


def test_D64_설정_파일로_상한을_바꾼다(tmp_path: Path):
    (tmp_path / C.CONFIG_NAME).write_text('{"skill_read_bytes": 300}', encoding="utf-8")
    th = C.Thresholds.load(tmp_path, {})
    assert th.skill_read_bytes == 300


def test_D64_편집_순간과_일괄_검사가_같다(tmp_path: Path):
    p = _skill(tmp_path, "big", 401)
    th = C.Thresholds(skill_read_bytes=400)
    one = [(x.code, x.message) for x in C.run_one(tmp_path, p, th) if x.code == "D64"]
    allr = [(x.code, x.message) for x in C.run(tmp_path, "skills", th) if x.code == "D64"]
    assert one and one == allr


# ── D73 — skill 설명의 길이 ([DD-RM-104]<!--r489399932377-->) ─────────────────

def _skill_desc(tmp: Path, name: str, desc_lines: list[str], sub: str = "SKILL.md") -> Path:
    return _w(tmp / "skills" / name / sub, ["---", f"name: {name}", *desc_lines, "---", "", "# s", ""])


def _d73_one(tmp: Path, p: Path, cap: int) -> list:
    doc = C.load(p, tmp)
    return [x for x in C.check_skill_desc(doc, C.Thresholds(skill_desc_chars=cap)) if x.code == "D73"]


def test_D73_상한을_넘기면_skill_글자_수_상한을_보인다(tmp_path: Path):
    p = _skill_desc(tmp_path, "big", ['description: "' + "가" * 41 + '"'])
    got = _d73_one(tmp_path, p, 40)
    assert len(got) == 1
    assert "big" in got[0].message and "41" in got[0].message and "40" in got[0].message


def test_D73_상한_이하는_침묵한다(tmp_path: Path):
    p = _skill_desc(tmp_path, "ok", ['description: "' + "a" * 40 + '"'])
    assert _d73_one(tmp_path, p, 40) == []


def test_D73_바이트가_아니라_글자로_잰다(tmp_path: Path):
    p = _skill_desc(tmp_path, "ko", ['description: "' + "가" * 40 + '"'])   # 120 바이트 · 40 글자
    assert _d73_one(tmp_path, p, 40) == []


def test_D73_블록_값도_이어_읽는다(tmp_path: Path):
    p = _skill_desc(tmp_path, "blk", ["description: >-", "  " + "a" * 30, "  " + "b" * 30])
    doc = C.load(p, tmp_path)
    assert C.skill_description(doc) == "a" * 30 + " " + "b" * 30
    assert len(_d73_one(tmp_path, p, 60)) == 1


def test_D73_설명이_없으면_침묵한다(tmp_path: Path):
    p = _skill_desc(tmp_path, "none", [])
    assert _d73_one(tmp_path, p, 1) == []


def test_D73_곁_문서와_skills_밖은_침묵한다(tmp_path: Path):
    side = _skill_desc(tmp_path, "s", ['description: "' + "a" * 99 + '"'], sub="references/x.md")
    assert _d73_one(tmp_path, side, 10) == []
    out = _w(tmp_path / "documents" / "x" / "SKILL.md", _fm("reference", ['description: "' + "a" * 99 + '"']))
    assert _d73_one(tmp_path, out, 10) == []


def test_D73_기본_상한이_있다():
    assert C.Thresholds().skill_desc_chars > 0


def test_D73_설정_파일로_상한을_바꾼다(tmp_path: Path):
    (tmp_path / C.CONFIG_NAME).write_text('{"skill_desc_chars": 120}', encoding="utf-8")
    assert C.Thresholds.load(tmp_path, {}).skill_desc_chars == 120


def test_D73_skills_가_없는_저장소는_침묵한다(tmp_path: Path):
    _w(tmp_path / "documents" / "a.md", _fm("reference") + ["# a", ""])
    th = C.Thresholds(skill_desc_chars=1)
    assert [x for x in C.run(tmp_path, "documents", th) if x.code == "D73"] == []   # skills 축은 돌지 않는다


def test_D73_편집_순간과_일괄_검사가_같다(tmp_path: Path):
    p = _skill_desc(tmp_path, "big", ['description: "' + "a" * 50 + '"'])
    th = C.Thresholds(skill_desc_chars=40)
    one = [(x.code, x.message) for x in C.run_one(tmp_path, p, th) if x.code == "D73"]
    allr = [(x.code, x.message) for x in C.run(tmp_path, "skills", th) if x.code == "D73"]
    assert one and one == allr
