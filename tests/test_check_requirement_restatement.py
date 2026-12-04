# -*- coding: utf-8 -*-
"""`검사 D71` — 설계 줄이 가리킨 요구의 문장을 거의 그대로 다시 적었다 (`Q-556`).

설계: [DD-RM-101]<!--r237092263954--> · 규격 [SDD칸갈래]<!--r215725026362--> 의 «설계 줄은 위층 요구를 ID 로 가리킨다» 문단.
요구: [SR-258]<!--r775041836280--> — 검증 칸 넷을 그대로 짝으로 둔다(옮긴 줄은 울고 · 설계 몫만 남긴 줄은 침묵 ·
변경이력 줄은 침묵 · 오류 수는 그대로).
고정 입력: 2026-12-04 실측(하한 12)에서 걸린 줄의 꼴 — 이 저장소 열 · energy_tower 다섯.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)


def _write(tmp: Path, rel: str, text: str) -> Path:
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _syrs(tmp: Path, reqs: list[tuple[str, list[str]]], withdrawn: tuple = ()) -> Path:
    """요구 진입 파일 하나 — `## 1.` 절 아래 요구 소제목마다 «요구» 단락 · «왜» · «검증»."""
    body = ["---", "type: syrs", "entrypoint: file", "updated: 2026-12-04", "status: draft", "---", "",
            "# SyRS", "", "## 1. 기능 요구", ""]
    for rid, para in reqs:
        head = f"~~{rid}~~" if rid in withdrawn else rid
        body += [f"### {head} · 제목 [{rid}]<!--t1{rid[3:].zfill(11)}-->", "",
                 "**요구**: " + para[0], *para[1:], "",
                 "**왜**: 이 요구의 까닭을 길게 적은 단락이다 — 사용자 결정에서 나왔다.", "",
                 "**검증**: 무엇을 하면 무엇이 나온다.", ""]
    body += ["## 변경이력", "", "- **2026-12-04** — 신설.", ""]
    return _write(tmp, "documents/SyRS/000_SyRS_x.md", LF.join(body) + LF)


def _sdd(tmp: Path, lines: list[str], typ: str = "sdd", status: str = "draft",
         rel: str = "documents/SDD/010_SDD_x.md") -> Path:
    text = LF.join(["---", f"type: {typ}", "updated: 2026-12-04", f"status: {status}", "---", "",
                    "# 설계", "", "## 1. 절 (DD-X-01)", "", *lines, "",
                    "## 변경이력", "", "- **2026-12-04** — 신설.", ""]) + LF
    return _write(tmp, rel, text)


def _d71(tmp: Path, p: Path) -> list:
    return [x for x in C.check_requirement_restatement(C.load(p, tmp), tmp) if x.code == "D71"]


# 고정 입력 — 2026-12-04 실측의 꼴(이 저장소 `SR-245` 와 그 «왜» 줄 · energy_tower `SR-0079` 계열)
SR245 = ["사람은 꾸민 꼴과 대기열 문서에서 참조 번호가 붙은 표기를 가리키면, 그 번호의 닻이 있는 절의 내용을 그 자리에서 본다.",
         "그 표기를 누르면 그 절의 자리로 간다.",
         "그 창이 편집기의 본 창이든 새 창이든 같다.",
         "원문 보기에는 이 동작을 두지 않는다."]
QUOTE_LINE = ("  - 왜: [SR-245]<!--r165113563100--> «그 창이 편집기의 본 창이든 새 창이든 같다» — "
              "2026-11-25 의 손 확인은 모두 검토 화면의 새 창에서 했다.")
SR39 = ["자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다. 캔 에너지는 이어진 그 노드로 들어간다."]


# ── 뜬다 ──────────────────────────────────────────────────────────────────

def test_D71_요구를_거의_그대로_옮긴_줄에서_뜬다(tmp_path: Path):
    _syrs(tmp_path, [("SR-39", SR39)])
    p = _sdd(tmp_path, ["- 자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다 — 캔 에너지는 이어진 그 노드로 들어간다(요구 `SR-39`)."])
    got = _d71(tmp_path, p)
    assert len(got) == 1 and got[0].name == "D71.restated_requirement"
    assert got[0].line == 11
    assert "SR-39" in got[0].message


def test_D71_왜_줄의_인용도_뜬다(tmp_path: Path):
    """사람 결정 «Q-556 실측 — A (가) 되풀이» — 근거로 «» 인용한 것도 되풀이다."""
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, ["- **규범이다.**", QUOTE_LINE])
    got = _d71(tmp_path, p)
    assert len(got) == 1 and got[0].line == 12


def test_D71_여러_줄_요구의_한_줄만_옮겨도_뜬다(tmp_path: Path):
    """줄마다 맞대어 가장 큰 값 — 단락 전체와 맞대면 한 문장 옮긴 줄의 몫이 작아진다."""
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, ["- [SR-245] 그 표기를 누르면 그 절의 자리로 간다 — 창은 새로 열지 않는다."])
    assert len(_d71(tmp_path, p)) == 1


def test_D71_표_행도_본다(tmp_path: Path):
    _syrs(tmp_path, [("SR-39", SR39)])
    p = _sdd(tmp_path, ["| 항목 | 뜻 |", "|---|---|",
                        "| 채취 | 자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다([SR-39]) |"])
    assert len(_d71(tmp_path, p)) == 1


def test_D71_참조_Tag_없이_ID_글자만_있어도_본다(tmp_path: Path):
    _syrs(tmp_path, [("SR-0039", SR39)])
    p = _sdd(tmp_path, ["- 자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다 · 캔 에너지는 그 노드로 바로 넣는다(요구 SR-0039)."])
    assert len(_d71(tmp_path, p)) == 1


def test_D71_run_one_과_run_이_같은_답을_낸다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, [QUOTE_LINE])
    one = [f for f in C.run_one(tmp_path, p) if f.code == "D71"]
    every = [f for f in C.run(tmp_path, "documents") if f.code == "D71"]
    assert len(one) == 1 and len(every) == 1


# ── 침묵한다 ──────────────────────────────────────────────────────────────

def test_D71_설계_몫만_남긴_줄은_침묵한다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, ["  - 왜: [SR-245] — 2026-11-25 의 손 확인은 모두 검토 화면의 새 창에서 했다."])
    assert _d71(tmp_path, p) == []


def test_D71_가리키지_않은_요구와는_맞대지_않는다(tmp_path: Path):
    _syrs(tmp_path, [("SR-39", SR39), ("SR-40", ["건물은 한 칸에 하나만 선다 — 겹쳐 지으면 거절된다."])])
    p = _sdd(tmp_path, ["- 자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다(요구 SR-40)."])
    assert _d71(tmp_path, p) == []


def test_D71_요구의_왜_단락은_과녁이_아니다(tmp_path: Path):
    _syrs(tmp_path, [("SR-39", SR39)])
    p = _sdd(tmp_path, ["- [SR-39] 이 요구의 까닭을 길게 적은 단락이다 — 사용자 결정에서 나왔다."])
    assert _d71(tmp_path, p) == []


def test_D71_변경이력_구역은_침묵한다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _write(tmp_path, "documents/SDD/010_SDD_x.md", LF.join([
        "---", "type: sdd", "updated: 2026-12-04", "status: draft", "---", "", "# 설계", "",
        "## 1. 절", "", "- 본문.", "", "## 변경이력", "",
        "- **2026-12-04** — [SR-245] «그 창이 편집기의 본 창이든 새 창이든 같다» 를 받았다.", ""]) + LF)
    assert _d71(tmp_path, p) == []


def test_D71_변경이력_파일은_침묵한다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, [QUOTE_LINE], typ="changelog", rel="documents/SDD/CHANGELOG.md")
    assert _d71(tmp_path, p) == []


def test_D71_코드_펜스_안은_침묵한다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, ["```text", QUOTE_LINE, "```"])
    assert _d71(tmp_path, p) == []


def test_D71_설계가_아닌_문서는_침묵한다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)])
    p = _sdd(tmp_path, [QUOTE_LINE], typ="feature_plan",
             rel="documents/Implementation/u/f/feature_plan.md")
    assert _d71(tmp_path, p) == []


def test_D71_철회한_요구는_맞대지_않는다(tmp_path: Path):
    _syrs(tmp_path, [("SR-245", SR245)], withdrawn=("SR-245",))
    p = _sdd(tmp_path, [QUOTE_LINE])
    assert _d71(tmp_path, p) == []


def test_D71_풀리지_않는_ID_는_건너뛴다(tmp_path: Path):
    _syrs(tmp_path, [("SR-39", SR39)])
    p = _sdd(tmp_path, [QUOTE_LINE])         # SR-245 는 이 루트에 없다 — 검사 D27 의 몫
    assert _d71(tmp_path, p) == []


def test_D71_짧은_요구_줄은_재지_않는다(tmp_path: Path):
    """사람 결정 «Q-556 실측 — B 하한 12» — 여러 줄 요구의 짧은 토막(«…세션의 hook 은,»)."""
    _syrs(tmp_path, [("SR-218", ["꾸러미의 hook 은,",
                                 "그 장치의 python 이 `python` 이라는 이름 없이 `python3` 로만 불려도 돈다."])])
    p = _sdd(tmp_path, ["  - 왜: [SR-218] 셋째 문장 · 꾸러미의 hook 은 작업을 막지 않는다."])
    assert _d71(tmp_path, p) == []


def test_D71_SyRS_가_없으면_침묵한다(tmp_path: Path):
    p = _sdd(tmp_path, [QUOTE_LINE])
    assert _d71(tmp_path, p) == []


# ── 셈 ────────────────────────────────────────────────────────────────────

def test_D71_포함률은_요구_쪽_몫이다():
    """합집합 몫(Jaccard)이 아니다 — 설계 몫을 덧붙여도 값이 줄지 않는다."""
    req = C._d71_clean("그 창이 편집기의 본 창이든 새 창이든 같다.")
    short = C._d71_clean("그 창이 편집기의 본 창이든 새 창이든 같다")
    long = C._d71_clean("그 창이 편집기의 본 창이든 새 창이든 같다 — 손 확인은 모두 검토 화면의 새 창에서 했고 조정자가 승인했다")
    assert C._d71_containment(req, short) == 1.0
    assert C._d71_containment(req, long) == 1.0


def test_D71_씻기는_표지_링크_강조_ID_를_뗀다():
    a = C._d71_clean("[SR-245]<!--r165113563100--> **그 창이** [편집기](x.md)<!--r1--> 의 `본 창`")
    assert a == "그창이편집기의본창"


def test_D71_등재처(tmp_path: Path):
    assert "D71" in C.CODE_ORDER
    assert C.CODE_SINCE["D71"] == "v8.334"
    assert C._code_types()["D71"] == frozenset({"sdd"})


# ── 알림 문장 ─────────────────────────────────────────────────────────────

import pytest  # noqa: E402


@pytest.mark.parametrize("lang", ["ko", "en"])
def test_D71_고칠_길_문장에_가리킨_요구_ID_가_찍힌다(tmp_path: Path, monkeypatch, lang: str):
    """2026-12-04 — 고칠 길 문장이 `{tid}` 를 채우지 않아 자리표시가 그대로 찍혔다(cloudflare_proj 판 따라가기에서 발견)."""
    monkeypatch.setattr(C.DL, "_bound", lang)
    _syrs(tmp_path, [("SR-39", SR39)])
    p = _sdd(tmp_path, ["- 자원은 Energy Tower 나 Home Tower 와 cable 로 이어졌을 때만 캐진다 — 캔 에너지는 이어진 그 노드로 들어간다(요구 `SR-39`)."])
    got = _d71(tmp_path, p)
    assert len(got) == 1
    for text in (got[0].message, got[0].note):
        assert "SR-39" in text
        assert "{" not in text and "}" not in text
