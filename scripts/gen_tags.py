#!/usr/bin/env python
"""Tag 사전 `Tag.md` 생성기 — 문서에 심은 «닻» 을 훑어 별명·번호 사전을 만든다 (체계 §4.3.2).

왜 생성기인가
  사전을 손으로 쓰면 닻을 옮기거나 별명을 고칠 때마다 두 곳이 갈라진다(작업 원칙 WP-21).
  기계가 매번 다시 뽑으면 사본이 생기지 않아 낡을 몸이 없다.
  🔴 «정본» 은 문서에 심은 닻이다 — 이 파일은 그것을 비출 뿐이다.

왜 사전이 필요한가
  번호는 읽는 화면에서 «안 보인다». 참조를 «쓰려는» 사람은 번호를 알 길이 없으므로
  여기서 찾는다. 읽을 때는 검색이면 되고, 쓸 때 이 파일이 창구다.

문서에서 읽는 것
  파일 참조 `[별명](경로)<!--r번호-->` — 경로는 «파생값» 이다(체계 §4.3.2 · v8.103)
  닻   `[별명]<!--tNNNNNNNNNNNN-->`   접두 t · 12자리 이상 · 하이픈 없음
  참조 `[별명]<!--rNNNNNNNNNNNN-->`   접두 r · 같은 번호
  🔴 코드 펜스 안은 «예시» 라 세지 않는다 — 체계 문서가 자기 규격을 예시로 적는다.

사용
  python scripts/gen_tags.py --root <저장소 루트>
  python scripts/gen_tags.py --root . --check     # 갱신이 필요한지만 본다(exit 1)
  python scripts/gen_tags.py --root . --rename    # Tag.md 의 별명을 전 문서에 반영
"""
from __future__ import annotations

import argparse
import posixpath
import secrets
import re
import sys
from pathlib import Path

DOCS = "documents"
INDEX = "Tag.md"
NL = chr(10)
CR = chr(13)

# 닻과 참조. 별명은 «같은 줄» 바로 앞 대괄호에 있다.
# 경로는 «선택» 이다 — 파일을 가리킬 때만 붙는다(체계 §4.3.2 · v8.103).
#   이름 있는 그룹을 쓴다: 자리로 세면 경로가 끼어들 때 뒤가 밀린다.
TAG = re.compile(
    # 🔴 별명에 `[` 를 허용하지 않는다 — 허용하면 «바깥» 대괄호부터 잡아
    #    `[체계 §4.6[검사목록]<!--r…-->](경로)` 같은 링크를 통째로 삼킨다(2026-08-20 실사고).
    r"\[(?P<alias>[^\[\]\n]{1,30})\]"
    r"(?:\((?P<path>[^)\n]*)\))?"
    r"<!--(?P<kind>[tr])(?P<num>\d{12,})-->")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
H1 = re.compile(r"^#\s+")   # 제목 층 하나 — 파일 닻의 자리

# 추적 ID 의 «정의처» — 계열마다 모양이 다르다 (체계 §4.3.2 · `SR-54` · `DD-DS-05`).
#   🔴 언급된 자리가 아니라 «처음 선언된» 자리를 잡는다. 그래서 패턴이 넷이다.
ID_PATTERNS = (
    ("표 행",   re.compile(r"^\|\s*\*{0,2}\[?\*{0,2}((?:SR|IT)-\d+)\*{0,2}\]?\*{0,2}\s*\|")),
    ("제목",    re.compile(r"^#{1,6}\s+((?:OC|MRS)-\d+)\b")),
    # 🔴 «괄호 안 어디서든» 잡는다 — 실물은 요구 ID 와 병기한다(체계 §4.2.5 · v8.94).
    #    「여는 괄호 바로 뒤」만 인정하면 병기된 항목이 사전에 못 들어가고,
    #    사전에 없으면 닻을 심을 목록에도 없어 «빈자리가 스스로를 감춘다»(2026-08-19 실측).
    ("절 제목", re.compile(r"^#{1,6}\s+.*\([^)\n]*?\b(DD-[A-Z]+-\d+)\b")),
    ("frontmatter", re.compile(r"^id:\s*(ADR-[A-Z0-9-]*\d)\s*$")),
    # 🔴 `ADR` 은 frontmatter 에 «주석을 못 넣는다» — 닻은 H1 제목에 심는다(체계 §4.3.2 · v8.92).
    ("H1 제목", re.compile(r"^#\s+(ADR-[A-Z0-9-]*\d)")),
    # 작업 원칙 — 번호에 점이 든다(`WP-3.1`). 닻이 심기 전의 «보조» 다.
    ("원칙 항목", re.compile(r"^\d+\.\s+\*\*(WP-\d+(?:\.\d+)?)")),
)
ID_KIND = re.compile(r"^([A-Z]+(?:-[A-Z]+)?)-")

# 계열의 «집» — 정의처는 여기 있다. 다른 자리의 같은 표기는 **인용**이다.
# 🔴 이것이 없으면 rglob 순서가 정의처를 정한다 — `Implementation/` 이 `SyRS/` 보다
#    먼저 읽혀 이행 표의 한 줄이 요구의 정의처로 둔갑한다(실측 15건).
ID_HOME = {
    "SR": "SyRS/",
    "IT": "Integration_Test/",
    "OC": "OCD/",
    "MRS": "MRS/",
    "DD": "SDD/",
    "ADR": "Decisions/",
    "WP": "../profiles/",          # 작업 원칙 — `documents/` 밖이다(v8.92)
}


