#!/usr/bin/env python
# 옮겨 옴(2026-11-13 · Q-394): documents/Works/append_region_exemption/count_append_exempt.py — 거기 원본은 그때의 것(박제)으로 둔다. 세는 규칙을 고칠 자리는 여기다.
"""누적형 면제를 풀면 무엇이 새로 우나 — `Project_Task` Q-101 의 근거.

세는 규칙
  (1) `check_docs.Doc.frozen_lines` 를 «박제(FROZEN)에만» 남기고 `run` 을 두 번 돌린다.
  (2) 판정에 쓰는 것은 «전후 차이» 다 — 절대값이 아니다.
      🔴 절대값은 남의 작업으로도 움직인다(2026-08-26: 다른 세션이 phase 의 `status` 를
         `reviewed` → `closed` 로 바꾸는 중이라 문서가 면제 집합으로 들어갔다).
         차이는 «한 실행 안에서» 두 번 재므로 바탕이 움직여도 유지된다.
  (3) 새 지적을 `type` 과 검사 코드로 가른다 — «고칠 수 있는 것» 이 몇인지가 판정선이다.

사용
  python count_append_exempt.py --root <저장소 루트>
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # scripts/ — 표시 언어 사전
import display_language as DL  # noqa: E402

# 「열어야 할 것」 후보 — 누적형이되 «갱신 구역이 큰» type
SMALL = {"glossary", "project_task", "feature_task"}


def findings(mod, root: Path):
    res = mod.run(root, "documents")
    return res[0] if isinstance(res, tuple) else res


def key(f):
    return (f.code, getattr(f, "rel", None) or getattr(f, "path", None), f.line)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, type=Path)
    a = ap.parse_args()
    root = a.root.resolve()
    DL.bind(root)
    sys.path.insert(0, str((root / "scripts").resolve()))
    import check_docs as C

    # 면제 갈래 — 지금 무엇이 몇인가
    lifecycle = Counter()
    for p in (root / "documents").rglob("*.md"):
        try:
            d = C.load(p, root)
        except Exception:
            continue
        lifecycle[DL.t("measure.lc_not_exempt") if not d.frozen_lines else
                  DL.t("measure.lc_frozen" if d.lifecycle == C.FROZEN else "measure.lc_append")] += 1
    total = sum(lifecycle.values())
    print(DL.t("measure.ae_docs", total=total, lifecycle=dict(lifecycle)))

    before = findings(C, root)
    orig = C.Doc.frozen_lines
    C.Doc.frozen_lines = property(
        lambda self: False if self.is_new else self.lifecycle == C.FROZEN)
    try:
        after = findings(C, root)
    finally:
        C.Doc.frozen_lines = orig

    b, a_ = set(map(key, before)), set(map(key, after))
    new = a_ - b
    print()
    print(DL.t("measure.ae_findings", before=len(b), after=len(a_), diff=len(new)))
    print(DL.t("measure.ae_diff_note"))
    print()
    print(DL.t("measure.ae_by_code", counts=Counter(k[0] for k in new).most_common()))
    print(DL.t("measure.ae_files", count=len({k[1] for k in new})))

    tp = Counter()
    small = []
    for k in new:
        try:
            t = C.load(root / k[1], root).frontmatter.get("type", "")
        except Exception:
            t = "?"
        tp[t] += 1
        if t in SMALL:
            small.append((t, k[0], k[1], k[2]))
    print(DL.t("measure.ae_by_type", counts=tp.most_common()))
    print()
    print(DL.t("measure.ae_to_open", types=" · ".join(sorted(SMALL)), count=len(small)))
    for t, c, f, l in sorted(small):
        print("   %-13s %-4s %s:%s" % (t, c, str(f).replace("documents/", ""), l))
    if new:
        print()
        pct = "%.0f" % (100 * (len(new) - len(small)) / len(new))
        print(DL.t("measure.ae_unfixable", fixed=len(new) - len(small), total=len(new), pct=pct))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
