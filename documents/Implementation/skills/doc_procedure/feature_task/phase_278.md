---
type: phase
updated: 2026-11-23
status: closed
tag: t843690894960
---

## Phase 278 ✅ — skill 셋이 «구조 낱말은 심을 때 이미 그 언어» 를 가르친다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-DS-30](../../../../SDD/040_SDD_documentation_system/031_seed.md)<!--r700056190012--> |
| **조율** | [3-2 계획서](../../../../Works/multilingual_seed_language/work_plan.md)<!--r738344412240--> — Q-509 구현 묶음 3-2 |
| **변경 대상** | `skills/doc-language/SKILL.md` · `skills/doc-adopt/SKILL.md` · `skills/doc-work/references/skeleton.md` |
| **상태** | **닫았다**(2026-11-23) — [완료 804차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_seed_doc_language.md)<!--r529163668866--> |

---

### 무엇을 바꿨나

- **`doc-language`** — «구조 낱말은 그대로 · 병기만» 을 «구조 낱말은 seed 가 이미 그 언어 표의 낱말로 심었다 · 표에 없는 말로 옮기지 않는다 · 병기는 덧붙일 수 있다» 로.
  - 정의 밖인데 검사가 낱말 그대로 찾는 말(`제외` 칸의 값 · 시나리오 줄머리 라벨)은 **옮기지 않는다** 는 줄을 더했다 — 표로 옮기는 일은 묶음 3 뒤 대기열이 받는다(물음 2 «가)»).
- **`doc-adopt`** — 문서 본문 언어를 seed «앞» 에 묻고 적는다 — seed 가 그 값으로 구조 낱말을 고른다.
- **`skeleton.md`** — «본문 언어» 행: 구조 낱말은 표의 그 언어 낱말로 쓴다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말표 | 구조 낱말의 이름마다 언어별 낱말을 적은 표 — seed 와 검사가 같은 표를 읽는다 |