def _is_home(kind: str, rel: str) -> bool:
    """그 자리가 이 계열의 «집» 인가. 집이 정해지지 않은 계열은 어디든 집이다."""
    part = ID_HOME.get(kind)
    return True if part is None else part in rel
# 절 제목에 붙은 닻 표기 — 사전의 「절」 칸에서는 뗀다
TAG_IN_TITLE = re.compile(r"\s*\[[^\]]{1,30}\]<!--[tr]\d{12,}-->")

HEADER = """---
type: tag_index
updated: {date}
status: reviewed
---

# Tag — 절 이름 사전

| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도]({readme}) |
| **성격** | **생성물** — `gen_tags.py` 가 만든다. 손으로 고치지 않는다(체계 §4.5) |

> **규격은 [체계 §4.3.2]({spec}) 가 갖는다.**
> 여기는 «어디에 무엇이 있나» 만 비춘다.
>
> **읽을 때는 검색이면 된다** — 접두 `t` + 번호로 원문 하나, `r` + 번호로 참조 전부.
> 이 사전은 참조를 **쓸 때** 번호를 찾는 창구다.
>
> **「절」 칸이 무엇을 가리키는지 말한다** — 파일만으로는 그 안 어디인지 모른다.
> **「참조」 는 그 번호를 가리키는 곳의 수**다. `0` 이면 아직 아무도 안 쓴다.
>
> **「문서명」·「auto」 두 열은 «사람» 이 쓴다**(체계 §4.3.2 · `v8.105`).
> 나머지는 기계가 다시 뽑지만 **이 둘은 읽어서 보존한다** — 여기에 적으면 남는다.
> **「문서명」** 은 참조에 보일 표지다(`04_format.md` → **체계**).
> **「auto」** 는 별명을 자동으로 만들까다 — 절은 `자동`, 추적 ID 는 `수동`.
>
> **사람 입력의 정본은 «최상위» 사전 하나다.** 사전이 여럿이면 위쪽이 이긴다(`SR-53`).

---
"""


def _live_text(text: str) -> str:
    """코드 펜스 안을 비운다 — «줄 수» 를 유지해 줄 번호가 어긋나지 않게 한다.

    🔴 «문자 길이» 는 유지하지 않는다 — 펜스 안 줄은 빈 문자열이 된다.
       문자 인덱스로 원문을 치환하면 어긋난다. 줄 단위로 쓸 것(2026-08-18 실사고).
    """
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else line)
    return "\n".join(out)


def _section_of(lines: list[str], i: int) -> str:
    """그 줄이 속한 «가장 가까운 위쪽 제목»."""
    for k in range(i, -1, -1):
        m = HEADING.match(lines[k])
        if m:
            return m.group(1)
    return "—"


# 닻이 놓일 수 있는 자리 — `documents/` 밖에도 있다(체계 §4.3.2 · `WP` 의 집은 `profiles/`).
#   🔴 「파일」 열은 «사전 자리 기준» 이라, 밖의 것은 `../` 로 적는다.
#   🔴 `skills/`·`directives/` 는 넣지 않았다 — 지금 «정의처» 가 없다.
#      넣으면 참조 수만 늘어 사전이 통째로 바뀐다(그 판단은 실물이 생길 때 한다).
ANCHOR_DIRS = (DOCS, "profiles")


def scan(root: Path) -> tuple[list[dict], list[dict]]:
    """닻과 참조를 모은다. 반환은 (닻, 참조)."""
    base = root / DOCS
    anchors: list[dict] = []
    refs: list[dict] = []
    for name in ANCHOR_DIRS:
        top = root / name
        if not top.is_dir():
            continue
        for path in sorted(top.rglob("*.md")):
            if path.name == INDEX:
                continue
            raw = path.read_bytes().decode("utf-8").replace(CR + NL, NL)
            lines = _live_text(raw).split(NL)
            rel = (path.relative_to(base).as_posix() if name == DOCS
                   else posixpath.join("..", path.relative_to(root).as_posix()))
            for i, line in enumerate(lines):
                for m in TAG.finditer(line):
                    item = {
                        "alias": m["alias"], "num": m["num"],
                        "file": rel,
                        "section": _section_of(lines, i),
                        # 제목 층 하나에 심으면 «파일 닻» 이다(체계 §4.3.2).
                        #   절 닻과 «자리» 로 갈린다 — 깊으면 절이다.
                        "is_file": bool(H1.match(line)),
                        "path": m["path"],
                    }
                    (anchors if m["kind"] == "t" else refs).append(item)
    return anchors, refs


