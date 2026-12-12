#!/usr/bin/env python3
"""문서가 없는 project 에 «생성기가 돌 최소한» 을 심는다 (seeding).

규격: SDD 문서 체계 설계 [SDD_DS §3.10]<!--r612952399365-->(DD-DS-13) · [SDD_DS §3.12]<!--r120433489555-->(DD-DS-15)
요구: SR-67(심는다) · SR-69(골격에 트리거) · SR-71(본보기 사본 금지)

사용법
    python <ai_agent_skills>/scripts/seed_docs.py --root <루트>              # 유형 셋을 «제시» 만 한다
    python <ai_agent_skills>/scripts/seed_docs.py --root <루트> --type tool --dry-run
    python <ai_agent_skills>/scripts/seed_docs.py --root <루트> --type tool
    python <ai_agent_skills>/scripts/seed_docs.py --check                     # 본보기 전수 대조

🔴 유형은 «판정» 이라 기계가 고르지 않는다 ([OCD §1]<!--r192621043237--> · [체계 §2.1]<!--r675127520621-->).
   --type 없이 부르면 셋을 보여 주고 끝난다. 고르는 것은 사람이다.

🔴 본보기의 정본은 templates.md 하나다 (SR-71).
   여기에 본보기 문자열을 «베끼지 않는다» — 그 파일에서 뽑는다.

🔴 이미 있는 파일은 건드리지 않는다 — 멱등이다 (SR-04 와 같은 자).
"""
from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 🔴 이름 꼴은 검사기가 정본이다 — 여기서 다시 적으면 «둘이 갈린다»([체계 §5.7.3]<!--r884230376688-->).
sys.path.insert(0, str(HERE))
from check_docs import NAME_SHAPE, implementation_units  # noqa: E402
# 🔴 분류 번호의 열쇠 · 값 · 표지는 검사기(`검사 D70`)가 정본이다 — 다시 적으면 둘이 갈린다(작업 원칙 WP-3.7).
from check_docs import (CATEGORY_TABLE_MARK, CHAIN_ID_SCHEME_KEY, CHAIN_ID_SCHEMES,  # noqa: E402
                        _config_data, _declares_mark)
import display_language as DL  # noqa: E402
import struct_words as SW  # noqa: E402 — 구조 낱말은 심을 때 문서 언어로 고른다(DD-DS-30)

TEMPLATES = HERE.parent / "documents" / "documentation_system" / "templates.md"

# ── 유형별 «채택 범위» ────────────────────────────────────────────────
# 🔴 여기서 새로 판단하지 않는다 — [체계 §2.1]<!--r675127520621-->(제품형·도구형)과 [체계 §2.3]<!--r639647583761-->(module형)의 표를 옮긴 것이다.
#    표가 바뀌면 여기도 바뀐다. 판단의 정본은 그 절이다.
TYPES = {
    "product": {
        "label": "seed.label_product",          # 화면 문장의 이름 — 사전에서 꺼낸다
        # 🔴 `{project}` 는 «심는 저장소» 이름으로 치환된다 — 여기 박으면 남의 이름이 따라간다.
        #    이름 규격은 [체계 §5.7.5]<!--r374691477882--> — 진입점은 `000_<종류>_<project>.md` 다.
        "skeletons": [("MRS/000_MRS_{project}.md", "mrs"),
                      ("OCD/000_OCD_{project}.md", "ocd"),
                      ("SyRS/000_SyRS_{project}.md", "syrs"),
                      ("SDD/000_SDD_{project}.md", "sdd")],
        "dirs": ["Implementation", "Integration_Test", "Decisions", "Analysis",
                 "Reference", "Guide"],
    },
    "module": {
        "label": "seed.label_module",
        # MRS·OCD·SyRS·SDD 진입점은 «대상이 제품이라» 없다([체계 §2.3]<!--r639647583761-->)
        "skeletons": [],
        "dirs": ["SDD", "Implementation", "Decisions", "Analysis", "Reference", "Guide"],
    },
    "tool": {
        "label": "seed.label_tool",
        # OCD 는 «필수»([체계 §2.1]<!--r675127520621--> · v8.124) · SyRS·SDD 는 조건부라 심지 않는다
        "skeletons": [("OCD/000_OCD_{project}.md", "ocd")],
        "dirs": ["Decisions", "Analysis", "Reference", "Guide"],
    },
}

# ── 1층 — «생성기가 돌 최소한» ────────────────────────────────────────
# 🔴 뒤 둘은 check_all.SKIP_IF_MISSING 을 뒤집은 것이다 — «없으면 건너뛴다» 는
#    곧 «있으면 살아난다» 다. 🔴 앞 둘은 «그 목록에 없다» — 규칙이 요구하는 것이라
#    근거가 다르다([체계 §2.1]<!--r675127520621-->). 「전부 뒤집은 것」이라 적으면 근거가 하나로 뭉개진다.
BASE = [("README.md", "moc"), ("Project_Task.md", "project_task"),
        ("Works/README.md", "works_index"), ("Traceability.md", "traceability")]

# 🔴 «유형과 무관하게» 가 아니다 (2026-09-02 · [체계 §2.3]<!--r639647583761--> · v8.156).
#    module형의 `Project_Task.md` 는 «조건부» 다 — 그 module 을 «단독으로 개발할 때» 만 둔다.
#    흡수 상태의 정본은 top 이라, 심으면 같은 층이 두 벌이 되어 한쪽이 조용히 낡는다.
#    🔴 그 판정은 사람 몫이다 — 「단독으로 개발하나」는 코드에 안 적혀 있다.
CONDITIONAL = {"module": {"Project_Task.md"}}

# 조건부라 «안 심고 말로만» 알리는 것 — 유형별로 다르다([체계 §2.3]<!--r639647583761-->).
HAND_PLACED = {
    "module": (                                 # 화면 문장의 이름 — 사전에서 꺼낸다
        "seed.hand_module_project_task",
        "seed.hand_module_task",
    ),
}

NEWLINE = chr(10)

# README 「제외」 행 — «유형마다» 다르다 (`Q-254` · [체계 §5.1.1]<!--r561244327749--> 「제외」 행 규격 · 2026-09-14).
#   🔴 본보기는 도구형 문장 하나를 갖는다. 그대로 심으면 제품형에서는 «있는 MRS 를 제외했다» 는
#      거짓(`검사 D34`)이 되고, module형에서는 «도구형이라» 는 까닭이 거짓이 된다 — 검사도 안 운다.
#   🔴 성격은 규격이 정한다 — 도구형 `MRS` 는 «정의상», module형이 상위 넷을 안 두는 것은 «범위상».
#   🔴 제품형은 «없다» — 「제외」 행은 제외할 것이 있을 때만 둔다.
#   🔴 module형은 `SDD/` 폴더를 «둔다» — 안 두는 것은 진입점뿐이다. 폴더 이름을 백틱으로 적으면
#      `검사 D34` 가 그 폴더를 «제외했는데 실재한다» 로 옳게 짚는다(2026-09-14 재실험에서 걸렸다).
EXCLUSION_ROW = {
    "tool": "| **제외** | `MRS/` — **정의상**(도구형이라 시장 요구가 없다 · 체계 §2.1). 트리거 없음 |",
    "module": ("| **제외** | `MRS/` · `OCD/` · `SyRS/` · SDD 진입점(폴더는 둔다) — **범위상**"
               "(요구와 제품 구조는 상위 제품에 있다 · 체계 §2.3). 트리거 없음 |"),
    "product": None,
}


