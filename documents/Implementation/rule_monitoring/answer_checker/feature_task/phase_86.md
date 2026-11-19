---
type: phase
updated: 2026-11-19
status: closed
tag: t765438623786
---

## Phase 86 ✅ — 답변 기록 행에 저장소 · 떼어 낸 작업 폴더 칸 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r768323328709--> · 앞 Phase [85](phase_85.md)<!--r895393496382--> · 경위: [묶음 계획서](../../../../Works/hook_h12_answer_log_q493/work_plan.md)<!--r796166340703--> |
| **대기열** | `Q-494` 전체 |
| **이행** | 감시 설계 [DD-RM-72]<!--r405974970011--> — «기록 행이 밝히는 저장소 이름» · «떼어 낸 작업 폴더 이름을 다른 칸에» 를 답변 기록에서도 지킨다(규범은 이미 두 기록을 다뤘다) |
| **변경 대상** | `scripts/check_answer.py` · `tests/test_worktree_workspace.py` |
| **상태** | 닫았다(2026-11-19) — 층 `묶음 (1) SDD 층` 을 조정자 AI 세션이 승인 · 완료 780차 · 배포는 없다(hook 은 원래 작업 폴더에 들어가는 순간 반영된다) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-g` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_h12_answer_log_q493/work_task.md)<!--r976813150632--> 이 갖는다.

### 1. 무엇을 했나

조정자 결정 «묶음 (1) 계획 — 권고대로 · Q-493 은 사람에게 올림»(물음 1 · 2 가) 뒤다.

- `scripts/check_answer.py` — 새 함수 둘: `_original_folder`(공용 `harness.original_folder` 의 답 · 어댑터가 없으면 `None`) · `_folder_keys`(`repo` 는 원래 작업 폴더 이름 · `worktree` 는 떼어 낸 폴더에서만).
- `_run` 이 기록할 때 원래 작업 폴더를 한 번만 묻고, 그 답을 기록 자리(`_log_dir(root, orig)`)와 행의 칸에 함께 쓴다 — 턴마다 git 부르기가 늘지 않는다.
  `_log_dir(root)` 를 혼자 부르면 종전대로 스스로 묻는다(`_ASK` 표지).
- `write_log` 가 `folder` 인자를 받아 `harness` 다음에 칸을 둔다 · 손으로 준 `--log` 회차도 같다.
- 본보기는 표면 검토 기록의 `check_surface.repo_name` · `worktree_name` 이다 — `harness.py` 는 고치지 않았다(조정자 물음 2 가).

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 새 시험 `TestAnswerRowNamesTheWorktree` 둘을 고치기 «전» 코드로 | 실패 — `None != 'spec'`(행에 `repo` 가 없다) |
| 고친 뒤 시험 파일 · 답변 · 기록 자리 · harness 어댑터 묶음 | 통과(76) |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 원래 작업 폴더 | 공통 `.git` 을 가진 그 저장소의 본래 폴더 |
| 떼어 낸 작업 폴더(worktree) | 같은 저장소를 다른 폴더에 하나 더 꺼내 놓은 작업 사본 |
