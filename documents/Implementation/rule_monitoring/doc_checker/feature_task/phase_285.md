---
type: phase
updated: 2026-11-14
status: closed
tag: t836713512156
---

## Phase 285 — 번호 장부 스크립트 · 들이기 검사(`check_all` 20단계) · `검사 D55` 의 장부 발급 · 세션 시작 알림 (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [284](phase_284.md)<!--r908029004590--> · 묶음 [`W20` 계획서](../../../../Works/number_ledger_w20/work_plan.md)<!--r273612796532--> 8 절 실행 차례 D |
| **대기열** | `Q-437` — 대기열을 거치지 않고 묶음 `W20` 이 열고 닫았다 |
| **이행** | 감시 설계 [DD-RM-79]<!--r220421373998--> 번호 장부 · [DD-RM-80]<!--r507461917199--> 병렬 후보 |
| **변경 대상** | 새 `scripts/number_ledger.py` · `scripts/gen_tags.py`(`alias_issued`) · `scripts/check_all.py`(20단계 · `STEP_SINCE`) · `scripts/check_docs.py`(`검사 D55`) · `hooks/session_handoff_notice.py`(`ledger_lines`) · `.gitignore` · 새 시험 `tests/test_number_ledger.py` |
| **상태** | 닫았다(2026-11-14) — 완료 713차 · 판 `v8.299` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261113-7` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/number_ledger_w20/work_task.md)<!--r864471882194--> 이 갖는다.

### 1. 무엇을 했나

- **장부 스크립트** `number_ledger.py` — `claim`(`--takeover`) · `open-branch`(겹치면 거부 · `--allow-overlap <사유>`) · `reserve`(다섯 계열 · 배타 생성) · `release` · `list` · `land` · `candidates`(세 겹 확신도) · `check`.
  - 커밋하지 않는 것(주인 · 병렬 가지 · 커밋 전 발급)은 모두 `.ledger/pending/` 안 — 그 폴더만 무시 규칙에 들었다.
  - 호출자 확인: `CLAUDE_CODE_HOST_SESSION_ID` → 작업 폴더의 표지 파일 `.number_ledger_session` → 둘 다 없으면 쓰지 않고 멈춘다. 주인이 아니면 거부하고 `claim --takeover` 를 찍는다.
  - `--root` 를 명령 뒤에도 받는다 — `check_all` 은 루트를 맨 끝에 붙인다.
- **발급 최대** — `gen_tags.alias_issued` 로 `queue_issued` 의 닻 읽기를 접두만 바꿔 쓴다(대기열 함수는 그것을 부른다). Phase 는 `gen_work_task_index.next_phase`.
- **`check_all` 20단계 «장부 대조»** — 장부가 없거나 병렬 가지가 아니면 이유와 함께 «건너뜀». `STEP_SINCE` 에 `v8.299`.
- **`검사 D55`** — 장부가 발급한 대기열 번호를 «발급됨» 으로 센다 — 이어짐 판정에 넣는다.
- **세션 시작 hook(`hook H1`)** — 원래 작업 폴더에 장부가 있으면 주인 · 커밋 전 발급 수 · 이 가지가 병렬 가지인가 · 이 가지 몫 번호를 알린다.
- **시험**(19건) — 호출자 모름 · 표지 파일 · 주인 아님과 넘겨받기 · 등록 안 된 가지 · 다섯 계열과 자리수 · 동시 발급 80 → 80 · 커밋 전 발급이 `git status` 에 안 보임 · release · 장부 밖 번호와 남의 몫 번호 막힘 · land 뒤 앞으로 감기 통과와 정리 · 안 쓴 번호 warning · 새 Phase 파일 · 건너뜀 이유 · 겹침 거부와 사유 기록 · 병렬 후보 · `D55` 재료 · hook · 실물 저장소의 발급 최대.

### 2. 구현에서 설계를 바로잡은 것

- 처음 설계는 주인과 병렬 가지를 `.ledger/` 맨 위에 두었다 — 그러면 원래 작업 폴더에 미커밋 파일이 생겨 [SR-209]<!--r810789761507--> 의 «미커밋 변경으로 잡히지 않는 자리» 가 깨진다. `pending/` 안으로 옮기고 감시 설계를 고쳤다(사람 검토).

## 변경이력

- **2026-11-14 (닫음)** — 닫았다 — 묶음 `W20` 마감 · 판 `v8.299` · 완료 713차.
- **2026-11-14** — 열었다.
