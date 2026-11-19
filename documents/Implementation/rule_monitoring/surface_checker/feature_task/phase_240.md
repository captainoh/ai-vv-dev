---
type: phase
updated: 2026-11-19
status: draft
---

## Phase 240 — 표면 검토의 돌지 못한 회차 · 떼어 낸 폴더 · 건너뜀 · 시간 초과 · 물음 내용 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md) · 앞 Phase [239](phase_239.md) · 경위: [묶음 계획서](../../../../Works/hook_surface_tools_q480/work_plan.md) |
| **대기열** | `Q-480` 의 일부(분석 `B60`) · `Q-484` · `Q-485` · `Q-486` · `Q-492` |
| **이행** | 감시 설계 [DD-RM-17] «돌지 못한 회차를 남긴다» · «행이 어느 저장소인지 밝힌다» · 화면 요약 줄 · [DD-RM-51] 표 1행 · 시간 초과 안내 · [DD-RM-72] — 같은 묶음에서 설계를 함께 고쳤다 |
| **변경 대상** | `hooks/surface_check_notice.py` · `scripts/check_surface.py` · `tests/test_surface_hook.py` · `tests/test_worktree_workspace.py` · `tests/test_surface_reviewer_guard.py` · `tests/test_check_surface.py` |
| **상태** | 작업 중 — 사슬 층 멈춤 `묶음 1 SDD 층` 에서 조정자 AI 세션의 승인을 기다림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-a` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_surface_tools_q480/work_task.md) 이 갖는다.

### 1. 무엇을 했나

조정자 결정 «묶음 1 계획 — 권고대로»(물음 3 ~ 6 가) 뒤다.

- `B60` — `hooks/surface_check_notice.py` 의 검토자 명령이 없는 갈래가 문서마다 «검토자가 설정되지 않았다» 행을 남긴다.
  - 행 쓰기는 새 `_keep_hook_failure()` 가 맡고 `_keep_reentry_failure()` 는 그것을 부른다(시험이 바꿔 끼우는 이름 · 인자는 그대로).
  - hook 이 쓴 행도 `via: hook` 을 갖고, 회전은 검사기의 `rotate_log()` 를 쓴다 — 검토자 명령이 없는 장치는 Stop 마다 행이 붙기 때문이다.
- Q-484 — `scripts/check_surface.py` 에 `worktree_name()` — 떼어 낸 작업 폴더면 그 이름 · 원래 폴더면 빈 값. `keep_answer()` · `keep_failure()` 가 `worktree` 인자를 받아 값이 있을 때만 키를 둔다 · hook 의 실패 행도 같다. `repo` 는 그대로다.
- Q-485 — `run_one()` 의 «다른 검토가 도는 중» 갈래가 `[표면] 다른 검토가 도는 중 — 건너뛴다 (<rel>) …` 한 줄을 찍는다 · hook 의 `judge()` 는 «건너뛴다» 줄을 말하지 않으므로 검토자 쪽 턴은 늘지 않는다.
- Q-486 — 시간 초과면 `rerun_hint()` 가 «검토 없음 — 지적 0 이 아니다» 와 직접 회차 명령(`--timeout` 은 지금 제한의 두 배와 `RERUN_TIMEOUT` 중 큰 값)을 한 줄 찍는다 · 기록의 까닭은 그대로.
- Q-492 — 요약 줄 바로 아래에 `asked_heads()` 가 `물음: C1 <머리 구절> · C2 <머리 구절>` 꼴의 한 줄을 찍는다 · 머리 구절은 프롬프트의 물음 줄에서 «—» 앞까지 · 숨은 번호는 뺀다.
  - 기록 쪽(조정자 결정 «묶음 1 SDD 층 — 승인 · 물음 가)») — `keep_answer()` 가 `asks` 를 받아 verdict 항목마다 `ask` 칸에 같은 머리 구절을 싣는다 · 지적 0 행은 답 글이 없어 기록만으로 무엇을 물었는지 몰랐다. 화면과 기록은 `asked_head_map()` 한 곳에서 값을 얻는다.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 새 시험을 고치기 «전» 코드로 | `B60` · Q-484 · Q-485(직접 회차) · Q-486 · Q-492 실패 · 대조군 통과 |
| 고친 뒤 시험 파일 · 표면 · hook 묶음 회귀 | 통과 |
| 고친 검사기로 설계 셋 직접 회차 | 셋 다 «물음 2 · 지적 0» · 물음 줄이 찍힌다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 돌지 못한 회차 | 검토자를 부르지 못하거나 끊겨 검토가 없는 회차 — 실패 행으로 남는다 |
| 떼어 낸 작업 폴더 | git worktree — 같은 저장소의 다른 가지를 따로 꺼낸 폴더 |
| 직접 회차 | 사람이나 AI 가 검사기를 손으로 부른 회차 |
