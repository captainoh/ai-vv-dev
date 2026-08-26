#!/usr/bin/env python
"""표면 후보 재료의 «빈자리» 를 잰다 — `Project_Task` Q-122 · Q-128 의 근거.

세는 규칙
  (1) 대상은 «사슬 문서» 다 — 경로가 OCD/ · SyRS/ · SDD/ 인 .md (SDD §3.11.1)
  (2) 줄은 `surface_candidates.live_lines` 가 고른 «본문» 만이다
      frontmatter · 코드 펜스 · 변경이력 구역을 뺀다
  (3) 재현율은 `.surface_answers.jsonl`(작업공간) 에 남은 «검토자 원문» 으로 잰다
      🔴 좌표는 «그때의 파일 판» 이라 지금 파일에 대면 오차가 있다. 방향만 읽는다

사용
  python count_material_gap.py --root <저장소 루트> [--log <answers.jsonl>]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# ── 재는 변종 ────────────────────────────────────────────────────
# C2 — 수치. 🔴 «단위» 를 요구한다. 숫자만 보면 절 번호·판 번호가 딸려 온다
MEASURE_NUM = re.compile(r"[0-9][0-9,]*\s*(건|개|곳|줄|자|%|배|초|분|ms)")
# C1 — 스크립트 파일명. 🔴 «폴더 접두를 안 따진다» — 접두 목록은 계속 새는 자리다
BARE_SCRIPT = re.compile(r"[\w.-]+\.(py|ps1)\b")
ISO = re.compile(r"20\d\d-\d\d-\d\d")


def layer_of(rel: str) -> str | None:
    for k in ("OCD", "SyRS", "SDD"):
        if "/%s/" % k in rel or rel.endswith("/%s.md" % k):
            return k
    return None


def scan(root: Path, S) -> dict:
    docs = [p for p in (root / "documents").rglob("*.md")
            if layer_of(p.as_posix())]
    out = {"docs": len(docs), "lines": 0,
           "c1": 0, "c1_ext": 0, "c2": 0, "c2_ext": 0, "c2_nodate": 0}
    for p in docs:
        t = p.read_text(encoding="utf-8")
        lines = S.live_lines(t)
        cand = S.candidates(t, layer_of(p.as_posix()))
        c1, c2 = set(cand.get("C1", [])), set(cand.get("C2", []))
        num = {i for i, l in lines if MEASURE_NUM.search(l)}
        bare = {i for i, l in lines if BARE_SCRIPT.search(l)}
        nodate = {i for i, l in lines if MEASURE_NUM.search(l) and not ISO.search(l)}
        out["lines"] += len(lines)
        out["c1"] += len(c1)
        out["c1_ext"] += len(c1 | bare)
        out["c2"] += len(c2)
        out["c2_ext"] += len(c2 | num)
        out["c2_nodate"] += len(c2 | nodate)
    return out


def recall(root: Path, log: Path, S) -> dict:
    """검토자가 짚은 좌표가 후보 «안» 이었나 — 항목별."""
    got = {"C1": [0, 0, 0], "C2": [0, 0, 0]}   # [전수, 지금 안, 넓힌 뒤 안]
    if not log.exists():
        return got
    for line in log.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        rel = r.get("judged") or ""
        lay = layer_of(rel)
        p = root / rel
        if not lay or not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        lines = S.live_lines(t)
        cand = S.candidates(t, lay)
        ext = {
            "C1": set(cand.get("C1", [])) | {i for i, l in lines if BARE_SCRIPT.search(l)},
            "C2": set(cand.get("C2", [])) | {i for i, l in lines if MEASURE_NUM.search(l)},
        }
        for item in ("C1", "C2"):
            pat = r"ITEM\s+" + item + r"\s+JUDGE\s+Yes\s+LINES\s+([^\n]+)"
            for m in re.finditer(pat, r.get("answer", ""), re.S):
                for n in re.findall(r"L(\d+)", m.group(1)):
                    n = int(n)
                    got[item][0] += 1
                    got[item][1] += n in set(cand.get(item, []))
                    got[item][2] += n in ext[item]
    return got


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--log", type=Path, help="검토자 원문 로그(.surface_answers.jsonl)")
    a = ap.parse_args()

    sys.path.insert(0, str((a.root / "scripts").resolve()))
    import surface_candidates as S

    r = scan(a.root, S)
    n = max(r["lines"], 1)
    print("사슬 문서            : %d · 본문 줄 %d" % (r["docs"], r["lines"]))
    print("C1 지금              : %4d (%.1f%%)" % (r["c1"], 100 * r["c1"] / n))
    print("C1 + 접두 없는 파일명: %4d (%.1f%%  +%d)"
          % (r["c1_ext"], 100 * r["c1_ext"] / n, r["c1_ext"] - r["c1"]))
    print("C2 지금              : %4d (%.1f%%)" % (r["c2"], 100 * r["c2"] / n))
    print("C2 + 수치            : %4d (%.1f%%  +%d)"
          % (r["c2_ext"], 100 * r["c2_ext"] / n, r["c2_ext"] - r["c2"]))
    print("C2 + 날짜 없는 수치만: %4d  ← 위와 같으면 «날짜로 가르지 못한다»"
          % r["c2_nodate"])

    if a.log:
        print()
        g = recall(a.root, a.log, S)
        for item in ("C1", "C2"):
            tot, cur, ext = g[item]
            if not tot:
                continue
            print("%s 검토자 좌표 %d — 지금 안 %d (%.0f%%) → 넓힌 뒤 %d (%.0f%%)"
                  % (item, tot, cur, 100 * cur / tot, ext, 100 * ext / tot))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