def fit_exclusion(block: str, kind: str) -> str:
    """README 본보기의 「제외」 행을 그 유형의 사실로 바꾼다 — 없어야 하면 뺀다."""
    out = []
    for line in block.split(NEWLINE):
        if line.startswith("| **제외** |"):
            row = EXCLUSION_ROW.get(kind)
            if row:
                out.append(row)
            continue
        out.append(line)
    return NEWLINE.join(out)


# 사슬 골격 머리글의 「상위」 행 — 유형에 맞춘다 (`Q-308` · [DD-DS-13]<!--r612952399365--> «뽑아 심을 때 걷는 것»).
#   🔴 본보기의 `OCD` 는 제품형이라 상위가 `MRS` 다. 도구형에 그대로 심으면 «없는 `MRS`» 를 가리키는데
#      아무 검사도 울지 않았다(2026-10-21 실측). 위 «제외» 행과 같은 꼴이다.
#   🔴 제품형은 «없다» — `MRS` 를 함께 심으므로 본보기의 행이 맞다.
UPPER_ROW = {
    ("tool", "ocd"): "| **상위** | 없다 — 도구형이라 `MRS` 가 없다([체계 §2.1]<!--r675127520621-->) |",
}


def fit_upper(block: str, doc_type: str, kind: str | None) -> str:
    """골격 머리글의 「상위」 행을 그 유형의 사실로 바꾼다 — 바꿀 것이 없으면 그대로 둔다."""
    row = UPPER_ROW.get((kind, doc_type))
    if not row:
        return block
    return re.sub(r"^\| \*\*상위\*\* \|.*$", lambda _m: row, block, count=1, flags=re.M)

# 🔴 심은 저장소의 절을 절 번호로 가리키지 않는다 — 갓 심은 `Project_Task.md` 의 그 절에는 닻이 없어
#    골격마다 `검사 D22` 가 울었다(2026-11-30 · 공개본 Claude Code 회차 지적 12). 절 이름으로 가리킨다.
BANNER = ("> 🚧 **골격이다 — 아직 내용이 없다.** 채울 시점은 `Project_Task.md` 의 «예정» 절이 갖는다"
          "([체계 §5.6.1] 허용 조건 4).\n")

# 사슬 골격을 «언제» 채우나 — 트리거는 문서마다 다르다([SDD_DS §3.12]<!--r120433489555-->)
TRIGGERS = {
    "mrs": "시장 요구가 실제로 생겼을 때",
    "ocd": "사용자 역할이 둘 이상이 되거나 `boundary` 가 README 한 줄로 안 담길 때",
    "syrs": "지켜야 할 것이 생겨 요구로 적어야 할 때",
    # 🔴 열쇠는 골격의 «종류» 다 — 회수된 `sdd_top`(체계 v8.184)이 남아 `SDD` 골격이 기본값을 받았다(`Q-309`).
    "sdd": "설계 판단이 계획서 밖으로 넘칠 때",
}
TRIGGER_FALLBACK = "조건이 찰 때"     # 사전에 열쇠가 없을 때 — 이것이 보이면 열쇠가 빠진 것이다


def templates_by_type() -> dict[str, str]:
    """templates.md 의 펜스를 그 안의 `type:` 으로 색인한다.

    🔴 절 제목으로 가르지 않는다 — 한 절이 펜스를 여럿 갖는다(`Works` 는 넷).
       `type:` 은 문서 종류의 정본이므로([체계 §5.2.0]<!--r227778700382-->) 그것으로 잡는다.
    """
    if not TEMPLATES.is_file():
        return {}
    text = TEMPLATES.read_text(encoding="utf-8")
    out: dict[str, str] = {}
    for block in re.findall(r"^````markdown\n(.*?)^````", text, re.M | re.S):
        m = re.search(r"^type:\s*(\S+)", block, re.M)
        if m:
            out.setdefault(m.group(1), block)
        # 같은 종류가 여럿이면 «먼저 나온 것» 을 쓴다 — 절 순서가 곧 대표성이다
    return out


# 골격이 «진입점» 이면 그것을 선언한다 ([체계 §5.2]<!--r703342184161--> · v8.181 · ADR-DS-0028).
#   🔴 이름으로 유도하지 않는다 — `SDD/` 의 진입점은 `SDD.md` 가 아니다.
#      심는 자리에서 안 붙이면 새 저장소가 그 사각지대를 그대로 물려받는다.
ENTRYPOINTS = {"mrs": "file", "ocd": "file", "syrs": "file", "sdd": "file"}


# 링크 꼴 — 별명과 목적지를 따로 잡는다.
SKEL_LINK = re.compile(r"\[([^\]\n]*)\]\(([^)\s]+)\)")
# 링크 바로 뒤의 숨은 열쇠 — `demote_dead_links()` 가 꼴을 고르는 데 쓴다
REF_KEY = re.compile(r"<!--r\d{12}-->")


def demote_dead_links(block: str, here: Path, alive) -> str:
    """골격의 «깨질» 링크를 백틱으로 낮춘다 — 뜻은 남기고 링크만 죽인다.

    🔴 `strip_examples()` 와 짝이며 **대상이 다르다** — 저쪽은 운영 문서의 «행»,
       이쪽은 사슬 골격의 «링크» 다. 본보기의 예시 텍스트는 그대로 둔다
       (2026-08-29 판단 — 형식을 배우는 자리다).

    🔴 **본보기(`templates.md`)를 고치지 않는다** — 거기서는 살아 있는 링크가
       값어치다. 사람이 읽고 형식을 배우는 자리이기 때문이다.

    남기는 것은 **이 seed 가 실제로 심는 파일**뿐이다(`alive`).
    나머지는 본보기가 가리키던 «남의 저장소» 파일이라 심는 순간 깨진다.

    🔴 숨은 열쇠가 바로 뒤에 붙었으면 «경로만» 걷는다 (`Q-314` · 2026-10-21).
       백틱으로 낮추면 «열쇠는 있는데 별명이 없는» 꼴이 되어 `검사 D15` 가 울고 참조 맞추기가 따라가지 않았다.
       경로 없는 대괄호 별명은 저장소를 넘는 참조의 표준 꼴이다 — 열쇠가 규격 저장소의 그 절을 찾는다
       ([DD-DS-13]<!--r612952399365--> «머리 값 밖» 표).
    """
    def one(m):
        label, tgt = m.group(1), m.group(2)
        if tgt.startswith(("http://", "https://", "#")):
            return m.group(0)
        try:
            hit = (here / tgt).resolve() in alive
        except (OSError, ValueError):           # `<project>` 같은 꼴은 경로가 아니다
            hit = False
        if hit:
            return m.group(0)
        return f"[{label}]" if REF_KEY.match(m.string, m.end()) else f"`{label}`"
    return SKEL_LINK.sub(one, block)


