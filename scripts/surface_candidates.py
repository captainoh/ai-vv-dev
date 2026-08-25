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
TIME = re.compile(r"지금은|지금까지|종전에는|이전에는|현재|아직|이제|최근|20\d\d-\d\d-\d\d")
HEADDATE = re.compile(r"^#{2,6}\s.*20\d\d-\d\d-\d\d")
QUEUE = re.compile(r"예정\s*\d+")

# 🔴 «검사 코드» 를 넣은 것이 2026-08-25 의 넓히기다 (4단 실측).
#    `검사 L2` 인용이 하위층(구현) 식별자인데 ID 계열만 보고 놓쳤다.
CHECK_CODE = re.compile(r"검사\s+[EFWLRD]\d+|hook\s+`?H\d+")
PATH = re.compile(r"(scripts|hooks|adapters|install)/[\w./-]+\.(py|ps1)")

#   층마다 «아래» 가 다르다 — 자기 층 ID 는 혼입이 아니다.
LOWER = {
    "OCD":  re.compile(r"\b(SR|DD|IT)-\d"),
    "SyRS": re.compile(r"\b(DD|IT)-\d"),
    "SDD":  re.compile(r"\bIT-\d"),
}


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
        c["Y2"] = [i for i, l in lines if l.startswith("|") and l.count("|") >= 4]
        c["Y4"] = sec_lines("미작성")
        c["Y5"] = [i for i, l in lines if "충족" in "".join(
            t for t, (a, b) in secs.items() if a <= i <= b) and any(ch.isdigit() for ch in l)]
    if layer == "OCD":
        c["O1"] = sec_lines("운용 시나리오") or sec_lines("시나리오")
        c["O2"] = sec_lines("운용 범위")
        # 🔴 물음이 「역할 절 «밖» 에 있나」다 — 후보도 «밖» 이어야 한다 (2026-08-25 뒤집기).
        role = set(sec_lines("사용자 역할") or sec_lines("역할"))
        c["O3"] = [i for i, l in lines if i not in role and l.startswith("|")]

    return {k: v for k, v in c.items() if v}
