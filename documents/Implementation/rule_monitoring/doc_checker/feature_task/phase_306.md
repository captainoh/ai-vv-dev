---
type: phase
updated: 2026-11-23
status: closed
tag: t926427638440
---

## Phase 306 ✅ — `검사 D23` 이 알림에 끼우는 구역 이름을 문서 언어 낱말로 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 설계 [DD-RM-92](../../../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740--> · [DD-RM-91](../../../../SDD/020_SDD_rule_monitoring/220_structural_words.md)<!--r380692935483--> |
| **지킬 요구** | [SR-229](../../../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> |
| **조율** | [3-3 계획서](../../../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245--> — Q-509 구현 묶음 3-3 |
| **변경 대상** | `scripts/check_docs.py`(`D23_ZONE`) |
| **상태** | **닫았다**(2026-11-23) — [완료 805차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> |

---

### 무엇을 바꿨나

- `D23_ZONE` 의 구역 이름을 낱말 대신 표의 이름(`section.in_progress` · `section.planned`)으로 두고, 알림에 끼울 때 그 루트의 문서 언어 낱말로 고른다 — 3-1 은 읽는 쪽만 옮겼다.
- 한국어 루트의 알림은 글자 그대로다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구역 이름 | `Project_Task` 의 «진행 중» · «예정» 같은 절 제목 — 구조 낱말 |
