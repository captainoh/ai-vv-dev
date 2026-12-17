#!/usr/bin/env python
"""Tag 사전 `Tag.md` 생성기 — 문서에 심은 «닻» 을 훑어 별명·번호 사전을 만든다 ([체계 §5.3.1]<!--r813540782699-->).

왜 생성기인가
  사전을 손으로 쓰면 닻을 옮기거나 별명을 고칠 때마다 두 곳이 갈라진다(작업 원칙 WP-21).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.
  🔴 «정본» 은 문서에 심은 닻이다 — 이 파일은 그것을 비출 뿐이다.

왜 사전이 필요한가
  번호는 읽는 화면에서 «안 보인다». 참조를 «쓰려는» 사람은 번호를 알 길이 없으므로
  여기서 찾는다. 읽을 때는 검색이면 되고, 쓸 때 이 파일이 창구다.

문서에서 읽는 것
  파일 참조 `[별명](경로)<!--r번호-->` — 경로는 «파생값» 이다([체계 §5.3.1]<!--r813540782699--> · v8.103)
  닻   `[별명]<!--tNNNNNNNNNNNN-->`   접두 t · 12자리 이상 · 하이픈 없음
  참조 `[별명]<!--rNNNNNNNNNNNN-->`   접두 r · 같은 번호
  🔴 코드 펜스 안은 «예시» 라 세지 않는다 — 체계 문서가 자기 규격을 예시로 적는다.

사용
  python scripts/gen_tags.py --root <저장소 루트>
  python scripts/gen_tags.py --root . --check     # 갱신이 필요한지만 본다(exit 1)
  python scripts/gen_tags.py --root . --sync-refs # 참조의 별명·경로를 사전에 맞춘다(`--rename` 은 여기로 흡수됐다)
"""
from __future__ import annotations

import argparse
import posixpath
import secrets
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# 🔴 RECORD_ROW 처럼 문서 언어로 «다시 짓는» 패턴은 이름으로 붙잡지 않는다 — 부를 때 CD.<이름> 으로 읽는다(Q-584).
#    import 한 순간의 값(한국어)이 남아, en 루트로 묶은 뒤에도 영어 기록 행을 못 알아본다.
import check_docs as CD  # noqa: E402
from check_docs import (anchor_dirs as check_anchor_dirs, anchor_spot_files,
                        directives, directive_spans, fence_mask,   # noqa: E402 — 판정의 정본은 저쪽이다
                        link_text_spans, mask_spans, strip_code_spans,
                        load as cd_load, _number_space as cd_number_space,
                        section_marks as cd_section_marks,
                        workspace_of, same_repo_trees, worktree_top,
                        SECTION_NUM_PAT as cd_section_num_pat,
                        trace_body_hits as cd_trace_body_hits,
                        _id_anchor_numbers as cd_id_anchor_numbers)
from gen_common import same_ignoring_updated, write_generated  # noqa: E402
# 비밀 등급 폴더는 훑지 않고, 그리로 가는 참조는 맞추지 않는다(DD-TT-13)
from doc_scope import iter_docs, secret_link_spans  # noqa: E402
import gen_traceability  # noqa: E402 — 사람 칸을 가진 생성물의 «생성 구간» 은 그 생성기가 낸다
import display_language as DL  # noqa: E402 — 화면 알림 문장은 언어별 사전에서 꺼낸다
import struct_words as SW  # noqa: E402 — 쓰는 구조 낱말은 문서 언어 표의 첫째(DD-RM-91)

DOCS = "documents"
INDEX = "Tag.md"
# 사전 「절」 칸에서 «파일 닻» 을 나타내는 값. 별명이 아니라 표시다.
FILE_SEC = "(파일)"
NL = chr(10)
CR = chr(13)

def read_doc(path: Path) -> str:
    """문서를 읽는다 — CRLF 를 LF 로 접어서 준다 (Q-148 · 2026-08-28).

    🔴 «파싱하는 쪽» 은 전부 이것을 쓴다. 종전에는 자리마다 갈렸고,
       `anchor_by_file()` 이 `"---" + NL` 로 frontmatter 를 판정하다
       CRLF 파일을 «통째로» 건너뛰어 Phase 색인의 열쇠가 안 붙었다(2026-08-27 실사고).
    🔴 바이트를 되비교하는 자리는 이것을 쓰지 «않는다» — 접어서 읽으면
       「바뀌었나」 판정이 무너진다. 그 자리는 read_bytes() 를 그대로 둔다.
    """
    return path.read_bytes().decode("utf-8").replace(CR + NL, NL)


# 닻과 참조. 별명은 «같은 줄» 바로 앞 대괄호에 있다.
# 경로는 «선택» 이다 — 파일을 가리킬 때만 붙는다([체계 §5.3.1]<!--r813540782699--> · v8.103).
#   이름 있는 그룹을 쓴다: 자리로 세면 경로가 끼어들 때 뒤가 밀린다.
TAG = re.compile(
    # 🔴 별명에 `[` 를 허용하지 않는다 — 허용하면 «바깥» 대괄호부터 잡아
    #    `[체계 §5.6[검사목록]<!--r…-->](경로)` 같은 링크를 통째로 삼킨다(2026-08-20 실사고).
    r"\[(?P<alias>[^\[\]\n]+)\]"
    r"(?:\((?P<path>[^)\n]*)\))?"
    r"<!--(?P<kind>[tr])(?P<num>\d{12,})-->")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
H1 = re.compile(r"^#\s+")   # 제목 층 하나 — 파일 닻의 «옛» 자리 (ADR-DS-0021 이전)
#   🔴 지금 파일 닻은 frontmatter 의 `tag:` «뿐» 이다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021 · 2026-08-23).
#      본문에 심은 것은 자리가 어디든 «절 닻» 이다.
#   🔴 아래 `is_file` 갈래는 **죽은 길이다** — 실물 0 건(2026-08-26 실측).
#      지우지 «않는» 이유는 옛 표기를 가진 문서가 흘러들어올 때 «그때 무엇이었나» 를
#      되짚을 근거이기 때문이다. 규격으로 읽지 말 것.

# 절 제목에 붙은 닻 표기 — 사전의 「절」 칸에서는 뗀다
TAG_IN_TITLE = re.compile(r"\s*\[[^\]\n]+\](?:\([^)\n]*\))?<!--[tr]\d{12,}-->")

# 🔴 «파일 닻» 을 보존한다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
#    이 머리는 통짜 템플릿이라, 심은 닻이 다음 실행에 사라진다.
#    번호가 갈리면 그것을 가리키는 참조가 통째로 죽으므로 «읽어서 되돌려» 놓는다.
#    `updated` 가 이미 같은 방식으로 지켜지고 있다 — 그 선례를 편다.
HEADER = """---
type: tag_index
updated: {date}
status: reviewed
{tagline}---

# Tag — 절 이름 사전

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도]({readme}){readme_key} |
| **성격** | **생성물** — `gen_tags.py` 가 만든다. **사람 칸 셋만** 손으로 쓴다(체계 §5.5) |

> **규격은 {spec} 가 갖는다.**
> 여기는 «어디에 무엇이 있나» 만 비춘다.
>
> **읽을 때는 검색이면 된다** — 접두 `t` + 번호로 원문 하나, `r` + 번호로 참조 전부.
> 이 사전은 참조를 **쓸 때** 번호를 찾는 창구다.
>
> **「절」 칸이 무엇을 가리키는지 말한다** — 파일만으로는 그 안 어디인지 모른다.
> **「참조」 는 그 번호를 가리키는 곳의 수**다. `0` 이면 아직 아무도 안 쓴다.
>
> **「문서명」·「Tail_Nickname」·「auto」 세 열은 «사람» 이 쓴다**(체계 §5.3.1 · `v8.194`).
> 나머지는 기계가 다시 뽑지만 **이 셋은 읽어서 보존한다** — 여기에 적으면 남는다.
> **「번호」** 는 보존되지만 **고치지 않는다** — 닻과 사전을 잇는 열쇠다.
>
> **별명은 «세 조각» 이다** — `앞머리 + [§절번호] + [꼬리]`.
> **「문서명」** 이 앞머리이고, 비면 **확장자 뺀 파일명**이 대신한다.
> **「auto」** 는 «절번호를 붙일까» 다 — 절은 `자동`, 추적 ID 는 `수동`. **빈칸을 두지 않는다**.
> **「문서명」에 절번호를 넣지 않는다** — 넣으면 파생이 멈춰 절이 이사해도 안 따라온다.
> **「Tail_Nickname」** 은 절 이름과 자리로 안 드러나는 말이다 — `원천` 처럼 한두 낱말.
>
> **사람 입력의 정본은 «최상위» 사전 하나다.** 사전이 여럿이면 위쪽이 이긴다(`SR-53`).

---
"""


def _live_text(text: str) -> str:
    """코드 펜스 안을 비운다 — «줄 수» 를 유지해 줄 번호가 어긋나지 않게 한다.

    🔴 «문자 길이» 는 유지하지 않는다 — 펜스 안 줄은 빈 문자열이 된다.
       문자 인덱스로 원문을 치환하면 어긋난다. 줄 단위로 쓸 것(2026-08-18 실사고).
    """
    lines = text.split("\n")
    mask = fence_mask(lines)            # 판정의 정본은 check_docs 하나다 (2026-08-22)
    return "\n".join("" if mask[i] else l for i, l in enumerate(lines))


def _section_of(lines: list[str], i: int) -> str:
    """그 줄이 속한 «가장 가까운 위쪽 제목»."""
    for k in range(i, -1, -1):
        m = HEADING.match(lines[k])
        if m:
            return m.group(1)
    return "—"


# 닻이 놓일 수 있는 자리 — `documents/` 밖에도 있다([체계 §5.3.1]<!--r813540782699--> · `WP` 의 집은 `profiles/`).
#   🔴 「파일」 열은 «사전 자리 기준» 이라, 밖의 것은 `../` 로 적는다.
#   🔴 `skills/`·`directives/` 는 넣지 않았다 — 지금 «정의처» 가 없다.
#      넣으면 참조 수만 늘어 사전이 통째로 바뀐다(그 판단은 실물이 생길 때 한다).
# 🔴 자리를 «박지» 않는다 (2026-08-29) — `check_docs.anchor_dirs` 하나를 둘이 읽는다.
#    한쪽만 설정을 읽고 한쪽이 리터럴을 가지면 «반쪽» 이 된다.
#    판정을 베끼지 않는 것은 `doc_roots_or_self` 위임(312차)과 같은 형태다.
def anchor_dirs_of(root: Path) -> tuple[str, ...]:
    home, extra = check_anchor_dirs(root)
    return (home, *extra)


def scan(root: Path) -> tuple[list[dict], list[dict]]:
    """닻과 참조를 모은다. 반환은 (닻, 참조)."""
    base = root / DOCS
    anchors: list[dict] = []
    refs: list[dict] = []
    for name in anchor_dirs_of(root):
        # 🔴 칸은 폴더이거나 `.md` 파일이다 (2026-09-15 · Q-261 · [SDD_RM §13.3.1]<!--r196456795896-->) — 루트 `README.md` 의 닻.
        #    가르는 법은 판정 쪽과 한 함수다 — 여기만 폴더로 읽으면 사전에는 없고 판정에는 있는 번호가 생긴다.
        for path in anchor_spot_files(root / name):
            raw = read_doc(path)
            # 🔴 사전 «자신» 의 파일 닻은 거둔다 — 본문은 건너뛰지만
            #    그 파일도 가리킴의 대상이라, 빼면 그 참조가 «죽은 열쇠» 로 오보된다.
            if path.name == INDEX:
                _fm = FM_TAG.search(raw[:raw.find(NL + "---" + NL, 3) + 1]
                                    if raw.startswith("---" + NL) else "")
                if _fm:
                    anchors.append({
                        "alias": path.stem, "num": _fm.group(1)[1:],
                        "file": (path.relative_to(base).as_posix() if name == DOCS
                                 else posixpath.join("..", path.relative_to(root).as_posix())),
                        "section": FILE_SEC, "is_file": True, "path": None,
                    })
                continue
            lines = _live_text(raw).split(NL)
            rel = (path.relative_to(base).as_posix() if name == DOCS
                   else posixpath.join("..", path.relative_to(root).as_posix()))
            # 🔴 «파일 닻» 은 frontmatter 에 산다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
            #    별명을 갖지 않으므로 사전에 보일 값은 «파일명» 이다 — 기계가 뽑는
            #    파생값이지 사람이 고른 이름이 아니다. 겹쳐도 된다(v8.109).
            fm = FM_TAG.search(raw[:raw.find(NL + "---" + NL, 3) + 1]
                               if raw.startswith("---" + NL) else "")
            if fm:
                # 🔴 「절」 칸에 제목을 «담지 않는다» — 파일 닻은 파일 «자체» 를 가리키고,
                #    어느 파일인지는 옆 칸이 이미 말한다. 제목을 담으면 그 제목의
                #    글자까지 따라와, 박제 제목이면 사전에서 «고칠 수 없는 경고» 가 된다.
                anchors.append({
                    "alias": path.stem, "num": fm.group(1)[1:], "file": rel,
                    "section": FILE_SEC, "is_file": True, "path": None,
                })
            for i, line in enumerate(lines):
                for m in TAG.finditer(line):
                    item = {
                        "alias": m["alias"], "num": m["num"],
                        "file": rel,
                        "section": _section_of(lines, i),
                        # 🔴 **본문에 심은 것은 전부 «절 닻» 이다** ([체계 §5.3.1]<!--r813540782699--> ·
                        #    ADR-DS-0021). 파일 닻은 frontmatter 에 살고 위에서 따로 담는다.
                        #    이 갈래가 참을 내는 것은 «옛 표기» 뿐이고 실물은 0 이다.
                        "is_file": bool(H1.match(line)),
                        "path": m["path"],
                    }
                    (anchors if m["kind"] == "t" else refs).append(item)
    return anchors, refs


# 사전 한 행 — 사람이 쓰는 두 열까지 읽는다([체계 §5.3.1]<!--r813540782699--> · v8.105).
#   `번호` 뒤가 «문서명 · auto» 이고 그 뒤는 기계가 다시 뽑는다.
DICT_ROW = re.compile(r"\|\s*(?P<alias>[^|]+?)\s*\|\s*`(?P<num>\d{12,})`\s*\|")
# 🔴 «칸 수» 로 옛 판을 가른다 — 5열 사전에서는 3·4번 칸이 「파일·절」이다.
#    위치로만 읽으면 그 둘을 사람 입력으로 오인해 **행이 통째로 겹쳐 쓰인다**(2026-08-20 실사고).
DICT_COLS_V2 = 7
# 🔴 v3 은 «꼬리» 가 늘어 여덟이다 (체계 v8.194) — 칸 수로 판을 가르는 규율은 같다.
DICT_COLS_V3 = 8
AUTO_ON, AUTO_OFF = "자동", "수동"


def read_dict(base: Path) -> dict:
    """기존 사전에서 «사람이 쓴 값» 을 읽는다 ([체계 §5.3.1]<!--r813540782699--> · `DD-DS-08`).

    🔴 정본은 «최상위» 사전 하나다 — 사전은 여럿일 수 있어(`SR-53`) 각자 두면 갈라진다.
       그래서 위쪽(경로가 짧은 쪽)을 먼저 읽고 `setdefault` 로 덮이지 않게 한다.
    반환은 별명 → {"num", "docname", "auto"}.
    """
    known: dict[str, dict] = {}
    for d in sorted(iter_docs(base, INDEX), key=lambda p: len(p.parts)):
        if not d.exists():
            continue
        for line in read_doc(d).split(NL):
            m = DICT_ROW.match(line)
            if not m:
                continue
            cells = [c.strip() for c in line.split("|")[1:-1]]
            # 🔴 옛 판(5열)에는 사람 입력 칸이 «없다» — 빈 값으로 둔다.
            #    지어내면 「파일·절」이 문서명으로 둔갑한다(2026-08-20 실사고).
            n = len(cells)
            if n >= DICT_COLS_V3:            # v3 — 문서명 · 꼬리 · auto
                row = {"num": m["num"], "docname": cells[2],
                       "tail": cells[3], "auto": cells[4]}
            elif n >= DICT_COLS_V2:          # v2 — 꼬리가 «없다». 지어내지 않는다
                row = {"num": m["num"], "docname": cells[2],
                       "tail": "", "auto": cells[3]}
            else:                            # 옛 판(5열) — 사람 칸이 «없다»
                # 🔴 «비어 있다» 가 아니라 «칸이 없다» 다 — 처음 보는 닻과 같이
                #    다뤄 앞머리를 옮겨 심는다. 아니면 옛 저장소의 별명이 사라진다.
                row = {"num": m["num"], "docname": "", "tail": "",
                       "auto": "", "v1": True}
            # 열쇠는 «숨은 번호» 다 — 별명은 파생값이라 자동 생성으로 바뀐다(v8.105).
            #   별명으로만 찾으면 별명이 바뀐 다음 실행에서 «사람 입력을 잃는다».
            known.setdefault(m["num"], row)
            known.setdefault(m["alias"].strip(), row)     # 번호가 아직 없는 행을 위해
    return known


# 별명을 «세 조각» 으로 가른다 — 앞머리 · 절번호 · 꼬리.
# 🔴 절번호가 «끝» 에 있다고 보면 안 된다 — 뒤에 꼬리가 온다.
#    2026-09-09 에 끝만 보다가 «`계획서 §4 W10`» 을 통째로 앞머리에 넣었다(15건).
#    그러면 절번호가 사람 칸에 얼어붙어 절이 이사해도 안 따라온다.
ALIAS_SEC = re.compile(
    r"^(?P<head>.*?)\s*§(?P<sec>\d+(?:\.\d+)*)\s*(?P<tail>.*)$")


def apply_dict(rows: list[dict], known: dict) -> None:
    """읽어 둔 값을 실물 행에 얹는다. 번호는 없으면 새로 뽑는다.

    🔴 «잃지 않는 것» 이 이 함수의 일이다 — 사람이 쓴 세 열은 기계가 다시 뽑지 않는다.
    🔴 **사전에 앞머리가 «없으면» 닻의 대괄호에서 한 번 «옮겨 심는다»**(체계 v8.194).
       별명의 원천은 사전이지만(`SR-107`), 사전이 «생기기 전» 에 쓰던 이름까지
       버리면 그 손글씨가 첫 실행에 사라진다 — 시험 34건이 그것을 잡았다.
       **옮겨 심기는 «한 번» 이다** — 다음 실행부터는 사전 값이 이긴다.
    """
    for r in rows:
        # 번호로 «먼저» 찾는다 — 별명은 바뀔 수 있다(위)
        prev = known.get(r.get("num")) or known.get(r["alias"]) or {}
        r["num"] = r.get("num") or prev.get("num") \
            or str(secrets.randbelow(9 * 10**11) + 10**11)
        doc = prev.get("docname", "")
        tail, auto = prev.get("tail", ""), prev.get("auto", "")
        # 🔴 «처음 보는» 닻일 때만 옮겨 심는다 — 행이 이미 있는데 앞머리가
        #    비었다면 그것은 사람이 «비운» 것이라 파일명 fallback 이 맞다.
        if (not prev or prev.get("v1")) and not doc \
                and not r.get("is_file") and r.get("alias"):
            m = ALIAS_SEC.match(r["alias"])
            if m:
                # 세 조각으로 «갈라» 심는다 — 절번호는 사람 칸에 두지 않는다.
                doc = m["head"].strip()
                tail = tail or m["tail"].strip()
                if not auto:
                    auto = AUTO_ON
            else:
                doc = r["alias"].strip()
        r.setdefault("docname", doc)
        r.setdefault("tail", tail)
        # 🔴 «빈칸» 을 남기지 않는다 — 읽는 사람이 「안 정한 것」과
        #    「절번호를 안 붙인다」를 못 가른다(2026-09-09 사용자 지적).
        #    규칙상 빈칸은 «자동이 아님» 이라 뜻이 이미 «수동» 이다.
        r.setdefault("auto", auto or AUTO_OFF)


