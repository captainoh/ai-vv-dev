---
type: phase
updated: 2026-11-19
status: closed
tag: t285854591077
---

## Phase 301 — 장부가 시험 항목 번호(`IT`)를 발급하고 들이기에서 대조한다 `Q-496` (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [300](phase_300.md)<!--r543204491760-->(같은 회차 묶음 (4) 몫) · 경위: 조율형 — [묶음 계획서](../../../../Works/coordinate_ledger_q496_q499_q505/work_plan.md)<!--r439967225456--> |
| **대기열** | `Q-496` |
| **이행** | 요구 [SR-221]<!--r217810825784--> · 감시 설계 [DD-RM-79]<!--r220421373998-->(25.1 파일 이름 · 25.2 발급 최대 · 25.4 새로 생긴 별명) |
| **변경 대상** | `scripts/number_ledger.py`(`KINDS` · `ALIAS` · `same_kind` · `alias_of` · `issued_max` 접두 표 · 머리 도움말) · 시험 `tests/test_number_ledger.py`(`TestItems` · `RealIssued.test_reads_test_items`) |
| **상태** | 닫았다(2026-11-19) — 완료 779차 · 판 `v8.311` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-i` |

### 조정 기록

조정 기록은 [진척](../../../../Works/coordinate_ledger_q496_q499_q505/work_task.md)<!--r805999520252--> 이 갖는다.

### 1. 무엇을 했나

- **계열 하나를 더했다** — 장부가 받는 계열(`KINDS`)과 별명 정규식(`ALIAS`)에 `IT` 를 더했다. 장부 파일 이름은 사전 별명 그대로 `IT-46.json` 이다.
- **발급 최대** — `issued_max` 가 `IT` 를 요구 · 시나리오와 같은 닻 함수(`gen_tags.alias_issued`)의 접두 `^IT-(\d+)$` 로 센다 · 자리수는 사전의 기존 별명에서 읽는다(2).
- **들이기 검사** — 새로 생긴 별명을 `ALIAS` 로 거르므로, 장부 밖 시험 항목 번호도 그대로 막힌다. 검사 코드는 고치지 않았다.
- 스케줄의 «사슬 항목» 겹침(`CHAIN_ID`)에는 넣지 않았다 — 계획서 «사슬 항목» 행의 정의는 규격 050 이 갖는다(계획서 3.1 절).

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `TestItems.test_t1_reserve_it`(T1) | 사전 최대 `IT-45` → `reserve IT` 가 `IT-46` 을 찍고 커밋 전 자리에 파일을 만든다 | 실패 — 인자 밖(`invalid choice: 'IT'`) |
| `TestItems.test_t2_two_reserves_follow_ledger`(T2) | 잇달아 두 번 — `IT-46` · `IT-47` | 실패 |
| `TestItems.test_t3_unledgered_test_item_blocked`(T3) | 장부에 없는 `IT-46` 을 사전에 더한 가지 → `check` 가 막는다 | 실패 — 통과시켰다 |
| `TestItems.test_t4_ledgered_test_item_passes`(T4) | 장부에서 받은 번호 → `check` 통과 | 실패 — 발급부터 안 됐다 |
| `RealIssued.test_reads_test_items` | 이 저장소에서 시험 항목 발급 최대가 45 이상 · 자리수 2 | 실패 |
| 기존 장부 시험 전부(T5) | 다른 계열 · 폴더 대상 · 스케줄 — 지킴 | 통과 |

고친 뒤 — 장부 시험 71 통과 · `tests/test_check_d55.py` 39 통과(2026-11-19 · 작업 단계).

## 변경이력

- **2026-11-19 (닫음)** — 들이기 · 완료 779차(Claude Opus 5.5).

- **2026-11-19** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 계열 | 장부가 따로 세는 번호의 종류 — 대기열 · 요구 · 시나리오 · 시험 항목 · 설계 항목 · Phase |
| 발급 최대 | 원래 작업 폴더에 이미 들어간 그 계열의 가장 큰 번호 — 닻과 사전을 합쳐 센다 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
