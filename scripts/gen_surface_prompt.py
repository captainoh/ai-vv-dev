#!/usr/bin/env python
"""표면 검토 프롬프트 생성기 — `SKILL.md` 에서 뽑아 만든다.

설계: `SDD` §1(범주 `D`) · §3.11 — `documents/SDD/rule_monitoring/`

왜 생성기인가
  규칙의 정본은 `SKILL.md` 다([ADR-0021] §3). 프롬프트에 규칙을 손으로 옮겨 적으면
  사본이 되어 갈라진다. 기계가 매번 다시 뽑으면 낡을 몸이 없다(체계 §4.5).

  🔴 skill 을 «부르는» 방식은 기각됐다 — 통제 비교에서 3/3 → 1/3 이었다([ADR-0021] §3).
     불러 놓고도 그 기준으로 판정하지 않는다. 그래서 «뽑아서 넣는다».

무엇을 읽나
  `skills/doc-{ocd,syrs,sdd}/SKILL.md` 의 「사람만 잡는 자리」 목록에서
  `<!--surface:ID|갈래|범위-->` 가 붙은 항목을 거둔다.
  **`갈래` 가 `표면` 인 것만** 넣는다 — 행위·외부는 문서만 봐서는 답할 수 없다.

  🔴 표시가 없는 항목은 «조용히 빠진다». 새 항목을 더할 때 표시를 함께 붙인다.

가드가 필수다
  없이 돌리면 검토자가 작업공간 규약(작업 원칙 WP-3.3·WP-3.6)을 따라
  계획서를 먼저 쓰려 한다 — 실측에서 **6회 중 4회가 그 자리에서 멈췄다**([ADR-0021] §2.4).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LAYER_SKILL = {"OCD": "doc-ocd", "SyRS": "doc-syrs", "SDD": "doc-sdd"}
MARK = re.compile(r"<!--surface:([^|]+)\|([^|]+)\|([^>]*?)-->")

GUARD = """## 이 작업에만 적용되는 우선 규칙

파일을 만들거나 고치지 않는다. 계획서·진척서·태스크 문서를 쓰지 않는다.
작업공간의 문서 작성 규약은 이 작업에 적용되지 않는다 — 읽고 판정만 한다.
파일 읽기 말고 다른 도구를 부르지 않는다 — 셸 명령·검색 도구는 쓰지 않는다.
헤드리스로 도는 자리라 권한을 물을 수 없고, 물으면 그 자리에서 죽는다.
출력은 아래 형식의 텍스트 하나뿐이다.
"""

FORMAT = """## 출력 형식 — 이 형식만 출력한다

항목을 하나도 빠뜨리지 않는다.

ITEM  <ID>
JUDGE Yes|No           (Yes = 어긋난 곳이 있다)
LINES L<번호>, L<번호>   (Yes 면 반드시 적는다. No 면 -)
WHY   <한 줄>

## 지켜야 할 것
- LINES 의 줄 번호는 실제로 그 파일에 있는 줄이어야 한다. 지어내지 않는다.
- 근거가 여럿이면 최대 3개를 적되 **「이번에 바뀐 자리」에 속한 줄을 «먼저»** 고른다.
  그런 줄이 없거나 모자라면 **파일에서 먼저 나오는 순서로** 채운다.
  많이 적는 것이 아니라 «대표» 를 고르는 것이다 — 순서를 정해 두면 두 번 돌려도 같은 줄이 나온다.
- 최종 출력 텍스트가 그대로 결과값이다. 인사말이나 요약을 붙이지 않는다.
"""


def surface_items(skill_path: Path) -> list[tuple[str, str, str]]:
    """(ID, 범위, 물음) — 갈래가 `표면` 인 것만."""
    lines = skill_path.read_text(encoding="utf-8").splitlines()
    starts = [k for k, l in enumerate(lines) if l.strip().startswith("**사람만 잡는 자리")]
    if not starts:
        return []
    out: list[tuple[str, str, str]] = []
    for line in lines[max(starts):]:
        if re.match(r"^#{1,4}\s", line) or line.startswith("---"):
            break
        if not line.strip().startswith("- [ ]"):
            continue
        m = MARK.search(line)
        if not m or m.group(2).strip() != "표면":
            continue
        text = MARK.sub("", line).strip()[6:].strip()
        text = re.sub(r"[*🔴«»]", "", text).strip()
        out.append((m.group(1).strip(), m.group(3).strip(), text))
    return out


def build(root: Path, layer: str, target: Path) -> str:
    skill = root / "skills" / LAYER_SKILL[layer] / "SKILL.md"
    items = surface_items(skill)
    seen: set[str] = set()
    uniq = [(i, s, t) for i, s, t in items if not (i in seen or seen.add(i))]

    head = [GUARD, f"문서 하나를 읽고 «문장 표면» 항목을 판정한다.",
            "문서 내용의 참·거짓은 판정하지 않는다.", "",
            f"대상 파일: {target}", "이 파일을 처음부터 끝까지 읽어라. 줄 번호가 필요하다.", "",
            "## 판정 대상에서 빼는 것", "- frontmatter (파일 맨 앞 --- 사이)",
            "- 코드 펜스 안", "- 「변경이력」 절 — 거기 날짜는 그때의 사실이라 위반이 아니다", "",
            "## 항목", "",
            "아래 물음은 「제대로 했나」 꼴로 적혀 있다.",
            "🔴 **어긋난 곳이 있으면 `Yes`**, 없으면 `No` 다 — 물음의 낱말이 아니라 «어긋남» 을 답한다.", ""]
    for ident, scope, text in uniq:
        head.append(f"{ident}  ({scope} 범위)  {text}")
    head += ["", FORMAT]
    return "\n".join(head)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--layer", required=True, choices=sorted(LAYER_SKILL))
    ap.add_argument("--target", required=True, help="검토할 문서 경로")
    a = ap.parse_args()
    print(build(a.root, a.layer, a.target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
