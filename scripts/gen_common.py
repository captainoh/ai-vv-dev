#!/usr/bin/env python
"""생성기 공용 — 생성물의 갱신일을 «다시 쓰는 그 실행 안에서» 함께 쓰고,
다시 써도 «자기가 만들지 않은 머리» 를 이어받는다.

설계: `SDD` §3.25<!--r148718067014--> (`DD-DS-28`) · 요구: `SR-127`
      `SDD` §3.26<!--r149924754519--> (`DD-DS-29`) · 요구: `SR-130`
  documents/SDD/040_SDD_documentation_system/034_generated.md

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
from typing import NamedTuple

__all__ = ["same_ignoring_updated", "stamp_updated", "write_generated",
           "section_label", "section_key", "period_of",
           "inherited_frontmatter",
           "Undecided", "collect_undecided", "undecided_section", "undecided_basis_date"]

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


# ── 완료 구간 — 이름 · 정렬 · 기간 ([체계 §4.13.2]<!--r263143846134--> · [체계 §4.14.2]<!--r183608548257-->) ──
#   두 색인이 함께 쓴다 — `Project_Task.md` 의 «완료» 절(`gen_completed_index` · v8.246)과
#   module 진입점 `module_task.md` 의 «완료» 표(`gen_module_task` · v8.245).
#   🔴 사본을 두지 않는다 — 한쪽만 고치면 같은 구간이 두 색인에서 다른 이름 · 기간으로 선다.

def section_label(section: str) -> str:
    """`completed_151_180` → `151~180차` · `completed_000_early` → `초기`."""
    body = section.replace("completed_", "")
    if body.endswith("_early"):
        return "초기"
    a, b = body.split("_")
    return f"{int(a)}~{int(b)}차"


def section_key(section: str) -> int:
    """정렬 열쇠 — 새것이 위로 가게 큰 값을 준다. 초기 구간이 맨 아래다."""
    body = section.replace("completed_", "")
    return -1 if body.endswith("_early") else int(body.split("_")[0])


def period_of(dates: list[str], open_end: bool = False) -> str:
    """첫 날짜 ~ 마지막 날짜 — 같은 해면 끝을 `MM-DD` 로 줄인다.

    `open_end` 면 끝을 비운다(`첫 날짜 ~`) — 아직 차지 않은 가장 높은 구간이다(체계 v8.246).
    날짜가 없으면 `—` 다 — 구간 파일만 열고 항목이 아직 없는 때다.
    """
    if not dates:
        return "—"
    first, last = min(dates), max(dates)
    if open_end:
        return f"{first} ~"
    if first == last:
        return first
    return f"{first} ~ {last[5:] if first[:4] == last[:4] else last}"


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


# ── «미정» 목록 — 모으는 공용 함수 ([DD-DS-34]<!--r852962784319--> · 요구 `SR-186` · [미정목록]<!--r708907531025-->) ──
#   🔴 «모으는 일» 만 여기서 한다 — 파일에 쓰는 것은 그 파일의 생성기 하나다(`generated_by:`).
#      따르는 저장소의 metrics 생성기는 `metrics.md` 를 통째로 다시 지으므로, 이 함수가 낸 절을
#      «자기 출력에 싣는다». metrics 생성기가 없는 루트는 `gen_undecided.py` 가 그 절 하나로 쓴다.
#   🔴 세는 법을 저장소마다 베끼지 않는다 — 같은 문서가 저장소마다 다른 수가 된다.
#   🔴 «문서 루트마다 제 목록» 이다(2026-11-04 사람이 정함) — `<루트>/documents/` 안만 본다.
#      흡수한 module 루트(`<루트>/backend/documents/`)는 그 밖이라 저절로 빠진다 — 두 번 세지 않는다.

UNDECIDED_NAME = "marker.undecided"   # 낱말표 이름(DD-RM-91 · SR-231) — 문서 언어 낱말과 한국어 낱말을 다 받는다


def undecided_mark(lang: str | None = None) -> "re.Pattern":
    """«미정» 표지 꼴 `**미정**(날짜)` — 낱말은 표가 고른다."""
    return re.compile(r"\*\*" + SW.alt(UNDECIDED_NAME, lang=lang) + r"\*\*\((\d{4}-\d{2}-\d{2})\)")


_FENCE = re.compile(r"^\s*(```|~~~)")
_INLINE_CODE = re.compile(r"`[^`\n]*`")
_HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
def _sibling(name: str):
    """제 폴더의 짝 모듈을 파일 경로로 불러온다 — 경로로 불려도 혼자 선다([DD-DS-29]<!--r149924754519-->).

    🔴 맨 이름 import 는 `scripts/` 가 import 경로에 있다고 가정한다. 따르는 저장소의 경로 로더는
       그 폴더를 올리지 않아 `ModuleNotFoundError` 로 멈췄다(2026-11-27 · 대기열 Q-531).
    🔴 `sys.path` 를 건드리지 않는다 — 부르는 쪽의 import 를 바꾸지 않는다.
    🔴 이미 올라 있고 그 파일이 제 짝이면 그것을 쓴다 — 한 프로세스에 두 벌이 되면 표 캐시가 갈린다.
    """
    import importlib.util
    import sys
    path = Path(__file__).resolve().parent / f"{name}.py"
    have = sys.modules.get(name)
    if have is not None and getattr(have, "__file__", None) \
            and Path(have.__file__).resolve() == path:
        return have
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


SW = _sibling("struct_words")  # 구조 낱말은 표에서 고른다(DD-RM-91)

UNDECIDED_MARK = undecided_mark("ko")   # 옛 이름 — 한국어 꼴(부르는 쪽이 문서 언어를 모를 때)


def _changelog_head() -> "re.Pattern[str]":
    """변경이력 제목 — 묶인 문서 언어의 낱말과 한국어 낱말을 받는다(DD-RM-91)."""
    return re.compile(rf"^##\s+{SW.alt('section.changelog')}", re.I)
_ITEM_ID = re.compile(r"\((DD-[A-Z]+-\d+)\)")
_TAG_IN_HEADING = re.compile(r"\s*\[[^\]\n]+\]<!--[tr]\d{12,}-->")
_FM_TYPE = re.compile(r"^type:\s*(\S+)\s*$", re.MULTILINE)
_FM_TAG = re.compile(r"^tag:\s*t(\d{12,})\s*$", re.MULTILINE)
_BASIS = re.compile(r"\(기준일 (\d{4}-\d{2}-\d{2})\)")
UNDECIDED_HEAD = "## «미정» 목록"


class Undecided(NamedTuple):
    """«미정» 표지 하나 — 어느 문서의 어느 절에 언제부터 있나.

    🔴 `dataclass` 로 두지 않는다 — 따르는 저장소는 이 파일을 «경로로» 불러온다.
       `sys.modules` 에 올리지 않은 로더에서 `dataclass` 는 자기 모듈을 못 찾아 멈춘다
       (2026-11-04 판 `v8.279` · 두 저장소의 metrics 생성기). 공용 파일은 그 꼴을 쓰지 않는다([DD-DS-29]<!--r149924754519-->).
    """
    rel: str       # `documents/` 기준 경로 — `SDD/040_x/036_y.md`
    where: str     # 그 표지 위의 가장 가까운 절 — 설계 항목 ID 가 있으면 그것
    date: str      # 표지의 날짜 `YYYY-MM-DD`
    key: str       # 그 문서의 파일 닻 번호 — 없으면 빈 문자열


def _read_lf(path: Path) -> str:
    return path.read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


def _sdd_docs(docs: Path) -> list[Path]:
    """`type: sdd` 인 문서 — 비밀 등급 폴더는 세지 않는다(`SR-155`)."""
    out = []
    for p in sorted(docs.rglob("*.md")):
        if p.relative_to(docs).as_posix().startswith("secret/"):
            continue
        fm = _FM_BLOCK.match(_read_lf(p))
        if fm and (m := _FM_TYPE.search(fm.group(1))) and m.group(1) == "sdd":
            out.append(p)
    return out


def _where(heading: str) -> str:
    """절 제목을 «자리» 로 — 설계 항목 ID 가 있으면 그것만, 없으면 닻을 뗀 제목."""
    if m := _ITEM_ID.search(heading):
        return m.group(1)
    return _TAG_IN_HEADING.sub("", heading).strip()


def collect_undecided(doc_root: Path) -> list[Undecided]:
    """그 문서 루트의 모든 `SDD` 에서 «미정» 표지를 모은다 — 오래된 것부터.

    세지 않는 것: 낱말 «미정»(표지 꼴이 아니다) · 코드 블록 · 인라인 코드 · 변경이력 구역.
    🔴 예시와 그때의 기록은 정할 일이 아니다 — 세면 영영 줄지 않는다([DD-DS-34]<!--r852962784319-->).
    """
    docs = doc_root / "documents"
    if not docs.is_dir():
        return []
    mark = undecided_mark(SW.doc_language(doc_root))
    found: list[Undecided] = []
    for p in _sdd_docs(docs):
        text = _read_lf(p)
        fm = _FM_BLOCK.match(text)
        key = ""
        if fm and (t := _FM_TAG.search(fm.group(1))):
            key = t.group(1)
        body = text[fm.end():] if fm else text
        rel = p.relative_to(docs).as_posix()
        heading, fence, in_log = rel.rsplit("/", 1)[-1], False, False
        for line in body.split("\n"):
            if _FENCE.match(line):
                fence = not fence
                continue
            if fence:
                continue
            if h := _HEADING.match(line):
                if len(h.group(1)) <= 2:
                    in_log = bool(_changelog_head().match(line))
                heading = _where(h.group(2))
                continue
            if in_log:
                continue
            for m in mark.finditer(_INLINE_CODE.sub("", line)):
                found.append(Undecided(rel, heading, m.group(1), key))
    return sorted(found, key=lambda u: (u.date, u.rel, u.where))


def undecided_section(doc_root: Path, today: str | None = None) -> str:
    """«미정» 목록 절 — 그 파일의 생성기가 자기 출력에 싣는다.

    `today` 는 «지난 날수» 의 기준일이다. 다시 지어 견줄 때는 그 파일에 적힌 기준일을 넘긴다
    (`undecided_basis_date`) — 날마다 «낡았다» 로 울지 않게 한다([체계 §5.5.5]<!--r569348331303--> (6)).
    """
    day = today or _dt.date.today().isoformat()
    base = _dt.date.fromisoformat(day)
    items = collect_undecided(doc_root)
    out = [UNDECIDED_HEAD, "",
           "<!-- 생성물 — 공용 함수 gen_common.undecided_section 이 짓는다. "
           "고치지 않는다 — 설계 문서의 «미정» 표지를 고치면 다음 실행에 따라온다 -->", ""]
    if not items:
        out += [f"**미정 0건** (기준일 {day})", ""]
        return "\n".join(out)
    oldest = (base - _dt.date.fromisoformat(items[0].date)).days
    out += [f"**미정 {len(items)}건 · 가장 오래된 것 {oldest}일** (기준일 {day})", "",
            "| 자리 | 날짜 | 지난 날수 |", "|---|---|---:|"]
    for u in items:
        days = (base - _dt.date.fromisoformat(u.date)).days
        link = f"[{u.rel.rsplit('/', 1)[-1]}]({u.rel})" + (f"<!--r{u.key}-->" if u.key else "")
        out.append(f"| {link} · {u.where} | {u.date} | {days} |")
    out.append("")
    return "\n".join(out)


def undecided_basis_date(text: str) -> str | None:
    """이미 쓴 «미정» 목록의 기준일 — 없으면 None. 견주기(`--check`)가 쓴다."""
    i = text.find(UNDECIDED_HEAD)
    if i < 0:
        return None
    m = _BASIS.search(text, i)
    return m.group(1) if m else None