def build(anchors: list[dict], refs: list[dict], date: str, here: str = "",
          ids: list[dict] | None = None, tag: str = "",
          base: Path | None = None) -> str:
    from collections import Counter
    cnt = Counter(r["num"] for r in refs)
    rows = ["| 별명 | 번호 | 문서명 | Tail_Nickname | auto | 파일 | 절 | 참조 |",
            "|---|---|---|---|---|---|---|--:|"]
    # 한 표에 두 계열이 든다 — 열이 그대로 대응한다([체계 §5.3.1]<!--r813540782699--> · DD-DS-05).
    #   절 Tag 를 먼저, ID 를 뒤에 둔다. 계열은 `^[A-Z]+-` 로 갈린다.
    items = sorted(anchors, key=lambda x: (x["alias"], x["num"])) + list(ids or [])
    for a in items:
        # 🔴 절 제목에서 «별명 표기» 를 뗀다 — 닻이 그 제목에 붙어 있어 그대로 두면 겹쳐 보인다.
        sec = TAG_IN_TITLE.sub("", a["section"]).strip() or "—"
        if len(sec) > 34:
            sec = sec[:33] + chr(8230)      # 말줄임 — 절 제목은 원문이 정본이다
        # 🔴 파일 열«만» 그 사전 자리 기준이다 — 나머지 열은 모든 사전이 같다(SR-53).
        #    posixpath 를 쓴다: os.path 는 Windows 에서 `\` 를 섞는다.
        rel = posixpath.relpath(a["file"], here) if here else a["file"]
        # 표시 텍스트는 «파일명» 이다 — 경로를 두 번 적으면 줄이 200칸을 넘어
        #   검사 W6 가 그 자리에서 운다(2026-08-18 실측 95줄).
        shown = rel.rsplit("/", 1)[-1]
        used = cnt.get(a["num"], 0)
        # 🔴 사람이 쓰는 두 열 — 비어 있으면 «비운 채» 둔다. 지어내지 않는다.
        rows.append(f"| {a['alias']} | `{a['num']}` | "
                    f"{a.get('docname', '')} | {a.get('tail', '')} | "
                    f"{a.get('auto', '')} | "
                    f"[{shown}]({rel}) | {sec} | {used} |")
    body = NL.join(rows) if items else "**아직 심은 Tag 가 없다.**"
    # 🔴 머리글의 링크도 «그 사전 자리» 기준이다 — 표만 고치면
    #    검사 E3 가 중첩 사전에서 그 자리를 잡는다(2026-08-18 실측).
    def fix(q: str) -> str:
        return posixpath.relpath(q, here) if here else q

    # 🔴 규격 문서는 «이 저장소에 없을 수 있다» — 남의 저장소에서 경로를 지어내지 않는다.
    #    형제 폴더라는 보장이 없다. 지어내면 검사 E3 가 그 자리에서 운다(2026-08-31 · md_to_video).
    # 🔴 이름을 «박지» 않는다 (SR-55 · 2026-09-07) — 사전이 준다.
    #    종전에 `04_format.md` 를 박아 두었는데 그 조각이 개명돼 어느 저장소에서도
    #    참이 되지 않았고, fallback 이 «평문» 으로 떨어뜨려 «조용히» 깨져 있었다.
    SPEC_KEY = "813540782699"          # [체계 §5.3.1]<!--r813540782699--> — Tag 규격이 사는 절
    spec_rel = next((a["file"] for a in anchors if a.get("num") == SPEC_KEY), "")
    spec = (f"[체계 §5.3.1]({fix(spec_rel)})"
            if spec_rel and base is not None and (base / spec_rel).is_file()
            else "`체계 §5.3.1`")
    # 🔴 진입점 링크도 «열쇠» 를 찍는다 (Q-275 · 2026-09-25) — 링크 규격을 생성물도 따른다.
    #    열쇠 없이 찍으면 링크 전환이 붙이고 이 재생성이 떼어, 내용은 같은데 날짜만 바뀌었다.
    #    README 에 파일 닻이 없으면 붙일 번호가 없다 — 지어내지 않는다(전환도 붙일 것이 없다).
    readme_key = next((a["num"] for a in anchors
                       if a.get("is_file") and a.get("file") == "README.md"), "")
    head = _head_row(SW.localize(HEADER.format(date=date, readme=fix("README.md"),
                         readme_key=f"<!--r{readme_key}-->" if readme_key else "", spec=spec,
                         tagline=("tag: " + tag + chr(10)) if tag else "")))   # 머리의 구조 낱말은 문서 언어로(DD-RM-91)
    return head + NL + body + NL


def find_dicts(base: Path) -> list[Path]:
    """사전이 놓인 자리를 «발견» 한다 ([체계 §5.3.1]<!--r813540782699--> · `SR-53`).

    🔴 목록을 선언하지 않는다 — 사람이 `documents/` 아래 **임의의 자리**에 두면
       그 자리가 대상이 된다. 선언이 아니라 **발견**이 규격이다.
    🔴 정본(`documents/Tag.md`)은 없으면 만든다 — 그것이 없는 저장소는
       사전을 어디서도 못 찾는다.
    """
    found = iter_docs(base, INDEX)
    top = base / INDEX
    if top not in found:
        found.insert(0, top)
    return found



# ── 저장소 «밖» 참조 — 2층 해소 ([SDD_tag_tool §11]<!--r672172461866--> · DD-TT-09) ────────────
#   1층 규격 저장소는 «직접 조회» 한다 — 도구가 그 안에 살아 없을 수 없다.
#   2층 그 밖 저장소는 «캐시» 로 받는다 — 작업공간 구성이 자리마다 다르다.
#   🔴 캐시에 담을지는 «항목» 으로 가른다 — 사전이 «어디서 왔나» 를 묻지 않는다.
#      파일로 가르면 한 항목이 사전 전체의 판정을 뒤집어 자기 항목까지 실린다.
EXT_INDEX = "Tag_external.md"

# 사전 한 행 — 정본은 `check_docs.py` 다. 검사 입구(`검사 D55`)와 «한 벌» 이어야 한다
#   ([DD-RM-57]<!--r722696399683--> · Q-291) — 사본을 두면 조회가 답한 번호에 검사가 운다.
from check_docs import DICT_FULL, QUEUE_ALIAS  # noqa: E402


def spec_dict() -> Path:
    """규격 저장소의 사전 — 도구 «자기 자리» 에서 얻는다 ([SDD_tag_tool §11.3]<!--r594676675802--> A).

    🔴 설정을 두지 않는다 — 이 도구가 규격 저장소 «안» 에 살고 `scripts/` 는
       배포되지 않으므로, 그 저장소가 없으면 이 도구 자체가 없다(`SR-84`).
    """
    return Path(__file__).resolve().parent.parent / DOCS / INDEX


def dict_rows(path: Path) -> list[dict]:
    """사전 한 벌을 읽어 행 목록으로 낸다. 「경로」는 «그 사전 자리» 기준이다."""
    out: list[dict] = []
    if not path.is_file():
        return out
    for line in read_doc(path).split(NL):
        m = DICT_FULL.match(line)
        if m:
            out.append({"alias": m["alias"].strip(), "num": m["num"],
                        "path": m["path"].strip(), "section": m["sec"].strip()})
    return out


def workspace_dicts(root: Path) -> list[Path]:
    """작업공간에서 사전을 «발견» 한다 — 목록을 선언하지 않는다([체계 §5.3.1]<!--r813540782699-->).

    작업공간은 «내 루트의 부모» 다. 그 아래 project 폴더마다 `documents/` 를 훑는다.
    🔴 부모가 문서 루트(`documents/` 를 가진다)이면 그 사전도 훑는다 (2026-10-31 · gen_tags Phase 54) —
       흡수한 module 만 루트로 돌리면 부모는 «품은 저장소» 다. 폴더마다만 훑으면 형제 module 은 모으고
       품은 저장소 자신의 사전은 빠져, 설계가 «캐시로 내려간다» 고 적은 길이 비었다([SDD_tag_tool §11.5]<!--r877519856652-->).
    🔴 작업공간은 `workspace_of()` 가 푼다 — 떼어 낸 작업 폴더이면 원래 폴더의 부모다([SDD_tag_tool §11.13]<!--r311048614776--> · `Q-373`).
       같은 저장소의 다른 worktree(원래 폴더 포함)의 사전은 뺀다 — 같은 사전이 한 벌 더 잡혀 번호가 겹친다.
    🔴 다만 «나» 는 내 worktree 의 맨 위(`--show-toplevel`)와 그 안쪽이다 (`Q-623` · 2026-12-17) — 흡수한 module 만
       루트로 돌리면 품은 저장소도 «같은 저장소» 라, 빼면 맨 위와 형제 module 의 사전이 통째로 빠진다.
       맨 위보다 «위» 의 작업 트리는 조상이어도 남이다 — 저장소 안에 떼어 낸 worktree(`<repo>/.claude/worktrees/x`)면
       원래 저장소가 조상인데, 남기면 그 사본 사전이 되살아난다.
       사전 하나는 그것을 품은 가장 안쪽 작업 트리로 가른다 — 내 맨 위 안에 다른 worktree 가 있어도 그쪽은 남이다.
    """
    mine = root.resolve()
    ws = workspace_of(root)
    if not ws.is_dir():
        return []
    top = worktree_top(root)
    me = {mine} | {t for t in mine.parents if t == top or top in t.parents}   # 경로 꼴이 어긋나도 나는 빠지지 않는다
    trees = set(same_repo_trees(root)) | me

    def home(p: Path):
        inner = [t for t in trees if t in p.parents]
        return max(inner, key=lambda t: len(t.parts)) if inner else None
    seen: dict = {}
    for p in ws.glob("*/" + DOCS + "/**/" + INDEX):
        seen[p.resolve()] = None
    if (ws / DOCS).is_dir():
        for p in ws.glob(DOCS + "/**/" + INDEX):
            seen[p.resolve()] = None
    return sorted(p for p in seen if home(p) is None or home(p) in me)


def external_entries(root: Path) -> list[dict]:
    """캐시에 담을 항목 — «이 루트 밖» 을 가리키는 것만 ([SDD_tag_tool §11.6]<!--r247762912599-->).

    🔴 경계는 «이 루트» 다 — `documents` 가 아니다. 사전이 하위 폴더에 있거나
       닻이 `documents/` 밖에 살면 경로가 `..` 로 나가는데 그것은 자기 저장소 «안» 이다
       (2026-09-04 실측 — 그 경계로 잡으면 오탐 1,901건).
    """
    mine = root.resolve()
    ws = workspace_of(root)
    out: list[dict] = []
    seen: set = set()
    for d in workspace_dicts(root):
        try:
            origin = d.relative_to(ws).parts[0]
        except ValueError:
            continue
        # 품은 저장소(부모 자신)의 사전이면 출처는 그 저장소 이름이고 파일은 그 저장소 기준이다
        home = ws if origin == DOCS else ws / origin
        origin = ws.name if origin == DOCS else origin
        for r in dict_rows(d):
            try:
                target = (d.parent / r["path"]).resolve()
            except (OSError, ValueError):
                continue
            try:
                target.relative_to(mine)
                continue                      # 내 루트 «안» — 여기서 이미 풀린다
            except ValueError:
                pass
            if r["num"] in seen:
                continue
            seen.add(r["num"])
            try:
                shown = target.relative_to(home).as_posix()
            except ValueError:
                shown = target.name
            out.append({"alias": r["alias"], "num": r["num"], "origin": origin,
                        "file": shown, "section": r["section"] or "—"})
    return sorted(out, key=lambda x: (x["origin"], x["alias"], x["num"]))


HEAD_ROW = "| 항목 | 내용 |"


def _head_row(text: str) -> str:
    """두 사전 머리의 머리글 표 머리 줄을 문서 언어로 — 첫 한 줄만(DD-RM-91 «생성기가 쓰기만 하는 낱말» · Q-590).

    🔴 판에 선언 표지를 더하지 않는다 — 더하면 한국어 루트의 사전도 한 줄이 늘어 따르는 저장소마다 바뀐다.
    """
    return text.replace(HEAD_ROW, f"| {SW.written('head_table.key')} | {SW.written('head_table.value')} |", 1)


def _readme_key(readme: Path) -> str:
    """README 의 파일 닻 번호 — 없으면 빈 글. 밖 캐시 머리의 진입점 열쇠에 쓴다(Q-275)."""
    if not readme.is_file():
        return ""
    m = re.search(r"^tag: t(\d{12,})", read_doc(readme), re.M)
    return m.group(1) if m else ""


EXT_HEADER = """---
type: tag_external
updated: {date}
status: reviewed
---

# Tag — 밖 이름 캐시

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](README.md){readme_key} |
| **성격** | **생성물** — `gen_tags.py --external` 이 만든다. 손으로 고치지 않는다 |

> **다른 저장소의 번호를 담는다.** 이 루트 «밖» 을 가리키는 항목만 실린다.
> **git 이 관리하지 않는다** — 이 파일이 «없는 자리» 가 있어야 루트가 혼자 서는지 잴 수 있다.
> **번호에 접두를 붙이지 않는다** — 붙이면 「접두 `t` + 번호 → 원문 한 곳」이 두 곳을 준다.

---
"""


def cache_not_ignored(path: Path) -> bool:
    """그 파일이 git 작업 트리 안인데 «무시되지 않는가» — git 밖이면 판정하지 않는다(False)."""
    import subprocess
    d = str(path.parent)
    inside = subprocess.run(["git", "-C", d, "rev-parse", "--is-inside-work-tree"],
                            capture_output=True, text=True)
    if inside.returncode != 0 or inside.stdout.strip() != "true":
        return False
    return subprocess.run(["git", "-C", d, "check-ignore", "-q", path.name],
                          capture_output=True).returncode != 0


def build_external(root: Path, date: str) -> tuple[Path, int, bool]:
    """캐시를 «통째로» 다시 만든다. 반환은 (파일, 항목 수, 바뀌었나)."""
    items = external_entries(root)
    rows = ["| 별명 | 번호 | 출처 | 파일 | 절 |", "|---|---|---|---|---|"]
    for a in items:
        sec = a["section"]
        if len(sec) > 34:
            sec = sec[:33] + chr(8230)
        rows.append(f"| {a['alias']} | `{a['num']}` | {a['origin']} | "
                    f"{a['file']} | {sec} |")
    body = NL.join(rows) if items else "**담을 밖 번호가 없다.**"
    # 🔴 진입점 링크에 열쇠를 찍는다 — 사전 템플릿과 같은 까닭이다(Q-275).
    key = _readme_key(root / DOCS / "README.md")
    text = _head_row(SW.localize(EXT_HEADER.format(date=date, readme_key=f"<!--r{key}-->" if key else ""))) + NL + body + NL
    out = root / DOCS / EXT_INDEX
    old = read_doc(out) if out.is_file() else ""
    changed = old != text
    if changed:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(text.encode("utf-8"))
    return out, len(items), changed


def read_external(root: Path) -> dict:
    """캐시를 읽어 번호 → (별명, 출처, 파일, 절) 로 낸다. 없으면 빈 dict."""
    p = root / DOCS / EXT_INDEX
    idx: dict = {}
    if not p.is_file():
        return idx
    row = re.compile(r"^\|\s*(?P<alias>[^|]+?)\s*\|\s*`(?P<num>\d{12,})`\s*\|"
                     r"\s*(?P<origin>[^|]*?)\s*\|\s*(?P<file>[^|]*?)\s*\|\s*(?P<sec>[^|]*?)\s*\|")
    for line in read_doc(p).split(NL):
        m = row.match(line)
        if m:
            idx[m["num"]] = {"alias": m["alias"].strip(), "origin": m["origin"].strip(),
                             "file": m["file"].strip(), "section": m["sec"].strip()}
    return idx


def sibling_anchors(root: Path, siblings: list[Path] | None) -> list[dict]:
    """같은 작업 트리의 «형제 루트» 닻 — 경로를 «이 루트 기준» 으로 바꿔 담는다 ([SR-131]<!--r504035265959--> · [SDD_tag_tool §11.5]<!--r877519856652-->).

    🔴 형제 목록은 그 실행의 루트 목록이다 — 여기서 새로 찾지 «않는다»(`sibling_alias_index()` 와 같은 선).
       `--root <module>` 로 부르면 형제가 없어 빈 목록이다 — 단독 저장소는 캐시가 맡는다.
    🔴 같은 번호가 형제 둘 이상에 있으면 뺀다 — 어느 쪽인지 정할 수 없다.
    🔴 경로를 이 루트의 `documents/` 기준으로 바꾼다 — 갱신 축(`_at()`)이 그 기준으로 링크를 다시 쓴다.
    """
    import os
    here = root.resolve()
    base = (root / DOCS).resolve()
    found: list[dict] = []
    count: dict[str, int] = {}
    for q in siblings or []:
        if q.resolve() == here:
            continue
        for a in scan(q)[0]:
            src = ((q / DOCS) / a["file"]).resolve()
            found.append({**a, "file": Path(os.path.relpath(src, base)).as_posix(),
                          "origin": q.resolve().name})
            count[a["num"]] = count.get(a["num"], 0) + 1
    return [a for a in found if count[a["num"]] == 1]


def resolve_one(root: Path, num: str, anchors: list[dict],
                sibs: list[dict] | None = None) -> tuple[str, dict]:
    """번호 하나를 다섯의 차례로 푼다 ([SDD_tag_tool §11.5]<!--r877519856652-->).

    반환은 (어디서 풀었나, 값). 못 풀면 ("미해소", {}).
    🔴 형제 루트는 이 루트 «다음» · 규격 «앞» 이다 (v8.250 · [SR-131]<!--r504035265959-->) — 원본이 곁에 있다.
    """
    for a in anchors:
        if a["num"] == num:
            return "이 루트", {"alias": a["alias"], "origin": root.name,
                             "file": a["file"], "section": a["section"]}
    for a in sibs or ():
        if a["num"] == num:
            return "형제 루트", {"alias": a["alias"], "origin": a["origin"],
                              "file": a["file"], "section": a["section"]}
    for r in dict_rows(spec_dict()):
        if r["num"] == num:
            return "규격 저장소", {"alias": r["alias"], "origin": spec_dict().parents[1].name,
                                "file": r["path"], "section": r["section"]}
    hit = read_external(root).get(num)
    if hit:
        return "캐시", hit
    return "미해소", {}


# ── 조회 — 번호 하나로 절을 연다 ([SDD_tag_tool §14]<!--r166118996311--> · `DD-TT-12`) ──────
#   🔴 `--resolve` 를 «넓히지» 않고 모드를 더한다 — 저쪽 출력을 바꾸면 그것을 읽는 자리가 깨진다.
# ── 대기열 번호 — 발급 최대를 «닻» 으로 구한다 ([SDD_RM §21.1]<!--r494142582099--> · `DD-RM-57`) ──
#   `QUEUE_ALIAS` 는 `check_docs.py` 에서 가져온다 — 사전 행 정규식과 함께 «한 벌» 이다.


def queue_issued(root: Path, anchors: list[dict]) -> list[tuple[int, dict]]:
    """이 저장소가 «발급한» 대기열 번호 — 닻이 붙은 것만.

    🔴 본문의 «맨 번호» 를 세지 않는다 — 밖 저장소를 가리킨 인용이 섞인다.
       2026-09-17 에 그 인용이 최대값으로 읽혀 새 항목이 200 넘게 건너뛴 번호를 받았다.

    🔴 재료가 «둘» 이다 — 어느 하나만 보면 최대가 뒤로 물러난다(2026-09-17 구현 중 실측).
       닫힌 항목의 닻은 완료 항목의 «파일 닻» 으로 승계되는데([체계 §4.13.1]<!--r498091526149-->),
       그 자리의 이름은 파일명이라 살아 있는 닻만 보면 `Q-n` 으로 안 보인다.
       사전은 사람 칸을 얹어 그것을 `Q-n` 으로 되돌리고, 예정 표의 절 닻은 양쪽에 다 있다.
       **최대가 뒤로 물러나면 번호를 다시 발급한다** — 그래서 합집합을 쓴다.
    """
    return alias_issued(root, anchors, QUEUE_ALIAS)


