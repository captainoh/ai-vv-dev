# -*- coding: utf-8 -*-
"""«번호 찾기» 의 구성을 나눈다 — `tag_lookup_verdict.md` 의 탐색 표를 다시 낸다.

🔴 판정용 자가 «아니다» — 판정은 `tag_lookup_measure.py` 의 비율 하나다(Q-264 사전 등록).
   이것은 결과를 본 «뒤» 에 만든 탐색이라, 그 비율을 고치거나 대신하지 않는다.
   세는 규칙(DOCISH · WRITE · LOOKUP · NUMGREP)은 측정 도구의 것을 그대로 불러 쓴다.

무엇을 내나:
    (1) 번호 찾기 · 전용 조회를 «도구 이름» 별로
    (2) 번호 찾기의 «목적» — 사전(Tag.md) 행 · 생성기·검사 차례 · 자리 찾기 · 그 밖
    (3) 전용 Grep 도구 대 셸 안의 grep/rg/Select-String
    (4) 기간별 — 번호 찾기 중 사전 행 비중 · 공식 비율 · 사전 행을 뺀 비율

쓰는 법:
    python documents/Analysis/tag_lookup_composition.py --exclude <측정하는 세션 ID>
        [--started-after 2026-09-18T23:55Z] [--workspace <경로>] [--dir <전사폴더>]
"""
from __future__ import annotations

import argparse
import collections
import datetime
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tag_lookup_measure as M  # noqa: E402  세는 규칙을 한 곳에서만 갖는다

SHELL_GREP = re.compile(r"(^|[|;&\s])(grep|rg|Select-String)\s")
RECURSIVE_GREP = re.compile(r"grep\s+-\w*r")
UTC = datetime.timezone.utc
# 기간 경계 — 조회 도구 도입(2026-09-16) · 출력 스타일 배포(2026-09-19 08:55 KST)
PERIODS = [("09-01~09-16", datetime.datetime(2026, 9, 16, tzinfo=UTC)),
           ("09-16~09-19", datetime.datetime(2026, 9, 18, 23, 55, tzinfo=UTC)),
           ("09-19~ 배포 뒤", datetime.datetime(9999, 1, 1, tzinfo=UTC))]
PERIOD_FLOOR = datetime.datetime(2026, 9, 1, tzinfo=UTC)


def purpose(cmd: str, tool: str) -> str:
    """번호 찾기 한 건의 목적 — 앞 갈래가 이긴다(한 명령이 여럿을 하면 첫 갈래로 센다)."""
    if "Tag.md" in cmd:
        return "사전(Tag.md) 행 확인"
    if "gen_" in cmd or "check_" in cmd:
        return "생성기·검사 차례 안"
    if RECURSIVE_GREP.search(cmd) or tool == "Grep":
        return "저장소에서 자리·참조 찾기"
    return "그 밖(특정 파일 등)"


def tool_uses(path: str):
    """전사 한 개의 (도구 이름, 입력 dict, 입력 JSON 글) 을 차례로."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"tool_use"' not in line:
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            for c in (d.get("message") or {}).get("content") or []:
                if isinstance(c, dict) and c.get("type") == "tool_use":
                    inp = c.get("input") or {}
                    yield c.get("name"), inp, json.dumps(inp, ensure_ascii=False)


def classify(name: str, inp: dict, s: str) -> str | None:
    """측정 도구와 같은 규칙 — '전용' · '번호' · None."""
    if M.LOOKUP.search(s):
        return "전용"
    if M.WRITE.search(s) or not M.DOCISH.search(s):
        return None
    return "번호" if M.NUMGREP.search(s) else None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", default=M.DEFAULT_WORKSPACE)
    ap.add_argument("--dir", default="")
    ap.add_argument("--started-after", default="2026-09-18T23:55Z")
    ap.add_argument("--exclude", action="append", default=[])
    a = ap.parse_args()
    tdir = M.transcripts_dir(a.dir, a.workspace)

    by_tool = {"전용": collections.Counter(), "번호": collections.Counter()}
    goal = collections.Counter()
    names = collections.Counter()
    shell_grep = 0
    paths = M.sessions_started(tdir, a.started_after, 0, a.exclude)
    for p in paths:
        for name, inp, s in tool_uses(p):
            names[name] += 1
            cmd = inp.get("command") if isinstance(inp, dict) else None
            if name in ("Bash", "PowerShell") and isinstance(cmd, str) and SHELL_GREP.search(cmd):
                shell_grep += 1
            k = classify(name, inp, s)
            if k:
                by_tool[k][name] += 1
            if k == "번호" and name in ("Bash", "PowerShell", "Grep"):
                goal[purpose(cmd if isinstance(cmd, str) else s, name)] += 1
    print(f"표본: {a.started_after} 뒤 시작한 세션 {len(paths)}개 · 호출 {sum(names.values())}")
    print("(1) 도구별 — 번호 찾기", dict(by_tool["번호"].most_common()))
    print("           전용 조회", dict(by_tool["전용"].most_common()))
    print("(2) 번호 찾기의 목적(셸·Grep 만)", dict(goal.most_common()))
    print(f"(3) 전용 Grep 도구 {names['Grep']} · 셸 안의 grep/rg/Select-String {shell_grep}")

    stat = {k: collections.Counter() for k, _ in PERIODS}
    for p in glob.glob(os.path.join(tdir, "*.jsonl")):
        if os.path.splitext(os.path.basename(p))[0] in a.exclude:
            continue
        st = M.started_at(p)
        if st is None or st < PERIOD_FLOOR:
            continue
        c = stat[next(k for k, cut in PERIODS if st < cut)]
        c["세션"] += 1
        for name, inp, s in tool_uses(p):
            c["호출"] += 1
            k = classify(name, inp, s)
            if k:
                c[k] += 1
                if k == "번호" and "Tag.md" in s:
                    c["사전"] += 1
    print("(4) 기간별 (시작 시각 기준 — 공식 점과 세션 집합이 다르다)")
    for k, _ in PERIODS:
        c = stat[k]
        n, e, d = c["번호"], c["전용"], c["사전"]
        if not n:
            print(f"  {k}: {dict(c)}")
            continue
        rest = f"{e / (n - d):.2f}" if n > d else "—"
        print(f"  {k}: 세션 {c['세션']} · 호출 {c['호출']} · 전용 {e} · 번호 {n}"
              f" (사전 {d} = {d / n:.0%}) · 비율 {e / n:.2f} · 사전 뺀 비율 {rest}")


if __name__ == "__main__":
    main()
