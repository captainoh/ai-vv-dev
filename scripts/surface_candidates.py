#!/usr/bin/env python
"""표면 후보 규칙 — 「이 항목의 위반이라면 이런 표기가 있다」를 미리 뽑는다.

설계: `SDD` §1(범주 `D`) · §3.11 · §3.11.1 — `documents/SDD/rule_monitoring/`

무엇을 하나
  바뀐 사슬 문서에서 항목별 «후보 줄» 을 낸다. 외부 검토자가 답한 좌표를
  이 집합과 맞대어 **표시**한다 — 🔴 기각하지 않는다(`ADR-0021`).
  정규식이 못 본 것을 보게 하려고 부른 것이라, 기각하면 부른 이유가 사라진다.

🔴 모든 항목에 후보가 있지는 않다
  「버린 대안이 남았나」·「설계가 요구로 들어왔나」·「요구끼리 겹치나」는
  위반에 표기가 없어 정규식이 후보를 못 만든다. 그 항목은 키를 두지 않는다 —
  **없는 것을 있는 척하면 「대조 통과」가 두 가지 뜻을 갖는다.**

층은 «경로» 가 정한다 — `type` 은 문서 종류이지 층이 아니다(`SDD` §3.11.1).
  실측(2026-08-25): `documents/SDD/` 20개 중 `type: sdd` 는 5개뿐이고 13개가 `rule_file` 이다.
"""
from __future__ import annotations

import re

# ── 축별 정규식 ──────────────────────────────────────────────────
# 🔴 「지금」을 «조사 없이» 도 문다 (2026-08-26) — 종전에는 `지금은`·`지금까지` 만 보아
#    *"**지금** 부여된 것은 …"* 을 놓쳤다(검토자가 실동작에서 짚었다).
#    두 옛 낱말은 `지금` 에 포함되므로 **지웠다** — 남기면 두 벌이 된다.
#    실측(2026-08-26): C2 후보 363 → 405.
TIME = re.compile(r"지금|종전에는|이전에는|현재|아직|이제|최근|20\d\d-\d\d-\d\d")
HEADDATE = re.compile(r"^#{2,6}\s.*20\d\d-\d\d-\d\d")
QUEUE = re.compile(r"예정\s*\d+")

# 🔴 «검사 코드» 를 넣은 것이 2026-08-25 의 넓히기다 (4단 실측).
#    `검사 L2` 인용이 하위층(구현) 식별자인데 ID 계열만 보고 놓쳤다.
# 🔴 `Phase N` 을 2026-08-26 에 넣었다 — 검토자가 **세 번 연속** 「후보 밖」으로
#    같은 줄을 짚었다(`tag_tool_design` L21·88·133). `Phase` 는 «구현 층» 식별자인데
#    ID 계열도 검사 코드도 아니라 어느 재료에도 안 걸렸다.
#    🔴 **후보 대조는 «표시» 라 오탐이 경고가 되지 않는다** — 지시형인지 역사 서술인지는
#       읽는 주체가 가른다([SR-28]). 그래서 「예정 N」 때와 판정이 갈린다.
#    실측(2026-08-26): 후보 136 → 152 · 7문서. 소급은 하지 않는다.
CHECK_CODE = re.compile(r"검사\s+[EFWLRD]\d+|hook\s+`?H\d+|`?Phase\s+\d+")
# 🔴 `tests/` 를 2026-08-26 에 넣었다 — 설계가 회귀 시험 파일을 부르는데
#    그 경로만 빠져 있었다(`rule_monitoring_design` L49·L51). 실측: C1 152 → 157.
PATH = re.compile(r"(scripts|hooks|adapters|install|tests)/[\w./-]+\.(py|ps1)")

#   층마다 «아래» 가 다르다 — 자기 층 ID 는 혼입이 아니다.
LOWER = {
    "OCD":  re.compile(r"\b(SR|DD|IT)-\d"),
    "SyRS": re.compile(r"\b(DD|IT)-\d"),
    "SDD":  re.compile(r"\bIT-\d"),
}


# ── 문법 셋 — 체계 §3.2.1 · §3.3.2 · §3.3.3 (2026-08-25) ─────────
#   🔴 «좁히는» 규칙이다. 넓히면 오탐이 늘어 검사가 죽는다(ADR-0021).
FLOW = re.compile(r"^\d+\.\s")                      # 번호 매긴 흐름
PREMISE = re.compile(r"^\*\*(전제|어긋날 때)\*\*")   # 전제 · 어긋날 때
HEADING = re.compile(r"^#{2,6}\s")
#   흐름 줄도 «갈래·기준» 을 안으면 그 줄이 위반이다 (체계 §3.2.1).
CRIT = re.compile(r"[,·]|이면|경우|이내|이상|이하|아니면|둘 다|각각")

MEASURE = re.compile(r"\d.*(≤|<|>|=|이하|이상|미만|초과|건|ms|초|분|%|배|자)")
REPRO = re.compile(r"(면|시|때)\s")
LINKED = re.compile(r"\]\(")
VAGUE = re.compile(r"적절히|잘\s|충분히|가능한\s한|되도록")
TEST_ID = re.compile(r"\bIT-\d")
WORD = re.compile(r"[가-힣]{2,}")
SR_ROW = re.compile(r"\bSR-(\d+)")
BAND = 10          # 대역 폭 — 「대역이 주제를 지킨다」(체계 §3.3.3)
SHARE = 3          # 낱말을 이만큼 나눠 가지면 겹쳐 «보인다»