def alias_issued(root: Path, anchors: list[dict], pattern: "re.Pattern") -> list[tuple[int, dict]]:
    """별명이 `pattern` 인 «발급한» 번호 — 닻 ∪ 사전 ([SDD_RM §25]<!--r220421373998--> · DD-RM-79).

    `queue_issued` 의 읽기를 접두만 바꿔 쓴다 — 요구(`SR-`) · 시나리오(`OC-`) · 설계 항목(`DD-XX-`).
    🔴 재료 둘의 합집합은 그대로다 — 한쪽만 보면 최대가 뒤로 물러난다(위 함수의 까닭).
    """
    seen: dict[int, dict] = {}
    for a in anchors:
        m = pattern.match((a.get("alias") or "").strip())
        if m:
            seen[int(m.group(1))] = {"file": a.get("file", ""), "section": a.get("section", "")}
    for r in dict_rows(root / DOCS / INDEX):
        m = pattern.match(r["alias"])
        if m:
            seen.setdefault(int(m.group(1)),
                            {"file": r["path"], "section": r["section"]})
    return sorted(seen.items())


#      저쪽은 «어디인가» 까지 답하고, 이쪽은 «무엇이라 적혔나» 와 «누가 기대나» 를 함께 답한다.
CONTEXT_LINES = 40          # 본문 상한 — 넘으면 자르고 «발췌» 를 밝힌다
CONTEXT_NEIGHBORS = 10      # 이웃 상한 — 가장 많이 받는 번호가 1,200 을 받는다(2026-09-16 실측)


def updated_of(p: Path) -> str:
    """그 파일이 «언제의 것» 이라고 스스로 적었나 — 없으면 「모름」."""
    if not p.is_file():
        return "모름"
    m = re.search(r"^updated: (\S+)", read_doc(p), re.M)
    return m.group(1) if m else "모름"


def material_of(root: Path, where: str) -> str:
    """답이 «무엇에서 나왔나» — 낡은 재료로 답하면 조용히 틀린다.

    🔴 이 루트는 사전이 아니라 «지금 훑은 것» 이다 — 사전 날짜를 찍으면 거짓이 된다.
    화면에만 나가는 문장이라 표시 언어로 꺼낸다(`Q-509` 묶음 2-5).
    """
    if where in ("이 루트", "형제 루트"):
        return DL.t("gen_tags.material.scanned")
    if where == "규격 저장소":
        return DL.t("gen_tags.material.spec_dict", date=updated_of(spec_dict()))
    return DL.t("gen_tags.material.cache", date=updated_of(root / DOCS / EXT_INDEX))


# 🔴 `resolve_one` 의 «어디서» 값은 코드가 비교에 쓰는 데이터라 한국어 그대로 둔다 —
#    화면에 낼 때만 이 표로 알림 이름을 찾는다(`Q-509` 묶음 2-5 · 사람 «다섯 다 가 (권고)»).
WHERE_NAME = {"이 루트": "gen_tags.where.this_root", "형제 루트": "gen_tags.where.sibling_root",
              "규격 저장소": "gen_tags.where.spec_repo", "캐시": "gen_tags.where.cache"}


def where_text(where: str) -> str:
    """«어디서» 값의 화면 문장 — 표에 없는 값은 그대로 낸다."""
    name = WHERE_NAME.get(where)
    return DL.t(name) if name else where


def anchor_path(root: Path, rel: str) -> Path:
    """사전 「파일」 칸을 실제 경로로 — 밖의 것은 `../` 로 적힌다(scan 과 같은 규칙)."""
    return (root / rel[3:]) if rel.startswith(".." + "/") else (root / DOCS / rel)


def section_body(lines: list[str], i: int) -> list[str]:
    """닻이 있는 줄부터 «같은 단 이상의 다음 제목» 앞까지.

    🔴 닻이 제목에 없을 수도 있다 — 표 칸에 심은 닻이 그렇다.
       그때는 «다음 제목 앞» 까지로 한다.
    """
    head = HEADING.match(lines[i])
    level = len(lines[i]) - len(lines[i].lstrip("#")) if head else 0
    out = [lines[i]]
    for k in range(i + 1, len(lines)):
        m = HEADING.match(lines[k])
        if m:
            lv = len(lines[k]) - len(lines[k].lstrip("#"))
            if level == 0 or lv <= level:
                break
        out.append(lines[k])
    while out and not out[-1].strip():
        out.pop()
    return out


def file_body(text: str) -> list[str]:
    """파일 닻이면 절이 아니라 «파일» 이다 — frontmatter 다음부터 보인다.

    🔴 첫 빈 줄에서 끊지 않는다 — 제목 한 줄만 나와 쓸모가 없었다(2026-09-16 시험).
       어디서 자를지는 부르는 쪽의 상한이 정한다.
    """
    body = text
    if text.startswith("---" + NL):
        end = text.find(NL + "---" + NL, 3)
        if end >= 0:
            body = text[end + 5:]
    out: list[str] = []
    seen_head = 0
    for line in body.split(NL):
        if HEADING.match(line):
            seen_head += 1
            if seen_head > 1:          # 둘째 제목부터는 «그 절» 의 것이다
                break
        if out or line.strip():
            out.append(line)
    while out and not out[-1].strip():
        out.pop()
    return out


def context_of(root: Path, num: str, anchors: list[dict], refs: list[dict],
               lines_cap: int, neigh_cap: int) -> dict:
    """한 번호의 «본문 · 가리킨 곳 · 가리켜지는 곳» 을 모은다. 아무것도 고치지 않는다."""
    mine = next((a for a in anchors if a["num"] == num), None)
    out: dict = {"body": [], "cut": 0, "out_refs": [], "in_refs": [], "in_total": 0}
    if mine is None:
        return out
    path = anchor_path(root, mine["file"])
    if not path.is_file():
        return out
    text = read_doc(path)
    if mine.get("is_file"):
        body = file_body(text)
    else:
        doc = text.split(NL)
        idx = next((k for k, ln in enumerate(doc) if f"<!--t{num}-->" in ln), None)
        body = section_body(doc, idx) if idx is not None else []
    out["cut"] = max(0, len(body) - lines_cap)
    out["body"] = body[:lines_cap]
    seen: set[str] = set()
    for line in body:
        for m in TAG.finditer(line):
            if m["kind"] == "r" and m["num"] not in seen:
                seen.add(m["num"])
                out["out_refs"].append({"alias": m["alias"], "num": m["num"]})
    here = mine["file"]
    citers = [r for r in refs if r["num"] == num]
    citers.sort(key=lambda r: (r["file"] != here, r["file"], r["section"]))
    out["in_total"] = len(citers)
    out["in_refs"] = citers[:neigh_cap]
    return out

SKILLS = "skills"
# 동기화 대상 — 판정은 «배포되는가» 다([체계 §5.3.1]<!--r813540782699--> · `DD-DS-06`).
#   배포된 자리에는 사전이 없다. 그래서 표기가 «자기를 설명해야» 한다 —
#   숨은 번호가 없으면 절이 이사한 뒤 조용히 다른 절을 가리킨다.
#   🔴 배포된 «사본» 은 대상이 아니다(작업공간 CLAUDE.md 등) — 원본이 따로 있다.
SYNC_DIRS = (DOCS, SKILLS, "profiles", "directives")


# 🔴 지시 «바로 앞» 의 링크·별명 토큰 — 공백 없이 붙어야 인접이다 (Q-104).
DIRECTIVE_ADJ = re.compile(r"\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\](?:\([^)\n]*\))?\Z")
# 표에서는 닫는 파이프가 뒤에 와 «줄 맨끝» 이 될 수 없다 — 칸 끝이 같은 자리다(체계 v8.93).
DIRECTIVE_CELL_END = re.compile(r"[ \t]*\|")


# 🔴 「대상」 머리글 행의 절 번호는 «가리킴» 이 아니라 «그때 무엇을 고쳤나» 의 기록이다.
#    갱신하면 이력이 거짓이 된다(작업 원칙 `WP-21` · [체계 §6.2.1]<!--r827212297369-->).
# 🔴 «생성물» 은 손대지 않는다 — 붙여도 다음 생성 때 사라져 무한 왕복이 된다.
#    그 자리의 열쇠는 **생성기가 낸다**([체계 §5.3.1]<!--r813540782699--> · v8.128) — 이 도구의 몫이 아니다.
# 🔴 아래 `_is_generated()` 와 «같은 목록» 이어야 한다 — 갈리면 `--sync-refs` 와
#    `--convert-links` 가 서로 다른 것을 생성물로 본다. 옛 값 `index` 는 회수됐다.
GENERATED = ("changelog_index", "tag_index", "tag_external",
             "works_index", "traceability",
             "code_map_index",   # 박제 지도 색인 — [DD-DS-33]<!--r441646677868-->
             "metrics")      # [체계 §5.5]<!--r486376480671--> — 매번 통째로 다시 쓴다 (v8.213)
# 🔴 그중 «사람 칸을 가진» 생성물 — 생성기가 «구간» 만 쓰고 나머지는 사람이 쓴다([SDD_tag_tool §3.6]<!--r808002707771-->).
#    통째로 빼면 사람 칸이 버려진다 — `Traceability §4` 의 링크가 낡은 채 남았다(Q-315 · 2026-10-23 실측 33곳).
#    경계는 그 생성기가 낸다 — 여기 따로 적으면 표 머리가 바뀔 때 한쪽만 바뀐다.
PARTIAL = {"traceability": gen_traceability.generated_lines}
FM_TYPE = re.compile(r"^type:\s*(\S+)\s*$", re.M)

# `SKILL.md` 는 «배포된다» — 그 자리에는 사전이 없다. 그래서 표기가 자기를 설명해야 한다.
#   절 번호가 «열쇠» 이고 이름은 «파생값» 이다(SR-52 · DD-DS-04).
#   번호가 죽으면 조회가 실패하고 «그 실패가 곧 결함 신호» 다.
# 🔴 추적 ID 인용에 «자동으로» 열쇠를 붙이지 않는다 (ADR-DS-0020 · 2026-08-20).
#    ID 글자를 조회 열쇠로 삼으면 합류 때 말없이 잘못 묶고 멀쩡한 참조까지 덮어썼다.
#    ID 는 이제 «수동 별명» 이다 — 닻은 그대로 두고 정의처를 기계가 찾지 않는다.
SPAN_KEY = re.compile(r"\[[^\]\n]+\](?:\([^)\n]*\))?<!--r(\d{12,})-->")
LINK_TARGET = re.compile(r"\]\([^)\n]*\)")

# 🔴 종전 이름은 `SKILL_REF` 였다(2026-08-22 개명) — `skills/` 용이 아닌 지 오래다.
#    지금 역할은 셋이다: (1) 접두형을 별명 «안» 으로 옮긴다 (2) 코드 span 안의
#    절 번호를 맞춘다 (3) 맨몸 참조에 열쇠를 «제안» 한다(`--auto-key` 에서만 붙인다).
#    (1) 은 «이행기» 다 — 유지기로 두면 은퇴한 표기가 영구 보존된다.
# 🔴 경로가 «별명과 열쇠 사이» 에 낀다([체계 §5.3.1]<!--r813540782699--> · v8.113) — 그룹이 다섯이다.
#    경로는 «별명이 있을 때만» 받는다 — 그냥 뒤따르는 괄호를 삼키지 않기 위해서다.
PREFIX_REF = re.compile(
    r"(체계\s*(?:\*\*)?§)(\d+(?:\.\d+)*)"
    r"(?:(\[[^\]\n]+\])(\([^)\n]*\))?)?"
    r"(<!--r\d{12,}-->)?")


def _mark_key_ref(root: Path) -> "re.Pattern | None":
    """`체계` 밖 절 표지 뒤의 «맨 열쇠 꼴» — 그룹은 `PREFIX_REF` 와 같은 다섯이고 열쇠가 «필수» 다.

    🔴 표지 낱말은 검사기의 표지 사전을 읽는다(저장소가 넓힌 것 포함) — 리터럴로 두면 갈린다.
    🔴 `체계` 는 `PREFIX_REF` 가, `이 문서` 는 자기 절이라 빼 둔다 — 옮기면 앞머리를 채운 자기 절이 된다.
    🔴 대괄호 «안» 에서 시작하지 않는다 — `[SyRS §1]<!--r…-->` 는 이미 별명 꼴이다.
    """
    marks = [k for k in cd_section_marks(root) if k not in ("체계", "이 문서")]
    if not marks:
        return None
    alt = "|".join(re.escape(k) for k in sorted(marks, key=len, reverse=True))
    return re.compile(r"(?<![\w가-힣\[])((?:" + alt + r")\s*(?:\*\*)?§)(\d+(?:\.\d+)*)"
                      r"(?:(\[[^\]\n]+\])(\([^)\n]*\))?)?"
                      r"(<!--r\d{12,}-->)")


# 🔴 번호 뒤에 점 · 공백 · 끝이 와야 절번호다 (2026-09-14 · [SDD_tag_tool §2]<!--r153229120598--> · Q-251) —
#    번호 조각은 검사기의 것을 가져다 쓴다(`HEADING_NUM` 과 한 벌). `2단계 준비` 에 `§2` 를 붙이면 검사와 사전이 갈린다.
SEC_NO = re.compile("^" + cd_section_num_pat)


def make_aliases(anchors: list[dict], dead: list) -> None:
    """별명을 «세 조각» 으로 짓는다 — 앞머리 + [절번호] + [꼬리] ([체계 §5.3.1]<!--r813540782699--> · v8.194).

    ```text
    별명 = 앞머리  +  [§절번호]  +  [꼬리]
           │           │            └ Tail_Nickname 이 있을 때만
           │           └ 절번호가 있고 auto 가 «자동» 일 때만
           └ 문서명. 비면 «확장자 뺀 파일명»
    ```

    🔴 «세 조각이 다 사전에서 온다»(`SR-107`) — 본문의 대괄호는 그 결과를 «비추는»
       자리다. 종전에는 문서명이 비면 아무것도 만들지 않아, 그 자리의 별명이
       **본문에서** 왔다 — 파생 방향이 거꾸로 섰다(2026-09-09 실측).
    🔴 `auto` 빈칸은 «자동» 이 «아니다» — 규칙을 적힌 대로 읽는다.
    🔴 파일 닻에는 절 번호가 없으므로 앞머리(+꼬리)만이다.
       그 값은 «찾기 위한 파생값» 이지 문서로 미는 별명이 아니다(`SR-108` · `alias_index`).
    """
    for a in anchors:
        doc = (a.get("docname") or "").strip()
        tail = (a.get("tail") or "").strip()
        if not doc and not a.get("is_file"):
            # 앞머리 fallback — 이름이 없다고 «멎지 않는다». 다만 알린다.
            # 🔴 파일 닻은 «알리지 않는다» — 문서명을 갖지 «않는» 것이 규격이다(SR-108).
            what = f"문서명이 비어 파일명을 썼다: {a['alias']} ({a['file']})"
            if what not in dead:
                dead.append(what)
        head = doc or a["file"].rsplit("/", 1)[-1].removesuffix(".md")
        parts = [head]
        if not a.get("is_file") and (a.get("auto") or "") == AUTO_ON:
            m = SEC_NO.match(a["section"])
            if m:
                parts.append(f"§{m.group(1)}")
        if tail:
            parts.append(tail)
        a["alias"] = " ".join(parts)


# 🔴 번호가 «두 자리» 에 살면 그 번호는 사전에 담지 «않는다» (2026-09-02 · Q-192).
#    닻 승계 중에는 예정 줄과 항목 파일이 «잠깐» 같은 번호를 갖는다. 그때 사전을
#    「마지막이 이긴다」로 만들면 파일 정렬상 예정 줄이 이겨, 색인 행의 별명과 경로가
#    그쪽으로 끌려간다 — 실측에서 «링크가 부서졌다»(닫는 괄호와 여는 주석이 사라졌다).
#    두 갱신이 같은 자리를 고쳐 인덱스가 겹친 자국이다.
#    🔴 어느 닻이 옳은지는 «맥락» 이라 기계가 못 고른다(SR-28) — 그래서 «안 고친다».
#    판정은 `검사 D15` 가 이미 낸다(「닻이 2곳에 있다」). 겹침이 풀리면 다음 실행에 붙는다.
def ambiguous_nums(anchors: list[dict]) -> set[str]:
    """두 자리 이상에 사는 번호. 이 번호의 참조는 «건드리지 않는다».

    🔴 이름에 `nums` 를 붙인 것은 `check_docs.check_ambiguous` 와 낱말이 겹치기
       때문이다 — 저쪽은 «모호 폭 문자»(W2) 이고 이쪽은 «모호한 번호» 다.
    """
    seen: dict[str, int] = {}
    for a in anchors:
        seen[a["num"]] = seen.get(a["num"], 0) + 1
    return {n for n, k in seen.items() if k > 1}


def alias_index(anchors: list[dict]) -> dict:
    """번호 → 별명. **절 닻만** 담는다 — 순수 참조가 이것으로 맞춰진다.

    🔴 «파일 닻» 은 별명을 갖지 않는다([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
       사전의 별명 칸에 보이는 파일명은 **찾기 위한 파생값**이지 별명이 아니다.
       담으면 `_realias` 가 파일 참조의 표시 글자를 전부 파일명으로 덮는다 —
       `경위`·`계획서` 같은 «관계어» 가 통째로 사라진다(2026-08-23 실사고).
    """
    bad = ambiguous_nums(anchors)
    return {a["num"]: a["alias"] for a in anchors
            if not a.get("is_file") and a["num"] not in bad}


def _alias_from_dicts(paths: list[Path], mine: set) -> dict:
    """사전 여럿에서 번호 → 별명을 거둔다. 갱신 «재료» 를 만드는 공통 자리.

    🔴 빼는 것이 셋이다 ([SDD_tag_tool §11.12]<!--r952962551694-->) —
       이 루트에 이미 있는 번호(1층이 이긴다) · **파일 닻**(별명을 갖지 않는다) ·
       **겹친 번호**(어느 쪽인지 못 가른다 — `alias_index` 의 `ambiguous_nums` 와 같은 판정).
    """
    seen: dict = {}
    out: dict = {}
    for path in paths:
        for r in dict_rows(path):
            if r["num"] in mine or r["section"] == FILE_SEC:
                continue
            seen[r["num"]] = seen.get(r["num"], 0) + 1
            out[r["num"]] = r["alias"]
    return {n: a for n, a in out.items() if seen[n] == 1}


def sibling_alias_index(root: Path, siblings: list[Path],
                        anchors: list[dict]) -> dict:
    """«형제 루트» 의 사전에서 번호 → 별명 ([SR-88] · [SDD_tag_tool §11.12]<!--r952962551694-->).

    형제 루트란 **같은 작업 트리** 안의 다른 문서 루트다 — 흡수한 module 과
    그것을 품은 저장소가 서로 그렇다. 같은 트리라 **원본이 없을 수 없어** 재료가 된다.

    🔴 «루트 목록» 을 받는다 — 여기서 새로 찾지 «않는다». 찾으면 「어느 루트를 보나」가
       두 곳에서 정해져 갈라진다. 목록은 `main()` 의 `_doc_roots` 하나가 정한다.
    🔴 그래서 **갱신 범위가 그 실행의 루트 목록이다** — `--root <module>` 로 부르면
       형제가 없어 아무것도 안 바뀐다. 그것이 맞다([OC-0022]).
    """
    mine = {a["num"] for a in anchors}
    here = root.resolve()
    paths = [q / DOCS / INDEX for q in siblings if q.resolve() != here]
    return _alias_from_dicts([q for q in paths if q.is_file()], mine)


