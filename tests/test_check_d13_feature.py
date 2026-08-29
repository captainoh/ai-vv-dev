# -*- coding: utf-8 -*-
"""`검사 D13` 의 «Feature 축» — 거짓 이어짐을 막는다 (2026-08-28 · 338차).

🔴 `implements` 는 «문서 단위» 라 목록에 한 줄 더하면 사슬이 이어진 것으로 세어지는데,
   그 Feature 를 «도는 시험이 없어도» 아무도 몰랐다. 항목 표가 그 자리를 적으므로 맞댄다.

🔴 Feature 칸 정규식은 «상수가 아니라 함수» 다 (2026-08-29 · 349차).
   종전 `FEATURE_CELL` 은 이 저장소의 Unit 이름 다섯을 **박아** 두어 남의 저장소에서
   **한 행도 못 잡으면서 여기서는 멀쩡했다** — 경계를 넘을 때만 죽는 결함이었다.
   지금은 `feature_cell_re(root)` 가 `documents/Implementation/` 에서 이름을 «거둔다».
   그래서 이 시험도 **가짜 Unit 폴더를 심고** 부른다 — 거두는 동작 자체가 시험 대상이 됐다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

LF = chr(10)

UNITS = ("Deploy", "tag_tool", "rule_monitoring")


def _cell(tmp: Path, units: tuple[str, ...] = UNITS):
    """가짜 Unit 폴더를 심고 그 루트의 Feature 칸 정규식을 받는다.

    🔴 폴더 «이름» 만 쓴다 — `implementation_units()` 가 보는 것이 그것이라
       안에 파일을 두지 않아도 된다. 두면 무엇이 판정에 쓰이는지 흐려진다.
    """
    for u in units:
        (tmp / "documents" / "Implementation" / u).mkdir(parents=True, exist_ok=True)
    return C.feature_cell_re(tmp)


def test_닻이_붙어도_행을_잡는다():
    """🔴 본 시험 — 닻 부착이 이 검사를 «조용히» 껐던 자리다.

    2026-08-28 실측: 종전 정규식은 `| **IT-01**[IT-01]<!--t…--> |` 에서 **0행**을 잡았다.
    """
    row = "| **IT-01**[IT-01]<!--t509261811469--> | 무엇 · `Deploy/asset_sync` | SR-02 | 방법 | 기준 |"
    m = C.IT_ROW.match(row)
    assert m and m.group(1) == "IT-01", row


def test_닻이_없어도_잡는다():
    """대조군 — 옛 꼴도 읽는다. 두 꼴이 섞여도 된다."""
    m = C.IT_ROW.match("| **IT-02** | 무엇 | SR-01 | 방법 | 기준 |")
    assert m and m.group(1) == "IT-02"


def test_요구_칸을_돌려준다():
    """대조군 — 둘째 그룹은 «요구» 칸이다. 축을 더하며 그것이 밀리면 안 된다."""
    m = C.IT_ROW.match("| **IT-01**[IT-01]<!--t1--> | 무엇 | SR-02·SR-03 | 방법 | 기준 |")
    assert "SR-02" in m.group(2) and "SR-03" in m.group(2)


def test_Feature_를_뽑는다(tmp_path: Path):
    """본 시험 — 「검증 대상」 칸에 «병기» 한 것을 읽는다(열을 못 늘린다)."""
    got = _cell(tmp_path).findall("| **IT-01** | 무엇 · `Deploy/asset_sync` | SR-02 | x | y |")
    assert got == ["Deploy/asset_sync"]


def test_접두가_있어도_없어도_같다(tmp_path: Path):
    """대조군 — `Implementation/` 은 붙여 적어도 된다."""
    cell = _cell(tmp_path)
    a = cell.findall("| x | `Implementation/tag_tool/gen_tags` |")
    b = cell.findall("| x | `tag_tool/gen_tags` |")
    assert a == b == ["tag_tool/gen_tags"]


def test_한_칸에_둘도_읽는다(tmp_path: Path):
    """대조군 — 설계 항목의 주인이 둘일 수 있다(`IT-19` 가 그렇다)."""
    got = _cell(tmp_path).findall(
        "| x | 무엇 · `rule_monitoring/helpers`·`rule_monitoring/relation_checkers` |")
    assert len(got) == 2


def test_명령은_안_뽑는다(tmp_path: Path):
    """🔴 대조군 — 「방법」 칸의 명령을 Feature 로 읽으면 안 된다."""
    assert _cell(tmp_path).findall("| x | y | z | `install.ps1 -DryRun` | w |") == []


def test_실물에_없는_Unit_은_안_잡는다(tmp_path: Path):
    """🔴 본 시험 — «거둔다» 는 성질 자체. 상수 시절에는 잴 수 없던 것이다."""
    cell = _cell(tmp_path, ("Deploy",))
    assert cell.findall("| x | `Deploy/asset_sync` |") == ["Deploy/asset_sync"]
    assert cell.findall("| x | `tag_tool/gen_tags` |") == [], "심지 않은 Unit 을 잡았다"


def test_Unit_이_하나도_없으면_아무것도_안_잡는다(tmp_path: Path):
    """대조군 — 빈 저장소에서 «모든 것을 잡는» 정규식이 되면 안 된다.

    🔴 이쪽으로 깨지면 남의 저장소에서 오탐이 쏟아진다 — 조용히 0 이 되는 것보다 나쁘다.
    """
    (tmp_path / "documents" / "Implementation").mkdir(parents=True)
    assert C.feature_cell_re(tmp_path).findall("| x | `Deploy/asset_sync` |") == []
