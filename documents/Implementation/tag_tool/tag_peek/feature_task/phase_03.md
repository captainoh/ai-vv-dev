---
type: phase
updated: 2026-12-01
status: draft
tag: t481152833638
---

## Phase 03 — 배치 성능을 고정 합성 입력의 연산 횟수로 판정한다 `Q-539` (1) · `Q-535` (2026-12-01 ~)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r386593867271--> · 앞 Phase [02](phase_02.md)<!--r607204821541--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.1 절 |
| **대기열** | `Q-539` (1) · `Q-535` — 조율 계획서가 받는다 |
| **이행** | 설계 [DD-TT-14]<!--r678006650716--> «배치의 성능은 고정 합성 입력으로 잰다»(2026-12-01 사람 «묶음 설계 승인») |
| **변경 대상** | `obsidian/tag-peek/tools/logic_check.js` · `obsidian/tag-peek/tools/timing_gate.js` · `obsidian/tag-peek/tools/synth_graph.js`(새 파일) · `tests/test_tag_peek_plugin.py` · `obsidian/tag-peek/main.js`(셈을 vm 감싸기로 못 얻을 때만) |
| **상태** | 작업 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201-2` |

---

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/export_gate_stability/work_task.md)<!--r704015947217--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

`logic_check.js` 의 배치 절이 저장소 추적 문서 전체로 그래프를 지어 배치 60회를 돌고 «한 회가 60ms 미만» 을 시간으로 판정한다.
입력이 커밋마다 바뀌고 장치 · 부하에 따라 시간이 달라, 혼자 돌려도 63.7ms 로 실패했다(2026-11-30) · 공개본 관문에서도 70ms 였다.

### 할 것

1. 시험 먼저 — 합성 그래프가 같은 seed 에 같은 그래프를 내는지 · 셈 판정이 모든 쌍을 세는 가짜 배치에서 실패하고 지금 배치에서 통과하는지 · 시간은 판정하지 않고 기록만 하는지.
2. `synth_graph.js` — seed · 크기로 늘 같은 그래프(자체 난수 생성기 · `Math.random` 을 안 씀).
3. `logic_check.js` — 배치 절에 합성 입력 N · 2N 의 힘 계산 횟수와 비율 판정 · 60ms 줄을 걷음 · 실제 문서의 기능 단언은 그대로.
4. `timing_gate.js` — 판정기가 아니라 기록기로(혼자면 기록 · 나란히면 건너뜀).
