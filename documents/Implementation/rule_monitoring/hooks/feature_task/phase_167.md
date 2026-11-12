---
type: phase
updated: 2026-11-12
status: draft
tag: t995033735305
---

## Phase 167 — 표면 hook 재진입에서도 안 본 줄을 검토한다 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [166](phase_166.md)<!--r439638226189--> · 묶음 [W1 계획서](../../../../Works/worktree_first_snags/work_plan.md)<!--r843744718730--> 4.7 절 |
| **대기열** | 묶음 범위 더함 (5) — 대기열 항목 없음 |
| **이행** | 설계 [DD-RM-51]<!--r518019415053--> 표 5행 — 요구 [SR-45]<!--r779814695026--> |
| **변경 대상** | `hooks/surface_check_notice.py` · `scripts/check_surface.py`(기록 표지 — 짝 Feature [surface_checker](../../surface_checker/feature_plan.md)<!--r914266666500-->) · 시험 |
| **상태** | 진행 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/worktree_first_snags/work_task.md)<!--r789460736314--> 이 갖는다.

### 1. 무엇을 했나

- hook — 재진입(`stop_hook_active`)이어도 바뀐 사슬 문서를 찾아 검토를 부르고 `--reentry` 를 붙인다.
  재진입에서는 회차 줄에 «지적 1 이상» 이 있을 때만 말한다 · 건너뜀 · 실패 · 새 줄 없음은 말하지 않는다 · 검사기가 죽으면 그 사실을 기록 파일에 재진입 표지와 함께 남긴다.
- 검사기 — `--reentry` 면 건너뜀 · 실패 기록 행에 `reentry: true` 를 적는다(판정은 바꾸지 않는다).
- 시험 `tests/test_surface_reviewer_guard.py` — 옛 «재진입이면 안 본다» 시험을 걷고 여섯 더함: 재진입도 보고 표지를 붙임 · 지적만 말함 · 건너뜀 침묵 · 실패는 기록만 · 첫 Stop 은 종전대로(대조군) · 기록 행 표지. 35 통과 · 고치기 전 코드에서 여섯 실패.

## 변경이력

- **2026-11-12** — 열었다.
