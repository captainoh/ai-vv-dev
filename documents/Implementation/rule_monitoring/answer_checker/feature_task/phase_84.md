---
type: phase
updated: 2026-11-12
status: closed
tag: t643479392054
---

## Phase 84 — 답변 측정의 폭 초과도 표 행을 «넘친 줄» 로 세지 않는다 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r768323328709--> · 앞 Phase [83](phase_83.md)<!--r791215390264--> · 묶음 [`W4` 계획서](../../../../Works/checker_alignment/work_plan.md)<!--r272097034433--> 5.1 · 5.2 절 |
| **대기열** | `Q-371` |
| **이행** | 감시 설계 [DD-RM-07]<!--r297807378910--> · `§3.2` 세는 단위 — 요구 [SR-39]<!--r152053730242--> |
| **변경 대상** | `scripts/check_answer.py` · `tests/test_check_answer.py` |
| **상태** | 닫았다(2026-11-12) — 완료 693차 · 판 v8.291 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/checker_alignment/work_task.md)<!--r842486082505--> 이 갖는다.

### 1. 무엇을 했나

- `measure()` 의 `overflow_pct` 가 표 행을 «넘친 줄» 로 세지 않는다 · 센 줄(분모)에는 남긴다 — 문서 검사(`doc_checker` Phase 279)와 같은 규칙의 사본이다.
- 시험 `test_check_answer.py::Measure::test_table_rows_do_not_count_as_overflow` — 고치기 전 코드에서 실패했다.

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — 묶음 `W4` 마감 · 판 v8.291 · 완료 693차.
- **2026-11-12** — 열었다 · 구현.
