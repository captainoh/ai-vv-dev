---
type: phase
updated: 2026-11-20
status: draft
tag: t858326147363
---

## Phase 1 — 표시 언어의 바탕: 언어 고르기 · 알림 사전 틀 · 대조 시험 `Q-509` 구현 묶음 2-1 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 조율 [묶음 2-1 계획서](../../../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> · [DD-RM-89]<!--r100471352443--> · [DD-RM-90]<!--r368846094551--> — 요구 [SR-222]<!--r381887520336--> · [SR-224]<!--r564806331812--> · [SR-225]<!--r303428930019--> |
| **변경 대상** | `scripts/display_language.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `scripts/device_config.py` · `tests/test_display_language.py` · `tests/test_message_catalog.py` · `tests/message_assert.py` |
| **상태** | 진행 중(2026-11-20) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> «결정» 표와 [진척](../../../../Works/multilingual_catalog_base/work_task.md)<!--r283719880560--> 이 갖는다.

### 1. 무엇을 하나

- **시험 먼저** — 차례(개인 → project → 본문 언어 → 한국어 · 사전 없는 값은 넘기고 한 번 알림) · 사전 대조(이름 · 자리표시 집합) · 이름 단언 도우미.
- **모듈** — 언어를 고르는 함수 하나 · 알림 이름으로 문장을 꺼내는 함수 · 표준 라이브러리만.
- **사전 틀** — ko · en 두 벌 · 이 모듈 자신의 알림부터 담는다.
- **장치 설정** — 장치 설정에서 열쇠 하나를 읽는 자리(찾는 함수는 그대로).

### 2. 결과

(작업 뒤 채운다)

### 변경이력

- **2026-11-20** — 열었다(Claude Opus 5.5).