def scan_ids(root: Path) -> list[dict]:
    """추적 ID 의 «정의처» 를 모은다 (체계 §4.3.2 · `SR-54`).

    🔴 «닻» 은 심지 않지만 «번호» 는 준다 — 둘은 다른 것이다(체계 §4.3.2).
       ID 는 그 자체가 유일한 이름이라 원문에 닻을 심지 않는다.
       그래도 번호가 필요한 이유는 «합류» 다 — subtree 로 문서 루트가 여럿이 되면
       다른 저장소의 `SR-53` 과 겹칠 수 있고, 그때 둘을 가르는 것이 번호다.
       대신 계열마다 다른 «선언 모양» 을 여기서 푼다(`DD-DS-05`).
    🔴 코드 펜스 안은 «예시» 다 — 규격 문서가 자기 ID 를 예시로 적는다.
    """
    base = root / DOCS
    seen: dict[str, dict] = {}
    for path in sorted(base.rglob("*.md")):
        if path.name == INDEX:
            continue
        raw = path.read_bytes().decode("utf-8").replace(CR + NL, NL)
        lines = _live_text(raw).split(NL)
        for i, line in enumerate(lines):
            for _, pat in ID_PATTERNS:
                m = pat.match(line)
                if not m:
                    continue
                ident = m.group(1)
                rel = path.relative_to(base).as_posix()
                k = ID_KIND.match(ident)
                at_home = _is_home(k.group(1).split("-")[0] if k else "", rel)
                cur = seen.setdefault(ident, {
                    "alias": ident, "num": "",
                    "file": rel,
                    "section": _section_of(lines, i),
                    "dups": [], "home": at_home,
                })
                if at_home and not cur["home"]:
                    # 집을 뒤늦게 만났다 — 그쪽이 정의처다. 앞서 잡은 것은 인용이었다.
                    cur.update(file=rel, section=_section_of(lines, i), home=True)
                    continue
                if at_home != cur["home"] or rel == cur["file"]:
                    continue
                # 🔴 «조용히 버리지» 않는다 — 같은 ID 가 집 안에 둘이면 사전은 한 곳만
                #    가리키게 되고, 나머지 정의처는 **없는 것처럼** 보인다.
                if at_home and rel not in cur["dups"]:
                    cur["dups"].append(rel)
    for d in seen.values():
        d.pop("home", None)
    return sorted(seen.values(), key=lambda x: x["alias"])


def count_id_refs(root: Path, ids: list[dict]) -> dict:
    """ID 는 «평문» 으로 인용된다 — 닻·참조 표기가 없어 글자를 센다."""
    from collections import Counter
    base = root / DOCS
    want = {d["alias"] for d in ids}
    if not want:
        return {}
    pat = re.compile(r"\b(" + "|".join(sorted(map(re.escape, want), key=len, reverse=True)) + r")\b")
    cnt: Counter = Counter()
    for path in sorted(base.rglob("*.md")):
        if path.name == INDEX:
            continue
        for m in pat.finditer(path.read_bytes().decode("utf-8")):
            cnt[m.group(1)] += 1
    # 정의처 한 번은 «인용» 이 아니다
    return {k: max(v - 1, 0) for k, v in cnt.items()}


# 사전 한 행 — 사람이 쓰는 두 열까지 읽는다(체계 §4.3.2 · v8.105).
#   `번호` 뒤가 «문서명 · auto» 이고 그 뒤는 기계가 다시 뽑는다.
DICT_ROW = re.compile(r"\|\s*(?P<alias>[^|]+?)\s*\|\s*`(?P<num>\d{12,})`\s*\|")
# 🔴 «칸 수» 로 옛 판을 가른다 — 5열 사전에서는 3·4번 칸이 「파일·절」이다.
#    위치로만 읽으면 그 둘을 사람 입력으로 오인해 **행이 통째로 겹쳐 쓰인다**(2026-08-20 실사고).
DICT_COLS_V2 = 7
AUTO_ON, AUTO_OFF = "자동", "수동"


def read_dict(base: Path) -> dict:
    """기존 사전에서 «사람이 쓴 값» 을 읽는다 (체계 §4.3.2 · `DD-DS-08`).

    🔴 정본은 «최상위» 사전 하나다 — 사전은 여럿일 수 있어(`SR-53`) 각자 두면 갈라진다.
       그래서 위쪽(경로가 짧은 쪽)을 먼저 읽고 `setdefault` 로 덮이지 않게 한다.
    반환은 별명 → {"num", "docname", "auto"}.
    """
    known: dict[str, dict] = {}
    for d in sorted(base.rglob(INDEX), key=lambda p: len(p.parts)):
        if not d.exists():
            continue
        for line in d.read_bytes().decode("utf-8").split(NL):
            m = DICT_ROW.match(line)
            if not m:
                continue
            cells = [c.strip() for c in line.split("|")[1:-1]]
            # 🔴 옛 판(5열)에는 사람 입력 칸이 «없다» — 빈 값으로 둔다.
            #    지어내면 「파일·절」이 문서명으로 둔갑한다(2026-08-20 실사고).
            has = len(cells) >= DICT_COLS_V2
            row = {
                "num": m["num"],
                "docname": cells[2] if has else "",
                "auto": cells[3] if has else "",
            }
            # 열쇠는 «숨은 번호» 다 — 별명은 파생값이라 자동 생성으로 바뀐다(v8.105).
            #   별명으로만 찾으면 별명이 바뀐 다음 실행에서 «사람 입력을 잃는다».
            known.setdefault(m["num"], row)
            known.setdefault(m["alias"].strip(), row)     # 번호가 아직 없는 행을 위해
    return known


def apply_dict(rows: list[dict], known: dict) -> None:
    """읽어 둔 값을 실물 행에 얹는다. 번호는 없으면 새로 뽑는다.

    🔴 «잃지 않는 것» 이 이 함수의 일이다 — 사람이 쓴 두 열은 기계가 다시 뽑지 않는다.
    """
    for r in rows:
        # 번호로 «먼저» 찾는다 — 별명은 바뀔 수 있다(위)
        prev = known.get(r.get("num")) or known.get(r["alias"]) or {}
        r["num"] = r.get("num") or prev.get("num") \
            or str(secrets.randbelow(9 * 10**11) + 10**11)
        r.setdefault("docname", prev.get("docname", ""))
        r.setdefault("auto", prev.get("auto", ""))


