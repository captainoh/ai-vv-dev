---
type: phase
updated: 2026-11-27
status: draft
---

## Phase 175 — 표면 검토 hook 이 검사기를 끊을 때 트리째 끊는다 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [174](phase_174.md)<!--r160057060077--> · 조율: [surface_reviewing_marker_pileup 계획서](../../../../Works/surface_reviewing_marker_pileup/work_plan.md) 3 · 6 절 |
| **지킬 요구** | [SR-44]<!--r587004512699--> · [SR-45]<!--r779814695026--> · [SR-27]<!--r239583953602--> — 요구는 그대로다(2026-11-27 `doc-syrs §0` 재확인) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`(설계 [DD-RM-17]<!--r286005509756--> «여러 문서는 흩는다») · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 코드 · 시험은 설계 승인 뒤(`hooks/surface_check_notice.py` · hook 시험 — 파일 이름은 작업 단계에서) · 이 파일 · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄) |
| **상태** | 설계 층 — 멈춤 «표지 쌓임 설계» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-2` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_reviewing_marker_pileup/work_task.md) 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **hook `H10` 이 검사기를 시간 상한에서 끊을 때 자식 · 손자까지 트리째 끊는다** — 지금은 바로 아래 검사기만 끊겨 검토자 `agy` 가 고아로 남아 몫을 쓰고, 자기 Stop hook 으로 고리를 다시 돌렸다(계획서 2.3 절 · 6 절 물음 4 · 사람 «여섯 모두 권고대로»).
- 끊는 함수는 새로 짓지 않는다 — `check_surface._kill_tree` 를 다시 쓴다.
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 `SDD` 031 의 [DD-RM-17]<!--r286005509756--> 한 문단이다.

## 변경이력

- **2026-11-27** — 열었다 — 장부 번호(`Phase-rule_monitoring.hooks-175`) · 설계 층(Claude Opus 5.5).
