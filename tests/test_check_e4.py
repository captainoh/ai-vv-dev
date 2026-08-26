# -*- coding: utf-8 -*-
"""`검사 E4` — 링크 괄호가 닫히지 않았다 (298차 · 2026-08-26).

🔴 **이 검사가 메우는 것은 «장치 공백» 이다.** `검사 E3` 는 괄호가 안 닫히면
   마크다운이 링크로 파싱하지 않아 **대상이 아예 아니고**, `검사 D15` 는 열쇠의
   닻이 실재하면 통과한다. 실사고 15건이 사흘간 조용했다(`0cd4f338` · v8.122).

🔴 **오탐의 «전부» 가 인라인 코드였다** — 마스킹 전 20건 중 6, 여섯 다 백틱 안.
   그래서 마스킹이 이 검사의 «규격» 이지 최적화가 아니다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

DOC = """---
type: reference
updated: 2026-08-26
status: draft
---

# 시험 문서

{body}
"""


def _codes(tmp: Path, body: str) -> list[str]:
    f = tmp / "note.md"
    f.write_bytes(DOC.format(body=body).encode("utf-8"))
    return [x.code for x in C.check_unclosed_links(C.load(f, tmp))]


# ── 잡아야 하는 것 ────────────────────────────────────────────
def test_실사고_꼴을_잡는다(tmp_path: Path) -> None:
    """`03a_chain.md:521` 의 그 형태 — 경로가 먹히고 `)` 가 사라졌다."""
    body = "> **작성예시**: [templates](.templates.md<!--r822565670541--> 「Integration_Test」"
    assert _codes(tmp_path, body) == ["E4"]


def test_열쇠가_없어도_잡는다(tmp_path: Path) -> None:
    """`03b_non_chain.md:159` 꼴 — 열쇠조차 안 남았다."""
    assert _codes(tmp_path, "[templates](../documentation_systtemplates.md 「Works」") == ["E4"]


def test_경로가_중복_삽입된_꼴을_잡는다(tmp_path: Path) -> None:
    """`rule_monitoring_introduction:118` 꼴 — `)` 대신 `>` 로 끝났다."""
    assert _codes(tmp_path, "경위: [work_plan](../../Works/a_../a/work_plan.md>") == ["E4"]


def test_한_줄에_둘이면_둘_다_잡는다(tmp_path: Path) -> None:
    assert _codes(tmp_path, "[a](x.md 그리고 [b](y.md") == ["E4", "E4"]


# ── 잡으면 «안» 되는 것 ───────────────────────────────────────
def test_정상_링크는_조용하다(tmp_path: Path) -> None:
    assert _codes(tmp_path, "[a](b.md)<!--r123456789012--> 와 [c](d.md) 둘.") == []


def test_인라인_코드_안은_무시한다(tmp_path: Path) -> None:
    """🔴 실측 오탐 여섯이 «전부» 이 꼴이었다 — `../` 3자 × 링크 수 같은 서술."""
    assert _codes(tmp_path, "`](../` 3자가 링크마다 붙는다") == []


def test_코드_펜스_안은_무시한다(tmp_path: Path) -> None:
    body = "```\n[a](broken.md\n```"
    assert _codes(tmp_path, body) == []


def test_뒤_링크의_괄호를_앞것으로_오인하지_않는다(tmp_path: Path) -> None:
    """🔴 «다음 `](` 까지» 만 보는 이유 — 안 그러면 앞 깨짐이 뒤 `)` 로 덮인다."""
    assert _codes(tmp_path, "[a](x.md 뒤에 [b](y.md) 가 있다") == ["E4"]