def _cells(line: str) -> list[str]:
    return [c.replace("*", "").strip() for c in line.strip().strip("|").split("|")]


def live_lines(text: str) -> list[tuple[int, str]]:
    """본문 줄만 — frontmatter · 코드 펜스 · 변경이력 구역을 뺀다."""
    out: list[tuple[int, str]] = []
    fm = fence = inch = False
    for i, raw in enumerate(text.splitlines(), 1):
        line = raw.rstrip()
        if i == 1 and line.strip() == "---":
            fm = True
            continue
        if fm:
            if line.strip() == "---":
                fm = False
            continue
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if re.match(r"^#{1,3}\s*(변경\s?이력|📝)", line):
            inch = True
        elif re.match(r"^#{1,3}\s", line):
            inch = False
        if inch:
            continue
        out.append((i, re.sub(r"<!--.*?-->", "", line)))
    return out


def sections(text: str) -> dict[str, tuple[int, int]]:
    """절 제목 → (시작, 끝). 하위 절을 «품는다» — 같거나 더 높은 수준에서 끝난다."""
    lines = live_lines(text)
    marks = [(i, len(re.match(r"^(#+)", l).group(1)), l.strip())
             for i, l in lines if re.match(r"^#{2,6}\s", l)]
    out: dict[str, tuple[int, int]] = {}
    last = lines[-1][0] if lines else 0
    for n, (i, lv, title) in enumerate(marks):
        end = last
        for j, lv2, _ in marks[n + 1:]:
            if lv2 <= lv:
                end = j - 1
                break
        out[title] = (i, end)
    return out


def candidates(text: str, layer: str) -> dict[str, list[int]]:
    """항목별 후보 줄. 🔴 후보 규칙이 없는 항목은 키를 두지 않는다."""
    lines = live_lines(text)
    secs = sections(text)
    lower = LOWER[layer]

    def sec_lines(key: str) -> list[int]:
        for title, (a, b) in secs.items():
            if key in title:
                return [i for i, _ in lines if a <= i <= b]
        return []

    c: dict[str, list[int]] = {}
    c["C1"] = sorted({i for i, l in lines
                      if lower.search(l) or CHECK_CODE.search(l) or PATH.search(l)})
    c["C2"] = sorted({i for i, l in lines
                      if TIME.search(l) or HEADDATE.match(l.strip()) or QUEUE.search(l)})

    if layer == "SyRS":
        # 🔴 표 행 «전부» 가 아니라 «셋 중 아무것도 아닌 칸» 이다 (체계 §3.3.2).
        c["Y2"] = [i for i, l in lines if _y2_bad(l)]
        c["Y3"] = _y3_pairs(lines)
        c["Y4"] = sec_lines("미작성")
        c["Y5"] = [i for i, l in lines if "충족" in "".join(
            t for t, (a, b) in secs.items() if a <= i <= b) and any(ch.isdigit() for ch in l)]
    if layer == "OCD":
        # 🔴 절 «전체» 가 아니라 «넷이 아닌 줄» 이다 (체계 §3.2.1 · 2026-08-25).
        #    종전에는 229줄이라 어디를 짚어도 되었고 좌표 일치가 0.25 였다.
        scene = sec_lines("운용 시나리오") or sec_lines("시나리오")
        text_of = {i: l for i, l in lines}
        def _o1(i: int) -> bool:
            t = text_of[i].strip()
            if not t or HEADING.match(t) or PREMISE.match(t):
                return False
            if FLOW.match(t):
                return "—" in t and bool(CRIT.search(t))
            return True

        c["O1"] = [i for i in scene if _o1(i)]
        c["O2"] = sec_lines("운용 범위")
        # 🔴 물음이 「역할 절 «밖» 에 있나」다 — 후보도 «밖» 이어야 한다 (2026-08-25 뒤집기).
        role = set(sec_lines("사용자 역할") or sec_lines("역할"))
        c["O3"] = [i for i, l in lines if i not in role and l.startswith("|")]

    return {k: v for k, v in c.items() if v}


def _y2_bad(line: str) -> bool:
    """검증 칸이 «측정값 · 재현 절차 · 분석 링크» 셋 중 아무것도 아닌가."""
    if not line.startswith("|") or line.count("|") < 4:
        return False
    cells = _cells(line)
    if len(cells) < 3 or not SR_ROW.search(cells[0]):
        return False
    check = cells[-1]
    if not check or check == "—":
        return True
    if VAGUE.search(check) or TEST_ID.search(check):
        return True
    return not (MEASURE.search(check) or REPRO.search(check) or LINKED.search(check))


def _y3_pairs(lines: list[tuple[int, str]]) -> list[int]:
    """같은 대역 안에서 낱말을 나눠 갖는 쌍의 «행» (체계 §3.3.3).

    🔴 쌍이 있는 것 자체는 위반이 아니다 — 「가르는 문장」이 있는지는 사람이 본다.
    """
    rows = []
    for i, l in lines:
        if not l.startswith("|") or l.count("|") < 3:
            continue
        cells = _cells(l)
        m = SR_ROW.search(cells[0]) if cells else None
        if not m or len(cells) < 2:
            continue
        rows.append((i, int(m.group(1)) // BAND, set(WORD.findall(cells[1]))))
    out = set()
    for a in range(len(rows)):
        for b in range(a + 1, len(rows)):
            if rows[a][1] != rows[b][1]:
                continue
            if len(rows[a][2] & rows[b][2]) >= SHARE:
                out.add(rows[a][0])
                out.add(rows[b][0])
    return sorted(out)
