# -*- coding: utf-8 -*-
"""`SyRS` 요구를 «소제목» 으로도 읽고 그 양식을 잰다 (체계 `v8.193`).

🔴 **두 몫을 함께 잰다.** 파서가 소제목을 «받는가»(3단계)와
   `검사 D48` 이 빠진 항목을 «짚는가»(4단계)는 다른 물음이다.

🔴 **표 갈래가 아직 도는지도 함께 잰다** — 따르는 저장소가 표 꼴로 남아 있어
   둘 다 영구히 받는다. 소제목만 재면 «표를 걷은 것» 과 구별되지 않는다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402


def _doc(body: str, typ: str = "syrs") -> C.Doc:
    """🔴 `frontmatter` 는 «따로» 준다 — `Doc` 은 `lines` 에서 파싱하지 않는다.

    머리말을 «글자로만» 붙이면 `type` 이 빈 채 들어와 검사가 **조용히 통과**한다.
    이 시험을 쓰다 실제로 그렇게 만들었고, 「뜨는가」를 재는 표본이 그것을 잡았다 —
    「침묵하는가」만 재는 시험은 거짓 초록을 못 본다.
    """
    lines = body.splitlines()
    return C.Doc(path=Path("x.md"), rel="x.md", lines=lines,
                 in_fence=[False] * len(lines), frontmatter={"type": typ})


# ── 3단계 · 소제목을 읽는 helper ────────────────────────────────────

def test_소제목을_읽는다():
    assert C._syrs_head("### SR-30 · 연쇄 갱신 누락 [SR-30]<!--t1-->") == ("SR-30", False)
    assert C._syrs_head("#### SR-107 · 무엇 [SR-107]<!--t2-->") == ("SR-107", False)


def test_철회_소제목을_가른다():
    got = C._syrs_head("### ~~SR-104~~ · 옛 요구 [SR-104]<!--t3-->")
    assert got == ("SR-104", True)


def test_요구가_아닌_제목은_안_문다():
    assert C._syrs_head("## 1. 기능 요구") is None
    assert C._syrs_head("### 1.1 규칙 준수 감시") is None
    assert C._syrs_head("| **SR-01**[SR-01]<!--t4--> | 요구 | 검증 |") is None


# ── 4단계 · 검사 D48 ────────────────────────────────────────────────

FULL = """
# SyRS

## 1. 기능 요구

### SR-30 · 연쇄 갱신 누락을 알린다 [SR-30]<!--t9-->

**요구**: 한 문서를 고쳤을 때 함께 고쳐야 하는 문서를 짚는다.

**검증**: 짝을 안 고친 변경에서 뜨는가 · 함께 고치면 접히는가.
"""


def test_필수_둘이_있으면_조용하다():
    assert C.check_req_form(_doc(FULL)) == []


def test_검증이_없으면_오류다():
    body = FULL.replace("**검증**: 짝을 안 고친 변경에서 뜨는가 · 함께 고치면 접히는가.", "")
    out = C.check_req_form(_doc(body))
    assert [f.code for f in out] == ["D48"]
    assert "**검증**" in out[0].message
    assert "D48" in C.ERROR_CODES          # 경고가 아니라 오류다


def test_요구가_없으면_오류다():
    body = FULL.replace("**요구**: 한 문서를 고쳤을 때 함께 고쳐야 하는 문서를 짚는다.", "")
    assert [f.code for f in C.check_req_form(_doc(body))] == ["D48"]


def test_boundary_는_근거로_충족된다():
    """🔴 `boundary` 는 «검증» 이 아니라 «왜 안 하나» 를 갖는다.

    한쪽만 요구하면 §3 이 통째로 걸려 **없는 검증 절차를 지어내게** 만든다.
    """
    body = FULL.replace("**검증**: 짝을 안 고친 변경에서 뜨는가 · 함께 고치면 접히는가.",
                        "**근거**: 장치 고유 값이 섞여 있어 복사하면 오염된다.")
    assert C.check_req_form(_doc(body)) == []


def test_철회는_건너뛴다():
    body = "\n# SyRS\n\n## 1. 기능 요구\n\n### ~~SR-104~~ · 옛 요구 [SR-104]<!--t8-->\n\n2026-09-09 철회.\n"
    assert C.check_req_form(_doc(body)) == []


def test_변경이력_뒤는_안_본다():
    body = FULL + "\n## 변경이력\n\n### SR-99 · 옛 서술 [SR-99]<!--t7-->\n\n지난 일이다.\n"
    assert C.check_req_form(_doc(body)) == []


def test_SyRS_가_아니면_침묵한다():
    body = FULL.replace("**검증**: 짝을 안 고친 변경에서 뜨는가 · 함께 고치면 접히는가.", "")
    assert C.check_req_form(_doc(body, typ="ocd")) == []


# ── 표면 검사의 후보 생성기도 «소제목» 을 읽는가 (체계 v8.193) ───────────
#   🔴 `check_docs.py` 의 파서 셋을 고치고 이쪽을 «놓쳤다» — 같은 표 꼴 의존이다.
#      후보가 0 이 되어도 오류가 아니라 «침묵» 이라, 검토자만 보고 기계는 눈이 먼다.

import surface_candidates as S  # noqa: E402


SUB = """
## 1. 기능 요구

### SR-30 · 연쇄 갱신 누락을 알린다 [SR-30]<!--t9-->

**요구**: 한 문서를 고쳤을 때 함께 고쳐야 하는 문서를 짚는다.

**검증**: 어떻게든 잘 되는지 본다.

### SR-31 · 코드가 바뀌면 알린다 [SR-31]<!--t8-->

**요구**: 한 문서를 고쳤을 때 함께 고쳐야 하는 문서를 짚는다.

**검증**: 100건 투입 시 순서 동일.
"""


def test_소제목에서_항목을_거둔다():
    items = S._syrs_items(list(enumerate(SUB.split("\n"))))
    nums = [n for _, n, _, _, _ in items]
    assert nums == [30, 31]


def test_표_행도_계속_거둔다():
    row = "| **SR-01**[SR-01]<!--t1--> | 배포한다 | `install.ps1` 실행 후 확인 |"
    items = S._syrs_items(list(enumerate(row.split("\n"))))
    assert [n for _, n, _, _, _ in items] == [1]


def test_Y2_는_모호한_검증을_짚는다():
    got = S.candidates(SUB, "SyRS")
    assert got.get("Y2"), "소제목 꼴에서 Y2 후보가 «0» 이면 기계가 눈이 먼 것이다"


def test_Y3_는_후보를_두지_않는다():
    """🔴 겹침은 «뜻» 이라 글자로 못 잰다 (2026-09-10 회수 · Phase 28).

    이 모듈 머리글이 처음부터 *「요구끼리 겹치나」는 키를 두지 않는다* 라고
    적고 있었는데 코드가 그것을 어기고 있었다. 키가 있으면 `check_surface` 가
    검토자의 좌표를 «후보 밖» 으로 표시해, 문맥으로 옳게 짚은 것이 소음이 된다.

    🔴 **짝 시험이 하나뿐인 것은 사각지대가 아니다** — 위 `Y2` 시험이 같은
       파서(`_syrs_items`)를 쓰므로, 소제목 꼴에서 파서가 눈이 멀면 그쪽이 먼저 운다.
    """
    got = S.candidates(SUB, "SyRS")
    assert "Y3" not in got, "후보를 두면 «대조 통과» 가 두 가지 뜻을 갖는다"
