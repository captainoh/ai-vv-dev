"""문법 셋(체계 §4.2.1·§3.3.2·§3.3.3)이 후보를 «좁히는지» 잠근다.

🔴 좁히는 변경이다 — 넓히면 오탐이 늘어 검사가 죽는다(ADR-0021).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import surface_candidates as sc

OCD = """---
type: ocd
---

# OCD

## 2. 운용 시나리오

### OC-0001 · 무엇을 한다

1. 사람이 요구를 전달한다
2. AI 가 문서를 낸다

**전제**: 체계가 이미 적용돼 있다.
**어긋날 때**: 막지 않고 알린다.

### OC-0002 · 흘러든 것이 있다

1. 사람이 연다

| 갈래 | 처리 |
|---|---|
| 가 | 나 |

**전제**: 없다.
**어긋날 때**: 없다.
"""

SYRS = """---
type: syrs
entrypoint: file
---

# SyRS

## 1. 기능 요구

| ID | 요구 | 검증 |
|---|---|---|
| **SR-01** | 멱등이다 | 2회 연속 실행 시 2회차 변경 0건 |
| **SR-02** | 빠르다 | 적절히 빠른가 |
| **SR-03** | 근거가 밖에 있다 | [비교](../Analysis/x.md) |
| **SR-04** | 시험이 본다 | IT-03 |
| **SR-11** | 문서 규격 이탈을 기계가 검출한다 | 규격 이탈 문서 1건 투입 시 보고 |
| **SR-12** | 문서 규격 이탈을 사람이 검출한다 | 규격 이탈 문서 2건 투입 시 보고 |
"""


def test_o1_only_flags_lines_that_are_not_the_four():
    c = sc.candidates(OCD, "OCD")
    got = {i for i in c.get("O1", [])}
    lines = {i: l for i, l in sc.live_lines(OCD)}
    # 흘러든 표의 줄은 후보다
    assert any("| 갈래 | 처리 |" in lines[i] for i in got)
    # 번호 흐름 · 전제 · 어긋날 때 · 제목은 후보가 아니다
    for i in got:
        assert not lines[i].startswith("1. ")
        assert not lines[i].startswith("**전제**")
        assert not lines[i].startswith("**어긋날 때**")
        assert not lines[i].startswith("### OC-")


def test_o1_is_narrower_than_the_whole_section():
    c = sc.candidates(OCD, "OCD")
    secs = sc.sections(OCD)
    a, b = next(v for k, v in secs.items() if "운용 시나리오" in k)
    whole = len([i for i, _ in sc.live_lines(OCD) if a <= i <= b])
    assert len(c["O1"]) < whole


def test_y2_flags_only_rows_whose_check_cell_is_none_of_three():
    c = sc.candidates(SYRS, "SyRS")
    lines = {i: l for i, l in sc.live_lines(SYRS)}
    got = {lines[i] for i in c.get("Y2", [])}
    assert any("SR-02" in l for l in got)      # 정도부사만
    assert any("SR-04" in l for l in got)      # 시험 ID 만
    assert not any("SR-01" in l for l in got)  # 측정값
    assert not any("SR-03" in l for l in got)  # 분석 링크


def test_y3_flags_pairs_inside_one_band():
    c = sc.candidates(SYRS, "SyRS")
    lines = {i: l for i, l in sc.live_lines(SYRS)}
    got = {lines[i] for i in c.get("Y3", [])}
    assert any("SR-11" in l for l in got)
    assert any("SR-12" in l for l in got)
    assert not any("SR-01" in l for l in got)   # 대역이 다르다


def test_o1_keeps_flow_lines_that_carry_a_rule():
    """흐름 줄도 «갈래·기준» 을 안으면 후보다 — 실측이 낸 구멍이다(OCD L201)."""
    text = OCD.replace(
        "1. 사람이 요구를 전달한다",
        "1. **자동인가 수동인가**를 고른다 — 절은 자동, 추적 ID 는 수동")
    c = sc.candidates(text, "OCD")
    lines = {i: l for i, l in sc.live_lines(text)}
    assert any("자동인가 수동인가" in lines[i] for i in c["O1"])
    # 평범한 흐름 줄은 여전히 후보가 아니다
    assert not any(lines[i].strip().startswith("2. AI") for i in c["O1"])