def keep_numbers(base: Path, rows: list[dict]) -> None:
    """옛 이름 — `read_dict` + `apply_dict` 로 흡수했다. 부르는 곳이 남아 있을 수 있다."""
    for r in rows:
        r["num"] = ""
    apply_dict(rows, read_dict(base))


def build(anchors: list[dict], refs: list[dict], date: str, here: str = "",
          ids: list[dict] | None = None, id_refs: dict | None = None) -> str:
    from collections import Counter
    cnt = Counter(r["num"] for r in refs)
    rows = ["| 별명 | 번호 | 문서명 | auto | 파일 | 절 | 참조 |",
            "|---|---|---|---|---|---|--:|"]
    # 한 표에 두 계열이 든다 — 열이 그대로 대응한다(체계 §4.3.2 · DD-DS-05).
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
        # 🔴 닻이 심긴 ID 는 «열쇠로» 세고, 아직 안 심긴 것만 평문으로 센다(v8.92).
        #    조건을 계열로만 가르면 닻을 심은 뒤 참조가 «0» 으로 보인다.
        used = cnt.get(a["num"], 0)
        if not used and ID_KIND.match(a["alias"]):
            used = (id_refs or {}).get(a["alias"], 0)
        # 🔴 사람이 쓰는 두 열 — 비어 있으면 «비운 채» 둔다. 지어내지 않는다.
        rows.append(f"| {a['alias']} | `{a['num']}` | "
                    f"{a.get('docname', '')} | {a.get('auto', '')} | "
                    f"[{shown}]({rel}) | {sec} | {used} |")
    body = NL.join(rows) if items else "**아직 심은 Tag 가 없다.**"
    # 🔴 머리글의 링크도 «그 사전 자리» 기준이다 — 표만 고치면
    #    검사 E3 가 중첩 사전에서 그 자리를 잡는다(2026-08-18 실측).
    def fix(q: str) -> str:
        return posixpath.relpath(q, here) if here else q

    head = HEADER.format(date=date, readme=fix("README.md"),
                         spec=fix("documentation_system/04_format.md"))
    return head + NL + body + NL


def find_dicts(base: Path) -> list[Path]:
    """사전이 놓인 자리를 «발견» 한다 (체계 §4.3.2 · `SR-53`).

    🔴 목록을 선언하지 않는다 — 사람이 `documents/` 아래 **임의의 자리**에 두면
       그 자리가 대상이 된다. 선언이 아니라 **발견**이 규격이다.
    🔴 정본(`documents/Tag.md`)은 없으면 만든다 — 그것이 없는 저장소는
       사전을 어디서도 못 찾는다.
    """
    found = sorted(base.rglob(INDEX))
    top = base / INDEX
    if top not in found:
        found.insert(0, top)
    return found


SKILLS = "skills"
# 동기화 대상 — 판정은 «배포되는가» 다(체계 §4.3.2 · `DD-DS-06`).
#   배포된 자리에는 사전이 없다. 그래서 표기가 «자기를 설명해야» 한다 —
#   숨은 번호가 없으면 절이 이사한 뒤 조용히 다른 절을 가리킨다.
#   🔴 배포된 «사본» 은 대상이 아니다(작업공간 CLAUDE.md 등) — 원본이 따로 있다.
SYNC_DIRS = (DOCS, SKILLS, "profiles", "directives")
# 🔴 사람이 붙이는 «제외 표시» — 그 줄 전체를 건너뛴다(체계 §4.3.2).
#   규칙을 «가르치는» 문서의 본보기는 가리킴이 아니라 예시다.
#   🔴 기계가 «뜻» 을 못 가르므로 자동 판별을 만들지 않았다(`DD-DS-06` 기각 대안).
SKIP_MARK = "<!--tag:skip-->"
# 🔴 「대상」 머리글 행의 절 번호는 «가리킴» 이 아니라 «그때 무엇을 고쳤나» 의 기록이다.
#    갱신하면 이력이 거짓이 된다(작업 원칙 `WP-21` · 체계 §5.2.1).
# 🔴 «생성물» 은 손대지 않는다 — 붙여도 다음 생성 때 사라져 무한 왕복이 된다.
GENERATED = ("changelog_index", "tag_index", "index")
FM_TYPE = re.compile(r"^type:\s*(\S+)\s*$", re.M)

