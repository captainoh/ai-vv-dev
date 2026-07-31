#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""답변 가독성 측정기 (공용).

문서가 아니라 **대화 답변 자체**를 잰다. 규칙은 작업 원칙 [28]·[29] 로 같다.

  왜 별도 스크립트인가 — hook 은 도구 호출에는 걸리지만 **답변 텍스트에는 걸리지 않는다**.
  다만 Stop hook 은 답변을 마치려는 시점에 발동하며 대화 기록 경로를 받으므로,
  그 기록에서 마지막 턴의 답변을 꺼내 재는 것은 가능하다 (2026-07-31 실측 확인).

  🔴 지표 정의를 여기에 다시 쓰지 않는다. check_docs.py 에서 가져온다 —
     두 벌이 되면 반드시 갈라진다 (체계 §4.3 SSOT).

사용
  python check_answer.py --transcript <경로>        마지막 턴 답변을 잰다
  cat hook.json | python check_answer.py            Stop hook 입력(stdin JSON)에서 경로를 읽는다
  python check_answer.py --transcript <경로> --strict   상한을 넘으면 exit 2

🔴 기본은 «알린다»이지 «막는다»가 아니다.
   --strict 는 Stop hook 에서 답변을 되돌리게 만든다. 그것을 켤지는 사용자가 정한다.
   막으면 우회 동기가 생기고, 우회는 지표만 겨우 만족시키는 최소 행동으로 나타난다.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_docs import (          # noqa: E402  — 지표 정의의 정본은 저쪽이다
    BOLD, REF_CLASSES, SECTION_MARKS, SECTION_REF, TERM_WIDTH,
    LOOKBACK, Thresholds, count_cells, display_width, strip_quote,
)


def is_real_user_turn(entry: dict) -> bool:
    """진짜 사용자 발언인가 — 🔴 도구 결과도 `type: user` 로 기록된다.

    실측(2026-07-31): 한 세션의 `user` 항목 209건 중 **192건이 tool_result** 였다.
    이것을 가르지 않으면 도구를 부를 때마다 턴이 초기화돼 답변이 통째로 비어 보인다.
    """
    c = entry.get("message", {}).get("content")
    if isinstance(c, str):
        return True
    if isinstance(c, list):
        return not any(isinstance(b, dict) and b.get("type") == "tool_result" for b in c)
    return False


def last_turn_text(transcript: Path) -> str:
    """마지막 사용자 발언 이후의 assistant 텍스트를 모두 잇는다.

    한 턴은 텍스트 블록을 여러 개 낼 수 있다(도구 호출 앞뒤의 설명).
    마지막 블록만 보면 짧은 머리말만 재게 되므로 **턴 전체**를 모은다.
    """
    blocks: list[str] = []
    for line in transcript.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            d = json.loads(line)
        except Exception:
            continue
        t = d.get("type")
        if t == "user":
            if is_real_user_turn(d):
                blocks.clear()                 # 새 턴이 시작됐다
        elif t == "assistant":
            for b in d.get("message", {}).get("content", []):
                if isinstance(b, dict) and b.get("type") == "text" and b.get("text", "").strip():
                    blocks.append(b["text"])
    return "\n".join(blocks)