def as_skeleton(block: str, doc_type: str) -> str:
    """본보기를 골격으로 바꾼다 — `status: skeleton` 과 배너를 붙인다."""
    body = re.sub(r"^status:.*$", "status: skeleton", block, count=1, flags=re.M)
    v = ENTRYPOINTS.get(doc_type)
    if v and not re.search(r"^entrypoint:", body, flags=re.M):
        body = body.replace("status: skeleton",
                            "status: skeleton" + chr(10) + "entrypoint: " + v, 1)
    if "\n---\n" in body:                       # frontmatter 끝 뒤에 배너를 끼운다
        head, rest = body.split("\n---\n", 2)[0], body.split("\n---\n", 2)[-1]
        body = head + "\n---\n" + "\n" + BANNER + rest
    return body.rstrip("\n") + "\n"


def strip_examples(block: str) -> str:
    """운영 문서의 «예시 데이터 행» 을 걷어낸다.

    🔴 본보기를 그대로 심으면 안 되는 자리가 있다 (2026-08-29 · 실물에서 드러났다).
       `Project_Task` 본보기에는 예시 예정·완료 행이 들어 있어, 그대로 심으면
       **없는 작업이 있는 것처럼** 읽힌다. 형식을 배우는 자리와 사실이 담기는 자리는 다르다.

    | 자리 | 예시 데이터를 |
    |---|---|
    | 사슬 골격(`OCD`·`SyRS`…) | **남긴다** — 형식을 배우는 곳이고 배너가 골격임을 밝힌다 |
    | 운영 문서(`Project_Task`·`Traceability`…) | **걷는다** — 거짓 사실이 된다 |

    머리글 표는 남긴다 — 그 행은 project 데이터가 아니라 «이 문서가 무엇인가» 다.

    🔴 머리글 표는 «`<!--tag:head_table-->` 바로 아래 표» 다 — 표지가 있는 본보기에서는 그것만 남긴다
       (Mac 회차 2026-12-10 `R2`). «첫 `##` 앞» 으로만 가르면 절이 없는 생성물 본보기(`works_index`)의
       견본 행이 머리글 표로 읽혀 그대로 심겼다. 표지가 없는 본보기만 «첫 `##` 앞» 규칙을 쓴다.
    """
    lines = block.split("\n")
    marked = any(_declares_mark(l, "head_table") for l in lines)
    out, seen_section, in_table, kept_header = [], False, False, False
    keep_table, prev = False, ""
    for line in lines:
        if line.startswith("## "):
            seen_section, in_table, kept_header = True, False, False
        row = line.lstrip().startswith("|")
        if not row:
            in_table, kept_header = False, False
            out.append(line)
            prev = line
            continue
        if not in_table:                         # 표의 첫 줄 — 머리글 표인가
            keep_table = not seen_section and (not marked or _declares_mark(prev, "head_table"))
        prev = line
        if keep_table:                           # 머리글 표 — 그대로 둔다
            in_table = True
            out.append(line)
            continue
        sep = set(line.replace("|", "").replace(" ", "")) <= set(":-")
        if not in_table:                         # 표의 첫 줄 = 헤더
            in_table, kept_header = True, True
            out.append(line)
        elif sep and kept_header:                # 구분행
            out.append(line)
        # 그 밖의 본문 행은 버린다
    return "\n".join(out)


# 본보기 머리의 «남을 가리키는 값» — 본보기 저장소의 것이라 심는 저장소에서는 거짓이다
#   ([DD-DS-13]<!--r612952399365--> «뽑아 심을 때 걷는 것»).
FOREIGN_KEYS = ("tag", "implements", "source")


def drop_foreign_head(block: str) -> str:
    """본보기 머리의 `tag` · `implements` · `source` 를 뺀다 — 여러 줄 목록이면 이어진 줄까지.

    🔴 `tag` 를 옮기면 심은 문서 전부가 **한 번호** 를 나눠 갖는다 (`Q-250` · 2026-09-14 실측).
       `--plant-anchors` 는 «이미 있으면 안 건드린다» 라 그 겹침을 못 푼다 —
       새 project 가 태어나자마자 `검사 D15` 가 «닻이 5곳에 있다» 를 낸다.
       번호를 여기서 뽑지 않는다 — 닻 발급의 정본은 `gen_tags` 다(아래 `queue_rows` 와 같은 원칙).
    🔴 `implements` · `source` 도 같은 병이다 (`Q-308` · 2026-10-21 실측) — 없는 상위 ID 면
       `검사 D27`, 없는 근거면 신선도 `MISSING` 이 울고, 도구형 `OCD` 의 `MRS-` 는 아무도 안 울었다.
       값은 사람이 채운다([체계 §5.2.5]<!--r619387331328-->).
    """
    lines = block.split(NEWLINE)
    if not lines or lines[0] != "---":
        return block
    out, skipping = [lines[0]], False
    for i, line in enumerate(lines[1:], 1):
        if line == "---":                       # 머리 끝 — 본문은 건드리지 않는다
            return NEWLINE.join(out + lines[i:])
        m = re.match(r"^([A-Za-z_]+):", line)
        if m:                                   # 열쇠 줄이 아니면 앞 열쇠의 이어진 줄이다
            skipping = m.group(1) in FOREIGN_KEYS
        if not skipping:
            out.append(line)
    return block                                # 머리가 닫히지 않았다 — 손대지 않는다


# 변경이력 구역의 제목과 그 안의 항목 꼴 — `- **YYYY-MM-DD** — …`
CHANGELOG_HEAD = re.compile(r"^#{2,4} 변경이력[ \t]*$", re.M)
CHANGELOG_ENTRY = re.compile(r"^- \*\*\d{4}-\d{2}-\d{2}\*\* — (.*)$", re.M)


def dated(block: str, origin: str | None = None) -> str:
    """`updated:` 와 변경이력 첫 항목을 오늘로 — 본보기의 날짜를 그대로 심으면 처음부터 낡은 채 태어난다.

    🔴 변경이력 첫 항목도 본보기 문서의 이력이다 (`Q-313` · 2026-10-21).
       머리만 고쳐 새 문서가 «2026-07-27 — 최초 작성» 이라는 거짓 이력을 갖고 태어났다.
    🔴 `origin` 을 주면 문구도 «심은 명령» 으로 바꾼다 — «최초 작성» 은 사람이 쓴 것으로 읽힌다.
       작성자는 적지 않는다 — 도구는 누가 돌렸는지 모른다([DD-DS-13]<!--r612952399365--> «머리 값 밖» 표).
    🔴 첫 항목 «하나» 만 바꾼다 — 본보기는 항목이 한 줄이고, 시험이 그 가정을 지킨다.
    """
    today = datetime.date.today().isoformat()
    block = re.sub(r"^updated:.*$", f"updated: {today}", block, count=1, flags=re.M)
    head = CHANGELOG_HEAD.search(block)
    if not head:
        return block
    rest = block[head.end():]
    nxt = re.search(r"^#", rest, re.M)               # 구역은 다음 제목 앞에서 끝난다
    m = CHANGELOG_ENTRY.search(rest, 0, nxt.start() if nxt else len(rest))
    if not m:
        return block
    line = f"- **{today}** — {origin or m.group(1)}"
    return block[:head.end()] + rest[:m.start()] + line + rest[m.end():]


# `Project_Task` 의 변경이력 구역 — 항목 대신 이 한 줄을 심는다([체계 §4.13.1]<!--r498091526149--> · Q-319).
#   🔴 문장은 여기 «하나» 가 쥔다 — 작성예시의 같은 줄은 시험이 이 값과 맞댄다.
PROJECT_TASK_CHANGELOG_NOTE = ("항목을 여기 쌓지 않는다 — 한 일은 «완료» 절이, 이 문서의 편집 이력은 "
                               "`git` 이 갖는다([체계 §4.13.1]<!--r498091526149-->).")


