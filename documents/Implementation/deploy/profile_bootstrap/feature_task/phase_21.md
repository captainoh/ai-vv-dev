---
type: phase
updated: 2026-11-19
status: closed
tag: t770316488460
---

## Phase 21 — 적용기 `-Validate` 가 결손을 종료 코드로 낸다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r580529733832--> · 앞 Phase [20](phase_20.md)<!--r132429299205--> · 조율 [Q-479 계획서](../../../../Works/validate_exit_code_q479/work_plan.md)<!--r229047495254--> |
| **대기열** | [Q-479](../../../../Project_Task/completed_751_780/entry_2026-11-19_q479_validate_exit_code.md)<!--r799758669763--> |
| **이행** | 설계 [DD-TM-02]<!--r924630875732--> 의 «`-Validate`» 계약 — 요구 [SR-139]<!--r473781334833--> |
| **변경 대상** | `install/bootstrap_profile.ps1` · `tests/test_validate_exit_code.py`(배포기 Phase 와 함께) |
| **상태** | 닫았다(2026-11-19) — 판 그대로 |
| **작성자** | Claude (Opus 5.5) · `aas-worker-20261119` |

### 조정 기록

조정 기록과 최종 평가 목록은 조율의 [진척](../../../../Works/validate_exit_code_q479/work_task.md)<!--r116575433742--> 이 갖는다.

### 1. 무엇을 했나

- **시험 먼저** — `tests/test_validate_exit_code.py` 의 적용기 둘(빈 작업공간이면 0 이 아니다 · 적용한 뒤면 0).
  고치기 전 코드에서 «빈 작업공간» 이 실패했다 — 결손을 찍고도 0 으로 끝났다.
- **적용기** — «Validate» 절 끝의 `return` 을 `exit 0` / `exit 1` 로 바꿨다. 결손 수는 싣지 않는다.
- 시험은 스크립트를 임시 저장소 뿌리에 옮기고 `USERPROFILE` · `HOME` 을 임시 폴더로 돌린다 — 저장소의 장치 설정을 옮기지 않아 실제 홈을 건드리지 않는다.

### 2. 고치기 전 리허설

공개본 관문과 같은 꼴(새 clone · 임시 작업공간 · 임시 홈)에서 적용 → `-Validate` 가 «검증 통과» 였고, 이 장치의 작업공간에서도 결손이 없었다 — 고친 뒤 관문이 깨지지 않는다. 값은 조율의 [결과 보고](../../../../Works/validate_exit_code_q479/walkthrough.md)<!--r875830795591--> 가 갖는다.

### 변경이력

- **2026-11-19** — 작성 · 닫음(Claude Opus 5.5).
