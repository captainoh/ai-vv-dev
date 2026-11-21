#!/usr/bin/env python
"""표면 검토 프롬프트 생성기 — `SKILL.md` 에서 뽑아 만든다.

설계: [SDD_RM §1]<!--r199595199472-->(범주 `D`) · [SDD_RM §3.11]<!--r286005509756--> — `documents/SDD/020_SDD_rule_monitoring/`

왜 생성기인가
  규칙의 정본은 `SKILL.md` 다([ADR-0021 §3]<!--r825763168345-->). 프롬프트에 규칙을 손으로 옮겨 적으면
  사본이 되어 갈라진다. 기계가 매번 다시 뽑으면 낡을 몸이 없다([체계 §5.5]<!--r486376480671-->).

  🔴 skill 을 «부르는» 방식은 기각됐다 — 통제 비교에서 3/3 → 1/3 이었다([ADR-0021 §3]<!--r825763168345-->).
     불러 놓고도 그 기준으로 판정하지 않는다. 그래서 «뽑아서 넣는다».

무엇을 읽나
  `skills/doc-{ocd,syrs,sdd}/SKILL.md` 의 「사람만 잡는 자리」 목록에서
  `<!--surface:ID|갈래|범위-->` 가 붙은 항목을 거둔다.
  **`갈래` 가 `표면` 인 것만** 넣는다 — 행위·외부는 문서만 봐서는 답할 수 없다.

  🔴 표시가 없는 항목은 «조용히 빠진다». 새 항목을 더할 때 표시를 함께 붙인다.

  🔴 그 `SKILL.md` 는 «검사 대상 저장소» 가 아니라 **엔진 위치**에서 온다 — `rules_root()`.

가드가 필수다
  없이 돌리면 검토자가 작업공간 규약(작업 원칙 WP-3.3·WP-3.6)을 따라
  계획서를 먼저 쓰려 한다 — 실측에서 **6회 중 4회가 그 자리에서 멈췄다**([ADR-0021 §2.4]<!--r825763168345-->).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import display_language as DL  # 도움말 문장은 언어별 사전에서 꺼낸다

LAYER_SKILL = {"MRS": "doc-ocd", "OCD": "doc-ocd", "SyRS": "doc-syrs", "SDD": "doc-sdd"}
# 🔴 `MRS` 는 그 층을 이끄는 skill 이 없어 `doc-ocd` 를 빌리되 «공통 물음(`C*`)만» 던진다
#    (체계 v8.264 · 2026-10-28 · `SDD §3.11`). 고유 물음(`O*`)은 시나리오 · 밖 배정표 · 사용자 역할을
#    묻는다 — `MRS` 에는 그 구조가 없어 «해당 없음» 을 위반으로 읽게 된다.
LAYER_ONLY = {"MRS": "C"}
MARK = re.compile(r"<!--surface:([^|]+)\|([^|]+)\|([^>]*?)-->")


def rules_root() -> Path:
    """판정 규칙이 사는 곳 — «엔진 위치» 에서 유도한다 (Phase 20 · 2026-09-01).

        <ai_agent_skills>/scripts/이 파일  →  <ai_agent_skills>/skills/doc-*/SKILL.md

    🔴 «검사 대상 저장소»(`--root`) 아래가 아니다. 종전에는 거기서 읽어
       `skills/` 가 없는 저장소에서 **예외로 죽었다**(`md_to_video` 예정 `Q-20`).
    🔴 대상 저장소에 있으면 그것을 쓰는 갈래는 «기각했다» — 규칙의 정본은
       `SKILL.md` 하나이므로([ADR-0021 §3]<!--r825763168345-->) 저장소마다 판정 기준이 갈리면 안 된다.
       선례는 `check_change_contract.COMMON_CONTRACT` 다 — 공통 계약을 같은 방식으로 얻고
       `--contract` 로 덮는다(cover). 여기서는 `--rules-root` 가 그 몫이다.
    """
    return Path(__file__).resolve().parent.parent


def skill_file(rules: Path, layer: str) -> Path:
    """그 층의 판정 규칙 파일. 🔴 «있는지» 는 부르는 쪽이 본다.

    없을 때 빈 목록을 돌려주면 **물음이 0개인 프롬프트**가 나가 「검토했다」로 보인다 —
    그것이 [SR-45] 가 막으려는 조용한 실패다.
    """
    return rules / "skills" / LAYER_SKILL[layer] / "SKILL.md"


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


def layer_items(rules: Path, layer: str) -> list[tuple[str, str, str]]:
    """그 층에 던질 물음 — 규칙 파일의 표면 항목 중 그 층이 받는 것만(`LAYER_ONLY`).

    🔴 프롬프트와 항목 지문(`check_surface.item_digest`)이 «같은 함수» 를 부른다.
       따로 거르면 지문이 안 던진 물음까지 세어, 그 물음이 바뀔 때 엉뚱한 층이 «전부 새것» 이 된다.
    """
    only = LAYER_ONLY.get(layer)
    return [x for x in surface_items(skill_file(rules, layer)) if not only or x[0].startswith(only)]


def numbered(text: str) -> str:
    """줄 번호를 붙인다 — 검토자가 `LINES` 좌표를 낼 수 있어야 한다 (Phase 23)."""
    return "\n".join(f"{i:5d}| {l}"
                      for i, l in enumerate(text.splitlines(), 1))


def build(rules: Path, layer: str, target: Path, body: str | None = None) -> str:
    """🔴 첫 인자는 «규칙» 자리다 — 검사 대상 저장소가 아니다(`rules_root()`).

    🔴 `body` 를 주면 «본문을 실어» 보낸다 ([SR-45] · Phase 23 · 2026-09-01).
       종전에는 *「이 파일을 처음부터 끝까지 읽어라」* 라고만 하고 내용을 안 줬다.
       그러면 검토자가 **읽기 도구를 써야 하는데**, 헤드리스에서 그 권한을 물을 수
       없어 자동 거부된다 — 실측(2026-09-01) `md_to_video` 전수에서 **실호출 4 중 2** 가
       그 갈래로 죽었다. **크기와 무관하다**: 56줄짜리가 죽고 149줄짜리가 통과했다.
       본문을 실으면 **도구 호출이 0** 이 되어 이 갈래 자체가 사라진다.
    """
    items = layer_items(rules, layer)
    seen: set[str] = set()
    uniq = [(i, s, t) for i, s, t in items if not (i in seen or seen.add(i))]

    head = [GUARD, f"문서 하나를 읽고 «문장 표면» 항목을 판정한다.",
            "문서 내용의 참·거짓은 판정하지 않는다.", "",
            f"대상 파일: {target}"]
    head += (["🔴 본문이 아래 「## 본문」 에 «줄 번호와 함께» 실려 있다. "
              "도구를 부르지 마라 — 파일을 열 필요가 없다.", ""]
             if body is not None else
             ["이 파일을 처음부터 끝까지 읽어라. 줄 번호가 필요하다.", ""])
    head += [
            "## 판정 대상에서 빼는 것", "- frontmatter (파일 맨 앞 --- 사이)",
            "- 코드 펜스 안", "- 「변경이력」 절 — 거기 날짜는 그때의 사실이라 위반이 아니다", "",
            "## 항목", "",
            "아래 물음은 「제대로 했나」 꼴로 적혀 있다.",
            "🔴 **어긋난 곳이 있으면 `Yes`**, 없으면 `No` 다 — 물음의 낱말이 아니라 «어긋남» 을 답한다.", ""]
    for ident, scope, text in uniq:
        head.append(f"{ident}  ({scope} 범위)  {text}")
    head += ["", FORMAT]
    if body is not None:
        # 🔴 «맨 뒤» 다 — 물음을 읽은 뒤 본문을 보게 한다. 앞에 두면 물음이 밀린다.
        head += ["", "## 본문", "", numbered(body)]
    return "\n".join(head)


def main() -> int:
    DL.bind_from_argv(flags=())  # 도움말도 표시 언어로 — 만들기 «전» 에 묶는다(DD-RM-88)
    ap = argparse.ArgumentParser(description=DL.t("gen_surface_prompt.help.description"))
    # 🔴 옛 `--root`(대상 저장소)는 «없앴다» — 뜻이 뒤바뀌어 조용히 틀리느니
    #    그 인자를 쓰던 명령이 그 자리에서 실패하는 편이 낫다.
    ap.add_argument("--rules-root", type=Path, default=None,
                    help=DL.t("gen_surface_prompt.help.rules_root"))
    ap.add_argument("--layer", required=True, choices=sorted(LAYER_SKILL))
    ap.add_argument("--target", required=True, help=DL.t("gen_surface_prompt.help.target"))
    a = ap.parse_args()
    print(build(a.rules_root or rules_root(), a.layer, a.target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
