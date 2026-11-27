---
type: phase
updated: 2026-11-27
status: draft
---

## Phase 242 — 흩기 부모가 «검토자 안» 을 한 번 판정한다 · 형제에 문서별 상한 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [241](phase_241.md)<!--r693115955529--> · 조율: [surface_reviewing_marker_pileup 계획서](../../../../Works/surface_reviewing_marker_pileup/work_plan.md) 3 · 6 절 |
| **지킬 요구** | [SR-44]<!--r587004512699-->(그 작업 안에서 돈다) · [SR-45]<!--r779814695026-->(못 돌면 그 사실이 남는다) · [SR-27]<!--r239583953602-->(막지 않는다) — 요구는 그대로다(2026-11-27 `doc-syrs §0` 재확인) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`(설계 [DD-RM-51]<!--r518019415053--> · [DD-RM-17]<!--r286005509756-->) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 코드 · 시험은 설계 승인 뒤(`scripts/check_surface.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_surface_reviewer_guard.py` · `tests/test_surface_fanout.py`) · 이 파일 · `documents/Implementation/rule_monitoring/surface_checker/feature_plan.md`(변경이력 한 줄) |
| **상태** | 설계 층 — 멈춤 «표지 쌓임 설계» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-2` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_reviewing_marker_pileup/work_task.md) 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **흩기 부모가 띄우기 «전» 에 `reviewing_now` 를 한 번 묻는다** — 참이면 문서마다 «다른 검토가 도는 중» 건너뜀 행만 남기고 형제를 띄우지 않는다(계획서 6 절 물음 1 · 사람 «여섯 모두 권고대로»).
- 사람이 직접 부른 전수(`--all`)는 묻지 않는다(물음 2).
- 직접 회차의 «건너뛴다» 줄에 살아 있는 표지 수와 가장 오래된 나이를 덧붙인다(물음 3 · 문구 사전 두 언어).
- 흩기 형제에도 문서별 시간 상한을 주고, 넘으면 트리째 끊는다(물음 4의 검사기 몫).
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 `SDD` 031 의 두 설계 항목이다.

## 변경이력

- **2026-11-27** — 열었다 — 장부 번호(`Phase-rule_monitoring.surface_checker-242`) · 설계 층(Claude Opus 5.5).
