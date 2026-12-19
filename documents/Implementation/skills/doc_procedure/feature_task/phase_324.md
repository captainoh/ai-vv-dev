---
type: phase
updated: 2026-12-19
status: closed
tag: t851534976496
---

## Phase 324 — 새로 채택하는 project 의 무시 규칙에 표면 검토 상태 파일을 넣는다 (2026-12-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [323](phase_323.md)<!--r578098651649--> · 경위: 조율형 — [Mac 회차(2026-12-19) 지적 넷 고침 계획서](../../../../Works/mac_round_20261219_fixes/work_plan.md)<!--r684088327100--> |
| **이행** | 설계 변경 없음 — 설계가 이미 git 밖 파일로 적은 것을 skill 과 안내가 못 따라갔다 |
| **변경 대상** | `skills/doc-seed/SKILL.md`(5 절 차례 7) · `documents/Guide/adopt_in_new_workspace.md`(4-2) · `tests/test_surface_state_ignored.py`(새 파일) · 이행표 `v8.358` |
| **상태** | 닫았다(2026-12-19 · 작업 단계 마침) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261219` |

### 조정 기록

조정 기록은 [진척](../../../../Works/mac_round_20261219_fixes/work_task.md)<!--r522676866132--> 이 갖는다.

### 1. 무엇을 했나

- **무시 규칙에 한 줄을 더했다** — `.surface_check.json` 만 넣고 있어, 검사기가 쓰는 `documents/.surface_state.json` 이 첫 턴부터 작업 트리에 나타났다.
- **이미 채택한 저장소에는 이행표로 알린다** — 무시 규칙 한 줄 · 이미 추적 중이면 `git rm --cached`.
- **새 검사는 두지 않았다** — 이행표 한 줄로 닿는 일이다.

### 2. 시험

`tests/test_surface_state_ignored.py` — 장치 설정을 무시 규칙에 넣으라고 시키는 문서는 상태 파일도 함께 넣는다.
고치기 전에 skill 과 안내 둘이 실패했다. 찾는 식이 헛돌지 않는지도 따로 잰다.

## 변경이력

- **2026-12-19** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 무시 규칙 | `.gitignore` 에 적어 git 이 추적하지 않게 하는 줄 |
| 상태 파일 | 표면 검토가 어디까지 읽었는지 검사기가 적어 두는 파일 |
| 이행표 | 규격버전마다 따르는 저장소가 할 일을 적는 표 |