RECORD_ROW = re.compile(r"^\|\s*\*{0,2}(대상|변경 대상|바뀐 곳|적용 대상)\*{0,2}\s*\|")
# `SKILL.md` 는 «배포된다» — 그 자리에는 사전이 없다. 그래서 표기가 자기를 설명해야 한다.
#   절 번호가 «열쇠» 이고 이름은 «파생값» 이다(SR-52 · DD-DS-04).
#   번호가 죽으면 조회가 실패하고 «그 실패가 곧 결함 신호» 다.
# 추적 ID 인용 — `SR-53` · `WP-21` · `ADR-DS-0015` (체계 §4.3.2 · v8.92).
#   🔴 절 참조와 «다른 패턴» 이다 — 저쪽은 `체계 §N` 이 접두이고 이쪽은 ID 자체가 이름이다.
#   🔴 정의처(`<!--t…-->`)는 손대지 않는다 — 뒤에 오는 주석의 종류로 가른다.
ID_REF = re.compile(r"(?<![\w\-])((?:SR|IT|OC|MRS|DD|ADR|WP)-[A-Z0-9][A-Z0-9.\-]*[A-Z0-9])")
SPAN_KEY = re.compile(r"\[[^\]\n]{1,30}\]<!--r(\d{12,})-->")
LINK_TARGET = re.compile(r"\]\([^)\n]*\)")
ID_TAIL = re.compile(r"(\[[^\]\n]{1,30}\])?(<!--([tr])(\d{12,})-->)?")

SKILL_REF = re.compile(
    r"(체계\s*(?:\*\*)?§)(\d+(?:\.\d+)*)(\[[^\]]{1,30}\])?(<!--r\d{12,}-->)?")


SEC_NO = re.compile(r"^(\d+(?:\.\d+)*)")


def make_aliases(anchors: list[dict], dead: list) -> None:
    """`auto` 가 «자동» 인 행의 별명을 「문서명 + 절」로 만든다 (체계 §4.3.2 · v8.105).

    🔴 문서명이 비면 **만들지 않고 알린다** — 없는 이름을 지어내지 않는다.
    🔴 «수동» 은 손대지 않는다 — 추적 ID 가 그것이다.
    파일 닻은 절 번호가 없으므로 **문서명만** 쓴다(§4.3.2 「파일을 가리킬 때」).
    """
    for a in anchors:
        if (a.get("auto") or "") != AUTO_ON:
            continue                        # 수동이거나 아직 안 정했다
        doc = (a.get("docname") or "").strip()
        if not doc:
            what = f"문서명이 비었다: {a['alias']} ({a['file']})"
            if what not in dead:
                dead.append(what)
            continue
        if a.get("is_file"):
            a["alias"] = doc
            continue
        m = SEC_NO.match(a["section"])
        a["alias"] = f"{doc} §{m.group(1)}" if m else doc


def alias_index(anchors: list[dict]) -> dict:
    """번호 → 별명. **모든** 닻을 담는다 — 순수 참조가 이것으로 맞춰진다."""
    return {a["num"]: a["alias"] for a in anchors}


def _realias(line: str, by_alias: dict, skip: list) -> list:
    """한 줄의 «순수 참조» 별명을 사전에 맞춘다. 반환은 edits.

    🔴 `skip` 구간은 건드리지 않는다 — 접두가 붙은 참조는 그쪽이 통째로 다시 쓴다.
       두 곳이 같은 자리를 고치면 인덱스가 겹쳐 글이 깨진다.
    """
    edits = []
    for m in TAG.finditer(line):
        if m["kind"] != "r":
            continue                        # 닻은 원문이다
        if any(a <= m.start() < b for a, b in skip):
            continue
        want = by_alias.get(m["num"])
        if not want or want == m["alias"]:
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
        m = re.match(r"^(\d+(?:\.\d+)*)", a["section"])
        if not m:
            continue
        sec, num, alias = m.group(1), a["num"], a["alias"]
        by_sec[sec] = (num, alias)
        by_num[num] = (sec, alias)
    return by_sec, by_num


def file_index(anchors: list[dict]) -> dict:
    """번호 → 파일 경로. **파일 닻**(제목 층 하나)만 담는다 (체계 §4.3.2 · v8.103).

    절 닻은 담지 않는다 — 절을 가리키는 링크는 파일 «안» 자리까지 말해야 하는데
    그것은 앵커이고, 체계 §4.3.1 이 앵커를 금지한다.
    """
    return {a["num"]: a["file"] for a in anchors if a.get("is_file")}


def _relink(line: str, by_file: dict, here: str, dead: list, rel: str) -> list:
    """한 줄의 «파일 참조» 경로를 사전에서 다시 채운다. 반환은 edits.

    표기는 `[별명](경로)<!--r번호-->` 다 — 경로는 링크 «안», 열쇠는 링크 «밖».
    열쇠가 정본이고 경로는 파생값이다.
    🔴 열쇠를 링크 «안» 에 넣지 않는다 — 넣으면 링크가 깨진다.
    """
    edits = []
    for m in TAG.finditer(line):
        if m["kind"] != "r" or m["path"] is None:
            continue                      # 절 참조이거나 닻이다
        want = by_file.get(m["num"])
        if want is None:
            what = f"{rel}: 파일 열쇠 {m['num']}"
            if what not in dead:
                dead.append(what)
            continue
        # 🔴 두 기준을 잇는다 — 사전은 «사전 자리», 링크는 «참조하는 파일 자리» 다.
        new = posixpath.relpath(want, here) if here else want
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


