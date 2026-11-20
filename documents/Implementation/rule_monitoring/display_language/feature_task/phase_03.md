---
type: phase
updated: 2026-11-20
status: draft
tag: t985654487840
---

## Phase 3 — hook 의 알림을 표시 언어로 · 다시 찾는 알림에 언어와 무관한 표지 `Q-509` 구현 묶음 2-3a (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 조율 [묶음 2-3a 계획서](../../../../Works/multilingual_hook_notices/work_plan.md)<!--r942323487127--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> · [DD-RM-89]<!--r100471352443--> · [DD-RM-90]<!--r368846094551--> — 요구 [SR-222]<!--r381887520336--> · [SR-223]<!--r691588210526--> · [SR-225]<!--r303428930019--> |
| **변경 대상** | hook 일곱 · `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `H*`) · hook 시험 · 설계 `033_hook_code` · `260_display_language` · `Guide/system_internals.md` · `Guide/system_internals/041_hook_deep_dive.md` |
| **상태** | 진행 중(2026-11-20) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_hook_notices/work_plan.md)<!--r942323487127--> «결정» 표와 [진척](../../../../Works/multilingual_hook_notices/work_task.md)<!--r548190351560--> 이 갖는다.

### 1. 무엇을 하나

- **설계 먼저(사슬 멈춤)** — 다시 찾는 알림은 언어와 무관한 표지로 찾는다는 규범을 hook 설계와 표시 언어 설계에 한 줄씩.
- **hook 알림을 사전 이름으로** — 표시 언어는 그 루트의 `display_language.resolve` · 한국어 문장은 글자 그대로.
- **다시 찾기를 표지로** — `H7` · `H11` · 새 문서 알림 · `[마감]` 의 «이미 냈나».
- **대본 재생 시험** — 영어 알림이 든 대본에서도 같은 판정.

### 2. 결과

(작업 뒤 채운다)

### 변경이력

- **2026-11-20** — 열었다(Claude Opus 5.5).
