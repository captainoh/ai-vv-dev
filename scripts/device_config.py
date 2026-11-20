"""장치 설정을 «어느 루트에서» 읽나 — 흡수한 module 루트의 물려받기 ([DD-RM-77]<!--r170893669089--> · SR-204).

장치 설정(`.surface_check.json`)은 장치마다 값이 달라 커밋하지 않는 git 밖 파일이다.
흡수한 module 루트에 그 파일이 없으면 위로 올라가 품은 저장소의 문서 루트에서 찾는다 —
git 최상위를 넘지 않는다.

🔴 찾는 함수는 이 모듈 «하나» 다 — 턴 끝 hook · 손으로 부른 표면 검사기 · `검사 D35` 가 함께 쓴다.
   셋이 따로 찾으면 hook 은 물려받는데 `D35` 는 «빠졌다» 로 우는 갈림이 생긴다.
🔴 git 최상위에서 멈춘다 — module 을 단독 저장소로 연 자리는 그 루트가 곧 최상위라 제 설정을 쓴다.
   git 저장소가 아니면 물려받지 않는다(작업공간의 다른 저장소 설정을 잘못 집지 않는다).
🔴 `.doccheck.json` 은 여기서 찾지 않는다 — 저장소의 성질(임계값 · 따라온 판)이라 물려받으면
   module 루트의 판이 품은 저장소의 판으로 덮인다.

표준 라이브러리만 쓴다 — hook 이 가져다 쓴다.
"""
from __future__ import annotations

import json
from pathlib import Path

SURFACE_CONFIG = ".surface_check.json"
DOCS_DIR = "documents"


def _git_top(root: Path) -> Path | None:
    """`root` 와 그 위에서 처음 만나는 `.git`(폴더든 worktree 의 파일이든)을 가진 폴더 — 없으면 None."""
    for p in [root, *root.parents]:
        if (p / ".git").exists():
            return p
    return None


def containing_root(root: Path) -> Path | None:
    """`root` 를 품은 저장소의 문서 루트 — `root` 가 git 최상위이거나 git 밖이면 None.

    `root` 바로 위부터 올라가 `documents/` 를 가진 첫 폴더다. git 최상위를 넘지 않는다.
    """
    root = Path(root).resolve()
    top = _git_top(root)
    if top is None or top == root:
        return None
    for p in root.parents:
        if (p / DOCS_DIR).is_dir():
            return p
        if p == top:
            break
    return None


def find(root: Path, name: str = SURFACE_CONFIG) -> Path | None:
    """그 루트의 장치 설정 파일 — 없으면 품은 저장소의 것 · 둘 다 없으면 None."""
    root = Path(root)
    own = root / name
    if own.is_file():
        return own
    up = containing_root(root)
    if up is not None and (up / name).is_file():
        return up / name
    return None


def read_key(root: Path, key: str, name: str = SURFACE_CONFIG) -> str | None:
    """장치 설정의 열쇠 하나 — 파일이 없거나 깨졌거나 값이 비면 None.

    찾는 길은 `find` 하나다 — 표시 언어의 개인 덮어쓰기(DD-RM-88)가 이것을 부른다.
    """
    path = find(root, name)
    if path is None:
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    value = data.get(key) if isinstance(data, dict) else None
    return value.strip() if isinstance(value, str) and value.strip() else None


def both(root: Path, name: str = SURFACE_CONFIG) -> tuple[Path, Path] | None:
    """module 루트와 품은 저장소에 «둘 다» 있으면 (자기 것, 품은 쪽 것) — `검사 D66` 의 재료."""
    root = Path(root)
    own = root / name
    up = containing_root(root)
    if up is None or not own.is_file() or not (up / name).is_file():
        return None
    return own, up / name
