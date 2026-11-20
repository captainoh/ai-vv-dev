# -*- coding: utf-8 -*-
"""`OCD` 축의 사슬 검사 — `D26`·`D27` 신설과 `D10`·`D21`·`D25` 확장 (체계 v8.145).

🔴 **`report()` 를 타는 시험을 함께 둔다** — 280차에서 `CODE_DESC` 를 빠뜨려
   `check_docs` 가 통째로 죽었는데, 시험이 `run_one` 만 불러 잡히지 않았다.
"""
from __future__ import annotations

import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402
import message_assert as MA  # noqa: E402 — 출력은 «이름» 으로 단언한다

# 표 한 벌(머리·구분·행)이 시나리오 OC-0001 에 라벨 없이 들었을 때의 지적 — 행 수까지 본다
TABLE3 = MA.rendered("D26.unlabeled_table_fence", name="OC-0001", rows=3, fences=0)

OCD = """---
type: ocd
updated: 2026-08-26
status: draft
entrypoint: file
---

# OCD

| 항목 | 내용 |
|------|------|
| **상위** | 없다 — 이 문서가 사슬의 꼭대기다 |

## 2. 운용 범위와 제약

| 「밖」의 종류 | 어디가 갖나 |
|---|---|
| 안 하기로 정했다 | `SyRS` |

## 3. 운용 시나리오

### OC-0001 · 첫 흐름

> **어떤 상황인가.** 무엇이 없어서 이 일이 생긴다.

**행위자**: 사람 · 도구
**Trigger**: 사람에게 무엇이 필요해진다

**흐름**:

1. 사람이 무엇을 한다

**전제**: 무엇이 서 있다.
**어긋날 때**: 무엇이 벌어진다.

## 변경이력

- 없음

## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""

SYRS = """---
type: syrs
entrypoint: file
updated: 2026-08-26
status: draft
implements: [OC-0001]
---

# SyRS

| 항목 | 내용 |
|------|------|
| **상위** | OCD |

## 0.1 어느 요구가 어느 시나리오를 이행하나

| 시나리오 | 이 요구들이 이행한다 |
|---|---|
| OC-0001 첫 흐름 | SR-01 |

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 무엇을 한다 | 관찰 조건 |

## 변경이력

- 없음

## 용어 요약표

