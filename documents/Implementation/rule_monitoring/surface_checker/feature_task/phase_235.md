---
type: phase
updated: 2026-11-13
status: closed
tag: t287811273287
---

## Phase 235 — 위반만 찾은 회차에도 검토자 원문을 남긴다 (2026-11-13)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [234](phase_234.md)<!--r767449092184--> · 경위: 조율형 Phase B — 묶음 [`W13` 계획서](../../../../Works/surface_answer_keep_w13/work_plan.md)<!--r503756320593--> 조율표 |
| **대기열** | `Q-421` |
| **변경 대상** | `scripts/check_surface.py` `keep_answer`(원문 조건 · 주석) · 시험 `tests/test_surface_log_summary.py` 한 개 |
| **상태** | 닫았다(2026-11-13) — 완료 702차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261113_7` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/surface_answer_keep_w13/work_task.md)<!--r944371713268--> 이 갖는다.

### 1. 무엇이 문제였나

`keep_answer` 는 원문을 등급이 «통과» 아닌 항목이 있을 때(`hard`)만 실었다.
위반만 찾은 회차(«통과» + `Yes`)는 화면에 «위반» 으로 뜨는데, 통과 항목의 `why` 가 `Yes` · `No` 뿐이라 검토자의 이유 문장이 기록 어디에도 없었다.
설계는 묶음 `W13` 설계 층에서 감시 설계 `010` `§1` 의 «미정» 을 «원문은 지적 1 이상 회차에» 로 풀었다 — 이 Phase 는 그것을 이행한다.

### 2. 무엇을 했나

- **원문 조건** — `answer if hard` → `answer if found`. `found` 는 행을 남기는 조건과 같은 값이라 «세는 조건 · 남기는 조건 · 싣는 조건» 이 하나가 됐다.
- **`hard` 를 걷었다** — 그 함수 안에서 이 한 자리만 썼다(`grep -n "hard" scripts/check_surface.py` → 0 건).
- **주석** — «원문은 «어긋난 회차» 에만 — 전량을 담으면 부피가 커 아무도 안 읽는다» 를 새 규범과 그 까닭으로 바꿨다. 설계와 반대말을 하는 주석이 남으면 다음 사람이 옛 규칙을 따른다(조정자 지적).
- **시험** — 옛 규칙을 지키던 `test_pass_only_round_keeps_no_full_answer` 를 `test_violation_only_round_keeps_full_answer` 로 바꿨다(«통과» + `Yes` 회차의 `answer` 가 원문과 같다).
  지적 0 회차에 원문이 없는 것은 `test_surface_log_judged.py` 의 `test_passing_round_keeps_grades_only` 가, 어긋난 회차는 `test_bad_round_keeps_full_answer` 가 그대로 받는다.
- 새 설계 항목은 없다 — `implements` 는 그대로다.

### 3. 확인

`python -m pytest tests -q -k surface` — 통과(2026-11-13).

## 변경이력

- **2026-11-13 (닫음)** — 닫았다 — 묶음 `W13` 마감 · 완료 702차.
- **2026-11-13** — 열었다 · 구현(묶음 `W13` 구현 층).
