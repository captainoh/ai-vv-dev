#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SessionStart hook — 세션을 시작할 때 `session_handoff/` 를 보여 준다.

체계 §1.4 (1) 은 *"세션을 시작하면 session_handoff/ 를 읽고 · 판정하고 · 닫는다"* 로 정한다.
🔴 그런데 2026-07-31 세션에서 그 절차가 발동하지 않았다 —
   규칙은 작업공간 CLAUDE.md WP-3.6 에 적혀 있었는데도 지켜지지 않았다.

  왜 hook 인가 — 같은 세션의 실측이 답을 준다.
  CLAUDE.md 는 세션 시작에 '한 번' 주입되고 그 규칙은 누락됐다.
  출력 스타일 지시는 harness 가 '매 턴' 되돌려주고 한 번도 새지 않았다.
  차이는 규칙의 중요도가 아니라 재주입 여부였다.
  hook 은 그보다 강하다 — 사람도 모델도 빠뜨릴 수 없는 자리에서 harness 가 실행한다.

설계 원칙
  🔴 판정하지 않는다. 목록을 보여 줄 뿐이다.
     그래서 오탐이 '원리적으로' 불가능하다 — 이것이 이 hook 을 가장 먼저 거는 근거다.
  🔴 막지 않는다. 무슨 일이 있어도 exit 0 이다.
     hook 이 세션 시작을 막으면 그 순간 이 장치는 우회 대상이 된다.

입출력
  stdin   Claude Code 가 주는 JSON (cwd · session_id · source …)
  stdout  SessionStart 에서는 '컨텍스트에 주입'된다 — 그래서 여기에 쓴다
  exit    항상 0
"""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import date
from pathlib import Path

HANDOFF_DIR = "session_handoff"
MAX_SHOW = 10          # 이보다 많으면 접는다. 목록이 길면 그것대로 안 읽힌다

# 이만큼 지난 활성 파일은 «오래됐다» 고 덧붙인다 (체계 §1.4 v8.47).
#   🔴 여전히 판정하지 않는다 — 「N일 됐다」 만 적고 «닫으라고 하지 않는다».
#      §1.4 (1) 은 «자기 프로젝트» 것만 판정하게 하므로, 다른 프로젝트 것은
#      이 hook 도 사람도 닫을 «권한이 없다». 알리는 것이 할 수 있는 전부다.
#   실측(2026-08-14): 닫힌 9건은 평균 1.8일 살았는데 활성 3건 중 둘이 31일·15일이었다.
#      31일짜리는 그 프로젝트를 안 열어서 «판정 대상이 된 적이 없다».
#   🔴 14 는 첫 값이라 근거가 얇다. 관측한 뒤 조정한다(체계 §4.6.2).
STALE_DAYS = 14
DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")


def age_days(fm: dict[str, str], name: str, today: date) -> int | None:
    """활성 파일이 며칠 됐나. `updated:` 를 먼저 보고 없으면 파일명 앞머리를 쓴다.

    둘 다 못 읽으면 None 이다 — 🔴 «모르면 아무 말도 하지 않는다».
    """
    for src in (fm.get("updated", ""), name):
        m = DATE_RE.search(src)
        if not m:
            continue
        try:
            return (today - date(*map(int, m.groups()))).days
        except ValueError:
            continue
    return None


def find_workspace(start: Path) -> Path | None:
    """session_handoff/ 를 가진 가장 가까운 상위 디렉터리를 찾는다.

    🔴 경로를 하드코딩하지 않는다 — 장치마다 작업공간 위치가 다르다(요구 SR-10).
    """
    for d in [start, *start.parents]:
        if (d / HANDOFF_DIR).is_dir():
            return d
    return None


def read_frontmatter(path: Path) -> dict[str, str]:
    fm: dict[str, str] = {}
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        return fm
    if not lines or lines[0].strip() != "---":
        return fm
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def main() -> int:
    raw = ""
    if not sys.stdin.isatty():
        try:
            raw = sys.stdin.read()
        except Exception:
            raw = ""
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        payload = {}

    start = Path(payload.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or ".").resolve()
    ws = find_workspace(start)
    if ws is None:
        return 0                                   # 이 작업공간이 아니다 — 조용히 통과한다

    active = sorted(
        p for p in (ws / HANDOFF_DIR).glob("*.md")
        if p.is_file() and p.parent.name == HANDOFF_DIR      # done/ 은 제외 (체계 §1.4)
    )
    if not active:
        return 0                                   # 남은 것이 없으면 아무 말도 하지 않는다

    print(f"[session_handoff] 열려 있는 재개 문서 {len(active)}건 — 체계 §1.4 (1) 을 밟을 것")
    print("  세션 시작 절차: 읽는다 → Project_Task 로 완료를 판정한다 → 전부 완료면 done/ 으로 옮긴다")
    print("    · 그 §3 이 «색인 표» 면 Project_Task/ 아카이브를 연다 — 최근 것이 가장 높은 구간 위쪽에 있다")
    today, stale = date.today(), 0
    for p in active[:MAX_SHOW]:
        fm = read_frontmatter(p)
        bits = [f"session: {fm['session']}"] if "session" in fm else []
        if "status" in fm:
            bits.append(f"status: {fm['status']}")
        if "updated" in fm:
            bits.append(f"updated: {fm['updated']}")
        n = age_days(fm, p.name, today)
        if n is not None and n >= STALE_DAYS:
            bits.append(f"{n}일 됐다")
            stale += 1
        tail = f"   ({' · '.join(bits)})" if bits else ""
        print(f"  - {HANDOFF_DIR}/{p.name}{tail}")
    if len(active) > MAX_SHOW:
        print(f"  … 외 {len(active) - MAX_SHOW}건")
    print("  🔴 이번에 작업할 프로젝트와 session: 이 같은 것만 판정 대상이다. 아니면 손대지 않는다.")
    if stale:
        print(f"  {STALE_DAYS}일이 넘은 것이 {stale}건 있다 — 그 프로젝트를 열 때 «먼저» 판정할 것.")
        print("    닫으라는 뜻이 아니다. 남의 프로젝트는 이 hook 도 판정하지 않는다(체계 §1.4).")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 어떤 이유로도 세션 시작을 막지 않는다
        print(f"[session_handoff] 훅이 실패했으나 넘어간다: {e}", file=sys.stderr)
        sys.exit(0)
