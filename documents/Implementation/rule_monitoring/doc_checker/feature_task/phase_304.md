---
type: phase
updated: 2026-11-20
status: closed
tag: t984219036664
---

## Phase 304 — 장부가 계획서 «변경 대상» 에 적힌 새 Feature 의 첫 Phase 를 발급한다 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [303](phase_303.md)<!--r778386650581--> · 경위: 조율형 — [Q-518 계획서](../../../../Works/ledger_new_feature_q518/work_plan.md)<!--r575827054976--> |
| **대기열** | `Q-518` |
| **이행** | 감시 설계 [DD-RM-79]<!--r220421373998-->(`reserve Phase` 는 두 마디 꼴만 받고, 원래 작업 폴더에 있거나 계획서 «변경 대상» 에 적힌 Feature 를 받는다) |
| **변경 대상** | `scripts/number_ledger.py`(`cmd_reserve` 의 Phase 갈래 · 새 `planned_feature`) · 시험 `tests/test_number_ledger.py`(`NewFeature`) |
| **상태** | 닫았다(2026-11-20) — 완료 794차 · 판 `v8.318` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-j` |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_new_feature_q518/work_task.md)<!--r153986796935--> 이 갖는다.

### 1. 무엇을 했나

- **꼴 검사를 따로 세웠다** — `--feature` 가 `<Unit>/<Feature>` 두 마디가 아니거나 첫 마디가 `documents` · `Implementation` 이면 거부한다. 폴더가 없어도 받게 되어, 지금까지 폴더 검사가 겸하던 일이다.
- **새 Feature 를 받는다** — 원래 작업 폴더에 `feature_task/` 가 없으면 새 `planned_feature` 가 그 가지의 등록 계획서(`plan_at` · `plan_targets`)를 읽어, «변경 대상» 에 `documents/Implementation/<Unit>/<Feature>/` 아래 경로(파일이든 폴더 대상이든)가 있는지 본다. 있으면 발급하고 «새 Feature — 계획서에서 받았다» 한 줄을 덧붙인다.
- **거부 문구** — 있는 Feature 목록에 더해, 새 Feature 면 계획서에 `…/feature_task/` 를 적고 `open-branch <가지> --plan <계획서>` 로 등록하라는 다음 걸음을 찍는다.
- 번호 세기(`issued_max` · `ledger_max`)는 고치지 않았다 — 없는 폴더에서 1 이 나오고, 두 가지는 커밋 전 장부로 1 · 2 로 갈린다(아래 시험이 확인).

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `NewFeature.test_folder_target_issues_first_phase` | 계획서에 새 Feature 의 `feature_task/` 폴더 대상 → `Phase-U.New-1` | 실패 — «Feature 가 없다» |
| `NewFeature.test_file_under_feature_is_enough` | `feature_plan.md` 파일 경로만 적어도 받는다 | 실패 — 〃 |
| `NewFeature.test_new_feature_not_in_plan_refused` | 계획서에 없으면 거부 · 문구에 «계획서» 와 `open-branch` | 실패 — 문구 |
| `NewFeature.test_path_form_refused_even_if_planned` | 경로 전체 꼴은 계획서에 있어도 거부(2026-11-14 사고) | 통과(지킴) |
| `NewFeature.test_two_branches_same_new_feature` | 같은 새 Feature 를 두 가지가 받으면 1 · 2 | 실패 — «Feature 가 없다» |
| `NewFeature.test_reserved_phase_passes_check` | 발급 → 새 Phase 파일 → 장부 대조(`check`) 통과 | 실패 — «Feature 가 없다» |

- 결과: 고치기 전 — 시험만 더한 상태에서 돌렸다: 5 실패 · 1 통과. 고친 뒤 — 장부 시험 전체 통과(2026-11-20 · 작업 단계). 기존 `FeatureAndClose.test_missing_feature_refused` 도 그대로 통과한다.
- 확신도: `Base` 는 `issued_max` 를 고정값으로 갈음한다 — 이 묶음만 Phase 를 실물로 세게 바꿔 끼웠다(없는 폴더에서 1 이 나오는지가 이 묶음의 몫이다).

### 3. 계획대로 되지 않은 것

- 없다 — 코드 · 시험은 계획서 4 · 6 절 그대로 갔다. 들이기에서 달라진 것은 [결과 보고](../../../../Works/ledger_new_feature_q518/walkthrough.md)<!--r120211597685--> 가 갖는다.

## 변경이력

- **2026-11-20 (들이기)** — 닫았다 · 완료 794차 · `v8.318`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 새 Feature | 병렬 가지에서 처음 만드는 `Implementation/<Unit>/<Feature>/` — 들이기 전에는 원래 작업 폴더에 없다 |
| 두 마디 꼴 | `--feature` 인자가 `<Unit>/<Feature>` 처럼 정확히 둘로 나뉘는 꼴 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
