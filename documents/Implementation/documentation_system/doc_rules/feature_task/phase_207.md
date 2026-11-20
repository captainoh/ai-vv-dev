---
type: phase
updated: 2026-11-20
status: closed
tag: t175595447855
---

## Phase 207 — 규격 «본문 언어» 표에 표시 언어 열쇠 한 행 `Q-509` 구현 묶음 2-1 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> · 조율 [묶음 2-1 계획서](../../../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> 의 설정 열쇠 — 요구 [SR-222]<!--r381887520336--> |
| **변경 대상** | `documents/documentation_system/042_non_chain.md`(«본문 언어와 번역어 구역» 표) · `documents/documentation_system/980_glossary.md`(용어 한 행) · 판 올림 걸음의 파일(들이기 때) |
| **상태** | 닫았다(2026-11-20) — 완료 793차 · `v8.317` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> «결정» 표와 [진척](../../../../Works/multilingual_catalog_base/work_task.md)<!--r283719880560--> 이 갖는다.

### 1. 무엇을 하나

- 표에 `display_language` 행 — 짧은 언어 표기 · 없으면 본문 언어 · 그것도 없으면 `ko` · 검사기 · hook · 생성기 · 장부가 읽는다.
- `doc_language` 행의 «누가 읽나» 칸 — «seed 와 검사기는 읽지 않는다» 를 «표시 언어의 셋째 차례로 알림 도구가 읽는다» 로.
- 판 올림(`v8.317` 예정)은 들이기 때 `doc-edition` 으로 — 이행은 «없음»(열쇠가 없으면 동작이 그대로).

### 2. 결과

- [체계 §4.12.1]<!--r989667223799--> «본문 언어와 번역어 구역» 표에 `display_language` 행을 더했고, `doc_language` 행의 읽는 쪽 칸에 «알림 도구가 셋째 차례로 읽는다» 를 적었다 · 용어집에 «표시 언어» 한 행.
- 판을 `v8.317` 로 올렸다 — [변경로그](../../../../documentation_system/Changelog/change_log_2026-11-20_v8.317_display_language.md)<!--r111126116923--> · 이행 없음(열쇠가 없으면 동작이 그대로).

### 변경이력

- **2026-11-20 (2차)** — 결과를 채우고 닫았다 · 완료 793차 · `v8.317`(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
