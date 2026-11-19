# -*- coding: utf-8 -*-
"""문서 목록에서 비밀 등급 폴더를 뺀다 — 공용 함수.

설계: documents/SDD/020_SDD_rule_monitoring/230_secret_grades.md §23.1<!--r718766043922--> (DD-RM-61)
폴더와 정책 문서의 꼴: documents/SDD/040_SDD_documentation_system/035_secret_grades.md (DD-DS-31 · DD-DS-32)

비밀 등급 폴더는 문서 루트 아래 `secret/<등급>/` 이다 — `secret/` 바로 아래 «폴더» 하나가 등급 하나다.
`secret/` 바로 아래 «파일»(정책 문서)은 공개다.

🔴 자리마다 따로 거르지 않는다 — 문서 루트를 훑는 자리가 이 모듈을 지난다.
   하나를 빠뜨리면 그 생성물만 비밀을 세고, 그 생성물은 커밋되어 공개본에 실린다.
🔴 등급 이름을 정책에서 찾지 않는다 — `secret/` 아래 폴더는 정책에 없어도 전부 뺀다(틀리면 덜 퍼지는 쪽).
🔴 표준 라이브러리만 쓴다 — `check_docs.py` 는 생성기 전용 `gen_common` 을 가져오지 않는다.
"""
from __future__ import annotations

import os
import re
from pathlib import Path, PurePath, PurePosixPath
from typing import NamedTuple

from struct_words import strip_gloss

SECRET_DIR = "secret"
POLICY_NAME = "policy.md"


class Grade(NamedTuple):
    """등급 하나의 동작 — `commit` 은 못 읽으면 None(무시 규칙이 정한다), `export` 는 못 읽으면 거짓."""
    commit: bool | None
    export: bool


# 표에 없거나 못 읽은 등급은 내보내지 않는다 — 막는 것은 호출부다(`export_public.py` 의 `policy.get(g)`).
# 기본값 상수는 두지 않는다 — 아무도 쓰지 않아 «여기서 막는다» 로 잘못 읽혔다(Q-483 `C72` · 2026-11-19).

_ROW = re.compile(r"^\|\s*`([^`|]+)`\s*\|([^|]*)\|([^|]*)\|")
_COMMIT = {"커밋": True, "커밋 안 함": False}
_EXPORT = {"내보냄": True, "안 냄": False}
_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
# 링크 하나 — 뒤에 붙은 숨은 열쇠까지 한 구간이다
_LINK = re.compile(r"\[[^\[\]\n]*\]\(([^)\s]+)\)(?:<!--r\d{12,}-->)?")


def _parts(rel: str | PurePath) -> tuple[str, ...]:
    return PurePosixPath(str(rel).replace("\\", "/")).parts


def is_secret(rel: str | PurePath, *, is_dir: bool = False) -> bool:
    """문서 루트 기준 상대경로가 `secret/<등급>/…` 이면 참.

    `is_dir` 이면 등급 폴더 «자체»(`secret/level_1`)도 참이다 — 폴더를 훑는 검사가 쓴다.
    """
    parts = _parts(rel)
    if not parts or parts[0] != SECRET_DIR:
        return False
    return len(parts) >= 3 or (is_dir and len(parts) == 2)


def iter_docs(docs_root: Path, pattern: str = "*.md") -> list[Path]:
    """`docs_root.rglob(pattern)` 에서 비밀 등급 폴더 아래를 뺀 정렬 목록 — 폴더도 거른다."""
    out = []
    for p in docs_root.rglob(pattern):
        parts = p.relative_to(docs_root).parts
        if parts and parts[0] == SECRET_DIR and len(parts) >= 2:
            if len(parts) >= 3 or p.is_dir():
                continue
        out.append(p)
    return sorted(out)


def read_policy(docs_root: Path) -> dict[str, Grade]:
    """`secret/policy.md` 의 표를 읽어 등급 → 동작. 정책 문서가 없으면 빈 표다.

    칸의 낱말은 병기를 떼고 읽는다 — `커밋 (commit)` 도 `커밋` 이다.
    """
    p = docs_root / SECRET_DIR / POLICY_NAME
    try:
        text = p.read_bytes().decode("utf-8")
    except OSError:
        return {}
    out: dict[str, Grade] = {}
    for line in text.splitlines():
        m = _ROW.match(line.strip())
        if not m:
            continue
        commit = _COMMIT.get(strip_gloss(m.group(2).strip()))
        export = _EXPORT.get(strip_gloss(m.group(3).strip()), False)
        out[m.group(1).strip()] = Grade(commit=commit, export=export)
    return out


def secret_link_target(href: str, here: Path, docs_root: Path) -> str | None:
    """링크 목적지가 `secret/<등급>/` 을 지나면 문서 루트 기준 경로, 아니면 None.

    `here` 는 링크가 든 파일의 경로다 — 문서 루트 밖(`skills/`)이어도 된다.
    🔴 경로 «글자» 로 견주지 않는다 — `../../documents/secret/…` 는 문서 루트 기준 글자로는 루트 밖이다.
       파일 시스템을 묻지도 않는다(`resolve` 는 junction 을 따라가 루트 밖으로 나간다) — 절대경로를 정규화해 견준다.
    주소(`scheme:`) · 루트 기준(`/`) · 문서 루트 밖은 None.
    """
    target = href.split("#", 1)[0].split("?", 1)[0].strip()
    if not target or _SCHEME.match(target) or target.startswith("/"):
        return None
    dest = os.path.normpath(os.path.join(os.path.abspath(Path(here).parent), target))
    try:
        rel = Path(dest).relative_to(os.path.abspath(docs_root)).as_posix()
    except ValueError:
        return None
    return rel if is_secret(rel) else None


def secret_link_spans(line: str, here: Path, docs_root: Path) -> list[tuple[int, int]]:
    """줄 안의 비밀 참조 구간 — 링크와 뒤에 붙은 열쇠까지 ([DD-TT-13]<!--r131723856081-->).

    Tag 도구가 «맞추지 않을» 자리다 — 가려 두면 어느 갈래도 손대지 못한다.
    """
    return [(m.start(), m.end()) for m in _LINK.finditer(line)
            if secret_link_target(m.group(1), here, docs_root)]
