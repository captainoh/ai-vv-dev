#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PostToolUse hook — 문서를 고친 직후 그 파일만 검사한다.

체계 §4.5.5 는 검사를 «작업 직후 → 커밋 전 → CI» 순서로 조이라고 정한다.
이것이 첫 칸이다 — 방금 고친 파일 하나만, 그 자리에서.

  왜 «그 자리»인가 — 결함을 나중에 발견하면 왜 그렇게 썼는지 맥락이 사라진다.
  frontmatter 를 빠뜨린 것은 쓴 직후에는 3초면 고치지만,
  하루 뒤에는 그 문서를 다시 열어 읽어야 한다.

🔴 무엇을 되먹이고 무엇을 삼키는가 — 이 선택이 이 hook 의 전부다.
  되먹인다: E*(렌더가 깨진다) · F*(frontmatter) · L*(배치·수명주기·상위 링크)
            → 방금 «생긴» 결함이고 그 자리에서 고치는 비용이 작다.
  삼킨다:   W*(밀도·폭·모호 폭 문자) · R1(지칭어 표지)
            → 밀도와 문체는 그 순간에 고칠 것이 아니다. 체계 §0.1 이 정한
              «손댈 때 함께» 에 맡기고, 모아 보는 것은 doc-verify 가 한다.
  🔴 전부 되먹이면 문서를 고칠 때마다 경고가 쏟아져 곧 무시된다(체계 §6).

파일을 되돌리지 않는다 — PostToolUse 는 도구가 «이미 실행된 뒤»에 돈다.
exit 2 는 차단이 아니라 **고쳐 달라는 되먹임**이다.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

try:
    from check_docs import Thresholds, load, run_one          # noqa: E402
except Exception as e:                                        # 검사기를 못 찾으면 관여하지 않는다
    print(f"[doc_check] 검사기를 불러오지 못했으나 넘어간다: {e}", file=sys.stderr)
    sys.exit(0)

WATCHED_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
DOCS_DIR = "documents"

# 되먹일 코드 — 위 docstring 의 판단을 여기 한 곳에 둔다
FEEDBACK_PREFIX = ("E", "F", "L")


def find_root(target: Path) -> Path | None:
    """`documents/` 를 품은 가장 가까운 상위 디렉터리 = 그 프로젝트 루트."""
    for d in target.parents:
        if d.name == DOCS_DIR and (d.parent / DOCS_DIR).is_dir():
            return d.parent
    return None


def main() -> int:
    raw = "" if sys.stdin.isatty() else sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0

    if payload.get("tool_name") not in WATCHED_TOOLS:
        return 0
    fp = (payload.get("tool_input") or {}).get("file_path")
    if not fp:
        return 0

    target = Path(fp)
    if not target.is_absolute():
        target = Path(payload.get("cwd") or os.getcwd()) / target
    target = target.resolve()

    if target.suffix != ".md" or not target.is_file():
        return 0
    root = find_root(target)
    if root is None:
        return 0                                   # `documents/` 밖이면 이 체계의 대상이 아니다

    try:
        findings = run_one(root, target, Thresholds.load(root, {}))
    except Exception as e:
        print(f"[doc_check] 검사가 실패했으나 넘어간다: {e}", file=sys.stderr)
        return 0

    hits = [f for f in findings if f.code.startswith(FEEDBACK_PREFIX)]
    if not hits:
        return 0

    rel = target.relative_to(root).as_posix()
    print(f"[doc_check] {rel} — 방금 고친 문서에 손볼 것 {len(hits)}건", file=sys.stderr)
    for f in hits:
        loc = f":{f.line}" if f.line else ""
        print(f"  [{f.code}] {rel}{loc} — {f.message}", file=sys.stderr)
        if f.note:
            print(f"           {f.note}", file=sys.stderr)
    print("  (밀도·폭·지칭어 경고는 여기서 내지 않는다 — 모아 보려면 doc-verify)", file=sys.stderr)
    return 2                                       # stderr 를 모델에게 되먹인다. 파일은 그대로다


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 어떤 이유로도 작업을 멈추지 않는다
        print(f"[doc_check] 훅이 실패했으나 넘어간다: {e}", file=sys.stderr)
        sys.exit(0)
