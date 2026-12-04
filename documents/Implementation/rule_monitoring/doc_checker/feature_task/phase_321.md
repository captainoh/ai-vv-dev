---
type: phase
updated: 2026-12-05
status: closed
tag: t345628510784
---

## Phase 321 — 이행표는 크기 문턱에서 뺀다 (2026-12-05)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [320](phase_320.md)<!--r506037655428--> · 경위: 조율형 — [`Q-551` 계획서](../../../../Works/migration_table_size_q551/work_plan.md)<!--r942208044836--> |
| **대기열** | [Q-551](../../../../Project_Task/completed_841_870/entry_2026-12-05_q551_migration_table_size.md)<!--r515553603473--> |
| **이행** | 감시 설계 [DD-RM-86]<!--r252669589737--> «빼는 것» 첫 갈래(기계가 만드는 문서 — 줄은 생성기가 세우고 칸은 사람이 채우는 규격버전 이행표도 든다 · 확인할 자리 `TABLE_REL`) |
| **변경 대상** | `scripts/check_docs.py`(`check_doc_size` 한 갈래 · `migration_table_path.TABLE_REL` 들여오기) · `scripts/migration_table_path.py`(새 모듈) · `scripts/gen_migration_table.py`(`TABLE_REL` 을 그 모듈에서 들여온다) · `tests/test_check_d69_doc_size.py` · `documents/documentation_system/051_checks.md`(`D69` 행 침묵 조건) · `documents/.doc_warnings.json`(`D69` 1 → 0) |
| **상태** | **닫았다**(2026-12-05) — [완료 851차](../../../../Project_Task/completed_841_870/entry_2026-12-05_q551_migration_table_size.md)<!--r515553603473--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/migration_table_size_q551/work_task.md)<!--r178943271608--> 이 갖는다.

### 1. 무엇을 했나

- **`check_doc_size` 가 이행표를 «기계가 만드는 문서» 로 알아본다** — 문서의 루트 기준 경로가 생성기의 `TABLE_REL` 과 같으면 침묵한다. 생성물 `type` · `generated_by` 판정 바로 뒤에 둔다.
- **경로는 작은 모듈 한 곳이다** — `scripts/migration_table_path.py` 가 `TABLE_REL` 하나만 갖고 표준 라이브러리만 쓴다. 검사기는 `from migration_table_path import TABLE_REL as MIGRATION_TABLE_REL`, 생성기는 같은 상수를 들여와 `gen_migration_table.TABLE_REL` 이름을 지킨다(`check_all` 15단계 · `edition_step` 이 그 이름을 쓴다).
- **검사기는 생성기 전용 모듈을 싣지 않는다** — 처음엔 생성기에서 상수를 들여와 `check_docs` 가 `gen_common` 을 간접으로 실었다. 닫기 중 신선도 판정에서 SDD_RM §22.1 · §23.1 의 경계와 어긋남을 찾아 상수를 작은 모듈로 옮겼다(조정자 «두 줄 처리 — (나)»). 순환도 없다.
- **가독성 검사는 그대로 돈다** — 이행표의 `검사 W5` 등은 계속 잰다. 빠지는 것은 `검사 D69` 하나다.
- **규격 설명 문장을 맞췄다** — `051_checks.md` 의 `D69` 행 침묵 조건 괄호에 «규격버전 이행표» 한 항목(판 표기는 붙이지 않았다).
- **경고 기준선** — `D69` 1 → 0. 경고가 사라져 그 줄이 빠진 것이다 — 문서를 안 고치고 기준선만 다시 찍은 것이 아니다.

### 2. 시험

`tests/test_check_d69_doc_size.py`

| 시험 | 무엇 |
|---|---|
| 이행표 침묵 | 생성기의 경로에 둔 `type: reference` 문서가 문턱을 넘어도 침묵한다 |
| 옆 문서는 운다 | 같은 폴더 · 같은 `type` · 같은 크기의 다른 문서는 운다 — 빼는 것은 그 경로 하나 |
| 상수 하나 | 검사기 · 생성기의 경로가 `migration_table_path.TABLE_REL` 과 같은 객체다 |
| 순환 없음 | 깨끗한 프로세스에서 `check_docs` · `gen_migration_table` 을 어느 차례로 들여와도 선다 |
| 경계 | 깨끗한 프로세스에서 `check_docs` 만 들여오면 `gen_common` · `gen_migration_table` 이 실리지 않는다 |
| 표준 라이브러리만 | 경로 모듈의 들여오기가 `__future__` 뿐이다 |
| 편집 순간 · 일괄 | 이행표는 `run_one` 과 `run` 에서 함께 침묵한다 |

## 변경이력

- **2026-12-05 (3차)** — 경로 상수를 `scripts/migration_table_path.py` 로 옮겼다 · 시험 둘을 더했다(조정자 «Q-551 설계 2 승인»). Claude (Opus 5.5).

- **2026-12-05 (2차)** — 닫았다 — 완료 851차 · 조정자 «Q-551 닫기 승인»(사람 위임 «aas 위임 — 사슬 승인 포함 (Recommended)» 안). Claude (Opus 5.5).

- **2026-12-05** — 열었다(코드 층). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 이행표 | 규격 판마다 따르는 저장소가 할 일을 적은 표 — 줄은 생성기가, 칸은 사람 · AI 가 쓴다 |
| 순환 들여오기 | 두 모듈이 서로를 들여와 어느 한쪽이 먼저 실리면 깨지는 것 |