def external_alias_index(root: Path, anchors: list[dict]) -> dict:
    """밖 번호 → 별명. **규격 저장소(2층)까지만** 담는다 ([SDD_tag_tool §11.7]<!--r756746961095-->).

    조회는 네 층인데 — 이 루트 · 형제 루트 · 규격 저장소 · 캐시(`resolve_one`) — **갱신은 2층에서 멈춘다.**

    🔴 «캐시»(3층)를 갱신 재료로 쓰지 않는다 — git 미추적이라 낡을 수 있고,
       낡은 값으로 고치면 «틀린 별명으로 조용히 고치는» 사고가 된다.
       조회에서 캐시가 하는 일은 «끊기지 않았다» 를 보이는 것뿐이고
       이름의 «정확성» 은 보장하지 않는다.
    🔴 «파일 닻» 은 담지 않는다 — 별명을 갖지 않는다(`alias_index` 와 같은 근거).
    🔴 이 루트 «안» 의 번호는 담지 않는다 — 1층이 이미 푼다. 층 순서가 곧 우선순위다.
    🔴 이 루트가 «규격 저장소» 면 빈 dict 다 — 밖이 없다.
    """
    spec = spec_dict()
    try:
        spec.resolve().relative_to(root.resolve())
        return {}                       # 내가 규격 저장소다
    except ValueError:
        pass
    return _alias_from_dicts([spec], {a["num"] for a in anchors})


def self_alias_index(root: Path, anchors: list[dict]) -> dict:
    """번호 → (그 닻이 사는 파일, 앞머리를 비운 별명) — 자기 절 참조에만 쓴다 ([SDD_tag_tool §13]<!--r155865516680--> · DD-TT-11).

    🔴 절 번호는 사전의 «절» 칸에서 온다 — `auto` 와 무관하다. 추적 ID 로 이름 붙은 절도
       자기 절에서는 `§N` 으로 보인다([SR-117]). 번호 없는 제목이면 `None` 이라 종전대로 둔다.
    """
    bad = ambiguous_nums(anchors)
    out: dict = {}
    for a in anchors:
        if a.get("is_file") or a["num"] in bad:
            continue
        m = SEC_NO.match(a.get("section") or "")
        tail = (a.get("tail") or "").strip()
        short = (f"§{m.group(1)}" + (f" {tail}" if tail else "")) if m else None
        out[a["num"]] = (str((root / DOCS / a["file"]).resolve()), short)
    return out


def _space_of(root: Path, path: Path, rel: str) -> set:
    """참조하는 파일의 번호 공간 — 판정의 정본은 검사기다([SDD_tag_tool §7.9]<!--r443104507769--> 와 같은 규율)."""
    axis = DOCS if rel.startswith(DOCS + "/") else rel.split("/", 1)[0]
    try:
        return {str(Path(p).resolve()) for p in cd_number_space(root, axis, cd_load(path, root))}
    except Exception:
        return set()


def _realias(line: str, by_alias: dict, skip: list,
             by_self: dict | None = None, space=None) -> list:
    """한 줄의 «순수 참조» 별명을 사전에 맞춘다. 반환은 edits.

    🔴 `skip` 구간은 건드리지 않는다 — 접두가 붙은 참조는 그쪽이 통째로 다시 쓴다.
       두 곳이 같은 자리를 고치면 인덱스가 겹쳐 글이 깨진다.
    🔴 자기 절 참조는 앞머리를 «비운 채» 둔다 (2026-09-13 · DD-TT-11 · [SR-117]).
       «비웠나» 는 참조의 «지금 글자» 로 가른다 — 사람·AI 가 붙일 때 고른 꼴을 뒤집지 않는다.
       그래서 이미 앞머리를 단 자기 절 참조(실측 509건)는 그대로다.
       다른 번호 공간이면 사전 별명 전체로 «채운다» — 비운 채면 어느 문서인지 모른다.
    """
    edits = []
    for m in TAG.finditer(line):
        if m["kind"] != "r":
            continue                        # 닻은 원문이다
        if any(a <= m.start() < b for a, b in skip):
            continue
        want = (by_alias or {}).get(m["num"])
        if not want:
            continue
        if by_self is not None and space is not None and m["alias"].startswith("§"):
            info = by_self.get(m["num"])
            if info and info[1] and info[0] in space():
                want = info[1]
        if want == m["alias"]:
            continue
        edits.append((m.start("alias"), m.end("alias"), want))
    return edits


def section_index(anchors: list[dict]) -> tuple[dict, dict]:
    """(절 번호 → (숨은 번호, 별명), 숨은 번호 → (절 번호, 별명)).

    🔴 «숨은 번호» 가 열쇠다 — 절 번호는 파생값이라 절이 이사하면 따라 바뀐다.
       절 번호를 열쇠로 삼으면 «자리» 를 가리키게 되고, 자리는 비었다가 다시 찬다.
       숨은 번호는 «내용» 과 함께 태어나고 함께 죽는다(2026-08-18 사용자 판정).
    체계 문서의 닻만 쓴다 — 다른 폴더의 번호와 섞이지 않게 한다.
    """
    by_sec: dict[str, tuple[str, str]] = {}
    by_num: dict[str, tuple[str, str]] = {}
    for a in anchors:
        if not a["file"].startswith("documentation_system/"):
            continue
        m = SEC_NO.match(a["section"])     # 별명 절번호와 같은 규칙 (2026-09-14)
        if not m:
            continue
        sec, num, alias = m.group(1), a["num"], a["alias"]
        by_sec[sec] = (num, alias)
        by_num[num] = (sec, alias)
    return by_sec, by_num


def file_index(anchors: list[dict]) -> dict:
    """번호 → 그 닻이 «사는 파일». **전 닻**을 담는다 ([체계 §5.3.1]<!--r813540782699--> · v8.111).

    🔴 «갱신» 의 사전이다 — 경로가 이미 붙어 있으면 닻 종류를 가리지 않고 다시 채운다.
       사람이 절 참조에 경로를 붙일 수 있고, 그 경로도 기계가 유지한다(사용자 결정 2026-08-22).
       종전에는 파일 닻만 담아, 절 닻에 붙은 경로가 «죽은 파일 열쇠» 로 오보됐다.
    """
    bad = ambiguous_nums(anchors)
    return {a["num"]: a["file"] for a in anchors if a["num"] not in bad}


def attach_index(anchors: list[dict]) -> dict:
    """번호 → 파일 경로. **파일 닻만** 담는다 — «부착» 의 대상이다 ([체계 §5.3.1]<!--r813540782699--> · v8.111).

    🔴 «자리» 로 가른다 — frontmatter 면 파일 닻, 본문이면 절 닻이다
       ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021). `Tag.md` 를 읽지 않는다.
       사전은 생성물이라 읽으면 순환이 되고, 사전이 없는 첫 생성이 성립하지 않는다.
    """
    bad = ambiguous_nums(anchors)
    return {a["num"]: a["file"] for a in anchors
            if a.get("is_file") and a["num"] not in bad}


def _at(want: str, here: str, prefix: str) -> str:
    """사전의 값(문서 루트 기준)을 «참조하는 파일» 자리 기준으로 옮긴다.

    🔴 축을 가리지 않는다 (2026-08-23). `documents/` «안» 이면 그 안에서 상대경로를
       재고, «밖» 이면 루트까지 거슬러 올라간 접두를 앞에 붙인다.
       종전에는 밖이면 사전 값을 그대로 써서 `skills/` 의 링크가 매번 되돌아갔다
       (`검사 E3` 15건 — 사람이 고쳐도 다음 실행에 덮였다).
    🔴 밖에서 이은 경로는 «정규화한다» (2026-09-14 · [SDD_tag_tool §6]<!--r559592855795--> · Q-251) —
       잇기만 하면 `skills/` 를 가리킬 때 `../../documents/../skills/…` 가 남는다.
    """
    return posixpath.normpath(posixpath.join(prefix, want)) if prefix else (
        posixpath.relpath(want, here) if here else want)


def _leaves_root(rel: str, link: str) -> bool:
    """참조하는 파일(루트 상대 `rel`)에서 본 링크가 루트 «밖» 으로 나가나 — 경로 정규화 하나다(캐시 항목을 가르는 판정과 같은 꼴 · [SDD_tag_tool §11.6]<!--r247762912599-->)."""
    norm = posixpath.normpath(posixpath.join(posixpath.dirname(rel), link.split("#", 1)[0]))
    return norm == ".." or norm.startswith("../")


def unfixed_file_keys(root: Path, dead: list, away: set) -> tuple[list, list]:
    """죽은 열쇠 후보에서 «경로를 못 고쳤을 뿐» 인 것과 «판정 보류» 를 가른다 (`Q-622` · [SDD_tag_tool §11.12]<!--r952962551694-->).

    반환은 (알림 · 보류). 나머지는 그대로 죽은 열쇠다.
    🔴 규격 저장소 사전이나 밖 캐시에서 풀리면 끊긴 것이 아니다 — 형제가 없는 실행(module 만 루트)이 경로를 못 고쳤을 뿐이다.
       이 루트 · 형제 층은 묻지 않는다 — 경로 맞추기의 재료(`by_file`)가 이미 그 둘이다.
    🔴 내가 규격 저장소면 규격 층으로 풀지 않는다 — 제 사전이 낡았으면 진짜 죽은 열쇠가 숨는다.
    🔴 캐시 파일이 «없으면» 루트 밖으로 나가는 열쇠만 보류한다 — 루트 안은 이 루트의 닻으로 판정된다.
    🔴 두 층은 한 번씩만 읽는다 — 차례는 `resolve_one` 과 같다(규격이 캐시 앞).
    """
    try:
        spec_dict().resolve().relative_to(root.resolve())
        spec_ok = False                    # 내가 규격 저장소다
    except ValueError:
        spec_ok = True
    spec = {r["num"] for r in dict_rows(spec_dict())}
    cache = read_external(root)
    unfixed: list = []
    for x in dead:
        m = re.search(r"파일 열쇠 (\d{12})$", x)
        if m and (spec_ok if m.group(1) in spec else m.group(1) in cache):
            unfixed.append(x)
    pending: list = []
    if not (root / DOCS / EXT_INDEX).is_file():
        pending = [x for x in dead if x in away and x not in unfixed]
    return unfixed, pending


def _relink(line: str, by_file: dict, here: str, dead: list, rel: str,
            by_attach: dict | None = None, attach: bool = False,
            prefix: str = "", away: set | None = None) -> list:
    """한 줄의 «파일 참조» 경로를 사전에서 다시 채운다. 반환은 edits.

    표기는 `[별명](경로)<!--r번호-->` 다 — 경로는 링크 «안», 열쇠는 링크 «밖».
    열쇠가 정본이고 경로는 파생값이다.
    🔴 열쇠를 링크 «안» 에 넣지 않는다 — 넣으면 링크가 깨진다.
    🔴 못 찾은 열쇠의 링크가 루트 «밖» 으로 나가면 `away` 에 적는다 (`Q-622` · [SDD_tag_tool §11.12]<!--r952962551694-->) —
       캐시가 없을 때 보류하는 것은 그것뿐이다. 루트 안을 가리키면 이 루트의 닻만으로 판정된다.
    """
    edits = []
    for m in TAG.finditer(line):
        if m["kind"] != "r":
            continue                      # 닻은 원문이다
        if m["path"] is None:
            # 🔴 «부착» — 파일 닻을 가리키는데 경로가 없다 ([체계 §5.3.1]<!--r813540782699--> · v8.111)
            #    절 닻이면 붙이지 «않는다» — 사람이 필요할 때만 붙인다.
            #    배포되는 자산에도 붙이지 않는다(SR-63) — 배포된 자리에서 깨진다.
            if not attach or not by_attach:
                continue
            home = by_attach.get(m["num"])
            if home is None:
                continue                  # 절 닻이다
            new = _at(home, here, prefix)
            at = m.end("alias") + 1       # 닫는 `]` 바로 뒤
            edits.append((at, at, f"({new})"))
            continue
        want = by_file.get(m["num"])
        if want is None:
            what = f"{rel}: 파일 열쇠 {m['num']}"
            if what not in dead:
                dead.append(what)
            if away is not None and _leaves_root(rel, m["path"]):
                away.add(what)
            continue
        # 🔴 두 기준을 잇는다 — 사전은 «사전 자리», 링크는 «참조하는 파일 자리» 다.
        new = _at(want, here, prefix)
        if new == m["path"]:
            continue                      # 이미 맞다 — 멱등
        edits.append((m.start("path"), m.end("path"), new))
    return edits


def _code_spans(line: str) -> list[tuple[int, int]]:
    """인라인 코드 span 구간 — `백틱` 쌍이 만드는 자리.

    🔴 그 «안» 에는 열쇠를 넣지 않는다 — 코드 span 은 글자를 그대로 보여 주므로
       숨은 주석이 «화면에 그대로» 나온다(2026-08-19 사용자 관측 · 2,594건).
    """
    out, pos = [], 0
    while True:
        a = line.find("`", pos)
        if a < 0:
            break
        b = line.find("`", a + 1)
        if b < 0:
            break
        out.append((a, b))
        pos = b + 1
    return out


# ── DD-TT-07 «만들지 않는다» — 중첩을 전후로 파악한다 ──────────────
#    설계: [SDD_tag_tool §7]<!--r991805385003-->(documents/SDD/050_SDD_tag_tool/070_notation.md).
#    여기는 그 [SDD_tag_tool §7.3]<!--r189460555860--> · [SDD_tag_tool §7.4]<!--r146370381859--> 의 식을 그대로 옮긴다.

def _alias_spans(line: str) -> list[tuple[int, int]]:
    """정상 Tag 표기의 «별명 구간» `[시작, 끝)` ([SDD_tag_tool §7.2]<!--r847183426412-->)."""
    return [(m.start("alias"), m.end("alias")) for m in TAG.finditer(line)]


def keep_edit(pos: int, alias_spans: list, link_spans: list) -> bool:
    """편집 하나를 남길까 — «시작 자리» 로 판정한다 ([SDD_tag_tool §7.4]<!--r146370381859-->).

    🔴 (1)이 (2)보다 «먼저» 다. 정상 표기 `[별명](경로)<!--r번호-->` 의 별명은
       «별명 구간이면서 표시 글자 구간» 이라, 순서를 뒤집으면 정상 갱신이 함께 멈춘다.
    """
    if any(a <= pos < b for a, b in alias_spans):
        return True                        # (1) 자기 별명이다
    return not any(a <= pos < b for a, b in link_spans)   # (2) 남의 링크 «안» 이면 버린다


REF_TOKEN = re.compile(r"\[[^\]\n]*\](?:\([^)\n]*\))?<!--r\d{12,}-->")
DIFF_SHOW = 5        # 물음이 파일마다 찍는 줄 수 — 나머지는 수만(DD-TT-04)


def ref_changes(raw: str, edits: list) -> list[tuple[str, str]]:
    """한 줄의 편집을 «참조 토막» 단위의 (지금 표기, 맞출 표기)로 — 물음 출력용(Q-453).

    편집은 별명 · 경로 «구간» 이라 그대로 찍으면 어느 참조인지 안 보인다 — 감싼 참조 토막을 찾아 앞뒤를 낸다.
    감싼 토막이 없는 편집은 구간 그대로 낸다.
    """
    out, used = [], set()
    for tok in REF_TOKEN.finditer(raw):
        inner = [e for e in edits if tok.start() <= e[0] and e[1] <= tok.end()]
        if not inner:
            continue
        new = tok.group(0)
        for a2, b2, rep in sorted(inner, key=lambda e: e[0], reverse=True):
            new = new[:a2 - tok.start()] + rep + new[b2 - tok.start():]
        out.append((tok.group(0), new))
        used.update(id(e) for e in inner)
    out += [(raw[a2:b2], rep) for e in edits if id(e) not in used for a2, b2, rep in [e]]
    return out


