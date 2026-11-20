---
type: phase
updated: 2026-11-20
status: draft
tag: t754608584254
---

## Phase 4 — 검사 지적을 표시 언어로 · 도구 사이 결합에 언어와 무관한 표지 `Q-509` 구현 묶음 2-4a (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 조율 [묶음 2-4a 계획서](../../../../Works/multilingual_checker_notices/work_plan.md)<!--r797597550677--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> · [DD-RM-89]<!--r100471352443--> · [DD-RM-90]<!--r368846094551--> — 요구 [SR-222]<!--r381887520336--> · [SR-223]<!--r691588210526--> · [SR-225]<!--r303428930019--> |
| **변경 대상** | `scripts/check_docs.py` · `scripts/check_all.py` · `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 검사 코드 + 갈래) · 그 시험 · 설계 `260_display_language` |
| **상태** | 진행 중 — 사슬 멈춤 «Q-509 묶음 2-4a SDD 260» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_checker_notices/work_plan.md)<!--r797597550677--> «결정» 표와 [진척](../../../../Works/multilingual_checker_notices/work_task.md)<!--r762181817955--> 이 갖는다.

### 1. 무엇을 하나

- **설계 먼저(사슬 멈춤)** — 다시 찾는 표지의 규범을 hook 사이에서 도구 사이로 넓힌다(설계 `260` 한 행).
- **검사 지적을 사전 이름으로** — `check_docs` 의 지적이 검사 코드와 함께 알림 이름을 갖고, 문장은 표시 언어 사전에서 온다 · 한국어 문장은 글자 그대로 · 기준선은 검사 코드로 센다.
- **`HELD_LINE` 을 표지로** — `check_all` 이 `check_docs` 의 판 거름 줄을 표지로 찾는다 · 표지를 달기 전의 한국어 줄도 받는다.
- **시험** — 지적 문장 단언을 이름 단언으로 · 영어 저장소에서 지적 · 요약이 영어.

### 변경이력

- **2026-11-20** — 열었다 — 장부 발급 `Phase-rule_monitoring.display_language-4`(Claude Opus 5.5).
