# -*- coding: utf-8 -*-
"""흡수한 module 의 작업을 품은 상위 저장소에서도 찾는다 — `검사 W16` · `hook H11` 의 공용 함수([DD-RM-106]<!--r830442507092-->).

🔴 표준 라이브러리만 쓴다 — Stop hook 이 턴마다 부른다([DD-RM-55]<!--r988452663054-->). git 도 부르지 않는다.
🔴 «흡수 상태» 에서만 쓴다 — 흡수가 없는 저장소에서 두 판정은 제 맞추기를 그대로 쓴다(2026-12-15 범위 결정).
   `검사 W4` 는 예외다 — 자리 거두기를 모든 저장소에서 쓰고 module 판정만 여기서 받는다([DD-RM-14]<!--r566646774720-->).
   흡수 상태는 둘이다: (1) 판정 루트에 품은 상위가 있다 · (2) 판정 루트가 흡수한 module 을 품고,
   판정할 단위가 그 module 안에 있거나 맞댈 링크가 그 module 안으로 풀린다.

경로를 견주는 차례(설계 «경로는 꼴 하나로 견준다»):
  1. 링크는 그 링크가 적힌 파일의 폴더 기준으로 이어 붙이고 `..` 를 접는다(`os.path.normpath` — `검사 W11` 의 풀이와 같다).
     절대경로 링크는 그대로 둔다. 지름길(«문서 폴더 밖으로 나가나»)은 이 1단계 글자만으로 가린다.
  2. 견줄 때만 실경로(심볼릭 링크를 푼 것)로 바꾸고, 대소문자를 구별하지 않는 파일 시스템(Windows · macOS)에서는 접는다.

module 을 알아보는 꼴은 문서 루트 찾기(`check_docs.find_doc_roots`)를 따른다 — 판정 루트 아래 · 그 루트의 문서 폴더 밖에서
`documents/` 를 가진 가장 얕은 폴더 · `fixtures` 마디 아래는 거른다. 다만 여기서는 git 을 부르지 않고 «그 경로의 마디» 만 본다 —
그래서 git 이 모르는 폴더도 module 로 볼 수 있다. 둘이 어긋나면 더 엄격한 쪽(module 로 보고 자리로 맞대는 쪽)이 이 함수다.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

DOCS = "documents"
TASK = "Project_Task.md"
FIXTURE = "fixtures"

# 🔴 `hook H11` 이 경위 링크를 읽는 꼴과 같다 — `](….md)` · `#절` 은 떼고 받는다. 폴더 링크 · `<…>` 꼴은 받지 않는다(설계 «미정»).
MD_LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")

_FOLD = sys.platform in ("win32", "darwin")


def norm(path: str | os.PathLike) -> str:
    """견줄 꼴 하나 — 절대경로 → 실경로 → (Windows · macOS 면) 대소문자 접기 · 구분자는 `/`."""
    s = os.path.realpath(os.path.abspath(os.fspath(path))).replace("\\", "/")
    return s.lower() if _FOLD else s


def inside(path: str, folder: str) -> bool:
    """`norm` 꼴 둘 — path 가 folder 와 같거나 그 안에 드나."""
    return path == folder or path.startswith(folder.rstrip("/") + "/")


def enclosing_task_root(root: str | os.PathLike) -> Path | None:
    """판정 루트를 품은 상위 문서 루트 — 같은 git 작업 트리 안에서 `documents/Project_Task.md` 를 가진 «가장 바깥» 조상.

    🔴 판정 루트 자신은 들지 않는다 · 판정 루트 자신에 `.git`(폴더 · 파일)이 있으면 없다(홀로 선 저장소 · 떼어 낸 작업 폴더).
    🔴 올라가는 길은 `.git` 이 있는 첫 조상에서 멈추고 그 조상도 든다 · `.git` 을 못 찾으면 없다(작업공간 위로 넘지 않는다).
    🔴 판정 루트가 `fixtures` 마디 아래(시험 표본)면 없다.
    """
    r = Path(os.path.abspath(os.fspath(root)))
    if FIXTURE in r.parts:
        return None
    if (r / ".git").exists():
        return None
    found: Path | None = None
    for cand in r.parents:
        if (cand / DOCS / TASK).is_file():
            found = cand
        if (cand / ".git").exists():
            return found
    return None


def _rel_parts(root: Path, path: str) -> list[str] | None:
    """루트 기준 마디 — 루트 밖이면 None. 글자만 본다(파일 시스템을 묻지 않는다)."""
    a = os.path.normpath(os.path.abspath(path)).replace("\\", "/")
    b = os.path.normpath(os.path.abspath(os.fspath(root))).replace("\\", "/").rstrip("/")
    if _FOLD:
        a_cmp, b_cmp = a.lower(), b.lower()
    else:
        a_cmp, b_cmp = a, b
    if not a_cmp.startswith(b_cmp + "/"):
        return None
    return a[len(b) + 1:].split("/")


def absorbed_module_root(root: str | os.PathLike, path: str) -> Path | None:
    """그 경로를 품은 흡수 module 의 루트 — 루트의 문서 폴더 밖 · 더 아래 첫 `documents` 마디의 부모 · `fixtures` 아래가 아니다.

    🔴 돌려주는 경로는 받은 루트의 글자에 경로의 마디를 그대로 붙인다 — 대소문자를 접는 것은 «안에 드나» 판정뿐이다.
    🔴 그 module 에 진입점이 있는지는 묻지 않는다 — 진입점은 검사마다 «그 검사가 읽는 파일» 로 가린다([DD-RM-106]<!--r830442507092-->).
    """
    parts = _rel_parts(Path(root), path)
    if not parts or parts[0] == DOCS or DOCS not in parts[1:]:
        return None
    i = parts.index(DOCS, 1)
    if FIXTURE in parts[:i]:
        return None
    return Path(os.fspath(root)).joinpath(*parts[:i])


def in_absorbed_module(root: str | os.PathLike, path: str) -> bool:
    """그 경로가 판정 루트가 품은 흡수 module 안인가 — `absorbed_module_root` 가 있나."""
    return absorbed_module_root(root, path) is not None


def join_link(link: str, src_file: str | os.PathLike) -> str:
    """링크를 적힌 파일 기준으로 잇고 `..` 를 접는다(1단계 — 실경로로 풀지 않는다). 절대경로 링크는 그대로."""
    if os.path.isabs(link):
        return os.path.normpath(link)
    return os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(os.fspath(src_file))), link))


def md_links(text: str) -> list[str]:
    return MD_LINK.findall(text)


def strip_module_links(text: str, src_file: str | os.PathLike, root: str | os.PathLike) -> str:
    """흡수 상태 (2) — module 안으로 풀리는 링크를 글자 맞추기에서 뺀다.

    🔴 지름길: 글자만으로 가린다 — 실경로를 묻지 않는다. 문서 폴더 밖으로 나가지 않는 링크는 module 안일 수 없다.
    """
    if "](" not in text:
        return text

    def _cut(m: re.Match) -> str:
        if in_absorbed_module(root, join_link(m.group(1), src_file)):
            return "]()"
        return m.group(0)

    return MD_LINK.sub(_cut, text)


def resolves_to(link: str, src_file: str | os.PathLike) -> str:
    """링크가 풀리는 자리(`norm` 꼴) — 2단계까지."""
    return norm(join_link(link, src_file))
