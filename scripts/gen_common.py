#!/usr/bin/env python
"""생성기 공용 — 생성물의 갱신일을 «다시 쓰는 그 실행 안에서» 함께 쓰고,
다시 써도 «자기가 만들지 않은 머리» 를 이어받는다.

설계: `SDD` §3.25<!--r148718067014--> (`DD-DS-28`) · 요구: `SR-127`
      `SDD` §3.26<!--r149924754519--> (`DD-DS-29`) · 요구: `SR-130`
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

__all__ = ["same_ignoring_updated", "stamp_updated", "write_generated",
           "inherited_frontmatter"]

# frontmatter 의 `updated:` 한 줄. 맨 앞 구역에만 있다.
# 🔴 `\r` 를 값에 넣지 않는다 (2026-10-10 · Q-295) — `[^\n]*` 는 CRLF 줄의 `\r` 까지 먹어
#    갈아 끼운 그 한 줄만 LF 가 됐다. 생성기가 처음부터 쓴 LF 파일만 다룰 때는 안 드러났고,
#    사람이 쓴 진입점(`module_task.md` · 작업 트리 CRLF)을 다루며 드러났다.
_UPDATED = re.compile(r"^updated:[^\r\n]*", re.MULTILINE)
# 맨 앞 `---` 두 줄 사이 — 머리말 구역.
_FM_BLOCK = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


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


def inherited_frontmatter(path: Path,
                          keys: tuple[str, ...] = ("tag", "status")) -> dict[str, str]:
    """옛 파일 머리말에서 «생성기가 만들지 않는 값» 을 읽는다. 읽기만 한다.

    🔴 틀로 머리말부터 다시 짓는 생성기가 부른다(`SDD` §3.26<!--r149924754519-->).
       `tag:` 는 한 번 심으면 바꾸지 않는 값이라, 버리면 닻 심기가 새 번호를 심어
       그 파일을 가리키던 참조가 전부 끊긴다(2026-09-27 `triangle_game` 실사고).
    파일이 없거나 머리말이 없으면 빈 dict — 처음 만들 때는 닻 심기가 심는다.
    값이 빈 열쇠는 넣지 않는다 — 부르는 쪽은 그 줄을 안 쓴다(빈 `tag:` 는 심을 자리를 막는다).
    """
    if not path.is_file():
        return {}
    text = path.read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")
    m = _FM_BLOCK.match(text)
    if not m:
        return {}
    out: dict[str, str] = {}
    for line in m.group(1).splitlines():
        k, sep, v = line.partition(":")
        if sep and k.strip() in keys and v.strip():
            out[k.strip()] = v.strip()
    return out
