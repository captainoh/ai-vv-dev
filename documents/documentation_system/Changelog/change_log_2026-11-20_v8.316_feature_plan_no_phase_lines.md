---
type: changelog_entry
updated: 2026-11-20
status: reviewed
tag: t773734623924
---

# 2026-11-20 · v8.316 — Phase 를 닫을 때 Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | [체계 §5.1]<!--r682374265893--> «변경이력 분리» 예외 — 셋째 대상 문단 · `ADR-DS-0033` |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | 박제 — 그 판의 사실이다 · 고치지 않는다 |
| **경위** | 대기열 `Q-513` · [계획서](../../Works/feature_plan_phase_lines_q513/work_plan.md)<!--r618721517033--> |

## 왜 올리나

규격 [판올림판정]<!--r822839541044--> 의 네 갈래 가운데 하나가 예다.

- **규격 문장이 바뀌었다** — Phase 를 닫을 때 그 Feature 계획서 변경이력(또는 짝 `CHANGELOG.md`)에 Phase 링크 한 줄을 쓰지 않는다. 그 링크는 생성물 Phase 색인(`feature_task.md`)이 갖는다.
- 함께 바뀐 것: 공통 계약 `phase-to-feature-plan` 의 링크 항목이 계획서 · 짝 파일 대신 Phase 색인을 본다(설계 [DD-RM-05]<!--r442485736559--> 예) · skill `doc-impl` «Phase 를 닫을 때» 가 다섯에서 넷이 되었다.
- 근거: 큰 계획서 변경이력의 40~54% 이상이 Phase 줄이었고(2026-11-20 · 첫 줄만 셈), 같은 링크를 Phase 파일과 생성물 색인이 이미 가졌다.
- 결정과 버린 대안: [ADR-DS-0033](../Decisions/ADR-DS-0033_feature_plan_no_phase_lines.md)<!--r683780466469-->

## 따르는 쪽이 할 일

**없다** — 이미 있는 Phase 줄은 그때의 사실이라 지우지 않는다.
알아야 할 것 — 판을 밟은 뒤 새 Phase 부터는 계획서 변경이력에 Phase 줄을 쓰지 않고 `gen_work_task_index.py` 로 Phase 색인을 다시 짓는다.
판을 밟으면 공통 계약이 색인을 보므로, 색인을 다시 짓지 않은 Phase 에서 계약이 운다.
