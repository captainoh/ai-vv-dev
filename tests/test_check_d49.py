# -*- coding: utf-8 -*-
"""`검사 D49` — 규격이 든 «작성예시» 가 그 규격의 판정을 통과하나.

🔴 이 검사는 **판정 로직을 갖지 않는다** — `surface_candidates` 의 판정기를 빌린다.
   그래서 시험도 «판정이 맞나» 를 재지 않고 **«빌려 쓰나»** 를 잰다.
   두 벌을 두면 규칙이 바뀔 때 예시 쪽만 낡아, 막으려던 것을 그대로 낳는다.

🔴 «시간이 안 들어가는» 검사다 — 변경 계약도 신선도도 «함께 고쳤나» 를 묻는데,
   실사고 셋은 **처음부터 어긋나 있었다**(`Analysis/doc_code_contract_drift.md` §5.1).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

HEAD = """---
type: template
updated: 2026-09-10
status: reviewed
tag: t111222333444
---

# 작성예시

"""


def _run(tmp: Path, body: str) -> list[str]:
    d = tmp / "documents" / "documentation_system"
    d.mkdir(parents=True, exist_ok=True)
    (d / "templates.md").write_text(HEAD + body, encoding="utf-8")
    return [f.message for f in C.check_spec_examples(tmp)]


def test_잴_수_있는_검증은_통과한다(tmp_path: Path) -> None:
    assert _run(tmp_path, "**검증**: 2회 연속 실행 시 2회차 변경 0건.\n") == []


def test_분석_링크도_통과한다(tmp_path: Path) -> None:
    assert _run(tmp_path, "**검증**: [저장소 비교](../Analysis/x.md).\n") == []


def test_시험_ID_만_적힌_검증을_짚는다(tmp_path: Path) -> None:
    """🔴 이것이 2026-09-09 의 실사고다 — 규격이 금지한 꼴을 규격의 예시가 쓰고 있었다."""
    got = _run(tmp_path, "**검증**: `IT-03`.\n")
    assert len(got) == 1 and "검증" in got[0], got


def test_정도부사만_있는_검증을_짚는다(tmp_path: Path) -> None:
    got = _run(tmp_path, "**검증**: 적절히 동작하는가.\n")
    assert len(got) == 1, got


def test_요구에_수단이_들어오면_짚는다(tmp_path: Path) -> None:
    got = _run(tmp_path, "**요구**: 배포 방식은 CLI 별로 다르다(junction).\n")
    assert len(got) == 1 and "요구" in got[0], got


def test_수단이_없는_요구는_통과한다(tmp_path: Path) -> None:
    assert _run(tmp_path, "**요구**: 남의 전역 설정을 파괴하지 않는다.\n") == []


def test_파일이_없으면_조용하다(tmp_path: Path) -> None:
    """그 규격 문서가 없는 저장소가 있다 — 침묵이 맞다."""
    (tmp_path / "documents").mkdir(parents=True, exist_ok=True)
    assert C.check_spec_examples(tmp_path) == []


def test_판정기를_빌려_쓴다(tmp_path: Path) -> None:
    """🔴 «두 벌» 이 아님을 잰다 — 빌린 판정기를 바꾸면 이 검사도 따라 바뀐다."""
    import surface_candidates as S
    orig = S._y2_bad
    try:
        S._y2_bad = lambda v: True          # 판정기를 통째로 뒤집는다
        got = _run(tmp_path, "**검증**: 2회 연속 실행 시 2회차 변경 0건.\n")
        assert len(got) == 1, "판정기를 빌리지 않고 자기 로직을 갖고 있다"
    finally:
        S._y2_bad = orig


def test_줄_번호가_그_예시를_가리킨다(tmp_path: Path) -> None:
    d = tmp_path / "documents" / "documentation_system"
    d.mkdir(parents=True, exist_ok=True)
    body = "머리\n\n**검증**: `IT-03`.\n"
    (d / "templates.md").write_text(HEAD + body, encoding="utf-8")
    f = C.check_spec_examples(tmp_path)[0]
    assert f.line == (HEAD + body).splitlines().index("**검증**: `IT-03`.") + 1