def parallel_branch(root: Path) -> str:
    """장부에 등록된 병렬 가지면 그 이름 — 아니면 빈 글자([SDD_tag_tool §4]<!--r525482671308--> · Q-453).

    🔴 읽기만 한다 — 장부 함수를 못 부르거나 장부가 없으면 빈 글자다(세션 시작 hook 의 장부 알림과 같은 꼴).
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import number_ledger as L  # noqa: PLC0415
        orig = L.original_root(root)
        if orig is None or not (orig / L.LEDGER).is_dir():
            return ""
        b = L.current_branch(root)
        return b if b and (L.pend(orig) / L.BRANCHES / f"{L.safe_branch(b)}.json").is_file() else ""
    except Exception:                                # noqa: BLE001 — 알림이 도구를 막지 않는다
        return ""


def apply_order(edits: list) -> list:
    """한 줄의 편집을 «적용 차례» 로 — 시작 자리 순 · 겹치면 바깥만 ([SDD_tag_tool §7.7]<!--r232566107945--> (3)).

    🔴 편집은 갈래마다 따로 모여 순서가 없다 — 줄 세우지 않고 뒤에서부터 넣으면
       앞 갈래의 뒤 자리 편집이 낡은 인덱스에 들어간다(2026-10-22 · triangle_game · Q-316).
    🔴 겹치면 «바깥» 을 남긴다 — 시작이 앞선 것, 같으면 긴 것. 버린 안쪽은 다음 실행이 마저 맞춘다.
    """
    kept: list = []
    end = -1
    for e in sorted(edits, key=lambda e: (e[0], -e[1])):
        if e[0] < end:
            continue                       # 앞에 남긴 편집 «안» 에서 시작한다 — 겹침
        kept.append(e)
        end = max(end, e[1])
    return kept


def nest_count(line: str) -> int:
    """줄 하나의 «중첩 수» ([SDD_tag_tool §7.3]<!--r189460555860-->).

    🔴 Tag 의 «시작» 자리만 본다 — 표기 전체가 드는지로 재면 바깥 링크가 안쪽 표기의
       끝을 살짝 넘기는 자리에서 셈이 흔들린다. 시작은 표기마다 하나뿐이다.
    """
    spans = link_text_spans(line)
    return sum(1 for m in TAG.finditer(line)
               if any(a <= m.start() < b for a, b in spans))


def sync_refs(root: Path, by_sec: dict, by_num: dict,
              dry: bool = False,
              by_file: dict | None = None,
              by_attach: dict | None = None,
              by_alias: dict | None = None,   # 번호 → 별명 (제안·부착에 쓴다)
              infer: bool = False,
              cands: list | None = None,
              by_self: dict | None = None,
              diffs: list | None = None,
              only: set | None = None,
              left: list | None = None,
              away: set | None = None) -> tuple[list[str], list[str]]:
    """`SYNC_DIRS` 의 절 참조를 사전에 맞춘다. 반환은 (바뀐 파일, 못 찾은 참조).

    `diffs` 를 넘기면 참조마다 (파일, 줄, 지금 표기, 맞출 표기)를 모은다 — 물음이 «어디를 어떻게» 를 찍는다
    ([SDD_tag_tool §4]<!--r525482671308--> · Q-453). 반환형은 그대로라 부르는 곳이 안 깨진다.

    `only` 가 있으면 그 루트 상대 경로만 쓰고, 맞출 것이 남은 다른 파일은 쓰지 않고 `left` 에 모은다
    ([SR-261]<!--r179329797215--> · Q-565) — 남은 참조는 확정된 고침이라 알려야 한다. `diffs` 에는 둘 다 든다.

    🔴 열쇠는 «숨은 번호» 다 — 절 번호와 이름이 둘 다 파생값이라
       절이 이사하면 `§1.2` → `§1.5` 까지 따라 바뀐다.
    🔴 숨은 번호가 «아직 없는» 참조는 절 번호로 한 번 찾아 붙인다(마이그레이션).
       그 뒤로는 절 번호가 바뀌어도 숨은 번호가 자리를 지킨다.
    🔴 코드 펜스 안은 손대지 않는다 — `_live_text()` 는 «줄 수» 만 유지하므로 줄 단위로 쓴다.
    🔴 대상 폴더가 없으면 조용히 건너뛴다 — 없는 저장소를 울리면 [체계 §5.6.3]<!--r384691331686--> 의 경보 피로다.
    """
    if not any((root / n).is_dir() for n in SYNC_DIRS):
        return [], []
    mark_key = _mark_key_ref(root)
    changed: list[str] = []
    dead: list[str] = []
    # 🔴 본문이 한 겹 더 깊은 것은 두 겹 loop 를 `sync_targets` 로 뽑으며 본문을 옮기지 않아서다(Q-565 · diff 를 작게).
    for path, rel, kind in sync_targets(root):
          text = read_doc(path)
          machine = PARTIAL[kind](text) if kind in PARTIAL else set()
          lines = text.split(NL)
          live = _live_text(text).split(NL)
          hit = False
          _sp_cache: dict = {}

          def space(_c=_sp_cache, _p=path, _r=rel) -> set:
              if "s" not in _c:                 # 앞머리 빈 참조를 만났을 때만 잰다
                  _c["s"] = _space_of(root, _p, _r)
              return _c["s"]
          # 🔴 frontmatter 는 «기계가 읽는 값» 이다 — 열쇠를 넣으면 `implements` 가 깨진다.
          fm_end = 0
          if lines and lines[0].strip() == "---":
              for k in range(1, min(len(lines), 40)):
                  if lines[k].strip() == "---":
                      fm_end = k
                      break
          for i, line in enumerate(lines):
              if i <= fm_end and fm_end:
                  continue                      # frontmatter
              if i in machine:
                  continue                      # 생성 구간 — 그 생성기의 것이다(Q-315)
              _sp = directive_spans(line, "fixed")
              if not live[i] or CD.RECORD_ROW.match(line) or _sp is None:
                  continue                      # 코드 펜스 안 · 「대상」 기록 행 · 제외 표시
              raw_line = line
              # 🔴 비밀 참조도 가린다 ([DD-TT-13]<!--r131723856081--> · DD-TT-13) — 사전 이름은 비밀 절의 제목이라
              #    맞추면 그 값이 공개 문서로 옮겨진다. 가려 두면 어느 갈래도 손대지 못한다.
              _sp = _sp + secret_link_spans(line, path, root / DOCS)
              line = mask_spans(line, _sp)      # 인접 — 그 구간만 가린다 (Q-104)
              edits = []
              # 파일 참조 — 경로를 열쇠로 다시 채운다([체계 §5.3.1]<!--r813540782699--> · v8.103).
              #   `here` 는 그 «참조하는 파일» 이 놓인 폴더다.
              #   사전이 «비어도» 돈다 — 안 그러면 잘못 걸린 열쇠가 조용히 지나간다.
              # 🔴 축을 가리지 않는다 (2026-08-23) — `documents/` «안» 이면 그 안에서
              #    상대경로를 재고, «밖» 이면 루트까지의 접두를 앞에 붙인다.
              here, prefix = "", ""
              if rel.startswith(DOCS + "/"):
                  here = posixpath.dirname(rel[len(DOCS) + 1:])
              else:
                  up = posixpath.dirname(rel).count("/") + 1 if posixpath.dirname(rel) else 0
                  prefix = posixpath.join(*([".."] * up + [DOCS])) if up else DOCS
              # 🔴 부착은 `documents/` 에서만 돈다 — 배포 자산은 제외다(SR-63)
              path_edits = _relink(line, by_file or {}, here, dead, rel,
                                   by_attach, rel.startswith(DOCS + "/"), prefix, away)
              edits += path_edits
              code = _code_spans(line)
              # 🔴 코드 span 안의 «절 번호» 는 고치되 열쇠는 넣지 않는다(v8.96).
              #    표기는 `체계 §4.13.1`[Task양식]<!--r…--> 꼴이다 — 번호는 안, 열쇠는 밖.
              #    그 열쇠로 지금 번호를 찾아 span 안을 맞춘다. 안 그러면 그 참조가 조용히 낡는다.
              for a, b in code:
                  tail = SPAN_KEY.match(line, b + 1)
                  if not tail:
                      continue
                  found = by_num.get(tail.group(1))
                  if not found:
                      continue
                  ms = PREFIX_REF.search(line, a, b)
                  if ms and ms.group(2) != found[0]:
                      edits.append((ms.start(2), ms.end(2), found[0]))
              for m in PREFIX_REF.finditer(line):
                  if any(a <= m.start() < b for a, b in code):
                      continue                    # 코드 span 안 — 열쇠는 넣지 않는다(위에서 번호만 맞춘다)
                  # 🔴 그룹이 다섯이다 — 경로가 별명과 열쇠 사이에 낀다(v8.113).
                  sec, tag = m.group(2), m.group(5)
                  # 🔴 이름을 `path` 로 두지 «않는다» — 바깥 loop 의 «파일» 을 덮는다.
                  link = m.group(4) or ""
                  if tag:
                      key = tag[len("<!--r"):-len("-->")]
                      found_hit = by_num.get(key)
                      what = f"{rel}: 숨은 번호 {key}"
                  else:
                      # 🔴 열쇠가 «없다» — 절 번호로 닻을 고르는 «추론» 이다(`DD-TT-04`).
                      #    겹칠 수 있는 값으로 고르므로 틀릴 수 있다 —
                      #    기본에서는 «후보로만» 모으고 붙이지 않는다.
                      pair = by_sec.get(sec)
                      # 닻이 없는 절은 대상이 아니다 — 폐기 번호가 53건 있고 고칠 수 없다.
                      #   울리면 매 실행이 실패하고 [체계 §5.6.3]<!--r384691331686--> 의 경보 피로가 된다.
                      if not pair:
                          continue
                      # 🔴 제안은 «새 표기» 다(체계 v8.105) — 접두는 별명 «안» 으로 들어간다.
                      #    옛 형태로 제안하면 방금 옮긴 3,074건과 다시 갈라진다.
                      if cands is not None:
                          cands.append((rel, i + 1, m.group(0),
                                        f"[{(by_alias or {}).get(pair[0], pair[1])}]"
                                        f"{link}<!--r{pair[0]}-->"))
                      if not infer:
                          continue
                      hit_sec, key = (sec, pair[1]), pair[0]
                      what = ""
                      # 새 표기로 붙인다 — 접두를 밖에 두지 않는다
                      edits.append((m.start(), m.end(),
                                    f"[{(by_alias or {}).get(key, pair[1])}]"
                                    f"{link}<!--r{key}-->"))
                      continue
                  target = hit_sec if tag is None else found_hit
                  if not target:
                      # 열쇠는 «있는데» 사전에 없다 — 그 절이 사라졌다는 뜻이다
                      if what and what not in dead:
                          dead.append(what)
                      continue
                  # 🔴 접두를 «살리지 않고 옮긴다» ([체계 §5.3.1]<!--r813540782699--> · v8.105 · 2026-08-22).
                  #    종전에는 접두를 그대로 둔 채 번호만 고쳐, 은퇴한 표기를
                  #    매 실행이 되살렸다. 지금은 별명 «안» 으로 넣는다.
                  want = f"[{target[1]}]{link}<!--r{key}-->"
                  if m.group(0) == want:
                      continue                  # 이미 맞다 — 멱등
                  edits.append((m.start(), m.end(), want))
              # 🔴 `체계` 밖 표지 뒤의 맨 열쇠 꼴도 별명 꼴로 옮긴다 (2026-09-14 · [SDD_tag_tool §2]<!--r153229120598--> · Q-251).
              #    열쇠가 «있는» 꼴만이다 — 열쇠로 조회하므로 추론이 아니다. `by_num` 은 체계 닻만 담아
              #    여기서는 전 닻의 `by_alias` 로 찾는다. 못 찾으면 건드리지 않는다(`검사 D15` 의 몫).
              #    2026-09-14 전에는 `체계` 하나만 옮겨 `SyRS §1<!--r…-->` 가 본문에 굳었다.
              mk_spans = []
              for m in (mark_key.finditer(line) if mark_key else ()):
                  if any(a <= m.start() < b for a, b in code):
                      continue
                  key = m.group(5)[len("<!--r"):-len("-->")]
                  alias = (by_alias or {}).get(key)
                  if not alias:
                      continue
                  mk_spans.append((m.start(), m.end()))
                  want = f"[{alias}]{m.group(4) or ''}<!--r{key}-->"
                  if m.group(0) != want:
                      edits.append((m.start(), m.end(), want))
              if by_alias:
                  # 순수 참조 — 접두가 붙은 자리는 위에서 통째로 다시 쓰므로 피한다.
                  #   이 갈래가 `--rename` 을 흡수한다(4개 폴더 전부가 대상이다).
                  taken = [(m.start(), m.end()) for m in PREFIX_REF.finditer(line)] + mk_spans
                  edits += _realias(line, by_alias, taken, by_self, space)
              # 🔴 사람 칸을 가진 생성물은 «경로만» 맞춘다 — 표시 글자는 기계가 읽는다([SDD_tag_tool §3.6]<!--r808002707771--> · Q-315).
              #    이행 선언 «절» 칸의 `[§3.4]` 를 사전 별명으로 바꾸자 `check_docs` 가 `§N` 을 못 뽑아
              #    매핑이 조용히 비었다(2026-10-23 실물 · 되돌림). 별명 갈래가 모은 것은 버린다.
              if kind in PARTIAL:
                  edits = list(path_edits)
              # 🔴 (2) 사전 파악 — 남의 링크 «표시 글자» 안에서 시작하는 편집을 버린다
              #    ([SDD_tag_tool §7.4]<!--r146370381859-->). 갈래마다 막지 «않는» 이유는 [SDD_tag_tool §7.10]<!--r401719011174--> 대안 A 가 갖는다 —
              #    넷이 내는 편집의 «형태가 하나» 라 자리로 한 번에 판정한다.
              if edits:
                  a_sp, l_sp = _alias_spans(line), link_text_spans(line)
                  edits = [e for e in edits if keep_edit(e[0], a_sp, l_sp)]
              # 🔴 (3) 적용 — 줄 세운 «뒤» 뒤에서부터 넣는다([SDD_tag_tool §7.7]<!--r232566107945--> (3) · Q-316).
              #    갈래마다 따로 모은 목록을 그대로 뒤집으면 인덱스가 밀려 링크가 조용히 깨진다.
              edits = apply_order(edits)
              # 🔴 편집은 «원문» 에 넣는다 — 가린 줄에 넣고 그 줄을 쓰면 가린 구간이 공백으로 써진다
              #    (2026-10-26 실측 · 인접 `fixed` 링크가 사라졌다). 가림은 길이를 지켜 자리가 같다.
              line = raw_line
              before = nest_count(line) if edits else 0
              for a2, b2, rep in reversed(edits):   # 시작 자리 순이라 뒤에서부터면 인덱스가 안 밀린다
                  line = line[:a2] + rep + line[b2:]
              # 🔴 (4) 사후 파악 — «없던 중첩» 이 생겼으면 그 줄을 통째로 되돌린다
              #    ([SDD_tag_tool §7.5]<!--r560702571938-->). 되돌리는 단위가 «줄» 인 것은 원본이 그 단위로만 남아서다.
              #    «같으면 둔다» — 원래 중첩이던 줄의 별명 갱신은 수를 안 늘린다.
              if edits and (after := nest_count(line)) > before:
                  dead.append(f"중첩:{rel}:{i + 1} — 중첩 {before} -> {after}")
                  line, edits = lines[i], []
              if edits:
                  lines[i] = line
                  hit = True
                  if diffs is not None:
                      diffs.extend((rel, i + 1, old, new) for old, new in ref_changes(raw_line, edits))
          if not hit:
              continue
          if only is not None and rel not in only:
              if left is not None:
                  left.append(rel)          # 고르지 않았다 — 쓰지 않고 알린다(SR-261)
              continue
          if not dry:
              path.write_bytes(NL.join(lines).encode("utf-8"))
          changed.append(rel)
    return changed, dead


def sync_targets(root: Path):
    """동기화가 훑는 파일 — `(파일, 루트 상대 경로, frontmatter 종류)` 를 낸다.

    🔴 «고른 파일» 이 대상 안인지 가르는 것도 이 목록이다 — 사본을 두면
       훑는 자리와 맞대는 자리가 갈린다([DD-TT-04]<!--r525482671308--> · Q-565).
    """
    seen: set = set()
    for base in [d for d in (root / n for n in SYNC_DIRS) if d.is_dir()]:
        for path in iter_docs(base):
            if path in seen or path.name == INDEX:
                continue                      # 사전은 생성물이다
            head = path.read_bytes()[:400].decode('utf-8', 'replace')
            mt = FM_TYPE.search(head)
            kind = mt.group(1) if mt else None
            if kind in GENERATED and kind not in PARTIAL:
                continue                      # 색인도 생성물이다
            seen.add(path)
            yield path, path.relative_to(root).as_posix(), kind


sync_skills = sync_refs   # 옛 이름 — 부르는 곳이 남아 있을 수 있다(인자 `--sync-skills` 와 같은 방식)


# ── 파일 닻 — frontmatter 에 심는다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021) ───────────────
# 🔴 «자리» 가 종류를 정한다 — frontmatter 면 파일 닻, 본문이면 절 닻이다.
#    별명을 갖지 않으므로 사람이 고를 값이 없고, 그래서 전량을 기계가 심는다.
FM_TAG = re.compile(r"^tag: (t\d{12,})\s*$", re.M)
FM_AFTER = re.compile(r"^status: [^\[\n]*$", re.M)    # 목록형 status 는 규격 밖이다
FM_FALLBACK = re.compile(r"^type: \S+$", re.M)


def _fm_span(text: str) -> tuple[int, int] | None:
    """frontmatter 의 `[시작, 끝)` — 없으면 None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 3)
    return (4, end + 1) if end > 0 else None


def plant_anchor(text: str, num: str) -> str | None:
    """frontmatter 에 닻을 심는다. 이미 있거나 심을 자리가 없으면 None (멱등)."""
    span = _fm_span(text)
    if span is None:
        return None
    a, b = span
    head = text[a:b]
    if FM_TAG.search(head):
        return None                              # 이미 있다 — 번호를 «바꾸지» 않는다
    m = FM_AFTER.search(head) or FM_FALLBACK.search(head)
    if not m:
        return None
    at = a + m.end()
    return text[:at] + "\ntag: " + num + text[at:]


def plant_targets(base: Path, root: Path):
    """심기가 훑는 파일 — `(파일, 루트 상대 경로)` 를 낸다.

    🔴 «발췌 사본» 은 뺀다 — `module_task/` 는 상위 항목에서 만들어지는 사본이라
       닻을 지니면 한 번호가 여러 자리를 준다([체계 §5.3.1]<!--r813540782699--> 「배포본은 닻을 갖지 않는다」).
    🔴 밖 이름 캐시도 뺀다 — git 밖 생성물이라 닻 자리가 아니다([SDD_tag_tool §11.7]<!--r756746961095-->).
    🔴 «고른 파일» 이 대상 안인지 가르는 것도 이 목록이다 — 사본을 두면 훑는 자리와 맞대는 자리가 갈린다([DD-TT-04]<!--r525482671308-->).
    """
    for f in iter_docs(base):
        rel = f.relative_to(root).as_posix()
        if "/module_task/" in rel or f.name == EXT_INDEX:
            continue
        yield f, rel


def plantable(text: str) -> bool:
    """심기가 닻을 둘 수 있는 문서인가 — 이미 닻이 있거나, 지금 심으면 심어진다.

    🔴 판정을 따로 세우지 않는다 — 심기 함수에 물어 같은 답을 낸다([DD-TT-15]<!--r780546173969-->).
       frontmatter 가 없는 파일은 대상 밖이다 — `--plant-anchors --file` 이 그 경로를 거부한다([SR-274]<!--r571418383840-->).
    """
    span = _fm_span(text)
    if span is None:
        return False
    return bool(FM_TAG.search(text[span[0]:span[1]])) or plant_anchor(text, "t" + "0" * 12) is not None


def plant_all(base: Path, root: Path, taken: set, dry: bool = False,
              only: set | None = None) -> list[str]:
    """`documents/` 아래 모든 `.md` 에 닻을 심는다 — 이미 있으면 건드리지 않는다.

    🔴 `dry` 면 «심을 파일» 만 내고 쓰지 않는다 — 미리 보기([DD-TT-04]<!--r525482671308-->)와 물음의 남은 몫([DD-TT-15]<!--r780546173969-->)이 이 길을 쓴다.
    🔴 `only` 가 있으면 그 루트 상대 경로만 심는다 — 고른 파일 밖은 바이트가 그대로다([SR-274]<!--r571418383840-->).
    """
    import secrets
    done = []
    for f, rel in plant_targets(base, root):
        if only is not None and rel not in only:
            continue
        text = read_doc(f)
        while True:
            num = "t" + str(secrets.randbelow(9 * 10 ** 11) + 10 ** 11)
            if num[1:] not in taken:
                break
        new = plant_anchor(text, num)
        if new is None:
            continue
        taken.add(num[1:])
        if not dry:
            f.write_bytes(new.encode("utf-8"))
        done.append(rel)
    return done


# ── 머리글 표 «선언» 심기 (Q-229 · 2026-09-09) ─────────────────────────
HEAD_TABLE_MARK = "<!--tag:head_table-->"


def plant_head_tables(base: Path, root: Path) -> list[str]:
    """머리글 표 «바로 위» 에 선언을 심는다 — 판정은 `check_docs` 가 한다.

    🔴 «대체» 가 아니라 «대조» 다 — 추론(규칙 `E`)은 그대로 돌고
       둘이 갈리면 `검사 D44` 가 짚는다. 마커가 추론을 가리면 그 판정이 굳어
       **되물을 수 없게 된다**([head_table_marker 계획서 §3]<!--r561733460529-->).
    🔴 «순환» 을 이렇게 푼다 — 어느 표가 머리글 표인지는 지금 푸는 문제 자체다.
       규칙 `E` 로 **한 번** 판정해 심고, 그 뒤로는 조회한다(`--plant-anchors` 와 같은 꼴).
    🔴 멱등이다 — 이미 있으면 건드리지 않는다. 표를 못 찾으면 아무것도 안 한다.
    🔴 번호가 «없다» — 이름의 원본이 아니라 도구 신호라 배포본에 실려도 된다
       ([SR-61] 밖 · 체계 「기계 지시 표시도 링크 보수다」).
    """
    from check_docs import head_table_span, load

    done = []
    for f in iter_docs(base):
        rel = f.relative_to(root).as_posix()
        if "/module_task/" in rel:
            continue                       # 발췌 사본 — 원본이 따로 있다
        # 🔴 «생성물» 은 건너뛴다 — 붙여도 다음 생성 때 사라져 «무한 왕복» 이 된다.
        #    착수 당일 실측: `Tag.md` 둘이 매 실행마다 다시 심겼다(예정 `Q-114` 가 예고한 자리다).
        if _is_generated(read_doc(f)):
            continue
        doc = load(f, root)
        span = head_table_span(doc.lines, doc.in_fence)
        if span is None:
            continue                       # 머리글 표가 없다 — 심을 자리가 아니다
        a = span[0]
        if a > 0 and doc.lines[a - 1].strip() == HEAD_TABLE_MARK:
            continue                       # 이미 있다
        lines = list(doc.lines)
        lines.insert(a, HEAD_TABLE_MARK)
        text = "\n".join(lines)
        if f.read_bytes().endswith(b"\n"):
            text += "\n"
        f.write_bytes(text.encode("utf-8"))
        done.append(rel)
    return done


# ── 전환 — 열쇠 «없는» .md 링크에 열쇠를 붙인다 ([체계 §5.3.1]<!--r813540782699--> · SR-55) ──────────
# 🔴 «추론» 이 아니라 «조회» 다 — 링크의 경로가 목적지를 하나로 확정한다.
#    절 참조의 `--auto-key` 가 기본에서 꺼진 근거(겹칠 수 있는 값으로 고른다)는
#    여기 해당하지 않는다.
PLAIN_LINK = re.compile(
    r"\[(?P<text>[^\[\]\n]{1,80})\]\((?P<path>[^)\n]+\.md)\)(?!<!--[tr]\d)")
SEC_IN_TEXT = re.compile(r"§[\d.]+")
# 발췌 사본은 대상이 아니다 — 원본이 따로 있다.
SKIP_PARTS = ("/module_task/",)


