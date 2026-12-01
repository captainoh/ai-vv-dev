---
type: phase
updated: 2026-12-01
status: closed
tag: t817390519835
---

## Phase 73 ✅ — 회귀를 «늘 돌라» 고 고르는 선택 · 조각마다 따로 쓰는 임시 폴더 `Q-539` (3) (2026-12-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r395295832341--> · 앞 Phase [72](phase_72.md)<!--r352671906217--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.3 절 |
| **대기열** | `Q-539` (3) — 조율 계획서가 받는다 |
| **이행** | 설계 [DD-RM-21]<!--r933993586605-->(2026-12-01 사람 «묶음 설계 승인») — 요구 [SR-73]<!--r198006157012--> |
| **변경 대상** | `scripts/check_all.py` · `tests/test_check_all_parallel.py` · `scripts/messages/ko.json` · `scripts/messages/en.json`(덧붙이기만) |
| **상태** | **닫았다**(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로(`v8.330`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201-2` |

---

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/export_gate_stability/work_task.md)<!--r704015947217--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

- `check_all` 의 회귀는 «시험이 읽는 자리» 에 미커밋 변경이 있을 때만 돈다 — 변경이 없는 clone 에서 도는 공개본 관문은 조각 실행을 못 쓰고 한 프로세스로 따로 돌았다.
- 조각들이 시험 도구의 사용자 임시 폴더를 함께 쓴다 — 함께 도는 다른 회귀가 오래된 임시 폴더를 정리하며 서로를 건드린다.

### 할 것

1. 시험 먼저 — 미커밋 변경이 없어도 선택을 주면 회귀가 돈다 · 주지 않으면 그대로 건너뛴다 · 조각마다 다른 임시 폴더를 받는다.
2. `check_all.py` — 선택 하나(`--tests`) · 조각마다 `--basetemp`.

### 한 것 — 2026-12-01

| 할 것 | 무엇을 했나 | 무엇이 지키나 |
|---|---|---|
| 1 | 시험 셋 — 조각마다 다른 `--basetemp` · 끝나면 걷음 · 조각 하나여도 임시 폴더 · `--tests` 선택 | `tests/test_check_all_parallel.py` 15 통과 |
| 2 | `check_all.py` — `--tests`(기본은 그대로) · `run_tests` 가 `tempfile.mkdtemp` 아래 조각마다 `s<k>` · 끝에 걷음 · 시간 판정 주석을 «기록» 으로 | 관문 한 번에서 조각 실행 동시가 흔들리지 않음 |

- 닫았다(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로.
