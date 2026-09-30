# -*- coding: utf-8 -*-
"""전용 조회 대 `grep` 비율을 잰다 — `tag_lookup_baseline.md` §2 의 자를 그대로 쓴다.

🔴 세는 규칙을 바꾸지 않는다 — 바꾸면 2026-09-16 기준선(0.21)과 견줄 수 없다.
   짝 문서: tag_lookup_baseline.md(기준선) · tag_lookup_intervention.md(개입 전후)
            · tag_lookup_verdict.md(판정 · 2026-09-30) — 분모의 구성은 tag_lookup_composition.py 가 나눈다

쓰는 법:
    python documents/Analysis/tag_lookup_measure.py [--since YYYY-MM-DD] [--sessions N]
                                                    [--workspace <경로>] [--dir <전사폴더>]
    python documents/Analysis/tag_lookup_measure.py --started-after 2026-09-18T23:55Z
                                                    [--sessions N] [--exclude <세션ID>] [--per-session]

🔴 개입의 전후를 가를 때는 `--started-after` 를 쓴다(2026-09-25 · Q-264 Phase E).
   `--since`·`--sessions` 는 파일 «수정 시각» 을 봐서, 배포 전에 시작해 다시 연 세션을 끌어온다.
   시스템 프롬프트는 세션이 «시작할 때» 굳으므로 기준은 시작 시각이어야 한다.
   이 옵션은 «표본 범위» 만 바꾼다 — 세는 규칙(아래 정규식)은 그대로다.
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


def started_at(path: str) -> datetime.datetime | None:
    """전사의 «시작 시각» — 처음 나오는 `timestamp`. 없으면 None."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.search(r'"timestamp"\s*:\s*"([^"]+)"', line)
            if m:
                return parse_time(m.group(1))
    return None


def parse_time(s: str) -> datetime.datetime:
    """ISO 시각 → UTC 기준 aware datetime. 끝의 Z 와 시간대 없는 값(UTC 로 본다)을 받는다."""
    t = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)


def sessions_started(tdir: str, after: str, limit: int, exclude: list[str]) -> list[str]:
    """`after` 이후에 «시작한» 세션을 시작 순(이른 것부터)으로 — 첫 N개가 주 표본이다."""
    cut = parse_time(after)
    hits = []
    for f in glob.glob(os.path.join(tdir, "*.jsonl")):
        if os.path.splitext(os.path.basename(f))[0] in exclude:
            continue
        t = started_at(f)
        if t and t > cut:
            hits.append((t, f))
    fs = [f for _, f in sorted(hits)]
    return fs[:limit] if limit else fs


def count(path: str) -> tuple[int, int, int]:
    """한 전사의 (도구 호출, 전용 조회, 12자리 번호 찾기)."""
    tot = look = num = 0
    with open(path, encoding="utf-8", errors="replace") as fh:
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
    return tot, look, num


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="", help="이 날짜 이후에 손댄 세션만")
    ap.add_argument("--sessions", type=int, default=0, help="최근 N개만")
    ap.add_argument("--workspace", default=DEFAULT_WORKSPACE,
                    help="작업공간 경로 (기본: 이 저장소의 부모)")
    ap.add_argument("--dir", default="",
                    help="전사 폴더를 직접 준다 — --workspace 를 무시한다")
    ap.add_argument("--started-after", default="",
                    help="이 ISO 시각 뒤에 «시작한» 세션만, 시작 순으로 (예: 2026-09-18T23:55Z)")
    ap.add_argument("--exclude", action="append", default=[],
                    help="뺄 세션 ID(전사 파일 이름) — 여러 번 줄 수 있다")
    ap.add_argument("--per-session", action="store_true",
                    help="세션별 분해와 1,000호출당 수를 덧붙인다")
    a = ap.parse_args()
    if a.started_after and a.since:
        ap.error("--started-after 와 --since 는 함께 쓰지 않는다 — 기준 시각이 둘이 된다")

    tdir = transcripts_dir(a.dir, a.workspace)
    if a.started_after:
        fs = sessions_started(tdir, a.started_after, a.sessions, a.exclude)
    else:
        fs = [f for f in sessions(tdir, a.since, 0)
              if os.path.splitext(os.path.basename(f))[0] not in a.exclude]
        fs = fs[:a.sessions] if a.sessions else fs
    rows = [(f, *count(f)) for f in fs]
    tot = sum(r[1] for r in rows)
    look = sum(r[2] for r in rows)
    num = sum(r[3] for r in rows)
    ratio = (look / num) if num else float("inf")
    print(f"전사 {tdir}")
    print(f"세션 {len(fs)}개 · 도구 호출 {tot}")
    print(f"  전용 조회(--context/--resolve) : {look}")
    print(f"  12자리 번호 찾기               : {num}")
    print(f"  비율                           : {ratio:.2f}")
    if not a.per_session:
        return
    per_k = (lambda n: 1000 * n / tot) if tot else (lambda n: 0.0)
    print(f"  1,000호출당 — 전용 조회 {per_k(look):.2f} · 번호 찾기 {per_k(num):.2f}")
    print("세션별 (시작 시각 UTC · 호출 · 전용 · 번호 · ID)")
    for f, t, l, n in rows:
        st = started_at(f)
        stamp = st.strftime("%Y-%m-%d %H:%M") if st else "?"
        print(f"  {stamp}  {t:5d}  {l:3d}  {n:3d}  {os.path.splitext(os.path.basename(f))[0]}")


if __name__ == "__main__":
    main()