def _is_generated(text: str) -> bool:
    """생성 색인인가 — 다음 실행에 덮이므로 손으로 붙일 자리가 아니다.

    🔴 «이름» 이 아니라 «type» 으로 가른다. `CHANGELOG.md` 넷 중 생성물은 하나뿐이고,
       이름으로 걸렀더니 손으로 쓰는 누적 변경이력 78곳이 통째로 빠졌다(2026-08-23 실측).
    🔴 목록을 «여기 다시 적지 않는다» — `GENERATED` 를 본다(2026-08-24).
       종전에는 정규식에 따로 박혀 있어 그 상수와 **다른 목록**을 갖고 있었다.
    """
    return _fm_type(text) in GENERATED


def _fm_type(text: str) -> str | None:
    """frontmatter 의 `type` — 없으면 None."""
    end = text.find(NL + "---" + NL, 3) if text.startswith("---" + NL) else -1
    head = text[:end] if end > 0 else ""
    m = FM_TYPE.search(head)
    return m.group(1) if m else None


def _machine_lines(text: str) -> set | None:
    """사람 칸을 가진 생성물이면 «생성 구간» 의 줄 번호 — 아니면 None (`PARTIAL` · Q-315)."""
    fn = PARTIAL.get(_fm_type(text))
    return fn(text) if fn else None


def _head_table_end(lines: list, mask: list) -> int | None:
    """머리글 표의 «마지막 줄 번호» — 표가 없으면 None.

    🔴 «첫 표» 를 머리글 표로 본다 — [체계 §5.1.1]<!--r561244327749--> 이 그것을 문서 맨 앞에 두라고 정하므로
       생성 표는 언제나 그 «뒤» 에 온다. 위치 규약이 곧 경계다.
    🔴 실측(2026-09-01 · 생성 색인 7파일 전수) — 첫 표 «뒤» 의 열쇠 없는 링크 2,194건이
       **전부 `Tag.md` 사전 본문**이었다. 그 자리는 열쇠가 없는 것이 맞다(사전이 경로를 나열한다).
       그래서 「첫 표까지」로 좁혀도 잃는 것이 없다 — 경계 주석을 새로 두는 안은 기각했다.
    """
    start = next((i for i, l in enumerate(lines)
                  if not mask[i] and l.lstrip().startswith("|")), None)
    if start is None:
        return None                      # 표가 없다 — 판정이 안 서면 종전 동작이다
    end = start
    for i in range(start, len(lines)):
        if mask[i] or not lines[i].lstrip().startswith("|"):
            break
        end = i
    return end


def convert_targets(base: Path, root: Path):
    """전환이 훑는 파일 — `(파일, 루트 상대 경로)` 를 낸다.

    🔴 «고른 파일» 이 대상 안인지 가르는 것도 이 목록이다 — 사본을 두면
       훑는 자리와 맞대는 자리가 갈린다([DD-TT-04]<!--r525482671308-->).
    """
    axes = [base] + [root / d for d in ("skills", "profiles", "directives")]
    for top in [d for d in axes if d.is_dir()]:
        for f in iter_docs(top):
            rel = f.relative_to(root).as_posix()
            if any(x in "/" + rel for x in SKIP_PARTS):
                continue
            yield f, rel


def convert_links(base: Path, root: Path, by_anchor: dict,
                  dry: bool = False, only: set | None = None) -> tuple[list, list]:
    """`.md` 링크에 열쇠를 붙인다. 반환은 (고친 곳, 사람 판단이 필요한 곳).

    🔴 «동기화» 와 같은 축을 돈다([체계 §5.3.1]<!--r813540782699-->) — `documents/` 밖에도 참조가 산다.
       열쇠는 주석이라 배포된 자리에서도 깨지지 않는다. 경로를 «새로» 붙이는
       부착과는 다르다([SR-63]).
    🔴 `only` 가 있으면 그 루트 상대 경로만 고친다 — 고른 파일 밖은 바이트가 그대로다([SR-260]<!--r774861610766-->).
    """
    done, ask = [], []
    for f, rel in convert_targets(base, root):
        if only is not None and rel not in only:
            continue
        raw = read_doc(f)
        lines = raw.split(NL)
        mask = fence_mask(lines)
        # 🔴 생성 색인은 «통째» 가 아니다 — 머리글 표는 사람이 쓴다 ([체계 §5.2.4]<!--r105895485722-->).
        #    `검사 D15` 가 2026-08-24(`v8.128`)에 파일 단위 면제를 걷었는데
        #    이 도구만 파일 단위로 남아, 새 저장소마다 사람이 손으로 붙여야 했다.
        limit = len(lines)
        # 🔴 사람 칸을 가진 생성물은 «첫 표까지» 가 아니라 «생성 구간 밖» 전부다 (Q-315).
        machine = _machine_lines(raw)
        if _is_generated(raw) and machine is None:
            end = _head_table_end(lines, mask)
            if end is None:
                continue             # 머리글 표가 없다 — 손댈 자리가 없다
            limit = end
        hit = False
        for i, line in enumerate(lines):
            if i > limit:
                break                # 여기부터는 생성 구역이다
            if machine and i in machine:
                continue             # 생성 구간 — 그 생성기의 것이다
            # 🔴 «낱말» 이 아니라 «지시» 를 본다 — 본문이 `no_check` 를 설명할 수 있다.
            _sp = directive_spans(line, "no_check")
            if mask[i] or _sp is None:
                continue
            line = mask_spans(line, _sp)   # 인접 — 그 구간만 가린다 (Q-104)
            if CD.RECORD_ROW.search(line):
                continue                 # 「대상」 기록 행 — 그때의 사실이다
            bare = strip_code_spans(line)
            edits = []
            for m in PLAIN_LINK.finditer(bare):
                tgt = (f.parent / m["path"].split("#")[0]).resolve()
                num = by_anchor.get(tgt)
                if not num:
                    continue             # 닻이 없는 목적지 — 규격상 «바닥» 이다
                if SEC_IN_TEXT.search(m["text"]):
                    ask.append(f"{rel}:{i + 1} — 표시 글자가 절을 말한다: {m['text']}")
                    continue             # 파일인지 절인지 사람이 가른다
                edits.append((m.end(), "<!--r" + num + "-->"))
            # 🔴 «원문» 에 넣는다 — 가린 줄에 넣고 쓰면 인접 `no_check` 링크가 공백으로 써진다(2026-10-26 실측)
            line = lines[i]
            for at, ins in reversed(edits):
                line = line[:at] + ins + line[at:]
            if edits:
                lines[i] = line
                hit = True
                done.append(f"{rel}:{i + 1}")
        if hit and not dry:
            f.write_bytes(NL.join(lines).encode("utf-8"))
    return done, ask


# ── 접기 — 한 줄에 여럿인 닻을 하나로 되돌린다 ([체계 §5.3.1]<!--r813540782699--> 「다중 닻」 · ADR-DS-0025) ──
#    🔴 «통과 상태» 를 없애는 일이다 — 합류가 남긴 것이지 사람이 두려던 것이 아니다.


def _git_out(root: Path, *args) -> str:
    """`git` 을 부르고 성공했을 때만 표준출력을 낸다 — 실패는 빈 문자열이다."""
    import subprocess
    try:
        r = subprocess.run(["git", "-C", str(root), *args],
                           capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=20)
    except (OSError, subprocess.SubprocessError):
        return ""
    return r.stdout if r.returncode == 0 else ""


def remote_nums(root: Path, rel: str) -> set:
    """그 파일의 «들어온 쪽» 닻 번호 — 못 가르면 빈 집합이다.

    🔴 «못 가르는 것이 정상» 이다 — 합류 맥락이 아니면 2단(참조 수)으로 물러선다.
       충돌 «중» 은 `MERGE_HEAD`, 커밋 «뒤» 는 마지막 합류의 두 번째 부모다.
    """
    text = _git_out(root, "show", "MERGE_HEAD:" + rel)
    if not text:
        head = _git_out(root, "log", "--merges", "-1", "--format=%H").strip()
        if head:
            text = _git_out(root, "show", head + "^2:" + rel)
    if not text:
        return set()
    return {m["num"] for m in TAG.finditer(text) if m["kind"] == "t"}


def _fuse_pick(nums: list, remote: set, used: dict) -> str:
    """남길 닻 하나 — 2단이다 ([SDD_tag_tool §10.3]<!--r791706744241-->).

    🔴 판정에 «저장소 상태» 를 안 쓴다 — 쓰면 양쪽 실행이 갈린다.
       1단은 그 파일의 git 사실이고, 2단은 그 저장소 안에서 되풀이된다.
    """
    cand = [n for n in nums if n in remote] or list(nums)
    return sorted(cand, key=lambda n: (-used.get(n, 0), n))[0]


def _fuse_groups(spans: list) -> dict:
    """한 줄의 닻을 표시 글자로 묶는다 — 접을 수 있는 것은 같은 묶음 안뿐이다 ([SDD_tag_tool §10.3]<!--r791706744241-->).

    🔴 합류의 잔재는 같은 제목에서 나와 표시가 같다. 표시가 다르면 다른 것을 가리키는 닻일 수 있다 —
       한 줄의 대기열 번호 둘을 접어 옛 칸 글의 번호가 바뀌고 사전 행이 사라졌다(2026-11-07 · 검사가 안 울었다).
    """
    groups: dict = {}
    for m in spans:
        groups.setdefault(m["alias"].strip(), []).append(m)
    return groups


def fuse_anchors(root: Path, refs: list, dry: bool = False, held: list | None = None) -> tuple:
    """한 줄의 닻 여럿을 표시가 같은 것끼리 접고 그 번호의 참조를 옮긴다.

    반환은 (접은 자리, 옮긴 참조 자리). **접을 것이 없으면 아무것도 안 한다.**
    `held` 를 주면 표시가 다른 닻이 남은 줄을 거기 모은다 — 부르는 쪽이 찍는다.
    🔴 «번호만 버리지 않는다» — 참조를 데려가지 않는 접기는 «하나 죽이기» 다.
    """
    from collections import Counter
    used = Counter(r["num"] for r in refs)
    axes = [d for d in (root / n for n in SYNC_DIRS) if d.is_dir()]
    moved: dict = {}                      # 접힌 번호 → 남은 번호
    fused: list = []
    for top in axes:
        for f in iter_docs(top):
            rel = f.relative_to(root).as_posix()
            if f.name == INDEX or any(x in "/" + rel for x in SKIP_PARTS):
                continue
            lines = read_doc(f).split(NL)
            mask = fence_mask(lines)
            hit = False
            remote: set = set()
            for i, line in enumerate(lines):
                if mask[i]:
                    continue
                spans = [m for m in TAG.finditer(line) if m["kind"] == "t"]
                if len(spans) < 2:
                    continue
                if not remote:
                    remote = remote_nums(root, rel)
                groups = _fuse_groups(spans)
                drop = []
                for members in groups.values():
                    if len(members) < 2:
                        continue
                    nums = [m["num"] for m in members]
                    keep = _fuse_pick(nums, remote, used)
                    for m in members:
                        if m["num"] != keep:
                            drop.append(m)
                            moved[m["num"]] = keep
                    fused.append(rel + ":" + str(i + 1) + " — " +
                                 " · ".join(n for n in nums if n != keep) +
                                 " → " + keep)
                if drop:
                    out, at = [], 0
                    for m in sorted(drop, key=lambda x: x.start()):
                        out.append(line[at:m.start()])
                        at = m.end()
                    out.append(line[at:])
                    lines[i] = "".join(out)
                    hit = True
                if len(groups) > 1 and held is not None:
                    held.append(rel + ":" + str(i + 1) + " — " +
                                " · ".join(f"[{alias}]" for alias in groups))
            if hit and not dry:
                f.write_bytes(NL.join(lines).encode("utf-8"))
    if not moved:
        return [], []
    # 참조를 데려간다 — 접힌 번호를 가리키던 자리를 남은 번호로
    carried: list = []
    for top in axes:
        for f in iter_docs(top):
            rel = f.relative_to(root).as_posix()
            if f.name == INDEX or any(x in "/" + rel for x in SKIP_PARTS):
                continue
            raw = read_doc(f)
            out = raw
            for old, new in moved.items():
                out = out.replace("<!--r" + old + "-->", "<!--r" + new + "-->")
            if out != raw:
                carried.append(rel)
                if not dry:
                    f.write_bytes(out.encode("utf-8"))
    return fused, carried


def anchor_by_file(base: Path) -> dict:
    """해석된 파일 경로 → 그 파일의 «파일 닻» 번호."""
    out = {}
    for f in iter_docs(base):
        raw = read_doc(f)
        if not raw.startswith("---" + NL):
            continue
        end = raw.find(NL + "---" + NL, 3)
        m = FM_TAG.search(raw[:end + 1]) if end > 0 else None
        if m:
            out[f.resolve()] = m.group(1)[1:]
    return out


def _doc_roots(root: Path) -> list[Path]:
    """`documents/` 를 가진 루트 «전부» — 하나면 그것 하나 ([SR-53]).

    🔴 판정을 **베끼지 않는다** — `check_docs.find_doc_roots` 가 정본이다.
       그쪽은 git 이 아는 파일만 보고 `node_modules` 안의 `documents` 를 거른다.
       사본을 두면 두 도구가 «다른 루트 집합» 을 보게 된다.
    🔴 못 불러와도 «막지 않는다» — 종전처럼 루트 하나로 돈다(SR-27 과 같은 선).
    🔴 **판정도 «안전 처리» 도 베끼지 않는다** (Q-125 · 2026-08-27) —
       `check_docs.doc_roots_or_self` 로 위임한다. 종전에는 이 함수가 사본이었고,
       나머지 넷을 고치며 사본이 **다섯 벌**이 될 뻔했다.
    """
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_docs import doc_roots_or_self
        return doc_roots_or_self(root, DOCS)
    except Exception:
        return [root]


# ── 본문 추적 ID 의 후보와 고른 행만 적용 ([DD-DS-11]<!--r549198146629--> · [DD-RM-102]<!--r498806328453--> · 2026-12-04) ──
#   🔴 읽는 자리는 `check_docs.trace_body_hits` 하나다 — `검사 D72` 와 후보가 같은 자리를 본다.
_APPLY_EDGE_BEFORE = re.compile(r"[A-Za-z0-9_\-\[]")
_APPLY_EDGE_AFTER = re.compile(r"[A-Za-z0-9_\-]")
_APPLY_SEP_LEAD = " \t·,"   # 줄임꼴 후보의 바꿀 글자가 시작하는 구분자 — 앞 경계를 보지 않는다(13.14.2)


def trace_candidates(root: Path) -> list[tuple[str, int, str, str]]:
    """사슬 문서 본문의 맨 추적 ID → (파일, 줄, 지금 글자, 붙일 표기) · `--suggest-refs` 의 후보 행.

    🔴 링크 표시 글자 안의 ID 는 후보가 아니다 — 까닭만 알린다([SDD_RM §13.14]<!--r498806328453-->).
    🔴 번호가 하나로 정해질 때만 후보다 — 고른 행은 그대로 적용되므로 틀린 번호는 틀린 Tag 가 된다.
       못 찾거나 둘이면 후보로 내지 않고 까닭을 알린다(까닭 셋은 [SDD_RM §13.13]<!--r104840435013--> 13.13.6).
    """
    docs = root / "documents"
    if not docs.is_dir():
        return []
    numbers = cd_id_anchor_numbers(str(root))
    out: list[tuple[str, int, str, str]] = []
    for path in iter_docs(docs):
        try:
            doc = cd_load(path, root)
        except (OSError, UnicodeDecodeError):
            continue
        rel = path.relative_to(root).as_posix()
        for i, s, e, tid, in_link, keep in cd_trace_body_hits(doc):
            if in_link:
                # 🔴 그 자리를 바꾸면 링크 표시 글자 안에 Tag 가 생긴다 — `검사 D15` 의 지적을 도구가 만든다(13.14)
                print(DL.t("gen_tags.trace_in_link_text", rel=rel, line=i + 1, tid=tid), file=sys.stderr)
                continue
            nums = numbers.get(tid, ())
            if len(nums) != 1:
                print(DL.t("gen_tags.trace_unresolved", rel=rel, line=i + 1, tid=tid, count=len(nums)),
                      file=sys.stderr)
                continue
            # 줄임꼴은 바꿀 글자가 구분자부터다 — 구분자는 남기고 번호만 Tag 로(13.14 · 13.14.2)
            out.append((rel, i + 1, doc.lines[i][s:e], f"{keep}[{tid}]<!--r{nums[0]}-->"))
    return out


def apply_refs(root: Path, tsv: Path) -> int:
    """판별한 후보 파일의 «남은 행만» 적용한다 — 줄에 «지금 글자» 가 그대로일 때만 바꾼다(DD-DS-11).

    🔴 줄 번호만 믿지 않는다 — 후보를 낸 뒤 문서가 고쳐졌으면 그 행을 건너뛰고 알린다.
    🔴 한 줄에 같은 글자가 둘이면 행마다 앞에서부터 하나씩 — 방금 넣은 표기 안은 다시 찾지 않는다.
    """
    rows: dict[str, dict[int, list[tuple[str, str]]]] = {}
    for raw in tsv.read_text(encoding="utf-8").splitlines():
        parts = raw.split("\t")
        if len(parts) != 4 or not parts[1].isdigit():
            continue
        rows.setdefault(parts[0], {}).setdefault(int(parts[1]), []).append((parts[2], parts[3]))
    applied, skipped = 0, []
    for rel, by_line in rows.items():
        path = root / rel
        if not path.is_file():
            skipped += [(rel, ln, b) for ln, pairs in by_line.items() for b, _ in pairs]
            continue
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        touched = False
        for ln, pairs in by_line.items():
            if not 1 <= ln <= len(lines):
                skipped += [(rel, ln, b) for b, _ in pairs]
                continue
            line, done = lines[ln - 1], []          # done = 넣은 표기의 범위
            for before, after in pairs:
                pos, hit = 0, -1
                while True:
                    k = line.find(before, pos)
                    if k < 0:
                        break
                    pos = k + 1
                    if any(a <= k < b for a, b in done):
                        continue
                    # 앞 경계는 바꿀 글자가 구분자로 시작하면 보지 않는다 — 줄임꼴의 `·15` 는 앞이 `4` 다(13.14.2)
                    if k and before[0] not in _APPLY_SEP_LEAD and _APPLY_EDGE_BEFORE.match(line[k - 1]):
                        continue
                    nxt = line[k + len(before):k + len(before) + 1]
                    if nxt and _APPLY_EDGE_AFTER.match(nxt):
                        continue
                    hit = k
                    break
                if hit < 0:
                    skipped.append((rel, ln, before))
                    continue
                line = line[:hit] + after + line[hit + len(before):]
                shift = len(after) - len(before)
                done = [(a + shift, b + shift) if a > hit else (a, b) for a, b in done]
                done.append((hit, hit + len(after)))
                applied += 1
            if line != lines[ln - 1]:
                lines[ln - 1], touched = line, True
        if touched:
            path.write_bytes("".join(lines).encode("utf-8"))
    for rel, ln, before in skipped:
        print(DL.t("gen_tags.apply_skipped", rel=rel, line=ln, before=before), file=sys.stderr)
    print(DL.t("gen_tags.apply_done", applied=applied, skipped=len(skipped)), file=sys.stderr)
    return 1 if skipped else 0


def convert_anchor_map(root: Path, siblings: list[Path] | None = None) -> dict:
    """전환이 붙일 번호 — 경로 → 파일 닻. 형제 루트의 파일 닻도 담는다.

    🔴 경로가 형제 루트에 들면 그 루트의 파일 닻을 본다 (v8.250 · [SR-55]<!--r788271081410--> · [SDD_tag_tool §6]<!--r559592855795-->).
       이 루트만 담으면 Top 에서 module 로 가는 링크가 «닻 없는 목적지» 로 읽혀 열쇠가 안 붙는다.
    """
    by_path = anchor_by_file(root / DOCS)
    for q in siblings or []:
        if q.resolve() != root.resolve():
            for p, n in anchor_by_file(q / DOCS).items():
                by_path.setdefault(p, n)
    return by_path


