---
type: phase
updated: 2026-11-23
status: closed
tag: t254641647471
---

## Phase 7 ✅ — 알림 문장 안의 구조 낱말을 문서 언어 낱말로 끼운다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 설계 [DD-RM-92](../../../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740-->(알림이 가리키는 구조 낱말) · [DD-RM-90](../../../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740-->(사전 대조) |
| **지킬 요구** | [SR-229](../../../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 알림이 구조 낱말을 가리키면 그 project 의 문서 언어 낱말로 가리킨다 |
| **조율** | [3-3 계획서](../../../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245--> — Q-509 구현 묶음 3-3 |
| **변경 대상** | `scripts/display_language.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `scripts/edition_step.py` · `tests/test_message_catalog.py` · 새 `tests/test_notice_struct_words.py` |
| **상태** | **닫았다**(2026-11-23) — [완료 805차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> · 판 `v8.322` |

---

### 무엇을 바꿨나

- **자리표시 `{@<중립 이름>}`** — 사전 문장 안의 구조 낱말 자리. `display_language` 가 그 루트의 문서 언어 표 «쓰는 낱말» 로 다른 자리표시보다 «먼저» 채운다 · `bind(root)` 가 문서 언어도 함께 묶는다(표시 언어와 다른 축).
  - en · ko 사전의 구조 낱말 37 이름을 자리표시로 — 한국어 표시 · 한국어 문서면 옮기기 전 문장 그대로(이름마다 대조 시험).
  - en 사전 10 이름의 한국어를 걷었다 — 표기 틀 `[별명](경로)` → `[alias](path)` 다섯 · 강조 인용 잔재 다섯. 그 밖의 한국어 35 이름은 남겼다(검사가 글자로 읽는 정의 밖 낱말 · 규격 용어 · 조정 원문 — `Q-521`).
- **사전 대조** — 자리표시 이름이 구조 낱말표에 있는지 본다 · 한 언어 사전에 낱말을 박으면 자리표시 집합이 달라져 짚힌다.
- **곁 대응** — `edition_step --next` 가 이행표 칸(규격 문장 · 한국어 그대로)을 보일 때 문서 언어가 한국어가 아니면 «한국어 낱말 → 문서 언어 낱말» 한 줄을 함께 낸다.
- **`implements`** 에 `DD-RM-92` — `검사 D13`(`SR-229`) · `D25`(`DD-RM-92`)가 풀린다.

### 시험

- 새 `tests/test_notice_struct_words.py`(`IT-50`) — 옮기기 전 한국어 문장 그대로 · 표시 영어에서 문서 언어만 바꾸면 낱말만 바뀐다 · 박아 넣은 낱말을 대조가 짚는다 · 곁 대응.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말 자리표시 | 사전 문장 안의 `{@<중립 이름>}` — 꺼낼 때 문서 언어 낱말로 채운다 |
| 곁 대응 | 규격 문장은 그대로 두고 옆에 «한국어 → 문서 언어» 낱말 짝을 보이는 것 |
