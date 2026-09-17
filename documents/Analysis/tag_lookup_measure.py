# -*- coding: utf-8 -*-
"""전용 조회 대 `grep` 비율을 잰다 — `tag_lookup_baseline.md` §2 의 자를 그대로 쓴다.

🔴 세는 규칙을 바꾸지 않는다 — 바꾸면 2026-09-16 기준선(0.21)과 견줄 수 없다.
   짝 문서: tag_lookup_baseline.md(기준선) · tag_lookup_intervention.md(개입 전후)

쓰는 법:
    python documents/Analysis/tag_lookup_measure.py [--since YYYY-MM-DD] [--sessions N]
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re

DIR = os.path.expanduser(r"~/.claude/projects/c--MyData-0-main-workspace")

# 분류 규칙 — 문서를 대상으로 한 조회만 남긴다
DOCISH = re.compile(r"\.md|documents|skills/")
WRITE = re.compile(r"cat >|<<'|python -c|write_bytes|check_docs|check_all")
LOOKUP = re.compile(r"--context|--resolve")          # 전용 조회
NUMGREP = re.compile(r"\b\d{12}\b")                   # 12자리 번호 찾기


def sessions(since: str, limit: int) -> list[str]:
    fs = sorted(glob.glob(os.path.join(DIR, "*.jsonl")),
                key=os.path.getmtime, reverse=True)
    if since:
        fs = [f for f in fs
              if datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%Y-%m-%d") >= since]
    return fs[:limit] if limit else fs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="", help="이 날짜 이후에 손댄 세션만")
    ap.add_argument("--sessions", type=int, default=0, help="최근 N개만")
    a = ap.parse_args()

    fs = sessions(a.since, a.sessions)
    tot = look = num = 0
    for f in fs:
        with open(f, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if '"tool_use"' not in line:
                    continue
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                for c in (d.get("message") or {}).get("content") or []:
                    if not isinstance(c, dict) or c.get("type") != "tool_use":
                        continue
                    tot += 1
                    s = json.dumps(c.get("input") or {}, ensure_ascii=False)
                    if LOOKUP.search(s):
                        look += 1
                        continue
                    if WRITE.search(s) or not DOCISH.search(s):
                        continue
                    if NUMGREP.search(s):
                        num += 1
    ratio = (look / num) if num else float("inf")
    print(f"세션 {len(fs)}개 · 도구 호출 {tot}")
    print(f"  전용 조회(--context/--resolve) : {look}")
    print(f"  12자리 번호 찾기               : {num}")
    print(f"  비율                           : {ratio:.2f}")


if __name__ == "__main__":
    main()
