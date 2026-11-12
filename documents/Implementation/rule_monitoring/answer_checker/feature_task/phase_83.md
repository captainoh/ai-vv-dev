---
type: phase
updated: 2026-11-12
status: draft
tag: t791215390264
---

## Phase 83 — 답변 기록의 자리를 공용 함수로 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r768323328709--> · 앞 Phase [82](phase_82.md)<!--r543488766449--> · 묶음 [W2 계획서](../../../../Works/hook_log_home/work_plan.md)<!--r382887529695--> 3.2 절 |
| **대기열** | `Q-402` · `Q-408` |
| **이행** | 설계 [DD-RM-72]<!--r405974970011--> — 요구 [SR-39]<!--r152053730242--> |
| **변경 대상** | `scripts/check_answer.py` — 짝 Phase: [hooks 168](../../hooks/feature_task/phase_168.md)<!--r622058660467--> |
| **상태** | 구현 1 끝(2026-11-12) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/hook_log_home/work_task.md)<!--r274376867304--> 이 갖는다.

### 1. 무엇을 했나

- `_log_dir(root)` 가 `harness.log_home(root)` 를 부른다 — 그 저장소 원래 작업 폴더의 부모다. 어댑터를 못 읽거나 답이 없으면 종전대로 `root.parent`.
- 종전 «표지 루트의 부모» 는 module 루트(자기 표지)에서 품은 저장소 «안», 떼어 낸 작업 폴더에서 그 모음 폴더였다(2026-11-12 측정: `0.spec_worktrees` 에 10 행).
- 시험은 hooks [Phase 168](../../hooks/feature_task/phase_168.md)<!--r622058660467--> 의 `tests/test_log_home.py` 가 함께 받는다(module · 떼어 낸 작업 폴더).

## 변경이력

- **2026-11-12** — 열었다 · 구현 1.