def _key_ids(line: str, by_id: dict, dead: list, rel: str) -> str:
    """한 줄의 추적 ID 인용에 «이름 + 숨은 번호» 를 붙인다 (체계 §4.3.2 · v8.92).

    🔴 정의처는 손대지 않는다 — 뒤에 `<!--t…-->` 가 오면 그 자리가 원문이다.
    🔴 닻의 «별명 안» 도 손대지 않는다 — `[SR-53]` 의 대괄호 바로 뒤는 인용이 아니다.
    🔴 사전에 없는 ID 는 «붙이지 않고» 알린다 — 없는 것을 가리키게 만들면 안 된다.
    """
    # 🔴 링크 «목적지» 안은 손대지 않는다 — `](경로)` 안에 열쇠를 넣으면 링크가 깨진다.
    spans = [(mm.start(), mm.end()) for mm in LINK_TARGET.finditer(line)]
    spans += _code_spans(line)                        # 인라인 코드 span — 화면에 그대로 보인다
    out, pos = [], 0
    for m in ID_REF.finditer(line):
        if m.start() < pos:
            continue
        if any(a <= m.start() < b for a, b in spans):
            continue                                  # 링크 목적지 · 코드 span
        if m.start() > 0 and line[m.start() - 1] == "[":
            continue                                  # 닻·참조의 별명 안이다
        j = m.end()
        bold = "**" if line.startswith("**", j) else ""   # `**SR-53**` — 닫는 볼드를 건너뛴다
        j += len(bold)
        tail = ID_TAIL.match(line, j)
        kind = tail.group(3)
        if kind == "t":
            continue                                  # 정의처
        ident = m.group(1)
        # 🔴 그 줄이 이미 «그 ID 의 닻» 을 갖고 있으면 정의처다 — 참조 열쇠를 붙이지 않는다.
        #    닻이 줄 «끝» 에 오는 계열(제목형)에서는 바로 뒤만 봐서는 못 가른다(2026-08-19).
        if f"[{ident}]<!--t" in line:
            continue
        if re.fullmatch(r"[A-Z]+(?:-[A-Z]+)?-N+", ident):
            continue                                  # `SR-NN` — 자리표시자다(규격이 «모양» 을 적는 자리)
        want_num = by_id.get(ident)
        if not want_num:
            # 🔴 «ID 별로 한 번» 만 알린다 — 철회된 요구는 이력 곳곳에 남아
            #    파일마다 울리면 28건이 되고, 그러면 아무도 안 본다(체계 §6).
            what = f"사전에 없는 ID {ident} (예: {rel})"
            if not any(x.startswith(f"사전에 없는 ID {ident} ") for x in dead):
                dead.append(what)
            continue
        want = f"{m.group(1)}{bold}[{m.group(1)}]<!--r{want_num}-->"
        out.append(line[pos:m.start()])
        out.append(want)
        pos = tail.end()
    out.append(line[pos:])
    return "".join(out)


def sync_refs(root: Path, by_sec: dict, by_num: dict,
              dry: bool = False, by_id: dict | None = None,
              by_file: dict | None = None,
              by_alias: dict | None = None) -> tuple[list[str], list[str]]:
    """`SYNC_DIRS` 의 절 참조를 사전에 맞춘다. 반환은 (바뀐 파일, 못 찾은 참조).

    🔴 열쇠는 «숨은 번호» 다 — 절 번호와 이름이 둘 다 파생값이라
       절이 이사하면 `§1.2` → `§1.5` 까지 따라 바뀐다.
    🔴 숨은 번호가 «아직 없는» 참조는 절 번호로 한 번 찾아 붙인다(마이그레이션).
       그 뒤로는 절 번호가 바뀌어도 숨은 번호가 자리를 지킨다.
    🔴 코드 펜스 안은 손대지 않는다 — `_live_text()` 는 «줄 수» 만 유지하므로 줄 단위로 쓴다.
    🔴 대상 폴더가 없으면 조용히 건너뛴다 — 없는 저장소를 울리면 체계 §6 의 경보 피로다.
    """
    targets = [d for d in (root / n for n in SYNC_DIRS) if d.is_dir()]
    if not targets:
        return [], []
    changed: list[str] = []
    dead: list[str] = []
    seen_paths: set = set()
    for base in targets:
      for path in sorted(base.rglob("*.md")):
          if path in seen_paths or path.name == INDEX:
              continue                      # 사전은 생성물이다
          head = path.read_bytes()[:400].decode('utf-8', 'replace')
          mt = FM_TYPE.search(head)
          if mt and mt.group(1) in GENERATED:
              continue                      # 색인도 생성물이다
          seen_paths.add(path)
          raw = path.read_bytes()
          text = raw.decode("utf-8").replace(CR + NL, NL)
          lines = text.split(NL)
          live = _live_text(text).split(NL)
          rel = path.relative_to(root).as_posix()
          hit = False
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
              if not live[i] or RECORD_ROW.match(line) or SKIP_MARK in line:
                  continue                      # 코드 펜스 안 · 「대상」 기록 행 · 제외 표시
              edits = []
              # 파일 참조 — 경로를 열쇠로 다시 채운다(체계 §4.3.2 · v8.103).
              #   `here` 는 그 «참조하는 파일» 이 놓인 폴더다.
              #   사전이 «비어도» 돈다 — 안 그러면 잘못 걸린 열쇠가 조용히 지나간다.
              here = posixpath.dirname(rel[len(DOCS) + 1:]) if rel.startswith(DOCS + "/") else ""
              edits += _relink(line, by_file or {}, here, dead, rel)
              code = _code_spans(line)
              # 🔴 코드 span 안의 «절 번호» 는 고치되 열쇠는 넣지 않는다(v8.96).
              #    표기는 `체계 §3.13.1`[Task양식]<!--r…--> 꼴이다 — 번호는 안, 열쇠는 밖.
              #    그 열쇠로 지금 번호를 찾아 span 안을 맞춘다. 안 그러면 그 참조가 조용히 낡는다.
              for a, b in code:
                  tail = SPAN_KEY.match(line, b + 1)
                  if not tail:
                      continue
                  found = by_num.get(tail.group(1))
                  if not found:
                      continue
                  ms = SKILL_REF.search(line, a, b)
                  if ms and ms.group(2) != found[0]:
                      edits.append((ms.start(2), ms.end(2), found[0]))
              for m in SKILL_REF.finditer(line):
                  if any(a <= m.start() < b for a, b in code):
                      continue                    # 코드 span 안 — 열쇠는 넣지 않는다(위에서 번호만 맞춘다)
                  sec, name, tag = m.group(2), m.group(3), m.group(4)
                  if tag:
                      key = tag[len("<!--r"):-len("-->")]
                      found = by_num.get(key)
                      what = f"{rel}: 숨은 번호 {key}"
                  else:
                      pair = by_sec.get(sec)     # 마이그레이션 — 절 번호로 한 번만
                      # 🔴 닻이 없는 절은 «대상이 아니다» — 조용히 건너뛴다.
                      #    폐기 번호(체계 §8·§9)가 53건 있고 고칠 수 없다.
                      #    울리면 매 실행이 실패하고 체계 §6 의 경보 피로가 된다.
                      if not pair:
                          continue
                      found, key = (sec, pair[1]), pair[0]
                      what = ""
                  if not found:
                      # 열쇠는 «있는데» 사전에 없다 — 그 절이 사라졌다는 뜻이다
                      if what and what not in dead:
                          dead.append(what)
                      continue
                  want = f"{m.group(1)}{found[0]}[{found[1]}]<!--r{key}-->"
                  if m.group(0) == want:
                      continue                  # 이미 맞다 — 멱등
                  edits.append((m.start(), m.end(), want))
              if by_alias:
                  # 순수 참조 — 접두가 붙은 자리는 위에서 통째로 다시 쓰므로 피한다.
                  #   이 갈래가 `--rename` 을 흡수한다(4개 폴더 전부가 대상이다).
                  taken = [(m.start(), m.end()) for m in SKILL_REF.finditer(line)]
                  edits += _realias(line, by_alias, taken)
              for a2, b2, rep in reversed(edits):   # 뒤에서부터 — 인덱스가 안 밀린다
                  line = line[:a2] + rep + line[b2:]
              if by_id:                                # 추적 ID 인용 — 절 참조와 따로 본다
                  keyed = _key_ids(line, by_id, dead, rel)
                  if keyed != line:
                      line = keyed
                      edits = edits or [(0, 0, "")]    # 바뀐 것을 아래가 알게 한다
              if edits:
                  lines[i] = line
                  hit = True
          if not hit:
              continue
          if not dry:
              path.write_bytes(NL.join(lines).encode("utf-8"))
          changed.append(rel)
    return changed, dead