def changelog_note(block: str, note: str) -> str:
    """변경이력 구역의 몸통을 안내 문장 하나로 바꾼다 — 날짜 항목을 심지 않는다 ([DD-DS-13]<!--r612952399365--> · Q-319).

    🔴 작성예시에 무엇이 있든 이 문장으로 바꾼다 — 종전 작성예시의 항목 한 줄이 «쌓는 본보기» 가 되어
       따르는 저장소에 8건이 쌓였다(2026-10-23 · `cloudflare_proj`).
    🔴 구역은 남긴다 — [체계 §5.2.4]<!--r105895485722--> 와 `검사 W14` 가 구역을 요구한다.
    """
    head = CHANGELOG_HEAD.search(block)
    if not head:
        return block
    rest = block[head.end():]
    nxt = re.search(r"^#", rest, re.M)               # 구역은 다음 제목 앞에서 끝난다
    tail = NEWLINE + rest[nxt.start():] if nxt else ""
    return block[:head.end()] + NEWLINE * 2 + note + NEWLINE + tail


def first_heading(block: str) -> str:
    return next((l for l in block.split(NEWLINE) if l.startswith("#")), "")


def example_feature_name(tpl: dict[str, str]) -> str | None:
    """본보기 기능 문서 둘의 제목이 «함께» 갖는 조각 — 그것이 예시 기능의 이름이다.

    🔴 이름을 여기 베끼지 않는다(SR-71) — 본보기가 바뀌면 따라간다.
       못 찾으면 None 이다 — 제목을 그대로 두고 `add_feature()` 가 그 사실을 알린다.
    """
    parts = [set(re.sub(r"^#+\s*", "", first_heading(tpl.get(t, ""))).split(" — "))
             for t in ("feature_plan", "feature_task")]
    common = parts[0] & parts[1]
    return common.pop() if len(common) == 1 else None


def retitle(block: str, doc_type: str, rename: tuple[str | None, str] | None) -> str:
    """기능 문서의 첫 제목을 그 기능의 것으로 — Phase 골격은 이름 뒤를 자리 표시로 비운다."""
    old = first_heading(block)
    if not old:
        return block
    if doc_type == "phase":                     # `## Phase 1 — <예시> ✅ (날짜)` → 이름 뒤를 비운다
        new = old.split(" — ", 1)[0] + " — (채운다)"
    elif rename and rename[0]:
        new = old.replace(rename[0], rename[1])
    else:
        return block
    return block.replace(old, new, 1)


def uncheck(block: str) -> str:
    """체크된 항목을 빈칸으로 — 빈 문서가 «한 일» 을 가질 수 없다. 뒤따르는 상태 기호도 뺀다."""
    return re.sub(r"^(\s*[-*] )\[[xX]\] (?:[🟢🟡🔴⬜✅] )?", r"\1[ ] ", block, flags=re.M)


# 심는 자리 셋 — 본보기의 값을 «어디까지» 걷나가 자리마다 다르다
#   ([DD-DS-13]<!--r612952399365--> «뽑아 심을 때 걷는 것»).
#   🔴 머리 값은 자리와 무관하게 걷는다 — 기계가 읽어, 예시가 닻 겹침 · 없는 근거 · 없는 상위가 된다.
#   🔴 본문 예시는 사슬 골격에서만 남긴다 — 형식을 배우는 자리이고 배너가 그것을 밝힌다(2026-08-29 판단).
OPS, SKELETON, FEATURE = "ops", "skeleton", "feature"


def walk(block: str, place: str, doc_type: str, kind: str | None = None,
         rename: tuple[str | None, str] | None = None, origin: str | None = None) -> str:
    """심을 블록을 고치고 «마지막 걸음» 으로 구조 낱말을 문서 언어로 바꾼다(DD-DS-30 · SR-228).

    🔴 고침(제외 · 상위 행 · 변경이력 제목 등)은 한국어 작성예시에 건다 — 작성예시는 늘 한국어다(SR-144).
       그 뒤 한 번에 바꾸면 고치는 자리마다 언어를 다루지 않는다.
    """
    return SW.localize(_walk(block, place, doc_type, kind, rename, origin))


def _walk(block: str, place: str, doc_type: str, kind: str | None = None,
         rename: tuple[str | None, str] | None = None, origin: str | None = None) -> str:
    """본보기에서 뽑은 펜스를 «심는 자리의 사실» 로 바꾼다 — 심는 길 둘이 이것 «하나» 를 부른다.

    🔴 길마다 걷기를 따로 두지 않는다 (`Q-308` · 2026-10-21).
       닻을 걷는 일이 유형 심기에만 붙어 있어, 기능 열기가 예시 닻 하나를 세 문서에 나눠 심었다.
    🔴 링크 낮추기(`demote_dead_links`)는 여기 없다 — 축이 다르고(행이 아니라 링크),
       «이 seed 뒤에 실재할 파일» 이라는 분모가 선 뒤에야 할 수 있다.
    🔴 `origin` 은 심는 길이 준다 — 무슨 명령으로 심었나는 그 길만 안다(`Q-313`).
    """
    body = dated(drop_foreign_head(block), origin)
    if place == OPS:
        body = strip_examples(body)
        if doc_type == "project_task":
            body = changelog_note(body, PROJECT_TASK_CHANGELOG_NOTE)
        return body
    if place == SKELETON:
        return fit_upper(as_skeleton(body, doc_type), doc_type, kind)
    # FEATURE — 본문 예시도 걷는다.
    #   🔴 배너는 «안내 인용 걷기 뒤» 에 붙인다 — 앞에 붙이면 배너의 열쇠 없는 절 참조 때문에 함께 걷힌다.
    if doc_type != "phase":
        body = strip_examples(body)
    body = uncheck(retitle(drop_meta_quotes(blank_header(body)), doc_type, rename))
    if doc_type == "phase":
        return as_skeleton(body, "phase")
    # 빈 계획서가 «검토됨» 일 수 없다 — 본보기의 `reviewed` 는 본보기 문서의 상태다
    return re.sub(r"^status:.*$", "status: draft", body, count=1, flags=re.M)


