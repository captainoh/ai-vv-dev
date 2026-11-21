#!/usr/bin/env python
# 옮겨 옴(2026-11-13 · Q-394): documents/Works/surface_c2_target/count_c2_target.py — 거기 원본은 그때의 것(박제)으로 둔다. 세는 규칙을 고칠 자리는 여기다.
"""표면 항목 `C2` 가 «무엇을» 짚는지 센다 — `Project_Task` Q-159 의 근거.

세는 규칙
  (1) 자료는 `.surface_answers.jsonl`(작업공간) 의 «요약층 좌표» 다.
      원문층이 아니라 요약층을 쓴다 — 원문은 `bad` 회차에만 있어 표본이 더 좁다.
  (2) `C2` 가 «울었다» 는 것은 등급이 「통과」가 아니거나, 통과인데 답이 `Yes` 인 것이다.
      `check_surface.run_one` 이 화면에 찍는 조건과 «같게» 맞춘다 — 사본을 두면 갈린다.
  (3) 좌표가 가리키는 줄을 «그때의 본문» 에서 꺼내 넷으로 가른다.
      제목이냐 본문이냐 × 날짜가 있느냐 없느냐.

🔴 «그때의 본문» 은 git 에서 되살린다.
  로그의 `digest` 는 판정 대상 본문의 sha1 앞 12자다(`keep_answer`).
  그 파일의 커밋을 훑어 지문이 맞는 판을 찾는다. 지금 본문으로 재면 줄이 밀려 틀린다.
  🔴 되살리지 못하는 판이 있다 — 커밋되지 않은 채 지나간 편집이다. «분모에서 뺀다».

🔴 표본에 «편향» 이 둘 있다 — 반드시 함께 읽는다.
  (1) `keep_answer` 는 지적이 «있는» 회차만 남긴다. 아무것도 안 문 회차는 기록이 없어
      「몇 회차 중 몇 번 울었나」의 **분모가 이 자료에는 없다**. 분모는 전수 회차의
      stdout 이 갖는다 — 이 계측기는 «울었을 때 무엇을 짚나» 만 답한다.
  (2) 검토자는 근거를 «최대 3개» 고른다(`gen_surface_prompt.FORMAT`).
      그러므로 이 분류는 「위반 전체」가 아니라 「대표로 뽑힌 것」의 분포다.
      사람이 화면에서 보는 것도 그 대표뿐이라 판정에는 이쪽이 맞다.

분모는 «stdout» 에만 있다
  `--rounds` 는 전수 회차의 화면 출력을 읽어 「몇 회차 중 몇 번 울었나」를 센다.
  `run_one` 은 지적을 «먼저» 찍고 그 문서의 요약 줄로 닫으므로, 요약 줄까지 모은
  항목이 그 문서의 지적이다. **안 찍힌 항목은 「아니오」다** — 로그에는 남지 않는 갈래다.

같이 세는 것 — 사슬 문서의 «모집단»
  검토자가 편향됐는지 보려면 원래 비율을 알아야 한다.
  `--corpus` 는 지금 사슬 문서에서 제목·날짜 줄과 본문·날짜 줄을 센다.

사용
  python count_c2_target.py --log <answers.jsonl> --root <저장소> [--item C2] [--corpus]
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))   # scripts/ — 표시 언어 사전
import display_language as DL  # noqa: E402

CHAIN_DIRS = ("documents/OCD", "documents/SyRS", "documents/SDD")
DATE = re.compile(r"20\d\d-\d\d-\d\d")
HEAD = re.compile(r"^#{1,6}\s")
LINE = re.compile(r"L(\d+)")


def fired(v: dict) -> bool:
    """화면에 뜨는 조건 — `run_one` 의 `bad + yes` 와 같다."""
    return v["grade"] != "통과" or v.get("why", "").strip().startswith("Yes")


def kind(line: str) -> str:
    """자리(제목·본문) × 날짜 — 대기열 `Q-159` 가 물은 그대로 가른다."""
    if HEAD.match(line):
        return "제목·날짜" if DATE.search(line) else "제목·날짜없음"
    return "본문·날짜" if DATE.search(line) else "본문·날짜없음"


def rule_kind(line: str) -> str:
    """규약을 지켰나로 가른다 — 「언제인지를 밝혔나」.

    🔴 `kind` 와 «축이 다르다». 저쪽은 대기열 항목이 물은 것을 그대로 재고,
       이쪽은 **고칠 수 있는 지적인가** 를 잰다. 둘을 합치면 어느 쪽도 못 읽는다.
    낱말 자료는 `surface_candidates` 에서 빌린다 — 사본을 두면 후보와 분류가 갈린다.
    """
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
    from surface_candidates import TIME, MEASURE_NUM, FRACTION
    if DATE.search(line):
        return "날짜 있음 — 스냅샷"
    if TIME.search(line):
        return "날짜 없음 · 시점 낱말"
    if MEASURE_NUM.search(line) or FRACTION.search(line):
        return "날짜 없음 · 수치"
    return "날짜 없음 · 그 밖"


def revisions(root: Path, rel: str) -> list[str]:
    r = subprocess.run(["git", "-C", str(root), "log", "--format=%H", "--", rel],
                       capture_output=True, text=True)
    return r.stdout.split()


def restore(root: Path, rel: str, want: set[str]) -> dict[str, list[str]]:
    """지문 → 그때의 줄 목록. 못 찾은 지문은 담기지 않는다."""
    out: dict[str, list[str]] = {}
    for rev in revisions(root, rel):
        if len(out) == len(want):
            break
        b = subprocess.run(["git", "-C", str(root), "show", f"{rev}:{rel}"],
                           capture_output=True).stdout.decode("utf-8", "replace")
        h = hashlib.sha1(b.encode("utf-8")).hexdigest()[:12]
        if h in want and h not in out:
            out[h] = b.splitlines()
    cur = (root / rel)
    if cur.is_file():
        b = cur.read_text(encoding="utf-8", errors="replace")
        h = hashlib.sha1(b.encode("utf-8")).hexdigest()[:12]
        if h in want:
            out.setdefault(h, b.splitlines())
    return out


# 🔴 회차 줄은 언어와 무관한 표지로 읽는다 — 문장은 표시 언어를 따라 바뀐다([DD-RM-89]<!--r100471352443--> «다시 찾는 표지»).
#    표지 꼴은 `check_surface.ROUND_TAG` 가 정본이다 · 표지를 달기 전의 기록(옛 한국어 줄)은 `SUMMARY` 로 읽는다.
ROUND = re.compile(r"\[check_surface:round doc=(\S+) asked=(\d+) findings=(\d+)\]")
SUMMARY = re.compile(r"^\[표면\]\s+(\S+?)(?:\s+→\s+(\S+))?\s+—\s+물음\s+(\d+)\s+·\s+지적\s+(\d+)")
FINDING = re.compile(r"^\s+\[[^\]]+\]\s+([A-Z]\d)")


def rounds(paths: list[Path], item: str) -> tuple[collections.Counter, list]:
    """전수 회차의 stdout → (문서별 «울었다» 횟수, 회차 목록).

    🔴 «분모» 를 여기서만 얻는다 — 로그는 지적이 있는 회차만 담는다.
    """
    fire = collections.Counter()
    seen = collections.Counter()
    rows = []
    for path in paths:
        held: list[str] = []
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            f = FINDING.match(line)
            if f:
                held.append(f.group(1))
                continue
            t = ROUND.search(line)
            m = None if t else SUMMARY.match(line)
            if not t and not m:
                continue
            doc = t.group(1) if t else (m.group(2) or m.group(1))
            n_asked = int(t.group(2) if t else m.group(3))
            seen[doc] += 1
            hit = item in held
            fire[doc] += hit
            rows.append((path.name, doc, "Yes" if hit else "No", n_asked))
            held = []
    return fire, rows, seen


def corpus(root: Path) -> collections.Counter:
    """지금 사슬 문서의 모집단 — 검토자가 «읽는» 자리만."""
    import sys
    sys.path.insert(0, str(root / "scripts"))
    from check_surface import resolve_layer, resolve_document

    seen: dict[str, str] = {}
    for d in CHAIN_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            if resolve_layer(rel, root):
                seen.setdefault(resolve_document(root, rel), rel)
    c = collections.Counter()
    for doc in seen:
        for line in (root / doc).read_text(encoding="utf-8", errors="replace").splitlines():
            if not line.strip():
                continue
            c[kind(line)] += 1
    c["판정 대상"] = len(seen)
    return c


def main() -> int:
    DL.bind_from_argv()  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("measure.count_c2_target.help.description"))
    ap.add_argument("--log", required=True, type=Path)
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--item", default="C2")
    ap.add_argument("--corpus", action="store_true")
    ap.add_argument("--upto", type=int, default=0,
                    help=DL.t("measure.count_c2_target.help.upto"))
    ap.add_argument("--rounds", nargs="*", type=Path, default=[],
                    help=DL.t("measure.count_c2_target.help.rounds"))
    a = ap.parse_args()
    root = a.root.resolve()
    DL.bind(root)

    raw = [l for l in a.log.read_text(encoding="utf-8").splitlines() if l.strip()]
    # 🔴 로그는 «자란다» — 박제의 수치를 되재려면 그때의 줄 수로 잘라야 한다.
    #    `LOG_MAX` 회전이 돌기 전까지만 성립한다(그 뒤에는 앞줄이 사라진다).
    rows = [json.loads(l) for l in (raw[:a.upto] if a.upto else raw)]
    # 🔴 옛 형태(`doc` 키·지문 없음)는 «되살릴 수 없다» — 분모에서 뺀다
    old = [r for r in rows if "judged" not in r or not r.get("digest")]
    rows = [r for r in rows if "judged" in r and r.get("digest")]

    want: dict[str, set[str]] = collections.defaultdict(set)
    for r in rows:
        want[r["judged"]].add(r["digest"])
    text = {(d, h): ls for d, hs in want.items() for h, ls in restore(root, d, hs).items()}

    seen_doc = collections.Counter(r["judged"] for r in rows)
    fire = collections.Counter()
    kinds = collections.Counter()
    rules = collections.Counter()
    samples = collections.defaultdict(list)
    nocoord = lost = 0
    for r in rows:
        for v in r["verdict"]:
            if v["item"] != a.item or not fired(v):
                continue
            fire[r["judged"]] += 1
            nums = [int(x) for x in LINE.findall(v.get("lines", ""))]
            if not nums:
                nocoord += 1
                continue
            ls = text.get((r["judged"], r["digest"]))
            if ls is None:
                lost += 1
                continue
            for n in nums:
                s = ls[n - 1] if 0 < n <= len(ls) else "<범위 밖>"
                kinds[kind(s)] += 1
                rules[rule_kind(s)] += 1
                samples[kind(s)].append((r["judged"], n, s.strip()[:78]))
                samples[rule_kind(s)].append((r["judged"], n, s.strip()[:78]))

    print(DL.t("measure.tg_data", rounds=len(rows), old=len(old), docs=len(seen_doc)))
    print(DL.t("measure.tg_restore", restored=len(text), wanted=sum(len(v) for v in want.values())))
    print()
    print(DL.t("measure.tg_fired", item=a.item))
    for d, n in seen_doc.most_common():
        print(f"  {fire.get(d, 0):>3} / {n:<3}  {d}")
    print(DL.t("measure.tg_total", fired=f"{sum(fire.values()):>3}", count=f"{len(rows):<3}"))
    print()
    tot = sum(kinds.values())
    print(DL.t("measure.tg_coords", total=tot, nocoord=nocoord, lost=lost))
    for k, v in kinds.most_common():
        print(f"  {v:>4} ({v * 100 / tot:5.1f}%)  {k}")
    print()
    for k in ("제목·날짜", "제목·날짜없음"):
        print(f"## {k} — {kinds[k]}")
        for d, n, s in dict.fromkeys(samples[k]):
            print(f"  {Path(d).name}:{n}  {s}")

    print()
    print(DL.t("measure.tg_rules", total=sum(rules.values())))
    for k, v in rules.most_common():
        print(f"  {v:>4} ({v * 100 / tot:5.1f}%)  {k}")

    if a.rounds:
        fire, rows, seen = rounds(a.rounds, a.item)
        print()
        print(DL.t("measure.tg_rounds", item=a.item))
        for doc, n in seen.most_common():
            print(f"  {fire[doc]:>3} / {n:<3}  {Path(doc).name}")
        print(DL.t("measure.tg_total", fired=f"{sum(fire.values()):>3}", count=f"{sum(seen.values()):<3}"))
        no = [r for r in rows if r[2] == "No"]
        print(DL.t("measure.tg_no_list", count=len(no), list=", ".join(f"{r[0]}:{Path(r[1]).name}" for r in no))
              if no else DL.t("measure.tg_no", count=0))

    if a.corpus:
        c = corpus(root)
        print()
        print(DL.t("measure.tg_corpus", docs=c["판정 대상"]))
        for k in ("제목·날짜", "제목·날짜없음", "본문·날짜", "본문·날짜없음"):
            print(f"  {c[k]:>6}  {k}")
        dated = c["제목·날짜"] + c["본문·날짜"]
        if dated:
            print(DL.t("measure.tg_title_share", pct=f"{c['제목·날짜'] * 100 / dated:.1f}"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
