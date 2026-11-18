---
type: phase
updated: 2026-11-18
status: closed
tag: t814484331987
---

## Phase 297 — 장부의 «계획 밖» 판정 틈 넷 — 같은 이름의 행 · «/» 없는 이름 · 공유 파일 행 · 무시 규칙 (2026-11-18)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [296](phase_296.md)<!--r358692176177--> · 경위: 조율형 — [장부 틈 넷 계획서](../../../../Works/ledger_plan_gaps/work_plan.md)<!--r132329707285--> |
| **대기열** | 없음(조정자 메모의 후보를 이 묶음이 다룸) |
| **이행** | 감시 설계 [DD-RM-80]<!--r507461917199-->(같은 이름의 행 · «/» 없는 파일 이름) · [DD-RM-82]<!--r185256378122-->(공유 파일 행) · [DD-RM-79]<!--r220421373998--> 25.1 절(무시 규칙 확인) |
| **변경 대상** | `scripts/number_ledger.py`(`plan_rows` · `plan_targets` · `_resolve` · 새 `file_name` · 새 `plan_shared` · `outside_plan` · 새 `warn_unignored` · `cmd_claim` · `cmd_open_branch`) · 시험 `tests/test_number_ledger.py`(`PlanGaps`) |
| **상태** | 닫았다(2026-11-18) — 완료 761차 · 판 `v8.307` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261118-4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_plan_gaps/work_task.md)<!--r115379933506--> 이 갖는다.

### 1. 무엇을 했나

- **틈 1 — 같은 이름의 행** — `plan_rows` 가 같은 이름의 머리글 행을 « · » 로 이어 붙인다(첫 행이 앞) · `plan_targets` 가 그 결과의 «변경 대상» 칸을 읽는다.
- **틈 2 — «/» 없는 이름** — `_resolve` 가 파일 이름(`file_name` — 알려진 확장자 · 점으로 시작하는 이름)이 루트 · `scripts/` · `hooks/` 어디에도 없으면 루트 기준 경로(«새로 만듦»)로 받는다.
- **틈 3 — 공유 파일 행** — `plan_shared` 가 계획서 «들이기 단계에서 고칠 공유 파일» 행의 파일과 폴더 접두를 내고, `outside_plan` 이 그것을 고정 목록에 «더해» 센다 · 겹침 판정 다섯 자리는 `plan_targets` 만 쓰므로 그 행이 들지 않는다.
- **틈 4 — 무시 규칙** — `warn_unignored` 가 `git check-ignore` 로 `.ledger/pending/` 을 보고, 안 걸리면 넣을 줄을 찍는다 · `claim` · `open-branch` 가 성공한 뒤 부른다 · `.gitignore` 는 고치지 않는다.

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `PlanGaps.test_rows_of_same_name_are_joined` | 두 행의 «변경 대상» 이 한 칸 · 두 파일 | 실패 |
| `PlanGaps.test_second_target_row_is_inside_plan` | 둘째 행의 파일이 계획 밖이 아니다 | 실패 |
| `PlanGaps.test_missing_root_name_with_extension_is_a_path` | 없는 `AGENTS.md` · `.editorconfig` 가 파일 · 함수 이름 · 판 번호는 아니다 | 실패 |
| `PlanGaps.test_shared_row_is_inside_plan` | 행의 파일 · 점 이름 · 폴더 아래가 계획 밖이 아니다 · 고정 목록은 행이 있어도 깔린다 · 그 밖은 운다 | 실패 |
| `PlanGaps.test_claim_and_open_branch_say_pending_not_ignored` | 줄이 없으면 둘 다 알리고 0 · `.gitignore` 는 그대로 | 실패 |
| `PlanGaps.test_shared_row_is_not_overlap` | 그 행은 겹침에 안 든다 — 지킴 | 통과(지킴) |
| `PlanGaps.test_quiet_when_pending_ignored` | 줄이 있으면 조용하다 — 지킴 | 통과(지킴) |

장부 시험 전체 59 통과(2026-11-18 · 작업 단계).

### 3. 계획대로 되지 않은 것

- 계획서 «변경 대상» 의 `phase_NN.md` 를 받은 번호로 고쳐 적었다 — 경위는 [결과 보고](../../../../Works/ledger_plan_gaps/walkthrough.md)<!--r361012274772--> 2 절

## 변경이력

- **2026-11-18** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 공유 파일 행 | 계획서 머리글 «들이기 단계에서 고칠 공유 파일» 행 |
| 무시 규칙 | `.gitignore` — git 이 커밋 대상으로 보지 않는 경로 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
