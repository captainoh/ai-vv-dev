#!/usr/bin/env python
# 옮겨 옴(2026-11-13 · Q-394): documents/Works/candidate_volume_ruler/count_c2_volume.py — 거기 원본은 그때의 것(박제)으로 둔다. 세는 규칙을 고칠 자리는 여기다.
"""`C2` 후보의 «부피» 를 잰다 — `Project_Task` Q-160 의 근거.

🔴 이 계측기가 존재하는 까닭은 «자가 없었기» 때문이다.
   283차가 부피 상한 **10%** 를 세웠고 293차가 **9.6%** 를 적었는데,
   그 비율을 «어떻게 재는지» 는 어디에도 적히지 않았다.
   2026-08-28 에 같은 저장소를 두 번 재서 **9.8% 와 11.8%** 가 나왔고,
   하나는 상한 안이고 하나는 밖이다. **판정이 뒤집힌다.**

세는 규칙 — 이것이 «박은 자» 다
  (1) 대상은 `documents/{OCD,SyRS,SDD}` 아래의 **모든** `.md` 다.
      🔴 `type` 으로 «거르지 않는다» — 변경이력·용어집도 분모에 든다.
         걸러야 옳아 보이지만, 293차의 수치가 그렇게 재어졌고
         **자를 바꾸면 그때 세운 상한과 견줄 수 없다**(작업 원칙 WP-21).
  (2) 분모는 `live_lines` 의 길이다 — **빈 줄을 뺀다고 하지 않는다.**
      빈 줄은 후보가 될 수 없으므로 빼는 쪽이 뜻이 통하나, 그러면 분모가 **31% 줄어**
      같은 저장소가 9.8% → 11.8% 가 된다.
  (3) 분자는 `candidates(text, layer)["C2"]` 의 크기다.
      층은 경로가 정한다. 사슬이 아닌 파일도 «어느 폴더인가» 로 층을 준다 — (1)의 결과다.

🔴 «맞는 자» 를 고른 것이 아니라 «같은 자» 를 고른 것이다.
   더 나은 정의가 있으면 상한을 함께 다시 세워야 한다. 둘은 짝이다.

사용
  python count_c2_volume.py --root <저장소> [--add 낱말 낱말 …] [--both]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CHAIN_DIRS = ("documents/OCD", "documents/SyRS", "documents/SDD")
CAP = 0.10          # 283차가 세운 상한

# ── 빈자리 census (`--census`) ───────────────────────────────────
# 🔴 «지어낸 목록» 이 아니라 «국어의 때 부사» 다 — 실물이 몇 건인지는 이 census 가 답한다.
#    작업 원칙: 실물이 0이면 넣지 않는다(293차의 「N 대 M」 판정).
#    여기 있다는 것은 «후보로 넣자» 가 아니라 «몇 줄인지 세어 보자» 는 뜻이다.
TIME_WORDS = ("여전히", "아직도", "이미", "벌써", "곧", "앞으로", "당분간",
              "요즘", "오늘", "이번", "방금", "막", "여태", "그동안", "새로", "갓")

# 🔴 한글에는 낱말 경계가 없다 — 「막」이 「가로막」·「막는다」까지 문다.
#    앞 글자가 한글이면 «낱말 속» 으로 보고 버린다. 뒤는 조사가 붙으므로 안 본다.
HANGUL = re.compile(r"[가-힣]")


def _standalone(line: str, word: str) -> int:
    """그 낱말이 «낱말로» 선 횟수. 앞 글자가 한글이면 속에 든 것으로 본다."""
    hit = 0
    start = 0
    while True:
        i = line.find(word, start)
        if i < 0:
            return hit
        if i == 0 or not HANGUL.match(line[i - 1]):
            hit += 1
        start = i + 1


def _imports(root: Path):
    sys.path.insert(0, str(root / "scripts"))
    from check_surface import resolve_layer            # noqa: E402
    from surface_candidates import candidates, live_lines  # noqa: E402
    return resolve_layer, candidates, live_lines


def _layer(rel: str, resolve, root: Path) -> str:
    """사슬이 아닌 파일도 폭을 갖는다 — 폴더가 층을 준다(세는 규칙 (1))."""
    return resolve(rel, root) or (
        "SDD" if "/SDD/" in rel else "SyRS" if "/SyRS/" in rel else "OCD")


def measure(root: Path, drop_blank: bool = False, add: tuple[str, ...] = ()) -> dict:
    resolve, candidates, live_lines = _imports(root)
    den = num = files = 0
    extra = 0
    for d in CHAIN_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            t = p.read_text(encoding="utf-8", errors="replace")
            lines = live_lines(t)
            cand = candidates(t, _layer(rel, resolve, root)).get("C2", [])  # 후보가 없으면 키가 없다(빈 항목은 빠진다)
            files += 1
            den += sum(1 for _, l in lines if l.strip()) if drop_blank else len(lines)
            num += len(cand)
            if add:
                for n, l in lines:
                    if n in cand or not l.strip():
                        continue
                    if any(w in l for w in add):
                        extra += 1
    return {"files": files, "den": den, "num": num, "extra": extra}


def show(label: str, m: dict, add: tuple[str, ...]) -> None:
    den, num = m["den"], m["num"]
    print(f"{label}")
    print(f"  파일 {m['files']} · 분모 {den} · C2 후보 {num} ({num * 100 / den:.2f}%)")
    print(f"  상한 {CAP:.0%} 까지 여유 — {int(den * CAP) - num}줄")
    if add:
        tot = num + m["extra"]
        ok = "안" if tot <= den * CAP else "밖"
        print(f"  {'·'.join(add)} 을 더하면 +{m['extra']} → {tot * 100 / den:.2f}%  (상한 {ok})")


def census(root: Path) -> dict:
    """후보가 «아닌» 줄에서 때 부사를 센다 — 정규식의 빈자리 후보군.

    🔴 이것은 «넣자» 가 아니라 «몇 줄인가» 다. 넣을지는 부피와 실물이 정한다.
    """
    resolve, candidates, live_lines = _imports(root)
    hit = {w: 0 for w in TIME_WORDS}
    sample: dict[str, list] = {w: [] for w in TIME_WORDS}
    for d in CHAIN_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            t = p.read_text(encoding="utf-8", errors="replace")
            cand = candidates(t, _layer(rel, resolve, root)).get("C2", [])  # 후보가 없으면 키가 없다(빈 항목은 빠진다)
            for n, l in live_lines(t):
                if n in cand or not l.strip():
                    continue
                for w in TIME_WORDS:
                    if _standalone(l, w):
                        hit[w] += 1
                        if len(sample[w]) < 3:
                            sample[w].append(f"{Path(rel).name}:{n} {l.strip()[:72]}")
    return {"hit": hit, "sample": sample}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--add", nargs="*", default=[], help="더해 볼 낱말")
    ap.add_argument("--both", action="store_true",
                    help="빈 줄을 뺀 «다른 자» 도 함께 보인다 — 견주기 위한 것이다")
    ap.add_argument("--census", action="store_true",
                    help="후보가 «아닌» 줄에서 때 부사를 전수로 센다")
    a = ap.parse_args()
    root = a.root.resolve()
    add = tuple(a.add)

    show("[박은 자] 빈 줄을 «분모에 넣는다» — 293차와 같은 자", measure(root, False, add), add)
    if a.both:
        print()
        show("[다른 자] 빈 줄을 «뺀다» — 뜻은 통하나 상한과 짝이 아니다",
             measure(root, True, add), add)
        print()
        print("🔴 둘이 2%p 넘게 갈린다 — 상한을 어느 자로 세웠는지가 판정을 가른다.")

    if a.census:
        m = measure(root, False)
        c = census(root)
        print()
        print("[census] 후보가 «아닌» 줄의 때 부사 — 전수")
        for w, n in sorted(c["hit"].items(), key=lambda x: -x[1]):
            if not n:
                continue
            after = (m["num"] + n) * 100 / m["den"]
            mark = "안" if m["num"] + n <= m["den"] * CAP else "밖"
            print(f"  {n:>4}줄  {w:<5} → 넣으면 {after:.2f}% (상한 {mark})")
            for s in c["sample"][w]:
                print(f"          {s}")
        zero = [w for w, n in c["hit"].items() if not n]
        if zero:
            print(f"  실물 0 — 넣지 않는다: {' · '.join(zero)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