sync_skills = sync_refs   # 옛 이름 — 부르는 곳이 남아 있을 수 있다(인자 `--sync-skills` 와 같은 방식)


def rename(root: Path, anchors: list[dict]) -> list[str]:
    """`Tag.md` 의 별명을 정본으로 삼아 참조 쪽 별명을 맞춘다."""
    want = {a["num"]: a["alias"] for a in anchors}
    changed: list[str] = []
    for path in sorted((root / DOCS).rglob("*.md")):
        if path.name == INDEX:
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8").replace("\r\n", "\n")

        def fix(m: re.Match) -> str:
            new = want.get(m["num"])
            if not new or new == m["alias"]:
                return m.group(0)
            seg = f"({m['path']})" if m["path"] is not None else ""
            return f"[{new}]{seg}<!--{m['kind']}{m['num']}-->"

        out = TAG.sub(fix, text)
        if out.encode("utf-8") != raw:
            path.write_bytes(out.encode("utf-8"))
            changed.append(path.relative_to(root).as_posix())
    return changed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--check", action="store_true", help="갱신 필요 여부만 본다")
    ap.add_argument("--sync-refs", "--sync-skills", action="store_true",
                    dest="sync_refs",
                    help="documents/·skills/·profiles/·directives/ 의 절 참조를 사전에 맞춘다")
    ap.add_argument("--rename", action="store_true",
                    help="Tag.md 의 별명을 전 문서에 반영한다")
    ap.add_argument("--date", default=None, help="머리 frontmatter 의 updated")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    base = root / DOCS
    if not base.is_dir():
        print(f"[gen_tags] 문서 루트가 없다: {base}", file=sys.stderr)
        return 0

    anchors, refs = scan(root)
    ids = scan_ids(root)
    # 🔴 «닻 우선» — 닻이 심긴 ID 는 선언 모양으로 «다시» 담지 않는다(체계 §4.3.2 · v8.92).
    #    두 갈래가 같은 ID 를 담으면 사전에 행이 둘 생기고, 참조 수도 갈라진다.
    #    선언 모양은 «아직 닻이 없는» 것을 위한 보조로 남는다.
    planted = {a["alias"] for a in anchors}
    ids = [d for d in ids if d["alias"] not in planted]
    known = read_dict(base)
    apply_dict(anchors, known)          # 절 닻 — 사람이 쓴 두 열을 얹는다
    apply_dict(ids, known)              # 아직 닻이 없는 ID 도 같게 다룬다
    id_refs = count_id_refs(root, ids)

    if a.rename:
        changed = rename(root, anchors)
        for rel in changed:
            print(f"[gen_tags] 별명 반영: {rel}")
        if not changed:
            print("[gen_tags] 별명이 이미 맞다")
        anchors, refs = scan(root)

    # 🔴 절 번호가 «열쇠» 다 — 이름은 파생값이라 사전이 바뀌면 따라온다.
    #    `--check` 도 같은 일을 «쓰지 않고» 본다 — check_all 10단계가 그대로 받는다.
    alias_notes: list[str] = []
    make_aliases(anchors, alias_notes)      # 자동 별명 — 색인을 만들기 «전» 이다
    for item in alias_notes:
        print(f"[gen_tags] 알림: {item}", file=sys.stderr)
    by_sec, by_num = section_index(anchors)
    if a.sync_refs or a.check:
        by_id = {d["alias"]: d["num"] for d in ids}
        by_id.update({x["alias"]: x["num"] for x in anchors if ID_KIND.match(x["alias"])})
        by_file = file_index(anchors)
        moved, dead = sync_refs(root, by_sec, by_num, dry=a.check,
                                by_id=by_id, by_file=by_file,
                                by_alias=alias_index(anchors))
        # 🔴 «죽은 열쇠» 와 «사전에 없는 ID» 는 다른 것이다(v8.92).
        #    앞엣것은 결함이다 — 가리키던 원문이 사라졌다.
        #    뒤엣것은 «아직 없는 것» 이다 — 예시 ID · 철회된 요구 · 정의처 없는 설계 항목.
        #    뒤엣것으로 exit 1 을 내면 예시를 적은 규격 문서 때문에 축이 영영 붉어진다(체계 §6).
        unknown = [x for x in dead if x.startswith("사전에 없는 ID")]
        dead = [x for x in dead if x not in unknown]
        for item in unknown:
            print(f"[gen_tags] 알림: {item}", file=sys.stderr)
        if unknown:
            print("  예시·철회면 그대로 두고, 정의처가 있어야 할 것이면 그것부터 만든다",
                  file=sys.stderr)
        for item in dead:
            print(f"[gen_tags] 사전에서 못 찾았다: {item}", file=sys.stderr)
        if dead:
            print("  그 절이 사라졌거나 열쇠가 죽었다 — 참조가 가리킬 곳이 없다",
                  file=sys.stderr)
        if moved and a.check:
            for rel in moved:
                print(f"[gen_tags] 절 이름이 사전과 다르다: {rel}")
            print("  --sync-refs 로 맞출 것")
            return 1
        if moved:
            for rel in moved:
                print(f"[gen_tags] 절 이름 반영: {rel}")
        if dead:
            return 1
        if a.sync_refs and not moved:
            print("[gen_tags] 절 이름이 이미 맞다")

    dicts = find_dicts(base)
    # 🔴 Tag 를 아직 안 쓰는 저장소에 사전을 «만들어 주지» 않는다.
    #    닻이 0 이고 사전 파일도 없으면 «정상» 이다 — 없는 것을 만들라고 매번 울면
    #    체계 §6 이 경고한 «경보만 쌓이고 아무도 안 본다» 가 그대로 일어난다.
    if not anchors and not ids and not any(d.exists() for d in dicts):
        print("[gen_tags] Tag 를 쓰지 않는 저장소다 — 사전을 만들지 않는다")
        return 0

    clash = [d for d in ids if d.get("dups")]
    if clash:
        for d in clash:
            where = " · ".join([d["file"]] + d["dups"])
            print(f"[gen_tags] ID 가 두 곳 이상에서 정의됐다: {d['alias']} ← {where}",
                  file=sys.stderr)
        print("  정의처는 하나여야 한다 — 사전은 첫 자리만 담는다", file=sys.stderr)

    stale, wrote = [], []
    for idx in dicts:
        prev = idx.read_bytes() if idx.exists() else b""
        # 🔴 날짜를 새로 찍지 않는다 — 내용이 같은데 updated 만 바뀌면 매번 «갱신» 이 된다.
        keep = re.search(r"^updated: (\S+)", prev.decode("utf-8"), re.M) if prev else None
        date = a.date or (keep.group(1) if keep else "2026-08-18")
        here = idx.parent.relative_to(base).as_posix()
        new = build(anchors, refs, date, here, ids, id_refs).encode("utf-8")
        if new == prev:
            continue
        rel = idx.relative_to(root).as_posix()
        if a.check:
            stale.append(rel)
            continue
        idx.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 write_bytes 다 — write_text 는 Windows 에서 LF 를 CRLF 로 바꾼다.
        idx.write_bytes(new)
        wrote.append(rel)

    if stale:
        for rel in stale:
            print(f"[gen_tags] 사전이 실물과 어긋난다: {rel}")
        print("  --check 없이 다시 실행할 것")
        return 1
    if clash:
        return 1
    if wrote:
        for rel in wrote:
            print(f"[gen_tags] 사전 갱신: {rel}")
        print(f"  닻 {len(anchors)} · ID {len(ids)} · 참조 {len(refs)} · 사전 {len(dicts)}")
    else:
        print(f"[gen_tags] 이미 최신 (닻 {len(anchors)} · ID {len(ids)} · 참조 {len(refs)} · 사전 {len(dicts)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
