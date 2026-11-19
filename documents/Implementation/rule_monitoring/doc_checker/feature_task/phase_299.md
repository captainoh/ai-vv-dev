---
type: phase
updated: 2026-11-19
status: closed
tag: t700831351681
---

## Phase 299 — 장부가 계획서 «변경 대상» 의 «/» 로 끝나는 폴더를 폴더 대상으로 읽는다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [297](phase_297.md)<!--r814484331987--> · 경위: 조율형 — [Q-491 계획서](../../../../Works/ledger_phase_folder_q491/work_plan.md)<!--r783983084458--> |
| **대기열** | `Q-491` |
| **이행** | 감시 설계 [DD-RM-80]<!--r507461917199-->(폴더 대상 · 겹침) · [DD-RM-82]<!--r185256378122-->(계획 밖에서 폴더 대상이 그 아래 파일을 품는다) |
| **변경 대상** | `scripts/number_ledger.py`(`_resolve` · 새 `under` · `overlap` · `plan_shared` · `outside_plan`) · 시험 `tests/test_number_ledger.py`(`FolderTarget`) |
| **상태** | 닫았다(2026-11-19) — 완료 775차 · 판 `v8.309` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-e` |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_phase_folder_q491/work_task.md)<!--r574744096742--> 이 갖는다.

### 1. 무엇을 했나

- **폴더 대상** — `_resolve` 가 «/» 로 끝나는 백틱 낱말을 끝 «/» 를 붙인 채(`docs/ft/`) 집합에 둔다. 반환 모양은 그대로라 쓰는 곳 다섯(열기 · 스케줄 · 병렬 후보 · 들이기 검사의 겹침 · 계획 밖)이 같은 집합을 받는다.
- **겹침** — `overlap` 이 같은 경로에 더해, 한쪽 폴더 대상 아래의 다른 쪽 경로(파일이든 폴더든)를 겹침으로 낸다 · 경로 접두라 `docs/ftx.md` 는 `docs/ft/` 아래가 아니다(새 `under`).
- **계획 밖** — `outside_plan` 이 폴더 대상으로 시작하는 파일을 계획 안으로 센다.
- **공유 파일 행** — `plan_shared` 가 `_resolve` 의 폴더 대상을 그대로 접두로 쓰고, 끝 «/» 없는 있는 폴더도 지금처럼 접두로 받는다 · 같은 접두는 한 번만.
- 추정 겹(`queue_items` — `Project_Task` 예정 칸)도 같은 `_resolve` 를 써서 폴더 대상을 받는다(조정자 물음 5 (가)).

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `FolderTarget.test_folder_target_reads_as_prefix` | `docs/ft/` 가 폴더 대상 · 폴더↔파일 · 폴더↔폴더 겹침 · 글자 접두는 아니다 | 실패 |
| `FolderTarget.test_file_under_folder_target_is_inside_plan`(T1) | 폴더 아래 Phase 파일은 계획 밖이 아니다 · 그 밖 파일은 운다 | 실패 — «계획 밖: docs/ft/phase_9.md» 재현 |
| `FolderTarget.test_folder_plan_overlaps_file_plan_on_open`(T2) | 폴더 계획 · 그 아래 파일 계획 — `open-branch` 거부 | 실패 |
| `FolderTarget.test_schedule_puts_folder_and_file_in_other_waves`(T3) | 같은 둘이 다른 물결 | 실패 |
| `FolderTarget.test_actual_change_overlaps_folder_plan`(T4) | 열린 가지의 실제 변경이 폴더 계획과 겹친다 | 실패 |
| `FolderTarget.test_folder_without_slash_is_not_a_folder_target`(T5) | 끝 «/» 없는 있는 폴더는 폴더 대상이 아니다 — 지킴 | 통과(지킴) |
| `FolderTarget.test_shared_row_folder_not_doubled`(T6) | 공유 행의 폴더 접두가 두 번 붙지 않는다 — 지킴 | 통과(지킴) |

고치기 전 — 같은 작업 폴더에서 `scripts/number_ledger.py` 만 바탕 커밋의 것으로 바꿔 돌렸다: 5 실패 · 2 통과. 고친 뒤 — 장부 시험 전체 통과 · `tests/test_check_d55.py` 통과(2026-11-19 · 작업 단계).

### 3. 계획대로 되지 않은 것

- 시험 `test_actual_change_overlaps_folder_plan` 을 처음 쓸 때 계획서를 만들기 전에 원래 작업 폴더를 커밋해 빈 커밋으로 깼다 — 시험 차례를 고쳐 다시 «고치기 전 실패» 를 확인했다.

## 변경이력

- **2026-11-19** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 폴더 대상 | «변경 대상» 에 «/» 로 끝나게 적은 폴더 — 장부가 그 아래 경로 전부로 읽는다 |
| 경로 접두 | 경로가 그 폴더 «안» 에 있는가 — 글자만 같은 `docs/ftx.md` 는 `docs/ft/` 안이 아니다 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
