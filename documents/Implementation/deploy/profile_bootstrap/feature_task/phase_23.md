---
type: phase
updated: 2026-11-20
status: closed
tag: t269002741313
---

## Phase 23 — 적용기 안내를 고른 언어로: `-Language` `Q-509` 구현 묶음 2-2 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r580529733832--> · 조율 [묶음 2-2 계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-TM-14]<!--r171647537070--> — 요구 [SR-226]<!--r269511672715--> |
| **변경 대상** | `install/bootstrap_profile.ps1` · `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **상태** | 닫았다(2026-11-20) — 완료 795차 · 판 그대로(`v8.318`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> «결정» 표와 [진척](../../../../Works/multilingual_installer_language/work_task.md)<!--r700608199094--> 이 갖는다.

### 1. 무엇을 하나

- 인자 `-Language` · 없으면 영어 · 안내 문장을 사전에서 이름(`bootstrap.*`)으로 꺼낸다 — 사전 읽기 함수는 `deploy/asset_sync` Phase 13 의 것을 쓴다.
- 적용하는 내용(템플릿 · 조각)은 그대로다 — 바뀌는 것은 화면 안내뿐이다.

### 2. 결과

- `bootstrap_profile.ps1` 에 `-Language` — 안내 64 줄을 사전 이름(`bootstrap.*`)으로 옮겼다 · 적용하는 내용은 그대로다.
- 저장소 `AGENTS.md` 시험이 함수와 함께 사전 읽기 함수를 불러오고, «추적» · «상한» 단언을 이름 단언으로 바꿨다(2026-11-20).

### 변경이력

- **2026-11-20 (2차)** — 결과를 채우고 닫았다 · 완료 795차(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
