#!/usr/bin/env python
"""`C2` 재료의 «단위 없는 수치» 변종을 잰다 — `Project_Task` Q-132 의 근거.

세는 규칙
  (1) 대상은 사슬 문서(경로가 OCD/ · SyRS/ · SDD/)의 «본문» 줄이다.
  (2) 지금 `C2` 후보와 각 변종의 «합집합» 을 재고 증가분을 낸다.
  (3) 부피는 본문 줄 대비 비율이다 — 283차가 세운 상한은 10% 다.

🔴 «\b 를 쓰지 않는다» — 한글에는 낱말 경계가 서지 않는다.
  `아홉이다` 처럼 조사가 붙으면 `\b` 가 실패해 **절반만 세어진다**
  (2026-08-26 실측: 같은 규칙이 +224 대 +590).

사용
  python count_unitless.py --root <저장소 루트>
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# 분수·비 — 「3 / 10」 · 「3 대 10」
FRAC = re.compile(r"\d+\s*/\s*\d+|\d+\s*대\s*\d+")
# 한글 수사 — 🔴 경계를 안 쓴다
HANGUL_NUM = re.compile(r"(하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열|스물)")
# 단정 서술어 — 「지금 이렇다」로 읽히게 하는 말끝
ASSERT = re.compile(r"(이다|뿐이다|이고|있다|없다|그대로다)")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
LIMIT = 10.0            # 283차가 세운 부피 상한(%)


def layer_of(rel: str) -> str | None:
    for k in ("OCD", "SyRS", "SDD"):
        if "/%s/" % k in rel or rel.endswith("/%s.md" % k):
            return k
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    a = ap.parse_args()
    sys.path.insert(0, str((a.root / "scripts").resolve()))
    import surface_candidates as S

    docs = [p for p in (a.root / "documents").rglob("*.md")
            if layer_of(p.as_posix())]
    variants = {
        "분수": lambda l: FRAC.search(l),
        "한글 수사": lambda l: HANGUL_NUM.search(l),
        "한글 수사 + 단정": lambda l: HANGUL_NUM.search(l) and ASSERT.search(l),
        # 🔴 «볼드 안» 만 — 강조된 수사는 산문이 아니라 «주장» 이다 (2026-08-26 착상)
        "한글 수사 (볼드 안)": lambda l: any(HANGUL_NUM.search(m) for m in BOLD.findall(l)),
    }
    tot = cur = 0
    add = {k: 0 for k in variants}
    for p in docs:
        text = p.read_text(encoding="utf-8")
        lines = S.live_lines(text)
        c2 = set(S.candidates(text, layer_of(p.as_posix())).get("C2", []))
        tot += len(lines)
        cur += len(c2)
        for k, f in variants.items():
            add[k] += len(c2 | {i for i, l in lines if f(l)}) - len(c2)

    print("사슬 문서 %d · 본문 줄 %d" % (len(docs), tot))
    print("지금 C2 후보          : %4d (%.1f%%)" % (cur, 100 * cur / tot))
    for k, v in add.items():
        pct = 100 * (cur + v) / tot
        mark = "  상한 넘음" if pct > LIMIT else ""
        print("  + %-16s : +%-4d → %.1f%%%s" % (k, v, pct, mark))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
