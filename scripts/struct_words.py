# -*- coding: utf-8 -*-
"""구조 낱말 뒤의 병기를 떼고 견준다 — 공용 함수.

설계: documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.1<!--r371928992937--> (DD-RM-59)

구조 낱말은 검사기와 생성기가 «낱말 그대로» 찾는 말이다 — 구역 제목 · 머리글 표 열쇠 · 대기열 절 이름.
병기는 그 뒤에 다른 언어를 괄호로 덧붙인 꼴이다 — `변경이력(Change History)` · `진입점 (Entry Point)`.

🔴 자리마다 정규식을 따로 고치지 않는다 — 낱말을 찾는 자리가 이 모듈을 지난다.
   구역 제목은 «여기서 절이 끝난다» 는 경계 표지로도 쓰여, 한 자리만 빠져도 다른 검사가 엉뚱한 절에서 운다.
🔴 표준 라이브러리만 쓴다 — `check_docs.py` 는 생성기 전용 `gen_common` 을 가져오지 않는다.
"""
from __future__ import annotations

import re

# 끝의 괄호 한 묶음 — 병기의 꼴이다. 정규식 조각으로도 쓴다(굵은 글씨 «안» 처럼 $ 로 끝나지 않는 자리).
GLOSS = r"(?:\s*\([^()]*\))?"
_TAIL = re.compile(r"\s*\([^()]*\)\s*$")


def strip_gloss(text: str) -> str:
    """끝의 괄호 병기를 한 번 뗀다 — 떼고 남은 것이 비면 원문 그대로."""
    m = _TAIL.search(text)
    if not m:
        return text
    head = text[:m.start()]
    return head if head.strip() else text


def heading_re(word: str, level: int) -> str:
    """번호와 병기를 모두 받는 제목 정규식 — `## 3. 완료 (Done)` 도 `## 완료` 로 본다."""
    return rf"^#{{{level}}}\s*(?:\d+\.\s*)?{re.escape(word)}{GLOSS}\s*$"


# ── 구조 낱말표 — 중립 이름 → 언어마다의 낱말 (DD-RM-91 · documents/SDD/020_SDD_rule_monitoring/220_structural_words.md §22.5<!--r358318052856-->) ──
#   🔴 낱말은 표가 갖는다 — 자리마다 낱말을 박지 않고 이름으로 고른다.
#   🔴 받는 낱말 = 그 문서 루트의 문서 언어 낱말 + 한국어 낱말(+ 병기는 GLOSS 가 받는다).
#      한국어로 써 온 project 가 언어를 바꿔도 옛 문서가 지적을 받지 않아야 한다.
#   🔴 표의 값이 목록이면 첫째가 «쓰는 낱말» 이고 나머지는 받기만 하는 옛 꼴이다.
#   🔴 빈칸이 있는 언어는 고를 수 없는 언어로 본다 — 한국어 낱말만 받는다.
import json  # noqa: E402
from pathlib import Path  # noqa: E402

VOCAB_DIR = Path(__file__).resolve().parent / "struct_vocab"
BASE_LANGUAGE = "ko"
PROJECT_CONFIG = ".doccheck.json"
LANGUAGE_KEY = "doc_language"

_vocab_dir = VOCAB_DIR
_tables: dict[str, dict[str, list[str]]] = {}
_bound = BASE_LANGUAGE


def use_vocab_dir(folder: Path) -> None:
    """표 폴더를 바꾼다 — 시험이 쓴다."""
    global _vocab_dir
    _vocab_dir = Path(folder)
    _tables.clear()