def plan(root: Path, kind: str, tpl: dict[str, str],
         project: str | None = None) -> tuple[list, list, list]:
    """심을 것을 고른다 — (파일, 폴더, 골격). 이미 있는 것은 빼므로 멱등이다.

    🔴 `project` 는 진입점 이름에 들어간다 — 안 주면 폴더 이름을 쓴다.
       `main()` 이 규격을 재고 거르므로 여기서 다시 재지 않는다.
    """
    docs = root / "documents"
    files, dirs, skels = [], [], []
    skip = CONDITIONAL.get(kind, frozenset())
    origin = f"`seed_docs.py --type {kind}` 로 심었다."   # 변경이력 첫 항목 — `dated()`
    for rel, t in BASE:
        if rel in skip:
            continue                    # 조건부 — HAND_PLACED 가 말로 알린다
        p = docs / rel
        if not p.exists() and t in tpl:
            body = fit_exclusion(tpl[t], kind) if t == "moc" else tpl[t]
            files.append((p, t, walk(body, OPS, t, origin=origin)))   # 링크 낮추기는 아래에서 «분모가 선 뒤에» 한다
    for rel in TYPES[kind]["dirs"]:
        d = docs / rel
        if not d.exists():
            dirs.append(d)
    # 🔴 «이 seed 뒤에 실재할» 파일 집합 — 골격의 링크를 낮출지 가르는 분모다.
    #    본보기의 링크는 이 저장소의 실물을 가리키므로 그대로 심으면 전부 깨진다.
    planned = {q.resolve() for q, _, _ in files}
    for rel, _t in TYPES[kind]["skeletons"]:
        planned.add((docs / rel.format(project=project or root.name)).resolve())
    for rel, t in TYPES[kind]["skeletons"]:
        p = docs / rel.format(project=project or root.name)
        if not p.exists() and t in tpl:
            alive = planned | {q.resolve() for q in docs.rglob("*.md")}
            skels.append((p, t, demote_dead_links(walk(tpl[t], SKELETON, t, kind, origin=origin),
                                                  p.parent, alive)))
    # 🔴 운영 문서도 같은 병을 앓는다 — 본보기의 링크가 이 저장소 실물을 가리킨다.
    #    분모(`alive`)가 선 «뒤에» 해야 하므로 골격 루프 다음에 온다.
    alive = planned | {q.resolve() for q in docs.rglob("*.md")}
    files = [(q, t, demote_dead_links(b, q.parent, alive).rstrip(chr(10)) + chr(10))
             for q, t, b in files]

    return files, dirs, skels


