#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""과거 대화 기록에 «지금의» hook 로직을 돌려 발화율을 잰다 ([SDD_RM §3.2]<!--r198367223677--> 「래칫」).

  python scripts/replay_hook.py --transcripts <대화기록_디렉터리>

왜 필요한가 — [SDD_RM §3.2]<!--r198367223677--> 가 *"발화율은 사람이 기록을 열어 재고 그 결과로 2단을 검토한다"*
고 정했는데 «재는 길» 이 없었다. 사다리를 오르내릴 때마다 필요하므로 일회성으로 두지 않는다.

무엇을 재나 — H3(--mode stop)의 «발화 여부» 다. 한 사용자 발언 구간을 Stop 1회로 본다.
  🔴 되먹임(exit 2) 뒤의 재진입은 세지 않는다 — stop_hook_active 가 그 자리를 막으므로
     한 구간에 한 번만 말한다. 근사가 아니라 설계와 같은 셈이다([SDD_RM §3.4]<!--r656240867854--> 「반복」).

🔴 판정 로직을 «옮겨 적지 않는다» — hooks/session_close_notice.py 에서 import 한다.
   베끼면 hook 을 고칠 때 이 도구가 조용히 갈라져, 재는 것이 실물과 달라진다.
   여기 있는 것은 «턴 단위로 자르는» 루프뿐이며 그것이 재생 고유의 일이다.

🔴 경로를 하드코딩하지 않는다 — --transcripts 로 받는다.
   Claude Code 는 작업공간마다 다른 폴더에 기록을 쌓고, 그 위치는 장치마다 다르다.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import display_language as DL  # noqa: E402 — 표시 언어는 지금 폴더로 고른다(--root 가 없다)

from session_close_notice import (            # noqa: E402 — 위 경로 주입 뒤에야 보인다
    EDIT_TOOLS,
    IGNORE_PARTS,
    MAX_BYTES,
    MIN_NONDOC_EDITS,
    classify,
    is_real_user_turn,
    missing_upfront_doc,
)


def replay_one(transcript: Path, min_edits: int = MIN_NONDOC_EDITS) -> dict:
    """한 세션을 «사용자 발언 구간» 으로 잘라 각 구간의 H3 발화를 판정한다.

    min_edits 를 바꿔 부르면 «문턱을 달리했을 때» 의 발화율을 잴 수 있다.
    🔴 코드의 상수를 고치지 않는다 — 재는 것과 도는 것을 섞지 않는다.
    """
    if not transcript.is_file():
        return {"skipped": DL.t("replay_hook.no_file")}
    if transcript.stat().st_size > MAX_BYTES:
        return {"skipped": DL.t("replay_hook.too_large", size=f"{transcript.stat().st_size / 1024 / 1024:.0f}")}

    turns, fired, peak = 0, 0, 0
    cur: list[str] = []                        # 이 구간의 편집
    allp: list[str] = []                       # 세션 전체 — 순서 판정용
    started = False                            # 첫 «진짜» 사용자 발언을 만났나

    def close_turn() -> None:
        """구간 하나를 마감한다 — Stop 이 한 번 도는 자리다."""
        nonlocal turns, fired, peak
        if not started:
            return                             # 첫 발언 앞은 세션 초기화라 턴이 아니다
        turns += 1
        n = len(classify(cur)["other"])
        peak = max(peak, n)
        if n >= min_edits:
            fired += 1

    with transcript.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"tool_use"' not in line and '"user"' not in line:
                continue
            try:
                d = json.loads(line)
            except Exception:
                continue
            t = d.get("type")
            if t == "user":
                if is_real_user_turn(d):
                    close_turn()
                    cur = []
                    started = True
                continue
            if t != "assistant":
                continue
            for b in d.get("message", {}).get("content", []):
                if not isinstance(b, dict) or b.get("type") != "tool_use":
                    continue
                if b.get("name") not in EDIT_TOOLS:
                    continue
                fp = (b.get("input") or {}).get("file_path")
                if fp:
                    p = str(fp).replace("\\", "/")
                    cur.append(p)
                    allp.append(p)
    close_turn()                               # 파일 끝 — 마지막 구간

    g = classify(allp)
    return {
        "turns": turns,
        "fired": fired,
        "peak": peak,                          # 한 구간의 최대 «문서 아닌» 편집 수
        "edits": len(g["docs"]) + len(g["other"]),
        "nondoc": len(g["other"]),
        "missing_upfront": missing_upfront_doc(allp),
        "has_edit": bool(allp),
    }


