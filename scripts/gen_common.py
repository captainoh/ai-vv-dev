#!/usr/bin/env python
"""생성기 공용 — 생성물의 갱신일을 «다시 쓰는 그 실행 안에서» 함께 쓴다.

설계: `SDD` §3.25<!--r148718067014--> (`DD-DS-28`) · 요구: `SR-127`
  documents/SDD/040_SDD_documentation_system.md

왜 공통인가
  생성기마다 따로 구현하면 「내용이 바뀌었나」 판정이 여러 벌이 되어
  한 벌만 틀려도 그 생성물이 조용히 낡는다.

왜 «updated 를 빼고» 비교하나
  🔴 매 실행 날짜를 찍으면 원본을 안 고쳐도 파일이 바뀌어 변경 계약이 매번 운다.
     그래서 비교는 그 줄을 뺀 나머지로 하고, 다를 때만 날짜를 새로 박는다.
     그 결과 「내용이 같으면 바이트까지 같다」가 선다(`SR-127` 의 검증 둘째 줄).

대상이 아닌 것
  🔴 «파일로 저장되지 않는» 산출물 — `gen_surface_prompt` 는 표준출력으로 낸다.
     저장되지 않는 것에는 가리킬 몸이 없다(`SDD` §3.25<!--r148718067014-->).
  frontmatter 가 «없는» 파일 — 쓸 칸이 없으므로 내용만 쓰고 지나간다.
     그것이 결함인지는 `검사 F1` 이 따로 본다.
"""
from __future__ import annotations

import datetime as _dt
import re
from pathlib import Path

__all__ = ["same_ignoring_updated", "stamp_updated", "write_generated"]

# frontmatter 의 `updated:` 한 줄. 맨 앞 구역에만 있다.
_UPDATED = re.compile(r"^updated:[^\n]*$", re.MULTILINE)


def _strip_updated(text: str) -> str:
    """비교용 정규화 — `updated:` 줄의 «값» 을 지운다.

    줄 자체를 지우지 않는 것은 «그 줄이 있었나» 도 차이이기 때문이다.
    """
    return _UPDATED.sub("updated:", text, count=1)


def same_ignoring_updated(old: str, new: str) -> bool:
    """갱신일을 빼고 같은가 — 생성기의 「이미 최신」 판정이 쓴다."""
    return _strip_updated(old) == _strip_updated(new)


def stamp_updated(text: str, today: str | None = None) -> str:
    """frontmatter 의 `updated:` 를 그 실행일로 바꾼다.

    🔴 날짜를 «내용에서» 읽지 않는다 — 생성물마다 날짜가 있기도 없기도 하다.
       생성기가 아는 사실은 「내가 방금 다시 썼다」 하나다(`SDD` §3.25<!--r148718067014-->).
    frontmatter 가 없거나 그 줄이 없으면 **그대로 돌려준다.**
    """
    day = today or _dt.date.today().isoformat()
    return _UPDATED.sub(f"updated: {day}", text, count=1)


def write_generated(path: Path, new: str, *, today: str | None = None) -> None:
    """생성물을 쓴다 — 갱신일을 함께 박는다.

    🔴 `write_bytes` 다 — `write_text` 는 Windows 에서 LF 를 CRLF 로 바꾼다.
    🔴 부르는 쪽이 «달라졌을 때만» 부른다. 이 함수는 판정하지 않는다.
    """
    path.write_bytes(stamp_updated(new, today).encode("utf-8"))
