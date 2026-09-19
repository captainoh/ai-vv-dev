# -*- coding: utf-8 -*-
"""전용 조회 대 `grep` 비율을 잰다 — `tag_lookup_baseline.md` §2 의 자를 그대로 쓴다.

🔴 세는 규칙을 바꾸지 않는다 — 바꾸면 2026-09-16 기준선(0.21)과 견줄 수 없다.
   짝 문서: tag_lookup_baseline.md(기준선) · tag_lookup_intervention.md(개입 전후)

쓰는 법:
    python documents/Analysis/tag_lookup_measure.py [--since YYYY-MM-DD] [--sessions N]
                                                    [--workspace <경로>] [--dir <전사폴더>]
"""
from __future__ import annotations

import argparse
import datetime
import glob
import json
import os
import re

# 전사 폴더 — 경로를 «박지 않는다»(절대경로 하드코딩 금지).
#   Claude 는 작업공간 절대경로의 «비영숫자를 - 로 바꾼» 이름으로 폴더를 짓는다.
#   실측(2026-09-19): 드라이브·구분자·점·밑줄이 모두 - 가 되어
#                     "0.main_workspace" 가 "0-main-workspace" 로 온다.
#   🔴 드라이브 문자의 대소문자를 «건드리지 않는다» — Windows 는 안 가리지만 다른 OS 는 가린다.
#      종전 코드가 소문자로 박아 두어 Windows 에서만 우연히 열렸다.
PROJECTS = os.path.expanduser("~/.claude/projects")
DEFAULT_WORKSPACE = os.path.abspath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))

# 분류 규칙 — 문서를 대상으로 한 조회만 남긴다
DOCISH = re.compile(r"\.md|documents|skills/")
WRITE = re.compile(r"cat >|<<'|python -c|write_bytes|check_docs|check_all")
LOOKUP = re.compile(r"--context|--resolve")          # 전용 조회
NUMGREP = re.compile(r"\b\d{12}\b")                   # 12자리 번호 찾기


def slug(workspace: str) -> str:
    """작업공간 경로 → Claude 가 짓는 전사 폴더 이름."""
    return re.sub(r"[^A-Za-z0-9]", "-", os.path.abspath(workspace))


def transcripts_dir(explicit: str, workspace: str) -> str:
    """전사 폴더를 정한다.

    🔴 못 찾아도 glob 은 «빈 목록» 을 낸다 — 그러면 비율이 inf 로 나와
       「안 썼다」와 「못 읽었다」가 구별되지 않는다. 그래서 여기서 멈춘다.
    """
    d = os.path.expanduser(explicit) if explicit else os.path.join(PROJECTS, slug(workspace))
    d = os.path.normpath(d)
    if not os.path.isdir(d):
        raise SystemExit(
            "전사 폴더가 없다: " + d + "\n"
            "  --workspace 로 작업공간을 주거나, --dir 로 폴더를 직접 준다.")
    return d


def sessions(tdir: str, since: str, limit: int) -> list[str]:
    fs = sorted(glob.glob(os.path.join(tdir, "*.jsonl")),
                key=os.path.getmtime, reverse=True)
    if since:
        fs = [f for f in fs
              if datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%Y-%m-%d") >= since]
    return fs[:limit] if limit else fs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="", help="이 날짜 이후에 손댄 세션만")
    ap.add_argument("--sessions", type=int, default=0, help="최근 N개만")
    ap.add_argument("--workspace", default=DEFAULT_WORKSPACE,
                    help="작업공간 경로 (기본: 이 저장소의 부모)")
    ap.add_argument("--dir", default="",
                    help="전사 폴더를 직접 준다 — --workspace 를 무시한다")
    a = ap.parse_args()

    tdir = transcripts_dir(a.dir, a.workspace)
    fs = sessions(tdir, a.since, a.sessions)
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
    print(f"전사 {tdir}")
    print(f"세션 {len(fs)}개 · 도구 호출 {tot}")
    print(f"  전용 조회(--context/--resolve) : {look}")
    print(f"  12자리 번호 찾기               : {num}")
    print(f"  비율                           : {ratio:.2f}")


if __name__ == "__main__":
    main()
