#!/usr/bin/env python
"""표면 검사의 «되풀이 짚힌 자리» 를 센다 — `Project_Task` Q-124 의 근거.

세는 규칙
  (1) 자료는 `.surface_answers.jsonl`(작업공간) 의 «검토자 원문» 이다.
  (2) 항목별로 `JUDGE Yes` 의 `LINES` 좌표를 (판정 문서, 줄) 로 모아 센다.
  (3) 2회 이상 나온 것을 «되풀이» 로 본다.

🔴 표본에 «편향» 이 있다 — 반드시 함께 읽는다.
  `check_surface.keep_answer` 는 **어긋난 회차만** 남긴다(SDD §1 · 부피 때문).
  그래서 «C1·C2 가 Yes 인데 좌표가 전부 후보 «안» 인 회차» 는 **기록이 없다**.
  2026-08-26 에 그런 회차 셋이 실제로 지나갔고 로그는 17 그대로였다.
  → 이 계측은 «되풀이의 하한» 이다. 실제 되풀이는 이보다 많다.

🔴 좌표는 «그때의 파일 판» 이다 — 줄이 밀렸으면 같은 줄이 아니다.
  `--text` 를 주면 지금 본문을 함께 찍어 사람이 대조할 수 있게 한다.

사용
  python count_repeat.py --log <answers.jsonl> [--root <저장소>] [--text] [--min 2]
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

ITEMS = ("S1", "C1", "C2", "O1", "O2", "O3", "Y1", "Y2", "Y3", "Y4", "Y5")


def collect(log: Path) -> tuple[int, dict[str, Counter], Counter]:
    rounds = 0
    hits: dict[str, Counter] = {k: Counter() for k in ITEMS}
    docs: Counter = Counter()
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        rounds += 1
        doc = r.get("judged") or "(판정 문서 미기록)"
        docs[doc] += 1
        answer = r.get("answer", "")
        for item in ITEMS:
            m = re.search(r"ITEM\s+" + item + r"\s+JUDGE\s+Yes\s+LINES\s+([^\n]+)",
                          answer, re.S)
            if not m:
                continue
            for n in re.findall(r"L(\d+)", m.group(1)):
                hits[item][(doc, int(n))] += 1
    return rounds, hits, docs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True, type=Path)
    ap.add_argument("--root", type=Path, help="본문을 함께 찍을 저장소 루트")
    ap.add_argument("--text", action="store_true", help="지금 본문을 함께 찍는다")
    ap.add_argument("--min", type=int, default=2, help="되풀이로 볼 최소 횟수")
    a = ap.parse_args()

    rounds, hits, docs = collect(a.log)
    print("회차 %d · 판정 문서 %d" % (rounds, len(docs)))
    for d, c in docs.most_common():
        print("  %-52s %d" % (d.replace("documents/", ""), c))
    print()
    print("🔴 이 값은 «되풀이의 하한» 이다 — 전부 통과한 회차는 로그에 없다(docstring).")
    for item in ITEMS:
        if not hits[item]:
            continue
        rep = [(k, v) for k, v in hits[item].items() if v >= a.min]
        print()
        print("%s — 좌표 %d · %d회 이상 %d" % (item, len(hits[item]), a.min, len(rep)))
        for (doc, n), v in sorted(rep, key=lambda kv: (-kv[1], kv[0])):
            body = ""
            if a.text and a.root:
                p = a.root / doc
                if p.exists():
                    ls = p.read_text(encoding="utf-8").split("\n")
                    if 0 < n <= len(ls):
                        body = "  | " + ls[n - 1].strip()[:64]
            print("  %2dx  %s:%d%s" % (v, doc.replace("documents/", ""), n, body))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
