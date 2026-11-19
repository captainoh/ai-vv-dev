---
type: phase
updated: 2026-11-19
status: closed
---

## Phase 239 ✅ — 재진입 회차에서 검사기를 «부르지도» 못한 갈래도 기록만 남긴다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [238](phase_238.md)<!--r303968054092--> · 경위: [`sdd_trim_020_front` 계획서](../../../../Works/sdd_trim_020_front/work_plan.md) |
| **대기열** | `Q-472` 의 일부(분석 `B72`) |
| **이행** | 감시 설계 [DD-RM-51]<!--r518019415053--> 표 5행 — «같은 Stop 흐름에 다시 들어오면 지적만 말한다 · 건너뜀 · 실패는 말하지 않고 기록만 남긴다» 를 검사기를 부르지 못한 두 갈래에서도 지킨다. 설계는 고치지 않았다 |
| **변경 대상** | `hooks/surface_check_notice.py` · `tests/test_surface_reviewer_guard.py` |
| **상태** | 닫았다(2026-11-19) — 사슬 층 멈춤 `020앞 SDD 층 1` 과 함께 조정자 AI 세션이 승인 · 배포는 들이기 단계 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/sdd_trim_020_front/work_task.md) 이 갖는다.

### 1. 무엇을 했나

조정자 결정 «020앞 계획 — 물음 1 은 설계 고침 · 나머지 권고대로»(물음 2 가 — `B72` 만 코드 고침) 뒤다.
[SDD 코드 되풀이 분석](../../../../Analysis/sdd_code_redundancy_2026-11-19.md)<!--r889006107334--> 이 짚은 어긋남을 다시 맞대 «설계가 맞고 코드의 두 갈래만 빠졌다» 로 판정했다.

- `hooks/surface_check_notice.py`
  - `main()` 안에 `cannot_call()` 을 두었다 — 검사기를 부르는 `subprocess.run` 이 `OSError` · 시간 초과를 낼 때(문서 하나 · 여럿 두 자리) 이 함수로 간다.
  - 재진입이면 `_keep_reentry_failure()` 로 기록만 남기고 말하지 않는다 — 같은 함수의 `judge()` 실패 갈래와 같은 규칙이다. 첫 Stop 이면 종전대로 «검사기를 부르지 못했다. 검토 없이 지나갔다» 를 말한다.
  - 종전에는 두 갈래만 재진입에서도 말하고 기록을 남기지 않았다.
- `tests/test_surface_reviewer_guard.py`
  - `TestHookReentry._main` 에 `raise_` 인자 — 바꿔 끼운 `subprocess.run` 이 그 예외를 낸다.
  - 시험 둘 — 재진입에서 `OSError` · `TimeoutExpired` 가 말해지지 않고 기록된다 · 첫 Stop 에서는 말해지고 기록되지 않는다(대조군).

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 새 재진입 시험을 고치기 «전» 코드로 | 실패 |
| 시험 파일 전체 | 통과 |
| `check_all` 회귀 | 통과 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 재진입 | 같은 턴 끝 흐름에 hook 이 다시 불린 회차 |
| 바꿔 끼우기(mock) | 시험에서 진짜 함수 대신 정해진 동작을 하는 가짜를 넣는 것 |
