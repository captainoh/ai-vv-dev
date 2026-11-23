"""표시 언어를 고르고 알림 문장을 꺼낸다 — 알림을 내는 모든 자리가 쓰는 바탕.

설계: documents/SDD/020_SDD_rule_monitoring/260_display_language.md §26.1<!--r640568254027--> · §26.2<!--r100471352443--> (DD-RM-88 · DD-RM-89)

🔴 고르는 함수는 이 모듈의 `resolve` «하나» 다 — hook · 검사 · 생성기 · 장부 · hook 어댑터가 함께 부른다.
   자리마다 따로 고르면 한 장치에서 출력마다 언어가 갈린다.
🔴 차례: 개인 덮어쓰기(장치 설정 `.surface_check.json` 의 `display_language` · git 밖)
         → project 설정(`.doccheck.json` 의 `display_language`)
         → 문서 본문 언어(`.doccheck.json` 의 `doc_language`)
         → 한국어. 설정이 없는 저장소의 알림은 그대로 남는다.
🔴 사전이 없는 값은 «없는 값» 으로 보고 다음 차례로 넘기며, 그 사실을 한 번 알린다.
🔴 문장은 언어별 사전(`messages/<언어>.json`)에서 «이름» 으로 꺼낸다 — 출력하는 자리에서 이어 붙여 만들지 않는다.
   사전에 없는 이름은 이름 자체를 낸다 — 알림이 비어 나오지 않게.

표준 라이브러리만 쓴다 — hook 이 가져다 쓴다.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import device_config
import struct_words  # 구조 낱말 자리표시를 문서 언어 낱말로 채운다(DD-RM-92)

DEFAULT_LANGUAGE = "ko"
PROJECT_CONFIG = ".doccheck.json"
DISPLAY_KEY = "display_language"
BODY_KEY = "doc_language"
CATALOG_DIR = Path(__file__).resolve().parent / "messages"

_books: dict[str, dict[str, str]] = {}
_noticed: set[tuple[str, str]] = set()


def use_catalog_dir(folder: Path) -> None:
    """사전 자리를 바꾼다 — 시험이 시험용 언어를 더해 볼 때만 쓴다."""
    global CATALOG_DIR
    CATALOG_DIR = Path(folder)
    _books.clear()


def reset_notices() -> None:
    """«한 번 알림» 기억을 지운다 — 시험이 쓴다."""
    _noticed.clear()


def available() -> list[str]:
    """사전이 있는 언어 — 사전 파일 이름이 곧 언어 표기다."""
    if not CATALOG_DIR.is_dir():
        return [DEFAULT_LANGUAGE]
    return sorted(p.stem for p in CATALOG_DIR.glob("*.json"))


def catalog(lang: str) -> dict[str, str]:
    """그 언어의 사전 — 읽지 못하면 빈 사전."""
    if lang not in _books:
        try:
            data = json.loads((CATALOG_DIR / f"{lang}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        _books[lang] = data if isinstance(data, dict) else {}
    return _books[lang]


# 구조 낱말 자리표시 — `{@<중립 이름>}` (DD-RM-92 · 3-3 물음 1 가)
#   🔴 다른 자리표시(`{name}`)보다 «먼저» 채운다 — 채운 낱말에는 중괄호가 없어 뒤의 채우기와 부딪히지 않는다.
#   🔴 표에 없는 이름은 그대로 둔다 — 사전 대조 시험이 짚는다(DD-RM-90).
STRUCT_SLOT = re.compile(r"\{@([a-z_]+(?:\.[a-z_]+)+)\}")


def fill_struct(text: str, doc_lang: str | None) -> str:
    """문장 안의 구조 낱말 자리표시를 그 문서 언어 표의 «쓰는 낱말» 로 바꾼다 — 고를 수 없는 언어면 한국어 낱말."""
    def one(m: re.Match) -> str:
        try:
            return struct_words.written(m.group(1), doc_lang or struct_words.BASE_LANGUAGE)
        except KeyError:
            return m.group(0)
    return STRUCT_SLOT.sub(one, text) if "{@" in text else text


class _Keep(dict):
    """넘기지 않은 자리표시는 그대로 둔다 — 값이 빠졌다는 것이 보이게."""

    def __missing__(self, key: str) -> str:
        return "{" + key + "}"


def message(name: str, lang: str, /, *, doc_lang: str | None = None, **values: object) -> str:
    """알림 이름으로 그 언어의 문장을 꺼내 자리표시를 채운다.

    그 언어에 사전이 없으면 한국어 사전을 쓰고, 이름이 없으면 이름 자체를 낸다.
    구조 낱말 자리표시는 `doc_lang`(없으면 묶인 문서 언어 · 그것도 없으면 한국어)의 낱말로 먼저 채운다(DD-RM-92).
    """
    book = catalog(lang) if lang in available() else catalog(DEFAULT_LANGUAGE)
    text = book.get(name)
    if text is None:
        return name
    text = fill_struct(text, doc_lang if doc_lang is not None else _doc_bound)
    try:
        return text.format_map(_Keep({k: str(v) for k, v in values.items()}))
    except (ValueError, IndexError):
        return text


def _read(path: Path | None, key: str) -> str | None:
    if path is None or not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    value = data.get(key) if isinstance(data, dict) else None
    return value.strip() if isinstance(value, str) and value.strip() else None


def resolve(root: Path) -> str:
    """그 루트에서 쓸 표시 언어 — 처음 값이 있고 사전이 있는 차례를 쓴다."""
    root = Path(root)
    project = root / PROJECT_CONFIG
    candidates = [
        device_config.read_key(root, DISPLAY_KEY),
        _read(project, DISPLAY_KEY),
        _read(project, BODY_KEY),
    ]
    langs = available()
    unknown: list[str] = []
    chosen = DEFAULT_LANGUAGE
    for value in candidates:
        if not value:
            continue
        if value in langs:
            chosen = value
            break
        unknown.append(value)
    for value in unknown:
        key = (str(root.resolve()), value)
        if key in _noticed:
            continue
        _noticed.add(key)
        print(message("display_language.unknown_language", chosen,
                      value=value, available=", ".join(langs)), file=sys.stderr)
    return chosen


def say(name: str, root: Path, /, **values: object) -> str:
    """그 루트의 표시 언어로 알림 문장을 꺼낸다 — 출력하는 자리가 부른다."""
    return message(name, resolve(root), doc_lang=struct_words.doc_language(Path(root)), **values)


# ── 도구가 한 번 고르고 여러 번 꺼낸다 ──────────────────────────────────────
# 🔴 도구의 `main` 이 루트를 받은 «직후» `bind(root)` 를 한 번 부른다 — 그 뒤 `t(name, ...)` 은 그 언어로 꺼낸다.
#    고르는 함수는 여전히 `resolve` 하나다(DD-RM-88) — 여기는 그 답을 기억해 둘 뿐이다.
#    `bind` 를 부르지 않은 채(시험이 함수를 바로 부를 때) `t` 를 부르면 지금 폴더로 한 번 고른다.
_bound: str | None = None
_doc_bound: str | None = None   # 그 루트의 문서 언어 — 구조 낱말 자리표시를 채울 때만 쓴다(DD-RM-92)


def bind(root: Path) -> str:
    """그 루트의 표시 언어를 골라 기억한다 — 고른 언어를 돌려준다. 문서 언어도 함께 기억한다(둘은 다른 축이다)."""
    global _bound, _doc_bound
    _bound = resolve(root)
    _doc_bound = struct_words.doc_language(Path(root))
    return _bound


def bind_from_argv(argv: list[str] | None = None, flags: tuple[str, ...] = ("--root",)) -> str:
    """도움말(`--help`)을 만들기 «전» 에 언어를 묶는다 — 인자에서 루트만 먼저 읽는다.

    `argparse` 는 도움말 문장을 인자를 읽기 «전» 에 받는다. 그래서 `bind(root)` 를 기다리면
    도움말만 지금 폴더의 언어로 나온다. 고르는 함수는 여전히 `resolve` 하나다(DD-RM-88) —
    여기는 그 앞에서 루트를 찾을 뿐이다. 루트 인자가 없으면 지금 폴더.
    """
    args = list(sys.argv[1:] if argv is None else argv)
    root: str | None = None
    for i, arg in enumerate(args):
        for flag in flags:
            if arg == flag and i + 1 < len(args):
                root = args[i + 1]
            elif arg.startswith(flag + "="):
                root = arg.split("=", 1)[1]
    return bind(Path(root) if root else Path.cwd())


def unbind() -> None:
    """기억한 언어를 지운다 — 시험이 쓴다."""
    global _bound, _doc_bound
    _bound = None
    _doc_bound = None


def t(name: str, /, **values: object) -> str:
    """기억한 표시 언어로 알림 문장을 꺼낸다 — 출력하는 자리가 부른다."""
    lang = _bound if _bound is not None else bind(Path.cwd())
    return message(name, lang, **values)
