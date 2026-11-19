---
type: phase
updated: 2026-11-19
status: closed
tag: t543204491760
---

## Phase 300 — `검사 R6` 이 git 이 있을 때 이름 목록 대신 시험 · 문서 폴더만 건너뛴다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [299](phase_299.md)<!--r700831351681--> · 경위: 조율형 — [묶음 (4) 계획서](../../../../Works/checker_design_q498_q504/work_plan.md)<!--r815680083721--> |
| **대기열** | `Q-501` |
| **이행** | 감시 설계 [DD-RM-25]<!--r159520905471-->(«git 이 무시하는 파일은 세지 않는다» — 시험 폴더와 문서 폴더는 git 과 무관하게 건너뛴다) |
| **변경 대상** | `scripts/check_docs.py`(`check_src_coverage`) · 시험 `tests/test_src_dirs.py` |
| **상태** | 닫았다(2026-11-19) — 완료 778차 · 판 `v8.310` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-j` |

### 조정 기록

조정 기록은 [진척](../../../../Works/checker_design_q498_q504/work_task.md)<!--r707704214937--> 이 갖는다.

### 1. 무엇을 했나

- **이름 목록은 git 밖에서만** — `check_src_coverage` 가 git 이 보는 파일을 얻으면(`_git_visible`) 이름 목록(`SRC_SKIP`) 대신 문서 폴더(`docs` 인자)와 시험 폴더(`testing_dirs`)만 이름으로 건너뛴다. git 밖이면 지금처럼 이름 목록 전체로 물러선다.
- 결과: 추적되는 `build/` · `cache/` · `output/` 안의 소스도 목록 밖으로 센다 — 감시 설계의 어긋남 줄(2026-11-10)이 짚던 몫이다.
- 문서 폴더를 남긴 까닭: 이 저장소의 `documents/` 아래 추적되는 측정 스크립트를 세면 목록 밖이 7 → 24 로 문턱(10)을 넘었다(2026-11-19 실측 · 묶음 계획서 3.2 절).

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `TestGitIgnoredIsNotSource.test_tracked_name_list_folder_is_counted` | git 저장소에서 추적되는 `build/` 안 소스가 문턱 이상이면 `R6` | 실패(침묵) |
| `TestGitIgnoredIsNotSource.test_tracked_documents_scripts_are_silent` | 추적되는 문서 폴더의 스크립트는 세지 않는다 | 통과(지킴) |
| `TestOutOfListIsReported.test_name_list_without_git` | git 밖이면 `build/` 를 건너뛴다 — 물러서기 | 통과(지킴) |

고치기 전 — `tests/test_src_dirs.py` 1 실패 · 12 통과. 고친 뒤 — `tests/test_src_dirs.py` · `tests/test_check_r3_test_dirs.py` · `tests/test_check_r4.py` 48 통과(2026-11-19 · 작업 단계).
여섯 저장소(이 저장소 · `md_to_video` · `triangle_game` · `supabase2` · `firebase_proj` · `cloudflare_proj`)에 고친 검사를 읽기만으로 돌려 결과가 고치기 전과 같음을 확인했다 — `triangle_game` 의 `R6` 11건은 원래 있던 것이다.

### 3. 계획대로 되지 않은 것

- 회귀 13단계는 코드를 이미 가지 안에 커밋해 «코드 변경이 없다» 로 건너뛰었다 — 시험 전체를 따로 돌렸다(묶음 결과 보고 2 절).
- 판 거름(`CODE_SINCE`)에 `R6` 을 적지 않았다 — 열쇠가 코드 단위라 이미 울던 `R6` 까지 걸러진다(변경로그 `v8.310`).

## 변경이력

- **2026-11-19 (닫음)** — 들이기 · 완료 778차 · 판 `v8.310`(Claude Opus 5.5).

- **2026-11-19** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 이름 목록 | git 이 없을 때 «소스가 아닌 폴더» 로 건너뛰는 이름들(`SRC_SKIP`) |
| 물러서기 | git 이 없을 때 이름 목록으로 대신 판정하는 것 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
