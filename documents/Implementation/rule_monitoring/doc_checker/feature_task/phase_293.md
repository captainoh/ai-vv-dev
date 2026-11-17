---
type: phase
updated: 2026-11-17
status: closed
tag: t771223283826
---

## Phase 293 — 장부의 기준 가지는 원래 작업 폴더의 가지 · `land` 는 들이는 가지의 작업 폴더에만 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [292](phase_292.md)<!--r807891170921--> · 경위: 조율형 — [`Q-458` · `Q-459` · `Q-460` 계획서](../../../../Works/ledger_worktree_ops_q458_q460/work_plan.md)<!--r423176909462--> |
| **대기열** | `Q-458` · `Q-459` |
| **이행** | 감시 설계 [DD-RM-79]<!--r220421373998--> «25.1 장부의 꼴»(`land` 를 쓰는 자리) · «25.2 번호를 세는 법»(기준 가지) · 기준 가지 표기를 따르는 [DD-RM-80]<!--r507461917199--> · [DD-RM-82]<!--r185256378122--> |
| **변경 대상** | `scripts/number_ledger.py`(`MAIN` 상수를 걷고 `base_branch` · `need_base` · `branch_worktree` · 쓰는 곳 여섯 · `land` 거부 · `list` 문구 · `check` 건너뜀) · 시험 `tests/test_number_ledger.py`(`LandWhere` · `BaseBranch`) · skill 곁 문서 `skills/doc-work/references/worker_side.md` · 들이기에서 `skills/doc-coordinate/SKILL.md` §4 의 «제 가지에 `main` 합치기» 와 `worker_side.md` 의 같은 뜻 두 자리를 «기준 가지» 로(조정 쪽 결정 2026-11-17 — 그 skill 에는 변경이력 절이 없어 경위는 여기 둔다) |
| **상태** | 닫았다(2026-11-17) — 완료 741차 · 판 `v8.304` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-6` |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_worktree_ops_q458_q460/work_task.md)<!--r223954963569--> 이 갖는다.

### 1. 무엇을 했나

- **기준 가지** — 상수 `MAIN = "main"` 을 걷고 `base_branch` 가 원래 작업 폴더(`git worktree list` 첫 줄)의 `symbolic-ref` 를 답한다 · 가지 없이 있으면 없음.
  쓰는 곳 여섯(`branch_files` · `cmd_open_branch` 의 바탕 커밋 · `new_aliases` · `main_used` 둘 · `changed_files`)이 그것을 쓴다.
- **가지 없는 원래 작업 폴더** — 장부를 고치는 명령(`claim` · `open-branch` · `reserve` · `release` · `close-branch` · `schedule` · `land` · `limit --set`)은 `need_base` 에서 거부한다 · `check` 는 «건너뜀» 을 알리고 통과로 세지 않는다.
- **`land` 를 쓰는 자리** — `--root` 의 가지가 대상 가지가 아니면 쓰지 않고 거부하며, `branch_worktree` 로 그 가지가 꺼내진 작업 폴더를 찍는다.
- **`list`** — «정리할 것(커밋본 있음 — close-branch 가 지운다)».
- **안내** — `worker_side.md` «병렬 가지에서 일한다» 행이 `land` 의 `--root` 를 제 떼어 낸 작업 폴더로 밝힌다.

### 2. 시험

| 시험 | 무엇 |
|---|---|
| `BaseBranch` — 기준 가지 | 기본 가지 `main2` · 옛 `main` 이 뒤에 남은 저장소에서 원래 폴더와 떼어 낸 폴더 모두 `main2` 를 답한다 |
| `BaseBranch` — 거짓 겹침 없음 | 옛 `main` 과 견주면 잡힐 파일이 실제 겹에 없다 · `check` 가 `main2` 에 들어간 번호를 새 번호로 · 계획 밖으로 세지 않는다 |
| `BaseBranch` — detached | 고치는 명령 거부(문구에 detached) · `check` 는 «건너뜀» 이고 «통과» 가 없다 |
| `LandWhere` — 원래 폴더에서 `land` | 거부 · 문구에 그 가지의 작업 폴더 · 원래 폴더에 커밋본을 쓰지 않았다 |
| `LandWhere` — `list` 문구 | 앞으로 감기 뒤 «close-branch 가 지운다» |

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 741차 · `v8.304`) · «기준 가지» 낱말을 skill 세 자리에 맞췄다.

- **2026-11-17** — 최초 작성(작업 단계 · Claude Opus 5.5).