def mint(root: Path, n: int) -> list[str]:
    """겹치지 않는 닻 번호 n 개 — `gen_tags.py --mint` 를 «불러» 받는다 (`Q-254`).

    🔴 번호를 여기서 짓지 않는다 — 닻 발급의 정본은 `gen_tags` 다. 부르기만 한다.
    🔴 문서가 이미 쓰인 «뒤» 에 부른다 — 그래야 그 문서들의 번호를 피한다.
    """
    if n <= 0:
        return []
    try:
        r = subprocess.run([sys.executable, str(HERE / "gen_tags.py"), "--root", str(root),
                            "--mint", str(n)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return []
    got = [s.strip() for s in r.stdout.splitlines()]
    return [s for s in got if s.startswith("t") and s[1:].isdigit()][:n]


# 사슬 골격 본문 예시의 자리표 — 예시는 남기고 검사가 읽는 자리표만 그 저장소의 사실로 고친다
#   ([DD-DS-13]<!--r612952399365--> «뽑아 심을 때 걷는 것» · 2026-11-30 · 공개본 Claude Code 회차 지적 12).
#   🔴 골격을 파일로 쓴 «뒤» 에 고친다 — 닻 번호(`mint`)가 그 문서들의 번호를 피해야 한다.
T_SLOT = re.compile(r"\[([^\]\n]+)\]<!--t번호-->")
R_SLOT = re.compile(r"\[([^\]\n]+)\]<!--r번호-->")
SELF_SECTION = re.compile(r"이 문서 §(\d+(?:\.\d+)*)(?!\]<!--r)")


def fix_placeholders(root: Path, paths: list[Path]) -> int:
    """골격의 자리표 셋을 고쳐 다시 쓴다 — 고친 자리 수. 번호를 못 받으면 아무것도 안 고친다.

    - 예시 ID 제목의 `[ID]<!--t번호-->` → 새 닻 번호(예시 ID 가 그 골격의 정의가 된다)
    - 예시 참조 `[ID]<!--r번호-->` → 같은 seed 가 정의했으면 그 번호 · 없으면 별명째 걷는다(«(→ …)» 괄호째)
    - 열쇠 없는 «이 문서 §N» → 그 절 제목에 닻을 심고 `[§N]<!--r번호-->` 로
    🔴 번호가 모자라면 자리표를 그대로 둔다 — 검사가 경고로 드러낸다(조용히 묻지 않는다).
    """
    texts = {p: p.read_bytes().decode("utf-8") for p in paths if p.is_file()}
    slots = [(p, m.group(1)) for p, t in texts.items() for m in T_SLOT.finditer(t)]
    selfs = [(p, sec) for p, t in texts.items() for sec in dict.fromkeys(SELF_SECTION.findall(t))]
    need = len(slots) + len(selfs)
    if not need:
        return 0
    nums = mint(root, need)
    if len(nums) < need:
        return 0
    got = iter(n[1:] for n in nums)
    defined: dict[str, str] = {}
    fixed = 0
    for p, ident in slots:
        n = next(got)
        texts[p] = texts[p].replace(f"[{ident}]<!--t번호-->", f"[{ident}]<!--t{n}-->", 1)
        defined.setdefault(ident, n)
        fixed += 1
    for p, sec in selfs:
        n = next(got)
        head = re.compile(rf"^(#+ {re.escape(sec)}\.?\s[^\n]*?)[ \t]*$", re.M)
        m = head.search(texts[p])
        if not m:
            continue
        parts = p.stem.split("_")
        kind_part = parts[1] if len(parts) > 1 else p.stem  # 파일 이름의 종류 조각(`000_OCD_<project>` 의 `OCD`) · 없으면 이름 그대로
        alias = f"{kind_part} §{sec}"
        t = texts[p][:m.end(1)] + f" [{alias}]<!--t{n}-->" + texts[p][m.end(1):]
        texts[p] = re.sub(rf"이 문서 §{re.escape(sec)}(?!\]<!--r)", f"이 문서 [§{sec}]<!--r{n}-->", t)
        fixed += 1
    for p, t in texts.items():
        for ident in dict.fromkeys(R_SLOT.findall(t)):
            if ident in defined:
                t = t.replace(f"[{ident}]<!--r번호-->", f"[{ident}]<!--r{defined[ident]}-->")
            else:
                t = re.sub(rf"\s*\(→\s*\[{re.escape(ident)}\]<!--r번호-->\)", "", t)
                t = t.replace(f"[{ident}]<!--r번호-->", "")
            fixed += 1
        p.write_bytes(t.encode("utf-8"))
    return fixed


def next_queue(root: Path) -> int:
    """다음 대기열 번호 — `gen_tags.py --next-queue` 를 «불러» 받는다 (`Q-309`).

    🔴 번호를 여기서 세지 않는다 — 발급의 정본은 `gen_tags` 다([SR-125]<!--r749227337056-->).
       종전에는 «이번에 넣는 줄» 만 세어 늘 1 부터 매겼고, 도구형으로 심은 저장소에
       제품형을 다시 심자 `Q-1` 이 둘이 됐다(2026-10-21 실측).
    🔴 닻이 하나도 없으면 1 이다 — 그 도구는 그때 판정하지 않고 «없다» 로 끝난다.
       그 밖의 이유로 답을 못 받으면 1 로 매기되 «말한다» — 조용히 1 로 가면 같은 겹침이 돌아온다.
    """
    if not (root / "documents" / "Project_Task.md").is_file():
        return 1
    try:
        r = subprocess.run([sys.executable, str(HERE / "gen_tags.py"), "--root", str(root),
                            "--next-queue"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        r = None
    # 🔴 그 도구의 문장을 «글자로» 박지 않는다 — 대상 루트의 표시 언어로 같은 사전 이름에서 꼴을 짓는다.
    #    그 도구도 같은 루트로 언어를 고르므로(DD-RM-88) 어느 언어로 나와도 읽힌다.
    lang = DL.resolve(root)
    shape = re.escape(DL.message("gen_tags.queue_next", lang, top="\0TOP\0", next="\0NEXT\0"))
    shape = shape.replace(re.escape("\0TOP\0"), r"\d+").replace(re.escape("\0NEXT\0"), r"(\d+)")
    m = re.search(shape, r.stdout) if r else None
    if m:
        return int(m.group(1))
    if r is None or DL.message("gen_tags.queue_none", lang) not in r.stdout:
        print(DL.t("seed.no_next_queue"))
    return 1


def queue_rows(skels: list, anchors: list[str] | None = None, start: int = 1) -> str:
    """사슬 골격마다 예정 항목 한 줄 — 입도는 «문서마다» 다([SDD_DS §3.12]<!--r120433489555-->).

    🔴 첫 칸은 `[Q-n]<!--t번호-->` 다([체계 §4.13.1]<!--r498091526149--> · `Q-254`). 종전의 맨 `Q-n` 은
       판독기가 «살아 있는 번호» 로 못 읽어, 심은 첫날부터 `검사 D6` 이 그 줄을 닫힌 번호로 짚었다.
       닻을 못 받았으면 대괄호만 둔다 — 번호는 그래도 살아 있는 것으로 읽힌다.
    🔴 번호는 `start` 부터다 — 이미 발급된 번호 다음이다(`next_queue()` · `Q-309`).
    """
    rows = []
    for k, (p, t, _) in enumerate(skels):
        # 🔴 칸 수를 표 헤더(번호 · 목적 · 차단 요소)에 맞춘다 — 어긋나면 `검사 W1` 이 운다.
        n = start + k
        if anchors is None:
            first = f"Q-{n}"
        elif k < len(anchors):
            first = f"[Q-{n}]<!--{anchors[k]}-->"
        else:
            first = f"[Q-{n}]"
        rows.append(f"| {first} "
                    f"| **{p.name} 를 채운다** — 지금은 골격이라 사슬만 이어져 있다 "
                    # 🔴 «트리거» 는 차단 칸의 값이다 — 문서 언어 낱말로 심는다(SR-232 · DD-DS-30)
                    f"| **{SW.written('value.blocker.trigger')}:** {TRIGGERS.get(t, TRIGGER_FALLBACK)} |")
    return "\n".join(rows)


def drop_meta_quotes(block: str) -> str:
    """본보기의 «쓰는 법» 인용 줄을 뺀다 — 문서의 내용이 아니라 안내다.

    🔴 남기면 실물 문서가 열쇠 없는 절 참조를 갖게 되어 `검사 D22` 가 운다(2026-08-29 실증).
       열쇠는 사전 조회가 필요해 이 도구가 붙일 수 없다 — 그 일의 정본은 `gen_tags` 다.
    🔴 «모든» 인용을 빼지 않는다 — 기호 정의처럼 문서의 일부인 것이 있다.
       빼는 것은 **열쇠 없는 절 참조를 담은** 인용뿐이다.
    🔴 «블록» 째 뺀다 (`Q-308` · 2026-10-21). 줄로 빼면 걸린 줄만 빠지고 그 사이 줄이 남아
       «— 가리킬 설계에 ID 가 없으면» 같은 반 문장이 새 문서에 섰다.
    """
    def unkeyed(line: str) -> bool:
        return bool(re.search(r"체계 §[0-9.]+(?!<)", line)) and "<!--r" not in line

    lines, keep, i = block.split(NEWLINE), [], 0
    while i < len(lines):
        j = i
        while j < len(lines) and lines[j].lstrip().startswith(">"):
            j += 1
        if j == i:                               # 인용이 아니다
            keep.append(lines[i])
            i += 1
            continue
        if not any(unkeyed(l) for l in lines[i:j]):
            keep.extend(lines[i:j])
        i = j
    return NEWLINE.join(keep)


def blank_header(block: str) -> str:
    """머리글 표의 «값» 칸을 자리 표시로 바꾼다 — 행(라벨)은 남긴다.

    🔴 본보기의 머리글 표에는 예시 «값» 이 들어 있다(`[SDD_Sync](../SDD/SDD_Sync.md)`).
       그대로 심으면 **깨진 링크**가 되고 `검사 E3` 가 그 자리에서 운다(2026-08-29 실증).
       라벨은 `검사 D12`(계열별 필수 행)가 요구하므로 남기고 값만 비운다.
    """
    # 🔴 «첫 절 앞» 이 아니라 «첫 표» 로 잡는다 (2026-08-29). 본보기마다 제목 층이 달라
    #    `phase` 는 `## Phase 1 …` 이 제목이라 「첫 절 앞」 규칙이 그 표를 못 봤다.
    #    머리글 표는 «문서의 첫 표» 라는 것이 유일하게 공통이다.
    out, in_first, done = [], False, False
    for line in block.split(NEWLINE):
        row = line.startswith("|")
        if row and not done:
            in_first = True
            if line.startswith("| **") and line.count("|") >= 3:
                cells = line.split("|")
                cells[2] = " (채운다) "
                line = "|".join(cells)
        elif in_first and not row:
            done = True
        out.append(line)
    return NEWLINE.join(out)


def add_feature(root: Path, spec: str, tpl: dict, dry: bool) -> int:
    """`<Feature>` 나 `<Unit>/<Feature>` 를 연다 — 2종 + Phase 골격.

    🔴 한 조각이면 «한 단» 이다 — `Implementation/<Feature>/` 가 규격의 기본이고
       Unit 한 단은 선택이다([체계 §2.1]<!--r675127520621--> · `Q-312`). 종전에는 두 조각만 받아
       도구형이나 Unit 이 아직 없는 첫 기능을 못 열었다.
    🔴 Unit 은 «묻는다» — 없는 Unit 이면 만들지 않고 목록을 보이고 멈춘다.
       Unit 은 제품 구성 단위라 판정이 크고, 판정은 사람의 몫이다([OCD §1]<!--r192621043237-->).
    🔴 Unit 목록은 검사기의 것(`implementation_units()`)을 쓴다 — 따로 세면 도구와 `검사 D31` 이 갈린다.
    🔴 진입점 `feature_task.md` 를 «반드시» 만든다 — 이것이 없으면
       `gen_work_task_index` 가 그 Feature 를 조용히 건너뛴다(2026-08-29 실사고).
    """
    parts = spec.split("/")
    if len(parts) > 2 or not all(parts):
        print(DL.t("seed.feature_shape"))
        return 2
    unit, feat = (None, parts[0]) if len(parts) == 1 else parts
    if not NAME_SHAPE.match(feat):
        print(DL.t("seed.feature_name_bad", feat=feat))
        print(DL.t("seed.rename_now"))
        print(DL.t("seed.abbr_hint"))
        return 2
    units = implementation_units(root)
    if unit is None and feat in units:
        print(DL.t("seed.already_unit", feat=feat))
        return 2
    if unit is not None and unit not in units:
        print(DL.t("seed.not_unit", unit=unit))
        print(DL.t("seed.units_list", units=" · ".join(units) or DL.t("seed.units_none")))
        print(DL.t("seed.unit_is_judgement"))
        print(DL.t("seed.open_without_unit", feat=feat))
        return 2
    rel = feat if unit is None else f"{unit}/{feat}"
    d = docs_root(root) / "Implementation" / rel
    plan, task, ph = d / "feature_plan.md", d / "feature_task.md", d / "feature_task"
    want = [(plan, "feature_plan"), (task, "feature_task")]
    todo = [(f, t) for f, t in want if not f.exists() and t in tpl]
    skel = ph / "phase_01_skeleton.md"
    make_skel = not skel.exists() and "phase" in tpl
    if not todo and not make_skel:
        print(DL.t("seed.nothing_to_plant"))
        return 0
    for f, t in todo:
        print(DL.t("seed.will_plant" if dry else "seed.planting", path=f.relative_to(root), kind=t))
    if make_skel:
        print(DL.t("seed.will_skeleton" if dry else "seed.skeleton", path=skel.relative_to(root), kind="phase"))
    if dry:
        print(DL.t("seed.dry_run_done"))
        return 0
    ph.mkdir(parents=True, exist_ok=True)
    # 🔴 유형 심기와 «같은» 걷기를 부른다 — 따로 걷다가 예시 닻·`source:`·제목이 샜다(`Q-308`).
    example = example_feature_name(tpl)
    origin = f"`seed_docs.py --add-feature {rel}` 로 열었다."   # 변경이력 첫 항목 — `dated()`
    for f, t in todo:
        body = walk(tpl[t], FEATURE, t, rename=(example, feat), origin=origin)
        f.write_bytes((body.rstrip(NEWLINE) + NEWLINE).encode("utf-8"))
    if make_skel:
        skel.write_bytes(walk(tpl["phase"], FEATURE, "phase").encode("utf-8"))
    print(DL.t("seed.feature_opened", rel=rel))
    if todo and example is None:
        print(DL.t("seed.example_title_kept"))
    print(DL.t("seed.plan_not_skeleton"))
    print(DL.t("seed.then_index"))
    return 0


# 규칙 파일 «빈 껍데기» — 설계가 1층으로 적은 것이다 ([SDD_DS §3.10]<!--r612952399365--> · `Q-250` · 2026-09-14).
#   🔴 설계는 심는다고 적었는데 이 도구가 안 심었다 — 그 차이를 정한 기록이 없었다.
#   🔴 내용이 `rules: []` 로 정해져 판단이 끼지 않는다 — 그래서 도구가 한다.
#   🔴 공통 규칙은 복사하지 않는다 — 검사기가 자기 위치에서 찾아 따라온다.
CONTRACT_TEMPLATE = HERE.parent / "skills" / "change-contract" / "templates" / "change_contract.yaml"
CONTRACT_REL = "change_contract.yaml"


def docs_root(root: Path) -> Path:
    return root / "documents"


def register_triggers(docs: Path, skels: list) -> int:
    """사슬 골격마다 예정 항목 한 줄을 `§2` 표에 넣는다 ([체계 §5.6.1]<!--r337233200915--> 조건 4).

    🔴 «심는 그 자리에서» 한다 — 나중에 하면 안 한다. 그것이 이 도구의 진짜 일이다.
    🔴 이미 있는 줄은 다시 넣지 않는다 — 멱등이다.
    """
    pt = docs / "Project_Task.md"
    if not pt.is_file():
        return 0
    lines = pt.read_bytes().decode("utf-8").split(NEWLINE)
    # 🔴 예정 표 머리는 문서 언어로 심긴다 — 다시 찾을 때 문서 언어 꼴과 한국어 꼴(옛 루트)을 다 받는다
    #    (DD-RM-91 «쓰고 다시 찾는 표 머리» · Q-592). 한국어 꼴만 찾으면 en 루트에서 골격 예정 줄이 0 줄이 된다.
    heads = set(SW.table_heads("queue_planned"))
    try:
        i = next(n for n, l in enumerate(lines) if l.strip() in heads)
    except StopIteration:
        return 0
    # 🔴 표의 «마지막 줄» 뒤에 넣는다 — 새 항목은 끝에 붙어야 번호순이 선다([체계 §4.13.1]<!--r498091526149-->).
    #    종전에는 헤더 바로 아래에 끼워, 유형을 바꿔 다시 심으면 번호가 거꾸로 섰다(`Q-309`).
    at = i + 2
    while at < len(lines) and lines[at].startswith("|"):
        at += 1
    # 🔴 멱등을 «줄 비교» 로 가르지 않는다 — 닻 번호가 무작위라 같은 항목도 줄이 달라진다.
    text = NEWLINE.join(lines)
    fresh = [s for s in skels if f"**{s[0].name} 를 채운다**" not in text]
    if not fresh:
        return 0
    start = next_queue(docs.parent)                     # 🔴 새 줄을 넣기 «전» 에 묻는다
    rows = [r for r in queue_rows(fresh, mint(docs.parent, len(fresh)), start).split(NEWLINE) if r]
    lines[at:at] = rows
    pt.write_bytes(NEWLINE.join(lines).encode("utf-8"))
    return len(rows)


# ── 분류 번호를 켰으면 분류표 절을 심는다 ([DD-DS-13]<!--r612952399365--> · [DD-SK-22]<!--r342843345185--> · 2026-12-10 · `Q-560`) ──
#   🔴 열쇠는 «읽기만» 한다 — `.doccheck.json` 은 심기 전에 AI 가 적는다(설정은 도구가 쓰지 않는다).
#   🔴 분류표를 두는 계열은 `검사 D70` 이 재는 넷 중 seed 가 심는 셋이다 — 시험 계획(`IT`)은 seed 가 안 심는다.
#   🔴 행은 비운다 — 분류의 뜻은 사람이 정한다.
CATEGORY_DOC_TYPES = frozenset({"mrs", "ocd", "syrs"})


def chain_id_scheme_setting(root: Path) -> tuple[str | None, str | None]:
    """(켠 값, 모르는 값) — 열쇠가 없으면 둘 다 None(끈 것)."""
    data = _config_data(root)
    if CHAIN_ID_SCHEME_KEY not in data:
        return None, None
    v = data[CHAIN_ID_SCHEME_KEY]
    return (v, None) if v in CHAIN_ID_SCHEMES else (None, str(v))


def has_category_table(text: str) -> bool:
    """표지를 «선언» 한 줄이 있나 — 펜스 · 백틱 안은 인용이라 세지 않는다(검사기와 같은 규율)."""
    fence = False
    for line in text.split(NEWLINE):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if not fence and _declares_mark(line, CATEGORY_TABLE_MARK):
            return True
    return False


def plant_category_table(body: str) -> str:
    """머리글 표 다음 · 첫 절 앞에 빈 분류표 절을 넣는다 — 이미 있으면 그대로(멱등).

    🔴 낱말은 구조 낱말표의 «지금 묶인 언어» 로 고른다(DD-DS-30) — 검사는 표지와 첫 열만 읽는다.
    """
    if has_category_table(body):
        return body
    lines = body.split(NEWLINE)
    head = next((i for i, l in enumerate(lines) if _declares_mark(l, "head_table")), -1)
    fence = False
    at = None
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if i > head and not fence and line.startswith("## "):
            at = i
            break
    if at is None:
        return body
    block = [f"## {SW.written('section.category_table')}", "",
             f"<!--tag:{CATEGORY_TABLE_MARK}-->",
             f"| {SW.written('column.category_table.category')} | {SW.written('column.category_table.meaning')} |",
             "|---|---|", ""]
    lines[at:at] = block
    return NEWLINE.join(lines)


def category_tables(root: Path, kind: str, project: str, skels: list) -> list:
    """켰으면 심을 골격에 분류표 절을 넣고 · 알릴 것을 찍는다 — 고친 골격 목록을 돌려준다.

    🔴 이미 있는 진입 파일은 고치지 않는다 — seed 는 멱등이다. 대신 파일마다 «손으로 둔다» 를 말한다(SR-68).
    """
    on, unknown = chain_id_scheme_setting(root)
    if unknown is not None:
        print(DL.t("seed.category_unknown_value", value=unknown, known=" · ".join(CHAIN_ID_SCHEMES)))
        return skels
    if on is None:
        return skels
    out = []
    for p, t, body in skels:
        if t in CATEGORY_DOC_TYPES:
            body = plant_category_table(body)
            print(DL.t("seed.category_planted", path=p.relative_to(root)))
        out.append((p, t, body))
    fresh = {p for p, _, _ in skels}
    for rel, t in TYPES[kind]["skeletons"]:
        p = docs_root(root) / rel.format(project=project)
        if t in CATEGORY_DOC_TYPES and p.is_file() and p not in fresh \
                and not has_category_table(p.read_bytes().decode("utf-8")):
            print(DL.t("seed.category_existing", path=p.relative_to(root)))
    return out


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("seed.help.description"))
    ap.add_argument("--root", default=".", help=DL.t("seed.help.root"))
    ap.add_argument("--type", choices=sorted(TYPES), help=DL.t("seed.help.type"))
    ap.add_argument("--project-name", metavar="NAME",
                    help=DL.t("seed.help.project_name"))
    ap.add_argument("--dry-run", action="store_true", help=DL.t("seed.help.dry_run"))
    ap.add_argument("--check", action="store_true", help=DL.t("seed.help.check"))
    ap.add_argument("--add-feature", metavar="UNIT/FEATURE",
                    help=DL.t("seed.help.add_feature"))
    args = ap.parse_args()
    DL.bind(Path(args.root).resolve())
    want = SW.doc_language(Path(args.root).resolve())
    # 🔴 표에 그 언어가 없으면 한국어 구조 낱말로 심고 «말한다» — 조용하면 그 언어로 심겼다고 믿는다(SR-228)
    if SW.bind(want) != want:
        print(DL.t("seed.struct_language_missing", lang=want))

    tpl = templates_by_type()
    if args.check:
        need = {t for _, t in BASE} | {t for k in TYPES for _, t in TYPES[k]["skeletons"]}
        miss = sorted(need - set(tpl))
        print(DL.t("seed.templates_count", have=len(tpl), need=len(need)))
        if miss:
            print(DL.t("seed.templates_missing", missing=" · ".join(miss)))
            print(DL.t("seed.templates_silent"))
            return 1
        print(DL.t("seed.templates_all"))
        return 0

    root = Path(args.root).resolve()
    if not tpl:
        print(DL.t("seed.templates_unreadable", path=TEMPLATES))
        return 2

    if args.add_feature:
        return add_feature(root, args.add_feature, tpl, args.dry_run)

    # 🔴 진입점 이름에 들어갈 값이라 «심기 전에» 잰다 — 심고 나서 알면 개명 비용이 붙는다.
    #    폴더 이름을 그대로 쓰면 공백·대문자가 그대로 파일명이 된다(`My-App 2026` 실측).
    proj = args.project_name or root.name
    if not NAME_SHAPE.match(proj):
        print(DL.t("seed.project_name_bad", proj=proj))
        print(DL.t("seed.folder_name_risk"))
        print(DL.t("seed.give_project_name"))
        print(DL.t("seed.abbr_hint"))
        return 2

    if not args.type:
        print(DL.t("seed.type_by_person"))
        print(DL.t("seed.type_order"))
        print(DL.t("seed.type_q1"))
        print(DL.t("seed.type_q2"))
        for k, v in TYPES.items():
            files, dirs, skels = plan(root, k, tpl, proj)
            print(DL.t("seed.type_row", kind=f"{k:8s}", label=DL.t(v["label"])))
            print(DL.t("seed.type_counts", files=len(files), dirs=len(dirs), skels=len(skels)))
            if skels:
                print(DL.t("seed.type_skeletons", names=" · ".join(p.name for p, _, _ in skels)))
        print(DL.t("seed.choose_then_dry"))
        return 0

    files, dirs, skels = plan(root, args.type, tpl, proj)
    skels = category_tables(root, args.type, proj, skels)   # 켰을 때만 — 계획과 함께 찍혀 --dry-run 도 보인다
    contract = docs_root(root) / CONTRACT_REL
    want_contract = not contract.exists() and CONTRACT_TEMPLATE.is_file()
    if not (files or dirs or skels or want_contract):
        print(DL.t("seed.nothing_to_plant"))
        return 0

    for p, t, _ in files:
        print(DL.t("seed.planting" if not args.dry_run else "seed.will_plant", path=p.relative_to(root), kind=t))
    if want_contract:
        print(DL.t("seed.planting_contract" if not args.dry_run else "seed.will_plant_contract",
                   path=contract.relative_to(root)))
    for d in dirs:
        print(DL.t("seed.making_dir" if not args.dry_run else "seed.will_make_dir", path=d.relative_to(root)))
    hand = HAND_PLACED.get(args.type)
    if hand:
        # 🔴 «안 심었다» 는 것을 말로 알린다 — 침묵은 「해당 없음」과 구별되지 않는다(SR-68).
        print()
        print(DL.t("seed.conditional_docs"))
        for line in hand:
            print(DL.t("seed.hand_line", line=DL.t(line)))

    for p, t, _ in skels:
        print(DL.t("seed.skeleton" if not args.dry_run else "seed.will_skeleton", path=p.relative_to(root), kind=t))

    if skels:
        print(DL.t("seed.trigger_needed"))
        print(DL.t("seed.trigger_add"))
        print(queue_rows(skels, start=next_queue(root)))   # 🔴 실제로 붙일 번호를 보인다
        print(DL.t("seed.trigger_mint"))

    if args.dry_run:
        print(DL.t("seed.dry_run_done"))
        return 0

    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)
    for p, _, body in files + skels:
        p.parent.mkdir(parents=True, exist_ok=True)
        # 🔴 write_text 를 쓰지 않는다 — Windows 에서 LF 를 CRLF 로 바꾼다(사고 3회)
        p.write_bytes(body.encode("utf-8"))
    if want_contract:
        contract.parent.mkdir(parents=True, exist_ok=True)
        contract.write_bytes(CONTRACT_TEMPLATE.read_bytes())
    if skels:
        fix_placeholders(docs_root(root).parent, [p for p, _, _ in skels])
        n = register_triggers(docs_root(root), skels)
        print(DL.t("seed.triggers_registered", count=n))
        print(DL.t("seed.anchors_minted"))
    print(DL.t("seed.planted", files=len(files) + len(skels) + int(want_contract), dirs=len(dirs)))
    # 🔴 «안 심은 것» 을 말한다 — 침묵은 「다 됐다」와 구별되지 않는다(SR-68 · `Q-250`).
    print(DL.t("seed.left_settings"))
    print(DL.t("seed.left_settings_1"))
    print(DL.t("seed.left_settings_2"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
