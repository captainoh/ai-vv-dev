---
type: phase
updated: 2026-11-20
status: closed
tag: t599926595203
---

## Phase 5 — 표면 검사기 · 답변 측정의 알림을 표시 언어로 · 결합 셋을 표지로 `Q-509` 구현 묶음 2-4b (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 조율 [묶음 2-4b 계획서](../../../../Works/multilingual_surface_notices/work_plan.md)<!--r269014180164--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-RM-88]<!--r640568254027--> · [DD-RM-89]<!--r100471352443--> · [DD-RM-90]<!--r368846094551--> — 요구 [SR-222]<!--r381887520336--> · [SR-223]<!--r691588210526--> · [SR-225]<!--r303428930019--> |
| **변경 대상** | `scripts/check_surface.py` · `hooks/surface_check_notice.py` · `scripts/measure/count_c2_target.py` · `scripts/check_answer.py` · `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `check_surface.*` · `check_answer.*`) · 그 시험 |
| **상태** | 닫았다(2026-11-21) — 완료 800차 · 판 그대로(`v8.319`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_surface_notices/work_plan.md)<!--r269014180164--> «결정» 표와 [진척](../../../../Works/multilingual_surface_notices/work_task.md)<!--r430976543456--> 이 갖는다.

### 1. 무엇을 하나

- **표면 검사기의 화면 알림을 사전으로** — 표시 언어는 그 루트의 `display_language.bind` · 한국어 문장은 글자 그대로.
- **결합 셋을 표지로** — 회차 줄에 `[check_surface:round doc= asked= findings=]` · 건너뛴 줄에 `[check_surface:skip]`. 계측의 회차 읽기(`SUMMARY`) · hook `H10` 의 «건너뛴다» 거르기와 «지적 N»(`FINDING`)이 표지로 찾고 옛 한국어 줄도 받는다.
- **답변 측정의 화면 알림 여섯을 사전으로** — 측정 규칙의 낱말은 `Q-519` 몫.
- **시험** — 화면 문장 단언을 이름 · 표지 단언으로 · 영어 저장소에서 화면 문장이 영어.

### 2. 결과

- `check_surface` 의 화면 알림을 사전으로(이름 `check_surface.*` 24 · 한국어 글자 그대로 · 영어도 이 묶음) — 표시 언어는 `main` 에서 그 루트로 묶는다.
- 결합 셋을 표지로 — 회차 줄에 `[check_surface:round doc= asked= findings=]` · 건너뛴 줄 셋에 `[check_surface:skip]`. 계측 `measure/count_c2_target` 은 `ROUND` 표지로 · hook `H10` 은 `SKIP_TAG` · `FINDING` 표지로 찾고 옛 한국어 줄도 받는다.
- `check_answer` 의 화면 알림 여섯을 사전으로 — 첫 알림 전에 묶는다 · 측정 규칙의 낱말은 `Q-519` 몫으로 그대로.
- 시험 — 새 `test_surface_refind_markers`(두 언어 · 옛 줄) · 화면 문장 단언을 이름 · 표지로 · 회귀 전체 통과 · 영어 저장소에서 두 도구의 화면이 영어(2026-11-20).

### 변경이력

- **2026-11-21** — 결과를 채우고 닫았다 · 완료 800차(Claude Opus 5.5).

- **2026-11-20** — 열었다 — 장부 발급 `Phase-rule_monitoring.display_language-5`(Claude Opus 5.5).
