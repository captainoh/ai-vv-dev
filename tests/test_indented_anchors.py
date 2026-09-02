# -*- coding: utf-8 -*-
"""들여쓴 제목·표를 읽는 앵커 (2026-09-02 · Q-193 · [SR-32]).

🔴 이 시험이 없으면 «고쳤다» 를 보일 길이 없다 — 네 저장소 실물 지적이 0이라
   실행 전후로 아무 숫자도 안 움직인다. 결함을 «심어» 재는 것이 유일한 증거다.

🔴 가장 중요한 것은 «짝» 시험이다 — 변경이력 구역을 «여는» 앵커만 넓히면
   구역이 다음 제목에서 안 닫혀 뒤 본문이 통째로 검사에서 빠진다.
   그때 지적은 «줄어든다» — 고쳐진 것처럼 보이는 가장 위험한 형태다.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import check_docs as C  # noqa: E402

HEAD = ("---\ntype: {kind}\nupdated: 2026-09-02\nstatus: {st}\n---\n\n"
        "# 탐침\n\n")
TABLE = "| 항목 | 내용 |\n|---|---|\n| 성격 | 시험 |\n"


def _codes(tmp: Path, body: str, kind: str = "reference",
           st: str = "reviewed") -> list[str]:
    d = tmp / "documents"
    d.mkdir(parents=True, exist_ok=True)
    f = d / "a.md"
    f.write_bytes((HEAD.format(kind=kind, st=st) + TABLE + "\n" + body)
                  .encode("utf-8"))
    return [x.code for x in C.run_one(tmp, f)]


def _msgs(tmp: Path, body: str, code: str, kind: str = "reference",
          st: str = "reviewed") -> list[str]:
    d = tmp / "documents"
    d.mkdir(parents=True, exist_ok=True)
    f = d / "a.md"
    f.write_bytes((HEAD.format(kind=kind, st=st) + TABLE + "\n" + body)
                  .encode("utf-8"))
    return [x.message for x in C.run_one(tmp, f) if x.code == code]


WIDE = ("  | 가 | 나 | 다 | 라 | 마 | 바 |\n"
        "  |---|---|---|---|---|---|\n"
        "  | 1 | 2 | 3 | 4 | 5 | 6 |\n")
LOG = "  ## 변경이력\n\n- **2026-09-02** — 무엇\n"
GLOSS = "  ## 용어 요약표\n\n| 용어 | 뜻 |\n|---|---|\n| 가 | 나 |\n"


def test_들여쓴_넓은_표를_열_수_검사가_본다(tmp_path: Path) -> None:
    assert "W7" in _codes(tmp_path, WIDE + LOG + GLOSS)


def test_들여쓴_변경이력을_구역으로_본다(tmp_path: Path) -> None:
    got = _msgs(tmp_path, LOG + GLOSS, "W14")
    assert not [m for m in got if "변경이력" in m]


def test_들여쓴_용어_요약표도_구역이다(tmp_path: Path) -> None:
    """🔴 `type` 을 골라야 문다 — `reference` 는 요약표를 요구하지 않아 헛돈다."""
    got = _msgs(tmp_path, LOG + GLOSS, "W14", kind="work_plan", st="draft")
    assert not [m for m in got if "용어" in m]


def test_들여쓴_자기_절은_지칭어_예외다(tmp_path: Path) -> None:
    body = "  ## 3. 어떤 절\n\n본문에서 §3 을 가리킨다\n\n" + LOG + GLOSS
    assert "R1" not in _codes(tmp_path, body)


def test_구역이_다음_제목에서_닫힌다(tmp_path: Path) -> None:
    """🔴 짝 시험 — 여는 앵커만 넓히면 여기서 R1 이 «사라진다»."""
    body = (LOG + "\n  ## 뒤에 오는 절\n\n여기서 W2 를 표지 없이 쓴다.\n\n" + GLOSS)
    assert "R1" in _codes(tmp_path, body)


def test_공백_넷이면_코드_블록이라_구역이_아니다(tmp_path: Path) -> None:
    body = "    ## 변경이력\n\n- **2026-09-02** — 무엇\n\n" + GLOSS
    got = _msgs(tmp_path, body, "W14")
    assert [m for m in got if "변경이력" in m]