def sweep(files: list[Path], thresholds: list[int]) -> int:
    """문턱을 바꿔 가며 발화율을 잰다 — 값을 «고르는» 근거를 만든다.

    🔴 이 표가 값을 정해 주지는 않는다. *"몇 %가 견딜 만한가"* 는 사람이 정한다.
       기계가 주는 것은 «그 값에서 얼마나 말하는가» 뿐이다.
    """
    print(DL.t("replay_hook.sweep_title", count=len(files)))
    print(DL.t("replay_hook.sweep_header"))
    print("  " + "-" * 54)
    for th in sorted(thresholds):
        turns = fired = sess = 0
        worst = 0.0
        n = 0
        for f in files:
            r = replay_one(f, min_edits=th)
            if r.get("skipped"):
                continue
            n += 1
            turns += r["turns"]
            fired += r["fired"]
            if r["fired"]:
                sess += 1
            if r["turns"]:
                worst = max(worst, r["fired"] / r["turns"] * 100)
        rate = fired / turns * 100 if turns else 0
        print(f"  {th:>3}   {fired:>6} / {turns:<8}  {rate:>5.1f}%   {sess:>3} / {n:<4}   {worst:>5.1f}%")
    print()
    return 0


def main() -> int:
    DL.bind_from_argv(flags=())  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("replay_hook.help.description"))
    ap.add_argument("--transcripts", required=True, help=DL.t("replay_hook.help.transcripts"))
    ap.add_argument("--limit", type=int, default=0, help=DL.t("replay_hook.help.limit"))
    ap.add_argument("--verbose", action="store_true", help=DL.t("replay_hook.help.verbose"))
    ap.add_argument("--sweep", nargs="*", type=int, metavar=DL.t("replay_hook.help.metavar_threshold"),
                    help=DL.t("replay_hook.help.sweep"))
    args = ap.parse_args()

    root = Path(args.transcripts)
    if not root.is_dir():
        print(DL.t("replay_hook.no_dir", root=root), file=sys.stderr)
        return 2

    files = sorted(root.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)
    if args.limit:
        files = files[: args.limit]
    if not files:
        print(DL.t("replay_hook.no_jsonl", root=root), file=sys.stderr)
        return 2

    if args.sweep is not None:
        return sweep(files, args.sweep or [1, 2, 3, 4, 5])

    tot_turns = tot_fired = tot_skip = 0
    sess_fired = sess_order = sess_edit = 0
    rows = []
    for f in files:
        r = replay_one(f)
        if r.get("skipped"):
            tot_skip += 1
            if args.verbose:
                print(DL.t("replay_hook.skipped", session=f.name[:8], why=r["skipped"]))
            continue
        tot_turns += r["turns"]
        tot_fired += r["fired"]
        if r["fired"]:
            sess_fired += 1
        if r["has_edit"]:
            sess_edit += 1
            if r["missing_upfront"]:
                sess_order += 1
        rows.append((f, r))

    if args.verbose:
        for f, r in rows:
            if not r["has_edit"]:
                continue
            mark = DL.t("replay_hook.no_upfront_mark") if r["missing_upfront"] else "         "
            print(DL.t("replay_hook.session_row", session=f.name[:8], turns=f"{r['turns']:>3}",
                       fired=f"{r['fired']:>2}", edits=f"{r['edits']:>4}", nondoc=f"{r['nondoc']:>3}",
                       peak=f"{r['peak']:>3}", mark=mark))

    n = len(rows)
    rate = f"{(tot_fired / tot_turns * 100 if tot_turns else 0):.1f}"
    print(DL.t("replay_hook.summary_title", count=n, skipped=tot_skip, threshold=MIN_NONDOC_EDITS))
    print(DL.t("replay_hook.summary_turns", turns=f"{tot_turns:>6}"))
    print(DL.t("replay_hook.summary_fired", fired=f"{tot_fired:>6}", rate=rate))
    print(DL.t("replay_hook.summary_sessions", sessions=f"{sess_fired:>6}", count=n))
    print(DL.t("replay_hook.summary_order", order=f"{sess_order:>6}", edit=sess_edit))
    print(DL.t("replay_hook.blind_spot", ignored=len(IGNORE_PARTS)))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
