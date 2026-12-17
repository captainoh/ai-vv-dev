---
type: phase
updated: 2026-12-17
status: draft
tag: t808302866872
---

## Phase 336 — 딸린 worktree 규칙은 그 «맨 위» 에만 · 안의 module 루트는 부모 한 겹 (2026-12-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [335](phase_335.md)<!--r690904517522--> · 경위: [module_parent_dict_q622_q623 계획서](../../../../Works/module_parent_dict_q622_q623/work_plan.md)<!--r332483123270--> |
| **대기열** | `Q-623` |
| **이행** | Tag 도구 설계 [DD-TT-09]<!--r672172461866--> 의 [SDD_tag_tool §11.13]<!--r311048614776-->(작업공간 값만 가른다 · 같은 저장소 집합은 그대로) |
| **변경 대상** | `scripts/check_docs.py`(`_worktree_layout` · `workspace_of` · `_sibling_repo_names` 의 docstring) · `tests/test_worktree_workspace.py` · 이 파일 |
| **상태** | 구현 · 단위 시험 마침(2026-12-17) — 멈춤 «Q-622·623 구현 멈춤» · 들이기는 [진척](../../../../Works/module_parent_dict_q622_q623/work_task.md)<!--r706152170198--> 이 잇는다 · 짝 Phase [gen_tags 66](../../../tag_tool/gen_tags/feature_task/phase_66.md)<!--r816049618449--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261217` |

### 조정 기록

조정 기록은 [진척](../../../../Works/module_parent_dict_q622_q623/work_task.md)<!--r706152170198--> 이 갖는다.

### 1. 무엇을 했나

- **`_worktree_layout`** — `git rev-parse` 에 `--show-toplevel` 을 더해, 딸린 worktree 규칙(작업공간 = 원래 작업 폴더의 부모)을 루트가 그 worktree 의 «맨 위» 일 때만 쓴다.
  그 안의 흡수한 module 루트는 부모 한 겹(그 worktree 의 맨 위)이다 — 원래 폴더의 부모로 잡으면 내 worktree 의 맨 위가 작업공간 밖에 놓여 사전 발견에서 빠졌다(계획서 3.1 넷째 줄).
- **`worktree_top`** — 같은 `rev-parse` 가 이미 읽는 맨 위(`--show-toplevel`)를 세 번째 값으로 내고 그것을 돌려준다. `gen_tags.workspace_dicts` 가 «나» 를 가를 때 쓴다(조정자 수정 요청 · 2026-12-17). git 이 답하지 못하면 루트 자신이다.
- **같은 저장소 집합은 바꾸지 않았다** — `same` 은 종전대로 자기 · 원래 폴더 · 다른 worktree 다. 그래서 `검사 D6` 의 자기 이름(`_own_repo_names`)에서 품은 저장소가 빠지지 않는다.
- **docstring 둘** — `workspace_of` · `_sibling_repo_names` 가 «`D6` 밖 이름» 으로 적혀 있던 것을 지금 부르는 곳(`검사 D23` · 공개본)으로 고쳤다. `D6` 은 2026-12-01 부터 자기 이름만 본다.

### 2. 시험

| 시험 | 무엇 |
|---|---|
| `tests/test_worktree_workspace.py` (i) | 떼어 낸 worktree 안 module 루트의 작업공간이 그 worktree 맨 위다 · 맨 위 자신은 종전대로 원래 폴더의 부모다 |
| 〃 (iv) | module 루트의 같은 저장소 집합이 그대로다 · `D6` 자기 이름에 품은 저장소가 든다 |
| 기존 계약 여섯 | 그대로 통과 |

## 변경이력

- **2026-12-17 (2차)** — `worktree_top` 을 더했다 — 조정자 수정 요청(Claude Opus 5.5).
- **2026-12-17** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-rule_monitoring.doc_checker-336` · 조정자 전달)(Claude Opus 5.5).