def match_chosen(root: Path, roots: list[Path], chosen: list[str], targets) -> list[tuple[Path, set]] | None:
    """고른 경로를 루트마다 «그 루트 상대 경로» 집합으로 맞댄다 — 하나라도 안 맞으면 알리고 None.

    `targets(r)` 는 그 모드가 훑는 루트 상대 경로를 낸다(전환 · 동기화가 저마다 자기 목록을 준다).
    🔴 «먼저 다 맞대고, 그 다음 쓴다» — 경로 하나라도 없거나 대상 밖이면 아무 파일도 쓰지 않는다.
       오타가 «0곳 고침» 으로 통과하면 손으로 맞출 링크를 놓친다([DD-TT-04]<!--r525482671308-->).
    """
    want = {Path(c.replace("\\", "/")).as_posix() for c in chosen}   # `./a.md` · `a\b.md` 도 같은 꼴로
    # 루트마다 «그 루트 상대 경로 → 저장소 상대 경로»
    plan: list[tuple[Path, set]] = []
    seen: set = set()
    for r in roots:
        prefix = r.relative_to(root).as_posix()
        prefix = "" if prefix == "." else prefix + "/"
        mine = set()
        for rel in targets(r):
            full = prefix + rel
            if full in want:
                mine.add(rel)
                seen.add(full)
        plan.append((r, mine))
    bad = 0
    for c in sorted(want - seen):
        key = "gen_tags.file_missing" if not (root / c).is_file() else "gen_tags.file_out_of_scope"
        print(DL.t(key, path=c), file=sys.stderr)
        bad += 1
    if bad:
        print(DL.t("gen_tags.file_nothing_written", count=bad), file=sys.stderr)
        return None
    return plan


def convert_chosen(root: Path, chosen: list[str], dry: bool) -> int:
    """고른 파일 안의 열쇠 없는 링크에만 열쇠를 붙인다 — 사전은 쓰지 않는다([DD-TT-04]<!--r525482671308--> · [SR-260]<!--r774861610766-->).

    🔴 사전을 쓰지 않는다 — 사전은 공유 파일이라 범위를 좁힌 부름이 쓰면 `--refs-only` 와 같은 까닭으로
       [DD-DS-10]<!--r638945300112--> 와 어긋난다. 참조 수는 다음 전체 생성이 맞춘다.
    """
    roots = _doc_roots(root)
    plan = match_chosen(root, roots, chosen, lambda r: (rel for _f, rel in convert_targets(r / DOCS, r)))
    if plan is None:
        return 1
    total = 0
    for r, mine in plan:
        if not mine:
            continue
        prefix = r.relative_to(root).as_posix()
        prefix = "" if prefix == "." else prefix + "/"
        done, ask = convert_links(r / DOCS, r, convert_anchor_map(r, roots), dry=dry, only=mine)
        total += len(done)
        if dry:
            for item in done:
                print(DL.t("gen_tags.convert_at", item=prefix + item))
        for item in ask:
            print(DL.t("gen_tags.convert_ask", item=prefix + item), file=sys.stderr)
    print(DL.t("gen_tags.convert_done", count=total) if total else DL.t("gen_tags.convert_none"))
    return 0


def plant_chosen(root: Path, chosen: list[str], dry: bool) -> int:
    """고른 파일에만 파일 닻을 심는다 — 사전은 쓰지 않는다([DD-TT-04]<!--r525482671308--> · [SR-274]<!--r571418383840-->).

    🔴 맞대는 대상은 심기가 훑는 목록 가운데 닻을 둘 수 있는 문서다 — frontmatter 가 없으면 «대상 밖» 이다.
    🔴 번호는 모든 루트에서 쓰인 것을 피한다 — 번호는 저장소 전체에서 겹치면 안 된다.
    """
    roots = _doc_roots(root)

    def _targets(r: Path):
        for f, rel in plant_targets(r / DOCS, r):
            if plantable(read_doc(f)):
                yield rel

    plan = match_chosen(root, roots, chosen, _targets)
    if plan is None:
        return 1
    taken: set = set()
    for r in roots:
        anchors, refs = scan(r)
        taken |= {x["num"] for x in anchors} | {x["num"] for x in refs}
    total = 0
    for r, mine in plan:
        if not mine:
            continue
        prefix = r.relative_to(root).as_posix()
        prefix = "" if prefix == "." else prefix + "/"
        planted = plant_all(r / DOCS, r, taken, dry=dry, only=mine)
        total += len(planted)
        if dry:
            for rel in planted:
                print(DL.t("gen_tags.plant_at", path=prefix + rel))
    # 미리 보기는 «심었다» 를 쓰지 않는다 — 아무것도 안 썼다.
    done = "gen_tags.plant_would" if dry else "gen_tags.plant_done"
    print(DL.t(done, count=total) if total else DL.t("gen_tags.plant_none"))
    return 0


def sync_chosen(root: Path, a) -> int:
    """고른 파일 안의 열쇠 있는 참조만 사전에 맞춘다 — 사전은 쓰지 않는다([DD-TT-04]<!--r525482671308--> · [SR-261]<!--r179329797215-->).

    🔴 사전 재료(닻 · 형제 · 밖 별명)는 저장소 전체에서 나오므로 `run_root` 를 거친다 — 경로만 먼저 다 맞댄다.
    🔴 맞출 것이 남은 다른 파일은 쓰지 않고 «파일:줄» 로 알린 뒤 1 — 그 참조는 확정된 고침이라 남기면 낡는다.
       남은 것은 모든 루트에서 센다(닻이 옮겨 간 결과는 루트를 가리지 않는다).
    """
    roots = _doc_roots(root)
    plan = match_chosen(root, roots, a.only_files, lambda r: (rel for _p, rel, _k in sync_targets(r)))
    if plan is None:
        return 1
    a.sync_refs = a.refs_only = True                 # 사전은 쓰지 않는다 — `--refs-only` 와 같은 갈래로 돌아간다
    rc = 0
    for r, mine in plan:
        if len(roots) > 1:
            print(DL.t("gen_tags.root_header", root=r.relative_to(root).as_posix() or "."))
        a.only_sync = mine
        rc |= run_root(r, a, roots)
    return rc


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help=DL.t("gen_tags.help.check"))
    ap.add_argument("--sync-refs", "--sync-skills", action="store_true",
                    dest="sync_refs",
                    help=DL.t("gen_tags.help.sync_refs"))
    ap.add_argument("--refs-only", action="store_true", dest="refs_only",
                    help=DL.t("gen_tags.help.refs_only"))
    ap.add_argument("--rename", action="store_true",
                    help=DL.t("gen_tags.help.rename"))
    # 🔴 «추론» 은 기본에서 뺀다(`DD-TT-04`) — 조회는 열쇠로 대상이 확정되지만
    #    추론은 겹칠 수 있는 값으로 고르므로 틀릴 수 있다.
    ap.add_argument("--auto-key", action="store_true",
                    help=DL.t("gen_tags.help.auto_key"))
    ap.add_argument("--suggest-refs", action="store_true", dest="suggest",
                    help=DL.t("gen_tags.help.suggest_refs"))
    # 🔴 고른 행만 적용한다(`DD-DS-11`) — 후보를 낸 뒤 판별한 파일을 받아, 남은 행만 · 글자가 그대로일 때만 바꾼다.
    ap.add_argument("--apply-refs", metavar="TSV", dest="apply_refs",
                    help=DL.t("gen_tags.help.apply_refs"))
    ap.add_argument("--convert-links", action="store_true", dest="convert",
                    help=DL.t("gen_tags.help.convert_links"))
    # 🔴 «고른 파일» 로 좁힌다(`DD-TT-04` · SR-260) — 전환만 하고 사전을 쓰지 않는다.
    ap.add_argument("--file", action="append", default=[], dest="only_files",
                    metavar=DL.t("gen_tags.help.metavar_path"),
                    help=DL.t("gen_tags.help.file"))
    ap.add_argument("--fuse-anchors", action="store_true", dest="fuse",
                    help=DL.t("gen_tags.help.fuse_anchors"))
    ap.add_argument("--plant-anchors", action="store_true", dest="plant",
                    help=DL.t("gen_tags.help.plant_anchors"))
    ap.add_argument("--plant-head-table", action="store_true", dest="plant_head",
                    help=DL.t("gen_tags.help.plant_head_table"))
    ap.add_argument("--mint", type=int, default=0, metavar="N",
                    help=DL.t("gen_tags.help.mint"))
    ap.add_argument("--external", action="store_true", dest="external",
                    help=DL.t("gen_tags.help.external"))
    ap.add_argument("--context", default="", metavar=DL.t("gen_tags.help.metavar_number"),
                    help=DL.t("gen_tags.help.context"))
    ap.add_argument("--lines", type=int, default=CONTEXT_LINES, metavar="N",
                    help=DL.t("gen_tags.help.lines", context_lines=CONTEXT_LINES))
    ap.add_argument("--neighbors", type=int, default=CONTEXT_NEIGHBORS, metavar="M",
                    help=DL.t("gen_tags.help.neighbors", context_neighbors=CONTEXT_NEIGHBORS))
    ap.add_argument("--resolve", default="", metavar=DL.t("gen_tags.help.metavar_number"),
                    help=DL.t("gen_tags.help.resolve"))
    ap.add_argument("--next-queue", action="store_true", dest="next_queue",
                    help=DL.t("gen_tags.help.next_queue"))
    ap.add_argument("--date", default=None, help=DL.t("gen_tags.help.date"))
    a = ap.parse_args()
    root = Path(a.root).resolve()
    # 화면 알림의 언어 · 쓰는 구조 낱말의 문서 언어(DD-RM-91) — 루트를 받은 직후 한 번.
    #   🔴 SW.bind_root 만 부르면 check_docs 가 지어 둔 패턴(RECORD_ROW 등)이 한국어로 남는다(Q-584).
    CD.bind_languages(root)
    # 🔴 `--rename` 은 `--sync-refs` 로 흡수됐다 (2026-09-14 · [SDD_tag_tool §4]<!--r525482671308--> · Q-253) — 이름만 남긴다.
    #    옛 `rename()` 은 사람 칸을 지우고 · 닻 대괄호를 참조에 밀고 · 기록 행 · 코드 펜스 · 관계어까지 덮었다.
    #    `--sync-refs` 가 못 하는데 그것만 하던 일은 없었다. 지우면 손으로 부르던 명령이 인자 오류로 멈춘다.
    if a.rename:
        print(DL.t("gen_tags.rename_absorbed"), file=sys.stderr)
        a.sync_refs = True
    if a.apply_refs:                                 # 🔴 쓰는 모드는 이것 하나만 한다 — 사전 · 참조 동기화를 함께 돌리지 않는다
        return apply_refs(root, Path(a.apply_refs))
    if a.only_files:                                 # 🔴 좁힌 부름도 그것 하나만 한다 — 사전을 쓰지 않는다(DD-TT-04)
        # 쓰는 모드는 하나다 — 둘 이상이거나 셋 다 없으면 아무것도 쓰지 않는다(DD-TT-04)
        if [bool(a.plant), bool(a.convert), bool(a.sync_refs or a.refs_only)].count(True) != 1:
            print(DL.t("gen_tags.file_needs_mode"), file=sys.stderr)
            return 1
        if a.auto_key or a.suggest:                  # 추론 · 후보는 저장소 전체의 판별 일이다(Q-565)
            print(DL.t("gen_tags.file_with_inference"), file=sys.stderr)
            return 1
        if a.plant:
            return plant_chosen(root, a.only_files, dry=a.check)
        if a.convert:
            return convert_chosen(root, a.only_files, dry=a.check)
        return sync_chosen(root, a)
    if a.refs_only:                                  # 🔴 참조만 맞추는 것이라 `--sync-refs` 를 함께 뜻한다
        a.sync_refs = True
    # 🔴 루트가 여럿일 수 있다 ([SR-53] · 2026-08-26) — subtree 로 흡수한 module 이
    #    각자 `documents/` 를 가지면 «루트 목록» 을 받아 루트마다 독립적으로 돈다.
    #    🔴 목록을 «선언하지» 않는다 — 흡수·제거 때마다 갈라진다(작업 원칙 WP-21).
    #       판정은 `check_docs.find_doc_roots` 가 갖는다. 사본을 두지 않는다.
    #    🔴 `--mint` 는 루트를 가리지 않는다 — 번호는 저장소 전체에서 겹치면 안 된다.
    roots = _doc_roots(root)
    if len(roots) > 1 and not a.mint:
        print(DL.t("gen_tags.multi_roots", count=len(roots)))
    rc = 0
    for r in roots:
        if len(roots) > 1 and not a.mint:
            print(DL.t("gen_tags.root_header", root=r.relative_to(root).as_posix() or "."))
        # 🔴 루트 목록을 «그대로» 넘긴다 ([SR-88]) — 형제 루트를 갱신 재료로 쓰되
        #    「어느 루트를 보나」는 여기 한 곳에서만 정해진다.
        rc |= run_root(r, a, roots)
    return rc


# 남은 몫을 재기 시작한 판 — 판 거름의 값이다(`check_docs.CODE_SINCE` 와 같은 규칙 · DD-RM-65)
LEFTOVER_SINCE = "v8.352"
# 거른 남은 몫의 표지 — `check_all.HELD_LINE` 이 다시 읽는다. 꼴을 바꾸면 함께 고친다.
HELD_TAG = "[gen_tags:held count={count} have={have} early={early}]"

# 물음이 아닌 모드 — 하나라도 켜지면 «인자 없는 물음» 이 아니다(DD-TT-15)
_MODE_FLAGS = ("plant", "plant_head", "convert", "fuse", "sync_refs", "refs_only", "suggest",
               "mint", "resolve", "context", "external", "next_queue", "apply_refs", "rename")


def is_question(a) -> bool:
    """인자 없는 `--check` 인가 — `check_all` 의 «Tag 사전» 단계가 부르는 꼴이다.

    🔴 `getattr` 다 — `run_root` 를 바로 부르는 쪽(시험 · 다른 도구)은 인자 묶음을 손으로 만든다.
    """
    return bool(getattr(a, "check", False)) and not any(getattr(a, k, False) for k in _MODE_FLAGS)


def report_leftovers(root: Path, siblings: list[Path] | None = None) -> bool:
    """생성기가 고칠 몫이 남았나 — 심을 파일 닻은 «파일» 로, 붙일 열쇠는 «파일:줄» 로 찍는다([DD-TT-15]<!--r780546173969-->).

    🔴 판정은 생성기 자신의 함수를 쓰지 않는 길(`dry`)로 부른다 — 검사가 짚는 것과 도구가 고치는 것이 같다([SR-273]<!--r796313385395-->).
    🔴 아무 파일도 쓰지 않는다 — 커밋 전 검사가 쓰면 검사한 것과 커밋하는 것이 갈린다.
    🔴 사람 판단 링크(표시 글자가 절을 말한다)는 알림이다 — 명령으로 못 푸는 실패는 경보 피로다.
    🔴 Tag 를 안 쓰는 저장소(닻 0 · 사전 없음)에서는 재지 않는다 — 해당 없는 것에 우는 경보가 된다.
    """
    base = root / DOCS
    if not base.is_dir():
        return False
    anchors, refs = scan(root)
    if not anchors and not any(d.exists() for d in find_dicts(base)):
        return False
    # 🔴 판 거름 — 이 판을 밟기 전의 따르는 저장소에서는 «돌리되 세지 않는다»([DD-RM-65]<!--r731524318750--> · [SR-189]<!--r928319159156-->).
    #    안 거르면 판을 따라가기도 전에 `check_all` 10단계가 깬다. 재지 않고 거르면 밟을 일이 통과로 보인다.
    #    규격 저장소 · 판을 모르는 루트는 거르지 않는다.
    have = CD.root_edition(root)
    held = have is not None and not CD._is_spec_root(root) and have < CD.edition_num(LEFTOVER_SINCE)
    taken = {x["num"] for x in anchors} | {x["num"] for x in refs}
    plants = plant_all(base, root, taken, dry=True)
    keys, asks = convert_links(base, root, convert_anchor_map(root, siblings), dry=True)
    for rel in plants:
        print(DL.t("gen_tags.left_anchor", path=rel))
    files: list[str] = []
    for k in keys:
        rel = k.rsplit(":", 1)[0]
        if rel not in files:
            files.append(rel)
    for rel in files:
        mine = [k for k in keys if k.rsplit(":", 1)[0] == rel]
        print(DL.t("gen_tags.left_keys", path=rel, count=len(mine)))
        for k in mine[:DIFF_SHOW]:
            print(f"  {k}")
        if len(mine) > DIFF_SHOW:
            print(DL.t("gen_tags.diff_more", count=len(mine) - DIFF_SHOW))
    for item in asks:
        print(DL.t("gen_tags.convert_ask", item=item), file=sys.stderr)
    if plants or keys:
        print(DL.t("gen_tags.left_hint", anchors=len(plants), keys=len(keys)))
        if held:
            # 🔴 사람이 읽는 문장과 기계가 읽는 표지를 함께 낸다 — `check_all` 이 표지로 «통과» 와 가른다
            #    (`check_all.HELD_LINE` · `check_docs.HELD_TAG` 와 같은 꼴 · 언어와 무관하다).
            have_s = "v%d.%d" % have
            print(DL.t("gen_tags.left_held", count=len(plants) + len(keys), have=have_s, since=LEFTOVER_SINCE))
            print(HELD_TAG.format(count=len(plants) + len(keys), have=have_s, early=LEFTOVER_SINCE))
            return False
        return True
    return False


def run_root(root: Path, a, siblings: list[Path] | None = None) -> int:
    """루트 «하나» 의 일 — 물음이면 생성기가 고칠 몫을 먼저 재고, 그 다음 본래 일을 한다.

    🔴 남은 몫은 사전 대조와 «함께» 잰다 — 남았으면 사전이 맞아도 1 이다([DD-TT-15]<!--r780546173969-->).
    """
    left = report_leftovers(root, siblings) if is_question(a) else False
    rc = run_root_body(root, a, siblings)
    return 1 if left else rc


