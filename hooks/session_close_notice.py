#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stop / SessionEnd hook — 이번 세션에 무엇을 고쳤는지 보고 마무리를 묻는다.

  --mode stop   H3. 코드만 고치고 문서를 안 건드렸으면 한 줄 권고 (작업 원칙 [27] (3))
  --mode end    H4. 세션을 닫을 때 handoff 필요 판정 조건을 제시 (체계 §1.4 (2))

🔴 둘 다 «알림형»이다. 어떤 경우에도 exit 0 이며 작업을 멈추지 않는다.
   H3 은 대리 지표(파일이 바뀌었는가)만 보므로 오탐이 필연이다 —
   질문에만 답한 세션, 규모 「소」 작업은 문서를 안 남기는 것이 «정답»이다(doc-work §1.1).
   막으면 그 정답들이 매번 우회 대상이 되고, 우회는 «의미 없는 문서 한 줄»로 나타난다.

🔴 알려진 한계 — 알림형 stdout 은 눈에 잘 띄지 않는다.
   되먹임형(exit 2)으로 올릴지는 관찰 뒤에 정한다(계획서 Phase 8).
   지금 올리지 않는 이유는 위의 오탐 구조 때문이다.

이번 세션에 무엇을 고쳤는지는 **대화 기록의 도구 호출**에서 읽는다.
git 을 쓰지 않는 이유가 둘이다 — 작업공간 루트는 대개 git 저장소가 아니고(체계 §1.4),
미커밋 변경은 «이번 세션» 것인지 알 수 없다.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

EDIT_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
MAX_BYTES = 60 * 1024 * 1024        # 지나치게 큰 기록은 건너뛴다 — 세션 종료를 늦추지 않는다
MIN_CODE_EDITS = 3                  # 이보다 적으면 규모 「소」일 수 있어 묻지 않는다

# 작업 산출물이 아닌 경로 — 세지 않는다
IGNORE_PARTS = ("scratchpad", "/tmp/", "\\temp\\", "AppData/Local/Temp", ".bak-pre-aiskills")


def edited_paths(transcript: Path) -> list[str]:
    """이번 세션에 편집 도구가 건드린 경로를 순서대로 모은다."""
    if not transcript.is_file() or transcript.stat().st_size > MAX_BYTES:
        return []
    out: list[str] = []
    with transcript.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"tool_use"' not in line:           # 값싼 선별 — 대부분의 줄을 파싱하지 않는다
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            if d.get("type") != "assistant":
                continue
            for b in d.get("message", {}).get("content", []):
                if not isinstance(b, dict) or b.get("type") != "tool_use":
                    continue
                if b.get("name") not in EDIT_TOOLS:
                    continue
                fp = (b.get("input") or {}).get("file_path")
                if fp:
                    out.append(str(fp).replace("\\", "/"))
    return out


def classify(paths: list[str]) -> dict[str, list[str]]:
    docs, handoff, other = [], [], []
    for p in paths:
        if any(k.replace("\\", "/") in p for k in IGNORE_PARTS):
            continue
        if "/session_handoff/" in p:
            handoff.append(p)
        elif "/documents/" in p and p.endswith(".md"):
            docs.append(p)
        else:
            other.append(p)
    uniq = lambda xs: list(dict.fromkeys(xs))       # noqa: E731 — 순서를 지키며 중복만 제거
    return {"docs": uniq(docs), "handoff": uniq(handoff), "other": uniq(other)}


def mode_stop(g: dict, payload: dict) -> None:
    """H3 — 코드만 고치고 문서를 안 남겼는가."""
    if payload.get("stop_hook_active"):
        return                                     # 이미 한 번 알렸다. 되풀이하지 않는다
    if g["docs"] or g["handoff"]:
        return                                     # 문서를 건드렸다 — 물을 것이 없다
    if len(g["other"]) < MIN_CODE_EDITS:
        return                                     # 규모 「소」일 수 있다. 그때는 문서가 없는 것이 정답이다
    print(f"[session] 이번 세션에 파일 {len(g['other'])}건을 고쳤는데 documents/ 변경이 0건이다.")
    print("  작업 원칙 [27] (3) — 규모가 「중」 이상이면 뒤 문서화가 남아 있다.")
    print("  규모 「소」(한 세션 · 설계 판단 없음)라면 문서를 안 남기는 것이 맞다. 판단만 하면 된다.")


def mode_end(g: dict) -> None:
    """H4 — 세션을 닫을 때 handoff 가 필요한가 (체계 §1.4 (2))."""
    n_doc, n_other, n_ho = len(g["docs"]), len(g["other"]), len(g["handoff"])
    if not (n_doc or n_other or n_ho):
        return                                     # 아무것도 안 고쳤다 — 물을 것이 없다
    print(f"[session] 이번 세션 편집 — 문서 {n_doc}건 · 그 밖 {n_other}건 · handoff {n_ho}건")
    if n_ho:
        print("  handoff 를 이미 썼다. 체계 §1.4 규격(session·status·done/)을 지켰는지만 확인하면 된다.")
        return
    print("  체계 §1.4 (2) — 아래 넷 중 하나라도 해당하면 handoff 를 «프로젝트마다 하나» 쓴다.")
    print("    - 미완료 작업이 남았다        - 막힌 지점·결정 대기가 있다")
    print("    - 미커밋이 남았다             - 다음 세션이 맥락 없이는 못 이어간다")
    print("  하나도 아니면 만들지 않는다 — 빈 문서는 체계를 지키는 것이 아니라 흉내다.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("stop", "end"), required=True)
    args = ap.parse_args()

    raw = "" if sys.stdin.isatty() else sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return 0
    tp = payload.get("transcript_path")
    if not tp:
        return 0

    g = classify(edited_paths(Path(tp)))
    if args.mode == "stop":
        mode_stop(g, payload)
    else:
        mode_end(g)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                          # 🔴 세션 마무리를 어떤 이유로도 막지 않는다
        print(f"[session] 훅이 실패했으나 넘어간다: {e}", file=sys.stderr)
        sys.exit(0)
