---
type: phase
updated: 2026-11-12
status: closed
tag: t907822755941
---

## Phase 231 — 표면 기록의 저장소 이름과 회차 행 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [230](phase_230.md)<!--r566758554844--> · 묶음 [W2 계획서](../../../../Works/hook_log_home/work_plan.md)<!--r382887529695--> 3.1 · 3.2 절 |
| **대기열** | `Q-397` · `Q-408`(저장소 이름) |
| **이행** | 설계 [DD-RM-72]<!--r405974970011--> · [감시범주]<!--r199595199472-->(범주 `D` 기록의 회차 층) — 요구 [SR-45]<!--r779814695026--> |
| **변경 대상** | `scripts/check_surface.py` · 시험 — 짝 Phase: [hooks 168](../../hooks/feature_task/phase_168.md)<!--r622058660467--> |
| **상태** | 닫았다(2026-11-12) — 완료 690차 · 판은 안 올림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/hook_log_home/work_task.md)<!--r274376867304--> 이 갖는다.

### 1. 무엇을 했나 — 구현 1(저장소 이름)

- `repo_name(root)` — 기록 행의 `repo` 는 `harness.original_folder(root)` 의 이름이다 · 어댑터를 못 읽으면 종전 `root.name`. 기록하지 않는 호출(`--log` 없음)은 git 을 부르지 않는다.
- 2026-11-12 측정: `0.spec_worktrees` 의 표면 6 행이 떼어 낸 폴더 이름(`aas-worker-20261112-4`)을 저장소로 적었다 — 옛 행은 고치지 않는다.
- 시험은 hooks [Phase 168](../../hooks/feature_task/phase_168.md)<!--r622058660467--> 의 `tests/test_log_home.py` 가 함께 받는다.

### 2. 무엇을 했나 — 구현 2(회차 행)

- `keep_answer` — 검토가 돈 회차는 모두 한 행이다. 지적 0 이면 등급만(`verdict` 의 `item` · `grade`) · 원문 없음 · 이유와 좌표 없음. 모든 답 행에 지적 수(`findings`)와 부른 길(`via`).
- `keep_failure` — 실패 · 건너뜀 행에도 부른 길.
- 회전 — 지적 0 행은 제 몫(`LOG_ZERO_MAX`)을 따로 갖는다 · 답 · 실패 행 몫(`LOG_MAX`)을 밀지 않는다.
- CLI — `--log` 를 안 주면 hook 과 같은 자리(`default_log` → `harness.log_home`) · `--no-log` 는 쓰지 않음 · `--dry-run` 도 쓰지 않음 · `--via hook|direct`(기본 `direct`). 표면 hook 은 `--via hook` 을 준다 · 전수의 자식은 부모의 부른 길을 받고 부모가 기록하지 않으면 `--no-log` 를 받는다.
- 시험 — `tests/test_surface_rounds.py` 신설 10 · 옛 규칙(«지적 0 은 남지 않는다»)을 박은 시험 둘(`test_surface_log_judged` · `test_surface_log_summary`)을 새 규칙으로 뒤집었다. 고치기 전 코드에서 열하나 실패.
- 건너뜀 행은 분모에 넣지 않는다 — 기록에서 «검토가 돈 회차» 는 `findings` 가 있는 행이다.

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — 묶음 W2 마감 · 판은 안 올림 · 완료 690차.
- **2026-11-12 (2차)** — 구현 2(회차 행 · 회전 몫 · 부른 길 · `--log` 기본값).
- **2026-11-12** — 열었다 · 구현 1.
