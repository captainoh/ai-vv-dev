---
type: phase
updated: 2026-08-25
status: closed
tag: t103674767569
source:
  - skills/doc-impl/SKILL.md
  - skills/doc-work/SKILL.md
---

## Phase 16 — 사슬의 넷째 층에 skill 을 세웠다 🟢 (2026-08-25)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [`SDD` 스킬 층 설계](../../../../SDD/030_SDD_skills.md)<!--r455557823047--> §2 |
| **변경 대상** | `skills/doc-impl`(신설) · `doc-work` §1.6<!--r194771593753--> · 짝 skill 셋 |
| **경위** | [`chain_skill_for_implementation`](../../../../Works/chain_skill_for_implementation/walkthrough.md)<!--r794085478180--> |

---

**`doc-work` §1.6<!--r194771593753--> 의 층 표가 마지막 칸에서 «자기를 가리키고» 있었다** —
*"`Implementation` → 이 문서"*. 사슬은 넷인데 skill 이 셋이었다.

| 무엇 | 값 |
|---|---|
| 신설 | `skills/doc-impl/SKILL.md` |
| 담은 것 | 디렉토리 구조 · 2종만 만든다 · **Phase 가 닫힌다** · `implements` 는 설계 항목 · 조율형 |
| 등재 | `doc-work` §1.6<!--r194771593753--> · 짝 skill 셋 · `skill_layer_design` 두 곳 · 이 Feature 계획서 |

**디렉토리 구조를 그 skill 이 갖는다**(사용자 지시) —
규격은 `Implementation/<Feature>/` 가 기본이고 `<Unit>/` 한 단이 **선택**인데,
**이 저장소는 전수 2단**(`Deploy`·`Skills`·`documentation_system`·`rule_monitoring`·`tag_tool`)이다.

**배포는 손댈 것이 없다** — `manifest.yaml` 이 `skills/` 를 **폴더 단위**로 배포한다.

**표면 검사에는 넣지 않았다** — `gen_surface_prompt.LAYER_SKILL` 에 `Implementation` 을
더하면 **검사 대상이 늘어난다.** 따로 판단할 일이다.
