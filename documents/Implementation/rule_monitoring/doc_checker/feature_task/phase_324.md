---
type: phase
updated: 2026-12-05
status: closed
tag: t391928589333
---

## Phase 324 — 장부가 «판 올림 예측» 행을 이름 그대로 고른다 (2026-12-05)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [323](phase_323.md)<!--r730827641532--> · 경위: 조율형 — [`Q-567` · `Q-568` 계획서](../../../../Works/ledger_edition_row_push_log_q567_q568/work_plan.md)<!--r716325217147--> |
| **대기열** | [Q-567](../../../../Project_Task/completed_841_870/entry_2026-12-05_q567_q568_ledger_edition_row_push_log.md)<!--r814115677313--> |
| **이행** | 감시 설계 [DD-RM-81]<!--r429800395921--> 의 «행 이름» 구절 — «판 올림 예측» 은 이름이 «같은» 행 |
| **변경 대상** | `scripts/number_ledger.py`(`_named_cells` 새로 · `plan_bumps` · `plan_targets` 가 그것을 쓴다) · `tests/test_number_ledger.py`(`test_edition_row_found_by_exact_name`) |
| **상태** | **닫았다**(2026-12-05) — [완료 855차](../../../../Project_Task/completed_841_870/entry_2026-12-05_q567_q568_ledger_edition_row_push_log.md)<!--r814115677313--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/ledger_edition_row_push_log_q567_q568/work_task.md)<!--r593155296329--> 이 갖는다.

### 1. 무엇을 했나

- **이름이 «같은» 행만 고른다** — 새 도우미 `_named_cells` 가 끝 괄호 병기를 뗀 행 이름이 구조 낱말표의 그 낱말과 같은 행의 칸을 돌려준다.
  - `plan_bumps` 는 그 첫 칸을 쓴다 — 첫 마디 판정(첫 « — » 앞)은 그대로다.
  - `plan_targets` 도 같은 도우미를 쓴다 — 종전에 그 자리에 있던 같은 규칙을 옮긴 것이라 뜻은 그대로다.
  - 근거: 옛 꼴 «판 올림» 이 «든» 행으로 찾아, «판 올림 때 더할 파일» 행이 앞에 오면 그 칸을 읽었다(완료 853차 착수에서 실측).
- **바뀌지 않는 것** — «제공 · 필요» · «사슬 항목» 은 «포함» 그대로 · 낱말표(옛 꼴 «판 올림» 을 받는다) · 알림 문장.

### 2. 시험

`tests/test_number_ledger.py` 의 `test_edition_row_found_by_exact_name` — 시험을 먼저 써 첫 단언이 실패하는 것을 본 뒤 고쳤다.

| 단언 | 무엇 |
|---|---|
| 행 차례 | «판 올림 때 더할 파일» 이 앞에 와도 «판 올림 예측» 칸을 읽는다 |
| 품은 이름 | «판 올림 실제 횟수» 하나뿐이면 «판정 못 함»(`None`) |
| 옛 꼴 | 행 이름 «판 올림» 은 읽는다 |
| 끝 병기 | «판 올림 예측 (edition forecast)» 은 읽는다 |

`EnglishRowNames` · `test_edition_read_from_first_phrase` · «변경 대상» 시험은 그대로 통과한다.

## 변경이력

- **2026-12-05 (닫기)** — 닫았다 — 완료 855차. Claude (Opus 5.5).

- **2026-12-05** — 열었다(코드 층) — 대기열 `Q-567` 안 (가)(조정자 «Q-567 묶음 계획 승인» · «Q-567 SDD 승인»). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 끝 괄호 병기 | 행 이름 끝에 괄호로 붙인 다른 언어 낱말 — 맞댈 때 떼고 본다 |
| 옛 꼴 | 낱말표에서 받기만 하고 새로 쓰지 않는 옛 이름 |