def table(lang: str) -> dict[str, list[str]]:
    """그 언어의 표 — 이름 → 낱말 목록(첫째가 쓰는 낱말). 없거나 깨졌으면 빈 dict."""
    if lang not in _tables:
        out: dict[str, list[str]] = {}
        try:
            raw = json.loads((_vocab_dir / f"{lang}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            raw = {}
        if isinstance(raw, dict):
            for name, value in raw.items():
                words = [value] if isinstance(value, str) else value if isinstance(value, list) else []
                words = [w.strip() for w in words if isinstance(w, str) and w.strip()]
                if words:
                    out[name] = words
        _tables[lang] = out
    return _tables[lang]


def available() -> list[str]:
    """고를 수 있는 언어 — 표가 있고 한국어 표와 이름 집합이 같은 언어."""
    base = set(table(BASE_LANGUAGE))
    langs = sorted(p.stem for p in _vocab_dir.glob("*.json")) if _vocab_dir.is_dir() else []
    return [lg for lg in langs if set(table(lg)) == base]


def doc_language(root: Path) -> str:
    """그 루트의 문서 언어 — `<root>/.doccheck.json` 의 `doc_language` · 없으면 한국어."""
    try:
        data = json.loads((Path(root) / PROJECT_CONFIG).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return BASE_LANGUAGE
    value = data.get(LANGUAGE_KEY) if isinstance(data, dict) else None
    return value.strip() if isinstance(value, str) and value.strip() else BASE_LANGUAGE


def bind(lang: str) -> str:
    """받을 낱말의 문서 언어를 묶는다 — 고를 수 없는 언어면 한국어. 묶은 언어를 돌려준다."""
    global _bound
    _bound = lang if lang in available() else BASE_LANGUAGE
    return _bound


def bind_root(root: Path) -> str:
    """그 루트의 문서 언어로 묶는다."""
    return bind(doc_language(root))


def bound() -> str:
    """지금 묶인 문서 언어."""
    return _bound


def words(name: str, lang: str | None = None) -> list[str]:
    """그 이름으로 받는 낱말 — 문서 언어 낱말 먼저, 그다음 한국어 낱말. 겹치면 한 번."""
    lang = lang or _bound
    base = table(BASE_LANGUAGE)
    if name not in base:
        raise KeyError(f"구조 낱말표에 없는 이름: {name}")
    out: list[str] = []
    if lang != BASE_LANGUAGE and lang in available():
        out += table(lang)[name]
    out += base[name]
    return list(dict.fromkeys(out))


def written(name: str, lang: str | None = None) -> str:
    """그 이름을 «쓸» 낱말 — 문서 언어 표의 첫째 · 고를 수 없으면 한국어의 첫째."""
    lang = lang or _bound
    use = lang if lang in available() else BASE_LANGUAGE
    return table(use)[name][0] if name in table(use) else table(BASE_LANGUAGE)[name][0]


def alt(*names: str, lang: str | None = None) -> str:
    """이름들의 받는 낱말을 정규식 갈래로 — 낱말 안의 띄어쓰기는 `\\s*` 로 받는다."""
    seen: list[str] = []
    for n in names:
        for w in words(n, lang):
            if w not in seen:
                seen.append(w)
    parts = sorted((r"\s*".join(map(re.escape, w.split())) for w in seen), key=len, reverse=True)
    return "(?:" + "|".join(parts) + ")"


def alt_any(*names: str) -> str:
    """이름들의 낱말을 «고를 수 있는 모든 언어» 에서 모은 정규식 갈래 — 틀린 이름을 짚는 느슨한 자리가 쓴다."""
    seen: list[str] = []
    for lg in available():
        for n in names:
            for w in table(lg).get(n, []):
                if w not in seen:
                    seen.append(w)
    parts = sorted((r"\s*".join(map(re.escape, w.split())) for w in seen), key=len, reverse=True)
    return "(?:" + "|".join(parts) + ")"


def heading_name_re(*names: str, level: int) -> str:
    """이름들의 낱말을 받는 제목 정규식 — 번호 · 병기를 받는다(`heading_re` 의 표 판)."""
    return rf"^#{{{level}}}\s*(?:\d+\.\s*)?{alt(*names)}{GLOSS}\s*$"


# ── 표 머리 갈래 — 다른 표와 같은 낱말을 가진 표 머리 (DD-RM-91 «생성기가 쓰고 다시 찾는 표 머리» · Q-590) ──
#   🔴 «항목» 처럼 여러 표의 열 이름으로 오는 낱말은 열 이름 갈래(`column.*`)에 못 둔다 —
#      그 갈래는 모든 표 머리 행의 같은 낱말을 바꾼다. 그래서 표 하나의 머리를 «행 전체» 로만 맞댄다.
#   🔴 열의 차례는 여기, 낱말은 표가 갖는다 — 언어를 더할 때 이 목록은 그대로다.
TABLE_HEADS: dict[str, tuple[str, ...]] = {
    "traceability_stages": ("stage", "items", "linked", "broken"),
    "traceability_breaks": ("item", "stops_at"),
    "completed_sections": ("range", "period", "items", "file"),
    "module_excerpt": ("date", "item"),
    "phase_index": ("number", "phase", "status"),               # Phase 색인 — 생성기가 다시 찾는다(Q-592)
    "code_map_index": ("unit", "topic", "latest", "earlier", "basis", "changed"),   # 박제 지도 색인(Q-593)
    # 심기만 하는 표 머리 — 진입 문서(DD-RM-91 «심기만 하는 낱말» · Q-592) · 아무 도구도 다시 찾지 않는다
    "queue_running": ("task", "status", "link"),
    "queue_planned": ("number", "purpose", "blocker"),
    "doc_map_find": ("want", "where"),
    "doc_map_ssot": ("info", "source"),
    "declaration_market": ("requirement", "fulfilled_by"),
    "declaration_scenario": ("scenario", "fulfilled_by"),
}


def table_head_cells(name: str, lang: str | None = None) -> list[str]:
    """표 머리 `name` 의 열 이름을 그 언어의 «쓰는 낱말» 로 — 차례는 `TABLE_HEADS`."""
    return [written(f"table_head.{name}.{c}", lang) for c in TABLE_HEADS[name]]


def table_head(name: str, lang: str | None = None) -> str:
    """표 머리 행 한 줄(`| a | b |`) — 구분 행은 쓰는 쪽이 붙인다(정렬이 표마다 다르다)."""
    return "| " + " | ".join(table_head_cells(name, lang)) + " |"


def table_heads(name: str, lang: str | None = None) -> list[str]:
    """다시 찾을 때 받는 표 머리 행 — 문서 언어 꼴 먼저, 그다음 한국어 꼴. 같으면 한 번."""
    return list(dict.fromkeys((table_head(name, lang), table_head(name, BASE_LANGUAGE))))


def _localize_table_head(line: str, lang: str) -> str | None:
    """표 머리 행 «전체» 가 어떤 표 머리 갈래의 한국어 머리와 같으면 그 언어 꼴 — 아니면 None."""
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    for name in TABLE_HEADS:
        if cells == table_head_cells(name, BASE_LANGUAGE):
            return table_head(name, lang)
    return None


_LOC_HEAD = re.compile(r"^(#{1,6}[ \t]+(?:\d+\.[ \t]*)?)(\S.*?)([ \t]*)$")
_LOC_LABEL = re.compile(r"^(\|[ \t]*\*\*)([^*|]+?)(\*\*[ \t]*\|)")
_FENCE = re.compile(r"^[ \t]*(```|~~~)")


def localize(block: str, lang: str | None = None) -> str:
    """한국어 작성예시의 구조 낱말을 그 언어 표의 «쓰는 낱말» 로 바꾼다(DD-DS-30 · 심을 때 고른다).

    🔴 줄 «전체» 가 표의 한국어 낱말인 제목과 머리글 열쇠 칸만 바꾼다 — 문장 안의 낱말은 본문이라 건드리지 않는다.
    🔴 코드 펜스 안은 건드리지 않는다 — 예시다.
    🔴 고를 수 없는 언어(표가 없거나 빈칸)면 그대로 돌려준다 — 한국어로 심는다(SR-228).
    """
    lang = lang or _bound
    if lang == BASE_LANGUAGE or lang not in available():
        return block
    base = table(BASE_LANGUAGE)
    heads = {w: n for n, ws in base.items() if n.startswith("section.") for w in ws}
    labels = {w: n for n, ws in base.items() if n.startswith("label.") for w in ws}
    lines = block.split("\n")
    out: list[str] = []
    fence = False
    for i, line in enumerate(lines):
        if _FENCE.match(line):
            fence = not fence
            out.append(line)
            continue
        if not fence and i and lines[i - 1].strip() == HEAD_TABLE_MARK and line.lstrip().startswith("|"):
            out.append(_localize_head_row(line, base, lang))
            continue
        if (not fence and line.lstrip().startswith("|") and i + 1 < len(lines)
                and _LOC_SEP.match(lines[i + 1].strip())):
            head = _localize_table_head(line, lang)        # 표 머리 갈래 — 행 전체가 맞을 때만(Q-590)
            if head is not None:
                out.append(head)
                continue
        if not fence:
            m = _LOC_HEAD.match(line)
            if m and m.group(2) in heads:
                line = f"{m.group(1)}{written(heads[m.group(2)], lang)}{m.group(3)}"
            else:
                m = _LOC_LABEL.match(line)
                if m and m.group(2).strip() in labels:
                    name = labels[m.group(2).strip()]
                    rest = line[m.end():]
                    if name == "label.excluded":            # 제외 칸의 값 — 정의 밖 낱말(SR-232)
                        for n in _EXCLUSION_VALUES:
                            for w in base.get(n, []):
                                rest = rest.replace(w, written(n, lang))
                    elif name == "label.form":              # 형태 칸의 값 — 먼저 나온 하나만, 뒤의 설명은 본문이다
                        value = first_named(rest, *FORM_VALUES, lang=BASE_LANGUAGE)
                        if value:
                            rest = rest.replace(written(value, BASE_LANGUAGE), written(value, lang), 1)
                    line = f"{m.group(1)}{written(name, lang)}{m.group(3)}{rest}"
            line = _localize_out_of_definition(line, lines[i + 1] if i + 1 < len(lines) else "", base, lang)
        out.append(line)
    return "\n".join(out)


# ── 정의 밖 낱말도 심을 때 고른다 (SR-232 · DD-DS-30 · DD-RM-91) ──────────────────────
#   🔴 자리마다 «꼴» 이 정해져 있다 — 줄 앞 굵은 줄머리 · 표 머리 행의 칸 · 칸 첫머리의 값 · 표지.
#      문장 안의 같은 낱말은 본문이라 건드리지 않는다(구조 낱말과 같은 규율).
_EXCLUSION_VALUES = ("value.exclusion.by_definition", "value.exclusion.by_scope",
                     "value.exclusion.conditional", "value.exclusion.trigger")
FORM_VALUES = ("value.form.chain", "value.form.map")       # 설계 진입점 «형태» 칸의 두 값
_LOC_LINE = re.compile(r"^(>?[ \t]*\*\*)([^*]+?)(\.?\*\*)")
_LOC_SEP = re.compile(r"^\|?[ \t]*:?-{3,}")
_LOC_BLOCKER = (("value.blocker.none", ""), ("value.blocker.blocked", ":"), ("value.blocker.trigger", ":"))


HEAD_TABLE_MARK = "<!--tag:head_table-->"


def _localize_head_row(line: str, base: dict, lang: str) -> str:
    """머리글 표의 머리 줄(«항목 · 내용») — 표지 바로 아래 행만 바꾼다(DD-RM-91 «심기만 하는 낱말»).

    🔴 다른 표의 같은 낱말(«항목» 열 등)은 건드리지 않는다 — 그래서 열 이름 갈래(`column.*`)에 두지 않았다.
    """
    cols = {w: n for n, ws in base.items() if n.startswith("head_table.") for w in ws}
    return "|".join(c.replace(c.strip(), written(cols[c.strip()], lang)) if c.strip() in cols else c
                    for c in line.split("|"))


def _localize_out_of_definition(line: str, nxt: str, base: dict, lang: str) -> str:
    """한 줄의 정의 밖 낱말을 그 언어 표의 «쓰는 낱말» 로 — 줄머리 · 표 머리 열 이름 · 차단 칸 값 · «미정» 표지."""
    m = _LOC_LINE.match(line)
    if m:
        for n, ws in base.items():
            if n.startswith(("line.", "marker.")) and m.group(2).strip() in ws:
                return f"{m.group(1)}{written(n, lang)}{m.group(3)}{line[m.end():]}"
    if line.lstrip().startswith("|"):
        cells = line.split("|")
        if _LOC_SEP.match(nxt.strip()):                    # 표 머리 행 — 열 이름
            # «차단 요소» 는 머리글 열쇠이자 예정 표의 열 이름이다 — 같은 낱말로 둔다
            cols = {w: n for n, ws in base.items() if n.startswith("column.") or n == "label.blocker" for w in ws}
            cells = [c.replace(c.strip(), written(cols[c.strip()], lang)) if c.strip() in cols else c
                     for c in cells]
        else:                                              # 칸 첫머리의 값(차단 칸)
            for k, c in enumerate(cells):
                lead = c.lstrip().lstrip("*")
                hit = next(((n, w, tail) for n, tail in _LOC_BLOCKER for w in base.get(n, [])
                            if lead.startswith(w + tail) and (tail or lead[len(w):len(w) + 1] in ("", " ", "*"))),
                           None)
                if hit:
                    n, w, tail = hit
                    cells[k] = c.replace(w + tail, written(n, lang) + tail, 1)
        line = "|".join(cells)
    for w in base.get("marker.undecided", []):                 # «미정» 표지 `**미정**(날짜)`
        line = line.replace(f"**{w}**(", f"**{written('marker.undecided', lang)}**(")
    return line


def has(text: str, *names: str, lang: str | None = None) -> bool:
    """칸의 낱말이 그 이름들의 낱말을 «포함» 하나 — 머리글 행 판정의 «낱말 포함» 규칙."""
    low = strip_gloss(text).casefold()
    return any(w.casefold() in low for n in names for w in words(n, lang))


def first_named(text: str, *names: str, lang: str | None = None) -> str | None:
    """칸에서 «먼저 나온» 낱말의 이름 — 하나도 없으면 None(DD-RM-91 ««형태» 칸을 읽는 법»)."""
    low = text.casefold()
    hits = [(low.find(w.casefold()), n) for n in names for w in words(n, lang) if w.casefold() in low]
    return min(hits)[1] if hits else None


def lookup(word: str) -> list[str]:
    """한 낱말을 «어느 언어로 주든» 받는 이름들 — 표의 모든 언어 · 옛 꼴까지 견준다(DD-RM-91 «낱말을 찾는 길»)."""
    key = strip_gloss(word).strip().casefold()
    langs = available() or [BASE_LANGUAGE]
    return sorted({n for lg in langs for n, ws in table(lg).items() if key in (w.casefold() for w in ws)})


# ── 낱말을 찾는 명령 — `python scripts/struct_words.py --root <루트> --word <낱말>` ──
#   🔴 쓰는 사람이 한국어 작성예시의 낱말로 그 루트의 문서 언어 낱말을 찾는다 — 제 나름으로 옮기지 않게.
def main(argv: list[str] | None = None) -> int:
    import argparse
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import display_language as DL
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("struct_words.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("struct_words.help.root"))
    ap.add_argument("--word", required=True, help=DL.t("struct_words.help.word"))
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    DL.bind(root)
    lang = bind_root(root)
    names = lookup(args.word)
    if not names:
        print(DL.t("struct_words.word_missing", word=args.word))
        return 1
    for n in names:
        print(DL.t("struct_words.word_found", name=n, lang=lang, word=written(n, lang)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
