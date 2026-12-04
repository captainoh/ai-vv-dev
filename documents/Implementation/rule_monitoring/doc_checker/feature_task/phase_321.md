---
type: phase
updated: 2026-12-05
status: draft
tag: t345628510784
---

## Phase 321 — 이행표는 크기 문턱에서 뺀다 (2026-12-05)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [320](phase_320.md)<!--r506037655428--> · 경위: 조율형 — [`Q-551` 계획서](../../../../Works/migration_table_size_q551/work_plan.md)<!--r942208044836--> |
| **대기열** | `Q-551` |
| **이행** | 감시 설계 [DD-RM-86]<!--r252669589737--> «빼는 것» 첫 갈래(기계가 만드는 문서 — 줄은 생성기가 세우고 칸은 사람이 채우는 규격버전 이행표도 든다 · 확인할 자리 `TABLE_REL`) |
| **변경 대상** | `scripts/check_docs.py`(`check_doc_size` 한 갈래 · `gen_migration_table.TABLE_REL` 들여오기) · `tests/test_check_d69_doc_size.py` · `documents/documentation_system/051_checks.md`(`D69` 행 침묵 조건) · `documents/.doc_warnings.json`(`D69` 1 → 0) |
| **상태** | 진행 — 코드 · 시험 끝 · 닫기는 멈춤 «Q-551 닫기» 뒤 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/migration_table_size_q551/work_task.md)<!--r178943271608--> 이 갖는다.

### 1. 무엇을 했나

- **`check_doc_size` 가 이행표를 «기계가 만드는 문서» 로 알아본다** — 문서의 루트 기준 경로가 생성기의 `TABLE_REL` 과 같으면 침묵한다. 생성물 `type` · `generated_by` 판정 바로 뒤에 둔다.
- **경로를 검사기에 다시 적지 않았다** — `from gen_migration_table import TABLE_REL as MIGRATION_TABLE_REL` 로 들여온다. 생성기 · `check_all` 15단계 · 이 검사가 한 상수를 본다.
- **들여오기 사슬에 순환이 없다** — `gen_migration_table` 은 `display_language` · `gen_common` 만 들여오고, 둘 다 `check_docs` 를 들여오지 않는다. 시험이 두 차례로 깨끗한 프로세스에서 들여와 본다.
- **가독성 검사는 그대로 돈다** — 이행표의 `검사 W5` 등은 계속 잰다. 빠지는 것은 `검사 D69` 하나다.
- **규격 설명 문장을 맞췄다** — `051_checks.md` 의 `D69` 행 침묵 조건 괄호에 «규격버전 이행표» 한 항목(판 표기는 붙이지 않았다).
- **경고 기준선** — `D69` 1 → 0. 경고가 사라져 그 줄이 빠진 것이다 — 문서를 안 고치고 기준선만 다시 찍은 것이 아니다.

### 2. 시험

`tests/test_check_d69_doc_size.py`

| 시험 | 무엇 |
|---|---|
| 이행표 침묵 | 생성기의 경로에 둔 `type: reference` 문서가 문턱을 넘어도 침묵한다 |
| 옆 문서는 운다 | 같은 폴더 · 같은 `type` · 같은 크기의 다른 문서는 운다 — 빼는 것은 그 경로 하나 |
| 상수 하나 | 검사기의 경로가 생성기의 `TABLE_REL` 과 같은 객체다 |
| 순환 없음 | 깨끗한 프로세스에서 `check_docs` · `gen_migration_table` 을 어느 차례로 들여와도 선다 |
| 편집 순간 · 일괄 | 이행표는 `run_one` 과 `run` 에서 함께 침묵한다 |

## 변경이력

- **2026-12-05** — 열었다(코드 층). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 이행표 | 규격 판마다 따르는 저장소가 할 일을 적은 표 — 줄은 생성기가, 칸은 사람 · AI 가 쓴다 |
| 순환 들여오기 | 두 모듈이 서로를 들여와 어느 한쪽이 먼저 실리면 깨지는 것 |