def run_root_body(root: Path, a, siblings: list[Path] | None = None) -> int:
    """루트 «하나» 의 일 — 훑고 맞추고 사전을 쓴다.

    🔴 «루트마다 독립적으로» 돈다 ([SR-53] · 2026-08-26).
       흡수한 module 은 **단독으로도 서야 하므로**([체계 §2.2]<!--r730113140384-->) 사전도 자기 것을 갖는다.
       루트를 넘는 참조는 그 루트에서 «못 찾는다» — 그것이 단독 성립의 결함이라 알린다.
    """
    base = root / DOCS
    if not base.is_dir():
        print(DL.t("gen_tags.no_doc_root", path=base), file=sys.stderr)
        return 0

    anchors, refs = scan(root)
    # 🔴 «뽑기» 는 아무것도 고치지 않는다 ([체계 §5.3.1]<!--r813540782699--> · v8.141).
    #    사람이 «절 닻» 을 심으려면 겹치지 않는 번호가 필요한데, 그것을 얻을 길이
    #    없어 지어내게 된다 — [doc-work §1.7]<!--r155400701074--> 이 금하는 바로 그 일이다.
    #    파일 닻은 `--plant-anchors` 가 뽑아 주지만 절 닻에는 그 자리가 없었다.
    if a.mint:
        import secrets
        taken = {x["num"] for x in anchors} | {x["num"] for x in refs}
        out = []
        while len(out) < a.mint:
            num = str(secrets.randbelow(9 * 10 ** 11) + 10 ** 11)
            if num not in taken:
                taken.add(num)
                out.append(num)
        for num in out:
            print(f"t{num}")
        return 0
    # 🔴 «조회» 는 아무것도 고치지 않는다 ([SDD_tag_tool §11.9]<!--r518605194313-->).
    #    AI 가 문서를 읽지 않고 밖 번호를 처리하게 하는 것이 이 모드의 목적이다.
    if a.resolve:
        num = a.resolve.lstrip("tr")
        where, v = resolve_one(root, num, anchors, sibling_anchors(root, siblings))
        if where == "미해소":
            print(DL.t("gen_tags.unresolved", num=num))
            return 1
        print(DL.t("gen_tags.resolved", num=num, where=where_text(where)))
        print(DL.t("gen_tags.resolved_alias", alias=v["alias"], origin=v["origin"]))
        print(DL.t("gen_tags.resolved_file", file=v["file"], section=v["section"]))
        return 0
    # 🔴 «조회» 는 아무것도 고치지 않는다 ([SDD_RM §21.2]<!--r470388056360--> · `DD-RM-57`).
    #    «그 최대가 어느 닻인가» 를 함께 답한다 — 값만 주면 맞는지 확인할 길이 없다.
    if getattr(a, "next_queue", False):
        issued = queue_issued(root, anchors)
        if not issued:
            print(DL.t("gen_tags.queue_none"))
            return 1
        top, row = issued[-1]
        print(DL.t("gen_tags.queue_next", top=top, next=top + 1))
        print(DL.t("gen_tags.queue_anchor", file=row["file"], section=row["section"]))
        print(DL.t("gen_tags.queue_count", count=len(issued)))
        return 0
    # 🔴 «조회» 는 아무것도 고치지 않는다 ([SDD_tag_tool §14]<!--r166118996311--> · `DD-TT-12`).
    #    읽는 쪽이 파일을 다시 열지 않게 하는 것이 이 모드의 목적이다.
    # 🔴 `getattr` 로 읽는다 — 시험이 인자 객체를 «손으로» 만들어 새 필드가 없을 수 있다.
    #    필드 이름을 박으면 그 시험들이 이 모드와 무관하게 깨진다(2026-09-16 실측 · 회귀 1건).
    if getattr(a, "context", ""):
        num = a.context.lstrip("tr")
        where, v = resolve_one(root, num, anchors, sibling_anchors(root, siblings))
        if where == "미해소":
            print(DL.t("gen_tags.unresolved", num=num))
            return 1
        print(DL.t("gen_tags.context_resolved", num=num, where=where_text(where),
                   material=material_of(root, where)))
        print(DL.t("gen_tags.resolved_alias", alias=v["alias"], origin=v["origin"]))
        print(DL.t("gen_tags.resolved_file", file=v["file"], section=v["section"]))
        if where == "형제 루트":
            print(DL.t("gen_tags.context_sibling"))
            return 0
        if where != "이 루트":
            print(DL.t("gen_tags.context_no_source"))
            return 0
        lines_cap = getattr(a, "lines", CONTEXT_LINES)
        neigh_cap = getattr(a, "neighbors", CONTEXT_NEIGHBORS)
        ctx = context_of(root, num, anchors, refs, lines_cap, neigh_cap)
        print(DL.t("gen_tags.context_body_head_cut" if ctx["cut"] else "gen_tags.context_body_head"))
        if ctx["body"]:
            for line in ctx["body"]:
                print("  | " + line)
            if ctx["cut"]:
                print(DL.t("gen_tags.context_more_lines", count=ctx["cut"]))
        else:
            print(DL.t("gen_tags.context_no_body"))
        if ctx["out_refs"]:
            print(DL.t("gen_tags.context_out_head"))
            for r in ctx["out_refs"][:neigh_cap]:
                print(f"  → {r['alias']} (r{r['num']})")
        print(DL.t("gen_tags.context_in_head", count=ctx["in_total"]))
        for r in ctx["in_refs"]:
            print(f"  ← {r['file']} · {r['section']}")
        rest = ctx["in_total"] - len(ctx["in_refs"])
        if rest > 0:
            print(DL.t("gen_tags.context_in_more", count=rest))
        return 0
    # 🔴 «캐시» 는 그 파일 «하나» 만 쓴다 — 내 루트의 문서를 고치지 않는다.
    if a.external:
        prev = root / DOCS / EXT_INDEX
        keep = re.search(r"^updated: (\S+)", read_doc(prev), re.M) if prev.is_file() else None
        date = a.date or (keep.group(1) if keep else "2026-09-04")
        out, n, changed = build_external(root, date)
        rel = out.relative_to(root).as_posix()
        print(DL.t("gen_tags.external_updated" if changed else "gen_tags.external_current",
                   path=rel, count=n))
        # 🔴 캐시는 «미추적» 이다 (v8.251 · [SDD_tag_tool §11.7]<!--r756746961095--> · Q-302) — 만든 그 자리에서 알린다 · 막지는 않는다.
        #    커밋되면 «캐시가 없는 자리» 가 사라져 루트가 혼자 서는지 잴 수 없다.
        if cache_not_ignored(out):
            print(DL.t("gen_tags.external_tracked"))
        if n == 0:
            print(DL.t("gen_tags.external_empty"))
        return 0
    # 🔴 «심기» 는 훑기 «뒤», 나머지 일 «앞» 이다 ([체계 §5.3.1]<!--r813540782699--> · ADR-DS-0021).
    #    이미 쓰인 번호를 알아야 겹치지 않고, 심은 뒤에는 사전이 그것을 담아야 한다.
    if a.plant:
        taken = {x["num"] for x in anchors} | {x["num"] for x in refs}
        # 🔴 `--check` 면 심을 파일만 찍고 아무것도 쓰지 않는다 — 미리 보기다([DD-TT-04]<!--r525482671308--> · [SR-58]<!--r415299667129-->).
        #    2026-12-16 실측에서 미리 보려고 부른 물음이 그대로 심었다.
        if a.check:
            planned = plant_all(base, root, taken, dry=True)
            for rel in planned:
                print(DL.t("gen_tags.plant_at", path=rel))
            print(DL.t("gen_tags.plant_would", count=len(planned))
                  if planned else DL.t("gen_tags.plant_none"))
            return 0
        planted = plant_all(base, root, taken)
        print(DL.t("gen_tags.plant_done", count=len(planted))
              if planted else DL.t("gen_tags.plant_none"))
        anchors, refs = scan(root)

    # 🔴 머리글 표 선언은 «파일 닻 뒤 · 전환 앞» 이다 — 줄을 하나 끼우므로
    #    뒤 단계가 읽는 줄 번호가 밀린다. 심고 나서 다시 훑는다.
    if a.plant_head:
        # 🔴 «세 축» 이다 (체계 v8.191) — 선언은 `documents/` 만의 규격이 아니다.
        #    `검사 D44` 가 세 축을 다 보므로 심는 자리도 같아야 한다.
        marked = []
        for ax in (DOCS, SKILLS, "profiles"):
            axis = root / ax
            if axis.is_dir():
                marked += plant_head_tables(axis, root)
        print(DL.t("gen_tags.head_done", count=len(marked))
              if marked else DL.t("gen_tags.head_none"))
        anchors, refs = scan(root)

    # 🔴 «전환» 은 심기 «뒤» 다 — 목적지에 닻이 있어야 붙일 번호가 나온다.
    if a.convert:
        # 🔴 경로가 형제 루트에 들면 그 루트의 파일 닻을 본다 (v8.250 · [SR-55]<!--r788271081410--> · [SDD_tag_tool §6]<!--r559592855795-->).
        #    이 루트만 담으면 Top 에서 module 로 가는 링크가 «닻 없는 목적지» 로 읽혀 열쇠가 안 붙는다.
        by_path = convert_anchor_map(root, siblings)
        done, ask = convert_links(base, root, by_path, dry=a.check)
        print(DL.t("gen_tags.convert_done", count=len(done))
              if done else DL.t("gen_tags.convert_none"))
        for item in ask:
            print(DL.t("gen_tags.convert_ask", item=item), file=sys.stderr)
        if done and not a.check:
            anchors, refs = scan(root)

    # 🔴 «접기» 는 전환 «뒤» · 물음 «앞» 이다 ([체계 §5.3.1]<!--r813540782699--> 「다중 닻」 · ADR-DS-0025).
    #    닻이 제자리에 있어야 접을 것이 정해지고, 접은 뒤라야 `--check` 가 남은 어긋남을 잰다.
    #    🔴 «대상이 없으면 아무것도 안 한다» — 그래서 차례에 늘 두어도 해가 없다.
    if a.fuse:
        held: list = []
        fused, carried = fuse_anchors(root, refs, dry=a.check, held=held)
        for item in fused:
            print(DL.t("gen_tags.fused", item=item))
        for item in held:
            print(DL.t("gen_tags.fuse_held", item=item))
        print(DL.t("gen_tags.fuse_done", count=len(fused), files=len(carried))
              if fused else DL.t("gen_tags.fuse_none"))
        if fused and not a.check:
            anchors, refs = scan(root)

    # 추적 ID 는 «수동 별명» 이다 — 선언 모양을 따로 훑지 않는다(ADR-DS-0020).
    ids: list[dict] = []
    known = read_dict(base)
    apply_dict(anchors, known)          # 사람이 쓴 두 열을 얹는다

    # 🔴 절 번호가 «열쇠» 다 — 이름은 파생값이라 사전이 바뀌면 따라온다.
    #    `--check` 도 같은 일을 «쓰지 않고» 본다 — check_all 10단계가 그대로 받는다.
    alias_notes: list[str] = []
    make_aliases(anchors, alias_notes)      # 자동 별명 — 색인을 만들기 «전» 이다
    for item in alias_notes:
        print(DL.t("gen_tags.notice", item=item), file=sys.stderr)
    by_sec, by_num = section_index(anchors)
    if a.sync_refs or a.check or a.suggest:
        by_file = file_index(anchors)
        # 🔴 갱신도 형제를 본다 (v8.250 · [SDD_tag_tool §6]<!--r559592855795-->) — 전환이 붙인 다른 루트의 번호를
        #    이 루트 닻만으로 재면 «사전에서 못 찾았다» 로 운다. 이 루트가 이기고, 이 루트에서 겹친 번호는 넣지 않는다.
        _bad = ambiguous_nums(anchors)
        for s in sibling_anchors(root, siblings):
            if s["num"] not in _bad:
                by_file.setdefault(s["num"], s["file"])
        by_attach = attach_index(anchors)
        # 🔴 «안 고친 것» 을 말한다 — 조용히 건너뛰면 사람이 낡았다고 오해한다.
        _dup = ambiguous_nums(anchors)
        if _dup:
            print(DL.t("gen_tags.dup_untouched", count=len(_dup)), file=sys.stderr)
        cands: list = []
        # 🔴 갱신 재료는 «원본을 열어 볼 수 있나» 로 가른다 (`ADR-DS-0027`).
        #    층 번호가 축이 아니다 — 그것은 조회의 «차례» 이지 «권한» 이 아니다.
        #    캐시는 사본뿐이라 재료가 «아니다»([SR-90]) — 원본을 못 본 채 이름을 바꾼다.
        #    🔴 가까운 것이 뒤에 와서 덮는다 — 이 루트가 이긴다([SR-87]).
        _spec = external_alias_index(root, anchors)
        _sib = sibling_alias_index(root, siblings or [], anchors)
        if _spec or _sib:
            print(DL.t("gen_tags.sources", spec=len(_spec), sibling=len(_sib)), file=sys.stderr)
        diffs: list = []
        moved, dead = sync_refs(root, by_sec, by_num,
                                dry=a.check or a.suggest,
                                by_file=by_file,
                                by_attach=by_attach,
                                by_alias={**_spec, **_sib, **alias_index(anchors)},
                                infer=a.auto_key, cands=cands,
                                by_self=self_alias_index(root, anchors),
                                diffs=diffs,
                                only=getattr(a, "only_sync", None),   # `getattr` — 아래 `refs_only` 와 같은 까닭
                                left=(left := []),
                                away=(away := set()))
        if a.suggest:
            # 🔴 기계가 읽을 수 있는 형식이다 — AI 가 골라 되돌릴 수 있어야 한다(`DD-DS-11`).
            cands += trace_candidates(root)
            for rel, ln, before, after in cands:
                print(f"{rel}\t{ln}\t{before}\t{after}")
            print(DL.t("gen_tags.suggest_count", count=len(cands)), file=sys.stderr)
            return 0
        # «아직 없는 것» 은 알림이고 «죽은 열쇠» 는 결함이다 — 앞엣것으로 축을 붉히지 않는다.
        soft = [x for x in dead if x.startswith("문서명이 비었다")]
        # 🔴 «중첩을 만들 뻔했다» 도 결함이다 — 파일은 되돌려 안전하지만 그것은
        #    «사전 파악이 그 자리를 몰랐다» 는 뜻이다([SDD_tag_tool §7.8]<!--r204177074747-->). 조용하면 구멍이 안 보인다.
        nested = [x for x in dead if x.startswith("중첩:")]
        dead = [x for x in dead if x not in soft and x not in nested]
        # 🔴 «모호해서 안 고친 것» 은 죽은 열쇠가 아니다 (2026-09-02 · Q-192).
        #    닻이 둘이라 사전에서 뺐을 뿐이고, 그 자리는 `검사 D15` 가 짚는다.
        #    죽었다고 적으면 «사라진 절» 을 찾게 되어 엉뚱한 데를 뒤진다.
        held = [x for x in dead if any(n in x for n in _dup)]
        dead = [x for x in dead if x not in held]
        for item in held:
            print(DL.t("gen_tags.held_dup", item=item), file=sys.stderr)
        # 🔴 «경로를 못 고친» 파일 열쇠는 죽은 열쇠가 아니다 (`Q-622` · [SDD_tag_tool §11.12]<!--r952962551694-->) —
        #    module 만 루트로 돌리면 형제가 없어 맨 위를 가리키는 열쇠의 경로를 못 고친다.
        #    규격 · 캐시 층에서 풀리면 알림 · 캐시가 없으면 루트 밖으로 나가는 것만 한 줄로 보류한다.
        unfixed, pending = unfixed_file_keys(root, dead, away)
        dead = [x for x in dead if x not in unfixed and x not in pending]
        for item in unfixed:
            print(DL.t("gen_tags.unfixed_outside", item=item), file=sys.stderr)
        if pending:
            print(DL.t("gen_tags.pending_no_cache", count=len(pending),
                       cache=f"{DOCS}/{EXT_INDEX}"), file=sys.stderr)
        for item in soft:
            print(DL.t("gen_tags.notice", item=item), file=sys.stderr)
        for item in nested:
            print(DL.t("gen_tags.nested", item=item[len('중첩:'):]), file=sys.stderr)
        if nested:
            print(DL.t("gen_tags.nested_hint"), file=sys.stderr)
        for item in dead:
            print(DL.t("gen_tags.dead", item=item), file=sys.stderr)
        if dead:
            print(DL.t("gen_tags.dead_hint"), file=sys.stderr)
        dead = dead + nested          # 둘 다 결함이다 — 끝에서 축을 붉힌다
        # 🔴 고르지 않아 안 맞춘 파일 — 물음과 같은 꼴로 찍고 끝에서 1(SR-261 · Q-565).
        #    그 참조는 확정된 고침이라 남기면 낡는다 — 조용히 0 이면 `check_all` 10단계에서야 드러난다.
        for rel in left:
            print(DL.t("gen_tags.sync_left", path=rel))
            mine = [d for d in diffs if d[0] == rel]
            for _, ln, old, new in mine[:DIFF_SHOW]:
                print(f"  {rel}:{ln} — {old} → {new}")
            if len(mine) > DIFF_SHOW:
                print(DL.t("gen_tags.diff_more", count=len(mine) - DIFF_SHOW))
        if left:
            print(DL.t("gen_tags.sync_left_hint", count=len(left)), file=sys.stderr)
        if moved and a.check:
            for rel in moved:
                # 🔴 낱말이 판정보다 «좁으면» 사람이 범위를 잘못 읽는다 (v8.147).
                #    2026-08-26 에 두 세션이 각각 한 번씩 «절 이름만 본다» 로 오독했다.
                print(DL.t("gen_tags.refs_differ", path=rel))
                # 🔴 «어디를 어떻게» 를 찍는다 — 파일마다 앞 다섯과 나머지 수([SDD_tag_tool §4]<!--r525482671308--> · Q-453).
                #    파일 이름만이면 다시 열어 찾아야 하고, 한 파일에 둘이면 하나만 보고 끝내기 쉽다.
                mine = [d for d in diffs if d[0] == rel]
                for _, ln, old, new in mine[:DIFF_SHOW]:
                    print(f"  {rel}:{ln} — {old} → {new}")
                if len(mine) > DIFF_SHOW:
                    print(DL.t("gen_tags.diff_more", count=len(mine) - DIFF_SHOW))
            print(DL.t("gen_tags.refs_fix_hint"))
            return 1
        if moved:
            for rel in moved:
                print(DL.t("gen_tags.refs_applied", path=rel))
        if dead:
            return 1
        if a.sync_refs and not moved and not left:
            print(DL.t("gen_tags.refs_current"))
        # 🔴 참조만 맞추고 사전은 쓰지 않는다([SDD_tag_tool §4]<!--r525482671308--> · Q-453) — 사전은 공유 파일이라
        #    병렬 묶음의 작업 단계가 쓰지 않는다(DD-SK-05). 들이기 단계도 같은 가지라 도구가 단계를 못 가른다.
        # 🔴 `getattr` 다 — `run_root` 를 바로 부르는 쪽(시험 · 다른 도구)은 인자 묶음을 손으로 만든다.
        #    새 인자가 없으면 «꺼짐» 으로 읽어야 그쪽이 안 깨진다(2026-11-16 회귀 10건에서 찾음).
        if getattr(a, "refs_only", False):
            print(DL.t("gen_tags.refs_only_skip"))
            return 1 if left else 0

    dicts = find_dicts(base)
    # 🔴 Tag 를 아직 안 쓰는 저장소에 사전을 «만들어 주지» 않는다.
    #    닻이 0 이고 사전 파일도 없으면 «정상» 이다 — 없는 것을 만들라고 매번 울면
    #    [체계 §5.6.3]<!--r384691331686--> (2) 가 막는 «해당 없는 것에 우는 경보» 가 되어 곧 무시된다.
    if not anchors and not ids and not any(d.exists() for d in dicts):
        print(DL.t("gen_tags.no_tag"))
        return 0


    stale, wrote = [], []
    for idx in dicts:
        prev = idx.read_bytes() if idx.exists() else b""
        # 🔴 날짜를 새로 찍지 않는다 — 내용이 같은데 updated 만 바뀌면 매번 «갱신» 이 된다.
        keep = re.search(r"^updated: (\S+)", prev.decode("utf-8"), re.M) if prev else None
        date = a.date or (keep.group(1) if keep else "2026-08-18")
        # 🔴 파일 닻은 «읽어서 되돌린다» — 번호가 갈리면 참조가 통째로 죽는다.
        held = re.search(r"^tag: (t\d{12,})", prev.decode("utf-8"), re.M) if prev else None
        here = idx.parent.relative_to(base).as_posix()
        new_text = build(anchors, refs, date, here, ids,
                         tag=held.group(1) if held else "", base=base)
        new = new_text.encode("utf-8")
        # 🔴 갱신일을 빼고 본다 — 매 실행 날짜를 찍으면 멱등이 깨진다(DD-DS-28)
        if prev is not None and same_ignoring_updated(prev.decode("utf-8"), new_text):
            continue
        rel = idx.relative_to(root).as_posix()
        if a.check:
            stale.append(rel)
            continue
        idx.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        # 🔴 `--date` 를 넘긴다 (Q-278) — 안 넘기면 실제 오늘로 덮어써 날짜를 정한 재현이 무효가 된다.
        #    없으면 None 이라 종전대로 오늘을 찍는다. 밖 캐시(`build_external`)는 이미 그 날짜를 쓴다.
        write_generated(idx, new_text, today=a.date)
        wrote.append(rel)

    if stale:
        for rel in stale:
            print(DL.t("gen_tags.dict_stale", path=rel))
        print(DL.t("gen_tags.rerun_hint"))
        return 1
    if wrote:
        for rel in wrote:
            print(DL.t("gen_tags.dict_updated", path=rel))
        # 🔴 알리기만 한다 — 들이기 단계에서는 이 쓰기가 맞다(DD-TT-04 · Q-453).
        par = parallel_branch(root) if a.sync_refs else ""
        if par:
            print(DL.t("gen_tags.parallel_branch", branch=par), file=sys.stderr)
        print(DL.t("gen_tags.counts", anchors=len(anchors), ids=len(ids), refs=len(refs), dicts=len(dicts)))
    else:
        print(DL.t("gen_tags.dict_current", anchors=len(anchors), ids=len(ids), refs=len(refs),
                   dicts=len(dicts)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
