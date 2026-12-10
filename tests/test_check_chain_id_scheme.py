# -*- coding: utf-8 -*-
"""`검사 D70` — 사슬 ID 분류 번호를 켠 project 의 번호 꼴 (`Q-553`).

설계: [DD-RM-97]<!--r908782207240--> · [DD-RM-98]<!--r315226277865--> · [DD-RM-99]<!--r502980351306--> · [DD-RM-100]<!--r209476241043-->.
요구: [SR-252]<!--r985736847875--> · [SR-254]<!--r448108787062--> ~ [SR-257]<!--r859795268584--> — 검증 칸을 짝으로 둔다.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))

import check_docs as C  # noqa: E402
import doc_check_notice as H  # noqa: E402

LF = chr(10)
ON = {"chain_id_scheme": "category2_serial2"}
TABLE = ["## 분류표", "", "<!--tag:category_table-->", "| 분류 | 뜻 |", "|---|---|",
         "| 01 | 배포 |", "| 02 | 품질 |", ""]


def _repo(tmp: Path, cfg: dict | None) -> Path:
    if cfg is not None:
        (tmp / ".doccheck.json").write_text(json.dumps(cfg), encoding="utf-8")
    return tmp


def _doc(tmp: Path, rel: str, typ: str, body: list[str], extra: list[str] | None = None) -> Path:
    text = LF.join(["---", f"type: {typ}", "updated: 2026-12-03", "status: draft",
                    *(extra or []), "---", "", "# 요구", "", *body]) + LF
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _req(n: str, num: str = "111111111111") -> list[str]:
    return [f"### {n} · 무엇을 한다 [{n}]<!--t{num}-->", "", "**요구**: 한다.", "", "**검증**: 본다.", ""]


def _d70(tmp: Path, p: Path) -> list:
    return [x for x in C.check_chain_id_scheme(C.load(p, tmp), tmp) if x.code == "D70"]


SYRS = "documents/SyRS/000_SyRS_x.md"


# ── 꺼짐 — 열쇠가 없으면 아무것도 안 잰다 (SR-252) ──────────────────────────

def test_D70_열쇠가_없으면_침묵한다(tmp_path: Path):
    _repo(tmp_path, None)
    p = _doc(tmp_path, SYRS, "syrs", _req("SR-07"))
    assert _d70(tmp_path, p) == []


def test_D70_같은_문서를_켠_저장소에서만_알린다(tmp_path: Path):
    off, on = tmp_path / "off", tmp_path / "on"
    for root, cfg in ((off, None), (on, ON)):
        root.mkdir()
        _repo(root, cfg)
        _doc(root, SYRS, "syrs", TABLE + _req("SR-07"))
    assert _d70(off, off / SYRS) == []
    assert [x.name for x in _d70(on, on / SYRS)] == ["D70.not_four_digits"]


def test_D70_모르는_값은_켜지_않는다(tmp_path: Path):
    _repo(tmp_path, {"chain_id_scheme": "category2_serial3"})
    p = _doc(tmp_path, SYRS, "syrs", _req("SR-07"))
    assert _d70(tmp_path, p) == []


def test_D70_모르는_값을_한_줄_알린다(tmp_path: Path):
    _repo(tmp_path, {"chain_id_scheme": "category2_serial3"})
    got = [x for x in C.check_chain_id_scheme_config(tmp_path) if x.code == "D70"]
    assert [x.name for x in got] == ["D70.unknown_value"]
    _repo(tmp_path, ON)
    assert C.check_chain_id_scheme_config(tmp_path) == []
    (tmp_path / ".doccheck.json").unlink()
    assert C.check_chain_id_scheme_config(tmp_path) == []


# ── 켜짐 — 갈래 넷 (SR-254 · SR-255 · SR-256) ──────────────────────────────

def test_D70_맞는_꼴은_침묵한다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0101") + _req("SR-0201", "222222222222"))
    assert _d70(tmp_path, p) == []


def test_D70_네_자리가_아니면_운다(tmp_path: Path):
    _repo(tmp_path, ON)
    for bad in ("SR-07", "SR-101", "SR-01011"):
        p = _doc(tmp_path, SYRS, "syrs", TABLE + _req(bad))
        assert [x.name for x in _d70(tmp_path, p)] == ["D70.not_four_digits"], bad


def test_D70_큰_분류나_순번이_00_이면_운다(tmp_path: Path):
    _repo(tmp_path, ON)
    for bad in ("SR-0001", "SR-0100"):
        p = _doc(tmp_path, SYRS, "syrs", TABLE + _req(bad))
        assert [x.name for x in _d70(tmp_path, p)] == ["D70.not_four_digits"], bad


def test_D70_분류표에_없는_큰_분류에서_운다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0301"))
    got = _d70(tmp_path, p)
    assert [x.name for x in got] == ["D70.category_not_in_table"]
    assert "03" in got[0].message


def test_D70_분류표가_없으면_문서마다_한_줄(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", _req("SR-0101") + _req("SR-0102", "222222222222"))
    assert [x.name for x in _d70(tmp_path, p)] == ["D70.no_category_table"]


def test_D70_순번_89_는_침묵하고_90_에서_운다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0189"))
    assert _d70(tmp_path, p) == []
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0190") + _req("SR-0191", "222222222222"))
    got = _d70(tmp_path, p)
    assert [x.name for x in got] == ["D70.serial_threshold"]      # 분류마다 한 줄
    assert "01" in got[0].message


def test_D70_순번_문턱은_자릿수를_늘리라고_권하지_않는다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0195"))
    fix = _d70(tmp_path, p)[0].note
    assert "자리" not in fix or "늘리" not in fix


# ── 재지 않는 것 ──────────────────────────────────────────────────────────

def test_D70_철회_항목은_재지_않는다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + [
        "### ~~SR-07~~ · 옛 요구 (2026-12-03 철회) [SR-07]<!--t111111111111-->", "",
        "**요구**: ~~옛것~~ — 철회.", ""])
    assert _d70(tmp_path, p) == []


def test_D70_골격_문서는_재지_않는다(tmp_path: Path):
    """Q-579 — 골격의 작성예시 번호는 «항목» 이 아니라 형식 본보기다(DD-RM-99) · status 를 걷으면 다시 잰다."""
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", _req("SR-07"))                 # 분류표도 없고 번호도 옛 꼴
    p.write_text(p.read_text(encoding="utf-8").replace("status: draft", "status: skeleton"), encoding="utf-8")
    assert _d70(tmp_path, p) == []
    p.write_text(p.read_text(encoding="utf-8").replace("status: skeleton", "status: draft"), encoding="utf-8")
    assert {x.name for x in _d70(tmp_path, p)} == {"D70.no_category_table", "D70.not_four_digits"}


def test_D70_인용과_본문_언급은_재지_않는다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0101") + [
        "본문에서 SR-7 을 말한다 · [SR-07]<!--r111111111111--> 인용.", "",
        "### 참고 — [SR-07]<!--r111111111111--> 과 다르다", ""])
    assert _d70(tmp_path, p) == []


def test_D70_설계_항목은_대상_밖이다(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, "documents/SDD/010_SDD_x.md", "sdd", [
        "### 1.1 무엇 (DD-XX-01) [DD-XX-01]<!--t111111111111-->", ""])
    assert _d70(tmp_path, p) == []


# ── 계열마다 그 진입 파일의 분류표 (DD-RM-98) ────────────────────────────────

def test_D70_폴더가_된_문서의_조각은_진입_파일_분류표를_쓴다(tmp_path: Path):
    _repo(tmp_path, ON)
    _doc(tmp_path, SYRS, "syrs", TABLE, extra=["entrypoint: directory"])
    piece = _doc(tmp_path, "documents/SyRS/000_SyRS_x/010_a.md", "syrs",
                 _req("SR-0101") + _req("SR-0301", "222222222222"))
    assert [x.name for x in _d70(tmp_path, piece)] == ["D70.category_not_in_table"]


def test_D70_계열마다_따로_센다(tmp_path: Path):
    _repo(tmp_path, ON)
    _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-0101"))
    ocd = _doc(tmp_path, "documents/OCD/000_OCD_x.md", "ocd", [
        "### OC-0101 · 흐름 [OC-0101]<!--t333333333333-->", ""])
    assert [x.name for x in _d70(tmp_path, ocd)] == ["D70.no_category_table"]


def test_D70_분류표_표지는_백틱_안이면_선언이_아니다(tmp_path: Path):
    _repo(tmp_path, ON)
    body = ["표지는 `<!--tag:category_table-->` 꼴이다.", "", "| 분류 | 뜻 |", "|---|---|",
            "| 01 | 배포 |", ""] + _req("SR-0101")
    p = _doc(tmp_path, SYRS, "syrs", body)
    assert [x.name for x in _d70(tmp_path, p)] == ["D70.no_category_table"]


# ── 두 진입점 · 등재 (DD-RM-99) ────────────────────────────────────────────

def test_D70_두_진입점이_같은_답(tmp_path: Path):
    _repo(tmp_path, ON)
    p = _doc(tmp_path, SYRS, "syrs", TABLE + _req("SR-07"))
    one = [x.name for x in C.run_one(tmp_path, p) if x.code == "D70"]
    every = [x.name for x in C.run(tmp_path, "documents") if x.code == "D70" and x.path == "documents/SyRS/000_SyRS_x.md"]
    assert one == every == ["D70.not_four_digits"]


def test_D70_등재(tmp_path: Path):
    assert "D70" in C.CODE_ORDER
    assert C.CODE_SINCE.get("D70")
    assert C._code_types()["D70"] == frozenset(C.TRACE_DEF_HEAD)
    assert "chain_id_scheme" in C.config_keys()
    assert C.DL.t("D70.desc") != "D70.desc"


# ── 쓰는 자리 되먹임 (SR-257 · DD-RM-100) ──────────────────────────────────

def test_D70_은_편집_직후_되먹인다():
    assert "D70".startswith(H.FEEDBACK_PREFIX)
    assert "D70.serial_threshold".startswith(H.FEEDBACK_PREFIX)


def test_D70_되먹임이_다른_D_를_끌어들이지_않는다():
    for code in ("D7", "D69", "D53", "D25"):
        assert not code.startswith(H.FEEDBACK_PREFIX), code