| 용어 | 뜻 |
|---|---|
| x | y |
"""


def _build(tmp: Path, ocd: str = OCD, syrs: str = SYRS) -> Path:
    d = tmp / "documents"
    (d / "OCD").mkdir(parents=True)
    (d / "SyRS").mkdir(parents=True)
    (d / "OCD" / "OCD.md").write_bytes(ocd.encode("utf-8"))
    (d / "SyRS" / "000_SyRS_ai_agent_skills.md").write_bytes(syrs.encode("utf-8"))
    # 🔴 이행 선언은 `Traceability.md` §4 가 갖는다 (2026-08-28 이동)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from helpers import move_impl_tables
    move_impl_tables(d)
    return d


def _load(tmp: Path, rel: str) -> C.Doc:
    return C.load(tmp / rel, tmp)


# ── D26 시나리오 절 ────────────────────────────────────────────────
def test_규격을_지킨_시나리오는_조용하다(tmp_path: Path) -> None:
    _build(tmp_path)
    doc = _load(tmp_path, "documents/OCD/OCD.md")
    assert C.check_scenario_form(doc) == []


def test_시나리오_절의_표를_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("1. 사람이 무엇을 한다",
                      "1. 사람이 무엇을 한다\n\n| 갈래 | 어디로 |\n|---|---|\n| a | b |")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.unlabeled_table_fence"
    assert fs[0].message == TABLE3


def test_어긋날_때가_없으면_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("**어긋날 때**: 무엇이 벌어진다.\n", "")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.missing_fields"
    assert "어긋날 때" in fs[0].message      # 문서의 라벨(값)이다


def test_변경이력_뒤의_표는_대상이_아니다(tmp_path: Path) -> None:
    """🔴 시나리오 절은 변경이력 «앞» 에서 끝난다 — 박제 구역을 물면 안 된다."""
    _build(tmp_path)
    doc = _load(tmp_path, "documents/OCD/OCD.md")
    assert C.check_scenario_form(doc) == []      # 용어 요약표가 뒤에 있다


# ── D26 필수 여섯·라벨 범위 (체계 v8.175·v8.176) ──────────────────
def test_행위자가_없으면_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("**행위자**: 사람 · 도구\n", "")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.missing_fields"
    assert "행위자" in fs[0].message         # 문서의 라벨(값)이다


def test_Trigger가_없으면_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("**Trigger**: 사람에게 무엇이 필요해진다\n", "")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.missing_fields"
    assert "Trigger" in fs[0].message


def test_흐름_라벨이_없으면_잡는다(tmp_path: Path) -> None:
    """체계 v8.178 — 여섯 중 하나만 «이름이 없는» 항목이던 자리를 메웠다."""
    bad = OCD.replace("**흐름**:\n\n", "")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.missing_fields"
    assert "흐름" in fs[0].message           # 문서의 라벨(값)이다


def test_흐름_라벨은_다음_라벨에서_끝난다(tmp_path: Path) -> None:
    """🔴 대조군 — 흐름은 `SCEN_SKIP` 이 «아니라» 그 안의 표는 그대로 걸려야 한다."""
    bad = OCD.replace("1. 사람이 무엇을 한다",
                      "1. 사람이 무엇을 한다\n\n| 갈래 | 어디로 |\n|---|---|\n| a | b |")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.unlabeled_table_fence"
    assert fs[0].message == TABLE3


def test_case_라벨을_단_표는_건너뛴다(tmp_path: Path) -> None:
    """🔴 대조군 — 같은 표가 라벨 유무로만 갈린다."""
    tbl = "| 언제 | 어떤 모습 |\n|---|---|\n| a | b |"
    ok = OCD.replace("1. 사람이 무엇을 한다",
                     f"**case**: 상황이 둘이다.\n\n{tbl}\n\n1. 사람이 무엇을 한다")
    _build(tmp_path, ocd=ok)
    assert C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md")) == []


def test_라벨이_없으면_같은_표가_걸린다(tmp_path: Path) -> None:
    """🔴 위 시험의 대조군 — 라벨만 뺀다."""
    tbl = "| 언제 | 어떤 모습 |\n|---|---|\n| a | b |"
    bad = OCD.replace("1. 사람이 무엇을 한다", f"{tbl}\n\n1. 사람이 무엇을 한다")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D26"]
    assert fs[0].name == "D26.unlabeled_table_fence"
    assert fs[0].message == TABLE3


def test_예시항목_라벨은_흐름_안에서도_건너뛴다(tmp_path: Path) -> None:
    ok = OCD.replace("1. 사람이 무엇을 한다",
                     "1. 사람이 무엇을 한다\n\n**예시항목**: 이렇게 생겼다.\n\n"
                     "| 값 | 뜻 |\n|---|---|\n| a | b |")
    _build(tmp_path, ocd=ok)
    assert C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md")) == []


def test_전제가_여러_줄이어도_하나로_센다(tmp_path: Path) -> None:
    """🔴 세는 단위가 «항목» 이라 길이를 묻지 않는다(체계 v8.175)."""
    ok = OCD.replace("**전제**: 무엇이 서 있다.",
                     "**전제**: 무엇이 서 있다.\n그리고 뜻이 바뀌어 줄을 바꿨다.")
    _build(tmp_path, ocd=ok)
    assert C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md")) == []


def test_D26은_오류_등급이다(tmp_path: Path) -> None:
    """🔴 체계 v8.176 — 접두가 «E» 가 아닌데도 오류다."""
    assert C.is_error_code("D26") is True
    assert C.is_error_code("D25") is False
    bad = OCD.replace("**행위자**: 사람 · 도구\n", "")
    _build(tmp_path, ocd=bad)
    fs = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert fs[0].is_error is True


def test_ocd_가_아니면_보지_않는다(tmp_path: Path) -> None:
    _build(tmp_path)
    doc = _load(tmp_path, "documents/SyRS/000_SyRS_ai_agent_skills.md")
    assert C.check_scenario_form(doc) == []


# ── D27 dangling ─────────────────────────────────────────────────
def test_실재하는_상위는_조용하다(tmp_path: Path) -> None:
    _build(tmp_path)
    assert C.check_dangling(tmp_path, tmp_path / "documents") == []


def test_없는_시나리오를_가리키면_잡는다(tmp_path: Path) -> None:
    bad = SYRS.replace("implements: [OC-0001]", "implements: [OC-0001, OC-0099]")
    _build(tmp_path, syrs=bad)
    fs = C.check_dangling(tmp_path, tmp_path / "documents")
    assert [f.code for f in fs] == ["D27"]
    assert "OC-0099" in fs[0].message


def test_상위_문서가_없으면_조용하다(tmp_path: Path) -> None:
    """🔴 `MRS` 를 두지 않은 프로젝트에서 `MRS-…` 를 못 찾았다고 울면 안 된다."""
    d = tmp_path / "documents"
    (d / "SyRS").mkdir(parents=True)
    (d / "SyRS" / "000_SyRS_ai_agent_skills.md").write_bytes(SYRS.encode("utf-8"))
    assert C.check_dangling(tmp_path, d) == []


# ── D10 집합 대조 ────────────────────────────────────────────────
def test_목록과_이행표가_같으면_조용하다(tmp_path: Path) -> None:
    _build(tmp_path)
    doc = _load(tmp_path, "documents/SyRS/000_SyRS_ai_agent_skills.md")
    assert C.check_chain(doc, tmp_path) == []


def test_이행표에만_있으면_잡는다(tmp_path: Path) -> None:
    bad = SYRS.replace("| OC-0001 첫 흐름 | SR-01 |",
                       "| OC-0001 첫 흐름 | SR-01 |\n| OC-0002 둘째 흐름 | SR-02 |")
    _build(tmp_path, syrs=bad)
    fs = C.check_chain(_load(tmp_path, "documents/SyRS/000_SyRS_ai_agent_skills.md"), tmp_path)
    assert [f.code for f in fs] == ["D10"]
    assert fs[0].name == "D10.implements_declaration_mismatch"
    assert MA.rendered("D10.only_in_declaration", ids="OC-0002") in fs[0].message   # 어느 쪽에만 있나 — 갈래 표지


def test_여러_줄_implements_를_잃지_않는다(tmp_path: Path) -> None:
    """🔴 `doc.frontmatter` 는 «한 줄 = 한 값» 이라 뒷줄을 잃는다 — `fm_list` 를 쓴다."""
    two = SYRS.replace("implements: [OC-0001]", "implements: [OC-0001,\n              OC-0002]")
    two = two.replace("| OC-0001 첫 흐름 | SR-01 |",
                      "| OC-0001 첫 흐름 | SR-01 |\n| OC-0002 둘째 흐름 | SR-01 |")
    _build(tmp_path, syrs=two)
    assert C.check_chain(_load(tmp_path, "documents/SyRS/000_SyRS_ai_agent_skills.md"), tmp_path) == []


# ── D21 넓힌 두 갈래 ─────────────────────────────────────────────
def test_배정표에_하위_절_번호가_있으면_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("| 안 하기로 정했다 | `SyRS` |", "| 안 하기로 정했다 | `SyRS` §3 |")
    _build(tmp_path, ocd=bad)
    fs = C.check_chain_existence(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D21"]
    assert fs[0].name == "D21.assignment_cell_section_number"


def test_소재_선언에_하위_절_번호가_있으면_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("**전제**: 무엇이 서 있다.",
                      "목록은 `SyRS` §5 가 갖는다.\n\n**전제**: 무엇이 서 있다.")
    _build(tmp_path, ocd=bad)
    fs = C.check_chain_existence(_load(tmp_path, "documents/OCD/OCD.md"))
    assert [f.code for f in fs] == ["D21"]
    assert fs[0].name == "D21.location_claim_section_number"


def test_단순_참조는_대상이_아니다(tmp_path: Path) -> None:
    """🔴 자르는 축은 «무엇을 말하는 문장인가» 다 — 그냥 가리키면 `R2` 의 몫이다."""
    bad = OCD.replace("**전제**: 무엇이 서 있다.",
                      "자세한 것은 `SyRS` §5 에 있다.\n\n**전제**: 무엇이 서 있다.")
    _build(tmp_path, ocd=bad)
    assert C.check_chain_existence(_load(tmp_path, "documents/OCD/OCD.md")) == []


def test_변경이력의_하위_절_번호는_그대로_둔다(tmp_path: Path) -> None:
    bad = OCD.replace("- 없음", "- 2026-01-01 — 목록은 `SyRS` §5 가 갖는다고 적었다")
    _build(tmp_path, ocd=bad)
    assert C.check_chain_existence(_load(tmp_path, "documents/OCD/OCD.md")) == []


# ── D25 두 축 ────────────────────────────────────────────────────
def test_시나리오를_받는_요구가_있으면_조용하다(tmp_path: Path) -> None:
    _build(tmp_path)
    fs = C.check_chain_gap(tmp_path, tmp_path / "documents")
    assert not [f for f in fs if f.name == "D25.orphan_scenario"]


def test_아무_요구도_안_받는_시나리오를_잡는다(tmp_path: Path) -> None:
    bad = OCD.replace("## 변경이력",
                      "### OC-0002 · 둘째 흐름\n\n1. 무엇을 한다\n\n"
                      "**전제**: x.\n**어긋날 때**: y.\n\n## 변경이력")
    _build(tmp_path, ocd=bad)
    fs = C.check_chain_gap(tmp_path, tmp_path / "documents")
    assert any(f.name == "D25.orphan_scenario" and "OC-0002" in f.message for f in fs)


def test_이행표가_없으면_D25_는_조용하다(tmp_path: Path) -> None:
    """🔴 «이행표가 없다» 는 `D10` 의 몫이다 — 두 검사가 같은 자리에서 울지 않는다."""
    bad = SYRS.replace("| OC-0001 첫 흐름 | SR-01 |", "| — | — |")
    _build(tmp_path, syrs=bad)
    fs = C.check_chain_gap(tmp_path, tmp_path / "documents")
    assert not [f for f in fs if f.name == "D25.orphan_scenario"]


# ── 출력 경로 — `CODE_DESC` 누락을 잡는다 ─────────────────────────
def test_출력_경로가_모든_코드를_안다() -> None:
    missing = [c for c in C.CODE_ORDER if c not in C.CODE_DESC]
    assert missing == [], f"CODE_DESC 에 없는 코드: {missing}"


def test_report_가_죽지_않는다(tmp_path: Path) -> None:
    _build(tmp_path)
    fs = [C.Finding(c, "documents/x.md", 1, "무엇", "어떻게") for c in C.CODE_ORDER]
    buf, old = io.StringIO(), sys.stdout
    sys.stdout = buf
    try:
        C.report(fs, tmp_path, "documents")
    finally:
        sys.stdout = old
    assert "D26" in buf.getvalue() and "D27" in buf.getvalue()


# ── D26 「어떤 상황인가」 승격 (v8.190) ──────────────────────────────
CTX_LINE = "> **어떤 상황인가.** 무엇이 없어서 이 일이 생긴다."


def _drop_ctx(text: str) -> str:
    """배경 줄과 그 뒤 빈 줄을 걷는다 — 문자열에 «탈출 문자» 를 쓰지 않는다."""
    keep, skip = [], False
    for line in text.split(chr(10)):
        if line == CTX_LINE:
            skip = True
            continue
        if skip and line == "":
            skip = False
            continue
        skip = False
        keep.append(line)
    return chr(10).join(keep)


def test_배경이_없으면_잡는다(tmp_path: Path) -> None:
    """🔴 v8.190 이전에는 조용했다 — 필수 다섯에 없었기 때문이다."""
    _build(tmp_path, ocd=_drop_ctx(OCD))
    got = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert len(got) == 1
    assert got[0].name == "D26.missing_fields"
    assert "어떤 상황인가" in got[0].message   # 문서의 라벨(값)이다


def test_배경은_차례가_맨_앞이다(tmp_path: Path) -> None:
    """지적 문장이 문서의 차례를 따라야 어디를 채울지 바로 보인다."""
    bad = _drop_ctx(OCD).replace("**행위자**: 사람 · 도구", "")
    _build(tmp_path, ocd=bad)
    got = C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md"))
    assert got[0].name == "D26.missing_fields"
    assert got[0].message.index("어떤 상황인가") < got[0].message.index("행위자")


def test_인용_표시가_없어도_받는다(tmp_path: Path) -> None:
    """🔴 있는데 «꼴» 로 거절하면 빠진 것과 구별이 안 된다 — 꼴은 표면 검사가 본다."""
    plain = OCD.replace(CTX_LINE, CTX_LINE[2:])
    _build(tmp_path, ocd=plain)
    assert C.check_scenario_form(_load(tmp_path, "documents/OCD/OCD.md")) == []


def test_배경_누락은_오류_등급이다() -> None:
    """경고면 기준선이 흡수해 «늘지 않았다» 로 조용해진다 (체계 §4.2.1)."""
    assert "D26" in C.ERROR_CODES
