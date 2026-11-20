#!/usr/bin/env python
# 옮겨 옴(2026-11-13 · Q-394): documents/Works/unitless_numeral/count_unitless.py — 거기 원본은 그때의 것(박제)으로 둔다. 세는 규칙을 고칠 자리는 여기다.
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

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # scripts/ — 표시 언어 사전
import display_language as DL  # noqa: E402

# 분수·비 — 「3 / 10」 · 「3 대 10」
FRAC = re.compile(r"\d+\s*/\s*\d+|\d+\s*대\s*\d+")
# 한글 수사 — 🔴 경계를 안 쓴다
HANGUL_NUM = re.compile(r"(하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열|스물)")
# 단정 서술어 — 「지금 이렇다」로 읽히게 하는 말끝
ASSERT = re.compile(r"(이다|뿐이다|이고|있다|없다|그대로다)")
BOLD = re.compile(r"\*\*([^*]+)\*\*")
LIMIT = 10.0            # 283차가 세운 부피 상한(%)

# 🔴 «채택된» 변종 — 2026-09-11 에 `C2` 에 들어갔다 (Q-239 · 497차).
#    축이 다르다 — 위 셋은 「수사가 있나」를 묻고 이것은 «세는 대상이 시스템 재고인가» 를 묻는다.
#    실측(2026-09-11): +22 → 9.07%(상한 안) · 재현 3/4 · 오탐 0/4.
#    🔴 정본은 `scripts/surface_candidates.HANGUL_COUNT` 다 — 여기 것은 «재는» 사본이다.
#       두 벌이 갈리면 이 계측기가 거짓을 낸다. 저쪽을 고치면 여기도 함께 고친다.
ADOPTED = re.compile(
    r"(hook|검사 코드|검사기|요구|시험|생성기|skill|단계|규칙)"
    r"\s*(?:은|는|이|가)?\s*"
    r"(하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열하나|열둘|열|스물|서른|마흔|쉰|예순|일흔|여든|아흔)"
    r"(?!의)")


def layer_of(rel: str) -> str | None:
    for k in ("OCD", "SyRS", "SDD"):
        if "/%s/" % k in rel or rel.endswith("/%s.md" % k):
            return k
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    a = ap.parse_args()
    DL.bind(a.root.resolve())
    sys.path.insert(0, str((a.root / "scripts").resolve()))
    import surface_candidates as S

    docs = [p for p in (a.root / "documents").rglob("*.md")
            if layer_of(p.as_posix())]
    variants = {
        DL.t("measure.ul_fraction"): lambda l: FRAC.search(l),
        DL.t("measure.ul_hangul"): lambda l: HANGUL_NUM.search(l),
        DL.t("measure.ul_hangul_assert"): lambda l: HANGUL_NUM.search(l) and ASSERT.search(l),
        # 🔴 «볼드 안» 만 — 강조된 수사는 산문이 아니라 «주장» 이다 (2026-08-26 착상)
        DL.t("measure.ul_hangul_bold"): lambda l: any(HANGUL_NUM.search(m) for m in BOLD.findall(l)),
        # 🔴 이것만 «채택됐다» — 나머지 넷은 상한을 넘어 기각된 기록이다
        DL.t("measure.ul_adopted"): lambda l: ADOPTED.search(l),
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

    print(DL.t("measure.ul_docs", docs=len(docs), lines=tot))
    print(DL.t("measure.ul_current", count="%4d" % cur, pct="%.1f" % (100 * cur / tot)))
    for k, v in add.items():
        pct = 100 * (cur + v) / tot
        mark = DL.t("measure.ul_over") if pct > LIMIT else ""
        print("  + %-16s : +%-4d → %.1f%%%s" % (k, v, pct, mark))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
