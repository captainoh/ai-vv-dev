#!/usr/bin/env python
"""갱신형 본문의 «죽은 대기열 번호» 를 센다 — `Project_Task` 예정 90 의 근거.

세는 규칙 (2026-08-23 개정 · 예정 90 이 정했다)
  (1) 박제·누적 `type` 을 뺀다   그 안의 죽은 번호는 «그때의 사실» 이라 고칠 대상이 아니다
  (2) 갱신형 안에서도 «변경이력 구역» 을 뺀다   같은 이유다
  (3) 코드 펜스 안을 뺀다        지칭이 아니라 예시 코드다

살아 있는 번호는 `Project_Task.md` 에서 거둔다 — §2 표의 첫 칸과 §1 항목의 첫 칸이다
(`check_docs._live_queue_numbers` 와 같은 규칙 · 검사 D6).

사용
  python count_queue_refs.py --root <저장소 루트>
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

# 세는 «대상» — 평문만 본다. Tag 참조 `[Q-n]<!--r번호-->` 는 검사 D15 의 몫이다
QREF = re.compile(r"예정 (\d+)")

# 살아 있는 번호를 «거두는» 쪽 — 두 표기를 다 읽는다 (check_docs.py 와 같은 꼴 · 274차)
RUNNING_REF = re.compile(r"(?:예정\s*|\bQ-)(\d+)")
QUEUE_ROW = re.compile(r"^\|\s*\**(?:\[\s*\bQ-)?(\d+)\]?\**")

# 박제·누적 — 그 안의 죽은 번호는 정상이다
FROZEN_TYPE = {
    "analysis", "decision", "walkthrough",
    "completed", "completed_entry",
    "changelog", "changelog_index", "changelog_entry",
    "phase", "work_plan", "work_task",
}


def live_numbers(task: Path) -> set[str]:
    """§2 표의 첫 칸 + §1 항목의 첫 칸 (검사 D6 과 같은 규칙)."""
    live: set[str] = set()
    sec = 0
    for line in task.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^##\s*([123])\.", line)
        if m:
            sec = int(m.group(1))
            continue
        if line.startswith("## "):
            sec = 0
            continue
        if sec == 2:
            r = QUEUE_ROW.match(line)
            if r:
                live.add(r.group(1))
        elif sec == 1 and line.startswith("|"):
            first = line.split("|")[1] if "|" in line[1:] else ""
            live.update(RUNNING_REF.findall(first))
    return live


def front_type(lines: list[str]) -> str:
    if not lines or lines[0].strip() != "---":
        return ""
    for line in lines[1:40]:
        if line.strip() == "---":
            break
        if line.startswith("type:"):
            return line.split(":", 1)[1].strip()
    return ""


def scan(root: Path) -> dict:
    live = live_numbers(root / "documents" / "Project_Task.md")
    total = frozen = history = 0
    hits: list[tuple[str, int, str, str]] = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        lines = text.split("\n")
        kind = front_type(lines)
        in_history = fence = False
        for no, line in enumerate(lines, 1):
            if line.startswith("```"):
                fence = not fence
                continue
            if line.startswith("## "):
                in_history = "변경이력" in line or "변경 이력" in line
            found = QREF.findall(line)
            if not found:
                continue
            total += len(found)
            if kind in FROZEN_TYPE:
                frozen += len(found)
                continue
            if in_history:
                history += len(found)
                continue
            if fence:
                continue
            rel = path.relative_to(root).as_posix()
            for n in found:
                hits.append((rel, no, n, "live" if n in live else "dead"))
    return {"live": live, "total": total, "frozen": frozen,
            "history": history, "hits": hits}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    # 🔴 «살아 있는» 쪽이 Q-120 의 진짜 대상이다 (280차) — 죽은 번호는 더 나빠지지 않는다
    ap.add_argument("--show", choices=["dead", "live", "both"], default="dead",
                    help="자세히 볼 갈래 (기본: dead)")
    args = ap.parse_args()

    r = scan(args.root)
    dead = [h for h in r["hits"] if h[3] == "dead"]
    print(f"살아 있는 번호        : {len(r['live'])}")
    print(f"전수 「예정 N」        : {r['total']}")
    print(f"  박제·누적 type      : {r['frozen']}")
    print(f"  변경이력 구역        : {r['history']}")
    print(f"  갱신형 본문          : {len(r['hits'])}")
    print(f"    살아 있는 번호     : {len(r['hits']) - len(dead)}")
    print(f"    죽은 번호          : {len(dead)}")
    print()
    print("죽은 번호 분포:", Counter(h[2] for h in dead).most_common())
    print()
    want = {"dead": {"dead"}, "live": {"live"}, "both": {"dead", "live"}}[args.show]
    for rel, no, n, kind in r["hits"]:
        if kind in want:
            mark = "" if args.show != "both" else f"  [{kind}]"
            print(f"{rel}:{no}  예정 {n}{mark}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