def measure(text: str) -> dict:
    """check_docs 와 같은 잣대로 답변을 잰다. 코드 펜스는 뺀다."""
    body, fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if not fence and line.strip():
            body.append(line)
    n = max(len(body), 1)

    cols = 0
    for line in body:
        s = strip_quote(line)
        if s.startswith("|"):
            cols = max(cols, count_cells(s) - 1)

    bare: list[str] = []
    for line in body:
        s = strip_quote(line)
        if s.startswith("|"):                  # 표는 헤더가 표지 노릇을 한다 (작업 원칙 [29])
            continue
        clean = re.sub(r"`[^`]*`", "", line)
        for _name, pat, marks, want in REF_CLASSES:
            for m in pat.finditer(clean):
                pre = clean[max(0, m.start() - LOOKBACK):m.start()]
                if not any(k in pre for k in marks):
                    bare.append(f"{m.group(0)} → {want} 꼴로")
        for m in SECTION_REF.finditer(clean):
            pre = clean[max(0, m.start() - LOOKBACK):m.start()]
            if any(k in pre for k in SECTION_MARKS) or ".md" in pre or pre.rstrip().endswith(")"):
                continue
            bare.append(f"{m.group(0)} → 어느 문서의 절인지 밝힌다")

    return {
        "lines": len(body),
        "bold_per10": sum(len(BOLD.findall(l)) for l in body) / n * 10,
        "overflow_pct": sum(1 for l in body if display_width(l) > TERM_WIDTH) / n * 100,
        "max_cols": cols,
        "bare_refs": list(dict.fromkeys(bare)),
    }


def judge(m: dict, th: Thresholds) -> list[str]:
    out = []
    long_enough = m["lines"] >= th.min_lines
    if long_enough and m["bold_per10"] > th.bold_per10:
        out.append(f"[W5] 볼드 {m['bold_per10']:.1f}/10줄 — 상한 {th.bold_per10:g}")
    if long_enough and m["overflow_pct"] > th.overflow_pct:
        out.append(f"[W6] 폭 {TERM_WIDTH}칸 초과 {m['overflow_pct']:.1f}% — 상한 {th.overflow_pct:g}%")
    if m["max_cols"] > th.table_cols:
        out.append(f"[W7] 표 열 {m['max_cols']}개 — 상한 {th.table_cols}")
    if m["bare_refs"]:
        head = " · ".join(m["bare_refs"][:4])
        more = f" 외 {len(m['bare_refs']) - 4}건" if len(m["bare_refs"]) > 4 else ""
        out.append(f"[R1] 표지 없는 지칭어 {len(m['bare_refs'])}건 — {head}{more}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="답변 가독성 측정 (작업 원칙 [28]·[29])")
    ap.add_argument("--transcript", help="대화 기록(.jsonl). 없으면 stdin JSON 의 transcript_path")
    ap.add_argument("--root", default=".", help="임계값 설정(.doccheck.json)을 찾을 루트")
    ap.add_argument("--strict", action="store_true",
                    help="상한을 넘으면 exit 2 — 🔴 Stop hook 에서 답변을 되돌린다")
    ap.add_argument("--quiet", action="store_true", help="넘은 것이 없으면 아무것도 출력하지 않는다")
    args = ap.parse_args()

    path = args.transcript
    if not path and not sys.stdin.isatty():
        try:
            path = json.loads(sys.stdin.read() or "{}").get("transcript_path")
        except Exception:
            path = None
    if not path:
        print("[check_answer] 대화 기록 경로가 없다 (--transcript 또는 stdin JSON)", file=sys.stderr)
        return 0                                   # 🔴 알 수 없으면 조용히 통과한다. 막지 않는다

    p = Path(path)
    if not p.is_file():
        print(f"[check_answer] 대화 기록을 찾지 못했다: {p}", file=sys.stderr)
        return 0

    text = last_turn_text(p)
    if not text.strip():
        return 0

    th = Thresholds.load(Path(args.root).resolve(), {})
    m = measure(text)
    problems = judge(m, th)

    if not problems:
        if not args.quiet:
            print(f"[check_answer] 통과 — {m['lines']}줄 · 볼드 {m['bold_per10']:.1f}/10줄 · "
                  f"폭초과 {m['overflow_pct']:.1f}% · 표 {m['max_cols']}열")
        return 0

    where = sys.stderr if args.strict else sys.stdout
    print(f"[check_answer] 답변 {m['lines']}줄 — 손볼 것 {len(problems)}건", file=where)
    for s in problems:
        print(f"  {s}", file=where)
    return 2 if args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
