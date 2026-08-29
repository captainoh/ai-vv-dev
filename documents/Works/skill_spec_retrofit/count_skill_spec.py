#!/usr/bin/env python
"""`skills/` 의 본문 규격 셋을 센다 — `Project_Task` Q-80 의 근거.

🔴 이 계측기가 존재하는 까닭은 «자가 없었기» 때문이다.
   2026-08-14 실측(`Analysis/skill_layer_survey.md`)이 배너 **3 / 10** · 용어표 **7 / 10**
   을 적었는데 **어떻게 셌는지**를 안 남겼다. 그 커밋의 트리를 꺼내 아래 자로 다시 세면
   **5 와 6** 이다. 용어표의 차이는 `pandoc-slide-optimizer` 를 🟢 로 적은 **오기**로 확정되고,
   배너의 차이는 **원인을 못 짚는다** — 어떤 문구를 배너로 셌는지 알 수 없다.

세는 규칙 — 이것이 «박은 자» 다
  (1) 대상은 `skills/*/SKILL.md` 전부다. **`pilot-hello` 도 센다** —
      영구 면제는 «판정» 이지 «측정» 이 아니다(ADR-0010). 분모에서 빼는 것은 읽는 쪽이 한다.
  (2) **배너** — 문서 앞 `HEAD` 행 안에서 「규칙 전문은」·「규칙(의) 정본은」·
      「단일 출처」·「SoT」 중 하나를 담은 줄.
      🔴 **낱말 넷을 다 세는 근거는 실측이다** — 한둘만 세면 `wiki-compile` 의
         「설계 단일 출처(SoT)」를 놓친다. 첫 판이 실제로 놓쳤다.
      🔴 «인용 블록인가» 는 안 본다 — 표기가 갈려 셀 수 없다.
  (3) **용어표** — 본문 어디든 `용어 요약표` 또는 `용어/단어 요약표` 표제.
  (4) **version** — frontmatter 의 `version:` 값 그대로.
  (5) **밖 정본** — 본문이 이 저장소 «밖» 이나 `documents/` 를 규칙 근거로 가리키나.
      배너의 «적용 대상» 을 가르는 재료다. 🔴 **판정이 아니라 재료다** — 사람이 가른다.

🔴 «맞는 자» 가 아니라 «셀 수 있는 자» 다. 바꾸려면 옛 수치와 견줄 수 없음을 함께 적는다.

사용
  python count_skill_spec.py --root <저장소> [--rev <커밋>] [--only <스킬>]
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

HEAD = 40          # 배너를 찾는 범위 — 머리글 바로 아래다

# 🔴 «문구» 로 세면 거짓 음성이 난다 (2026-08-28 실측) — `wiki-compile` 은
#    「설계 단일 출처(SoT)」로 적어 첫 판이 놓쳤다. 표기가 넷으로 갈려 있다.
BANNER = re.compile(r"규칙 전문은|규칙의?\s*정본은|단일 출처|SoT")
# 🔴 영어 스킬도 대상이다 (2026-08-29) — `pandoc-slide-optimizer` 는 `## Glossary` 로
#    적는데 한글 문구만 세면 «없는 것» 이 된다. 규격이 요구하는 것은 «표가 있는가» 이지
#    «한국어로 적었는가» 가 아니다.
GLOSS = re.compile(r"용어\s*/?\s*단어?\s*요약표|용어 요약표|^#{1,6}\s*Glossary\b", re.M)

# 🔴 본문의 「언제 부르나」 — `description` 이 아니라 «본문» 을 센다 (2026-08-29).
#    규격(SDD §1.1)이 「본문이 갖출 것 셋」으로 적었고, 이 열이 없어 8/15 인 것을
#    손으로 알았다. `description` 은 부르기 «전», 본문은 부른 «뒤» 에 읽힌다.
#    🔴 절 제목만 본다 — 본문 산문이 그 낱말을 설명해도 세지 않는다.
WHEN = re.compile(r"^#{1,6}\s*(?:[0-9.]+\s*)?"
                  r"(?:언제 부르나|언제 쓰나|When to [Uu]se|When to [Cc]all)", re.M)
VERSION = re.compile(r"^version:\s*(\S+)", re.M)
OUTSIDE = re.compile(r"documents/documentation_system|Dev_Wiki|documents/Decisions")


def _skills(root: Path, rev: str | None) -> list[tuple[str, str]]:
    """(이름, 본문). `--rev` 를 주면 그때의 판을 git 에서 꺼낸다."""
    if rev:
        names = subprocess.run(
            ["git", "-C", str(root), "ls-tree", "-r", "--name-only", rev, "skills/"],
            capture_output=True, text=True).stdout.split()
        out = []
        for f in sorted(n for n in names if n.endswith("/SKILL.md")):
            b = subprocess.run(["git", "-C", str(root), "show", f"{rev}:{f}"],
                               capture_output=True).stdout.decode("utf-8", "replace")
            out.append((f.split("/")[1], b))
        return out
    return [(p.name, (p / "SKILL.md").read_text(encoding="utf-8", errors="replace"))
            for p in sorted((root / "skills").iterdir()) if (p / "SKILL.md").is_file()]


def measure(root: Path, rev: str | None = None, only: str | None = None) -> list[dict]:
    rows = []
    for name, text in _skills(root, rev):
        if only and name != only:
            continue
        head = "\n".join(text.splitlines()[:HEAD])
        m = VERSION.search(text)
        rows.append({
            "name": name,
            "banner": bool(BANNER.search(head)),
            "gloss": bool(GLOSS.search(text)),
            "when": bool(WHEN.search(text)),
            "version": m.group(1) if m else "—",
            "outside": bool(OUTSIDE.search(text)),
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--rev", help="그때의 판으로 센다 — 옛 수치를 되짚을 때")
    ap.add_argument("--only", help="스킬 하나만")
    a = ap.parse_args()
    rows = measure(a.root.resolve(), a.rev, a.only)

    print(f"{'스킬':<26}{'배너':<6}{'용어표':<7}{'언제':<6}{'밖 정본':<8}version")
    for r in rows:
        print(f"{r['name']:<26}{'O' if r['banner'] else '·':<6}"
              f"{'O' if r['gloss'] else '·':<7}{'O' if r['when'] else '·':<6}"
              f"{'O' if r['outside'] else '·':<8}{r['version']}")
    n = len(rows)
    b = sum(r["banner"] for r in rows)
    g = sum(r["gloss"] for r in rows)
    w = sum(r["when"] for r in rows)
    o = sum(r["outside"] for r in rows)
    v = sum(r["version"] == "0.1.0" for r in rows)
    print()
    print(f"분모 {n}(전수) · 배너 {b} · 용어표 {g} · 언제 {w} · "
          f"밖 정본 {o} · version 0.1.0 {v}")
    print("🔴 «영구 면제» 는 여기서 안 뺀다 — 판정이지 측정이 아니다(ADR-0010).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
