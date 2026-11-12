---
type: phase
updated: 2026-11-12
status: closed
tag: t864253463762
---

## Phase 56 — 떼어 낸 작업 폴더의 작업공간 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [55](phase_55.md)<!--r565053883636--> · 묶음 [W1 계획서](../../../../Works/worktree_first_snags/work_plan.md)<!--r843744718730--> |
| **대기열** | `Q-373`(worktree 쪽) |
| **이행** | 설계 [SDD_tag_tool §11.13]<!--r311048614776--> — 요구 [SR-197]<!--r828456343667--> |
| **변경 대상** | `scripts/gen_tags.py` · 시험 — 판정 함수는 `check_docs` 가 갖는다(짝 [doc_checker Phase 278](../../../rule_monitoring/doc_checker/feature_task/phase_278.md)<!--r842925761002-->) |
| **상태** | 닫았다(2026-11-12) — 완료 689차 · 판 `v8.290` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/worktree_first_snags/work_task.md)<!--r789460736314--> 이 갖는다.

### 1. 무엇을 했나

- `workspace_dicts` — 작업공간을 `check_docs.workspace_of()` 로 푼다 · 같은 저장소의 다른 worktree(원래 폴더 포함)의 사전을 뺀다.
- `external_entries` — 출처 이름을 같은 작업공간 기준으로 뗀다.
- 시험은 짝 Phase 의 `tests/test_worktree_workspace.py` 가 함께 받는다(`workspace_dicts` 한 건 포함).

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — Q-373(worktree 쪽) · 판 `v8.290` · 완료 689차.
- **2026-11-12** — 열었다.
