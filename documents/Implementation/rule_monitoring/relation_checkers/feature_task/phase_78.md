---
type: phase
updated: 2026-08-15
status: closed
tag: t389672937167
---

## Phase 78 — 계약 `phase-to-feature-plan`: Phase 를 더하면 계획서를 본다 ✅ (2026-08-15)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | 요구 [SR-33]<!--r875951831942-->(변경 계약) |
| **경위** | 조율형 [`feature_plan_drift`](../../../../Works/feature_plan_drift/work_plan.md)<!--r891161348684--> Phase A |

- [x] 🟢 새 규칙 `phase-to-feature-plan` — `change_contract.common.yaml`
- [x] 🟢 트리거는 **Phase 파일만** — `documents/Implementation/**/Work_Task/*.md`
- [x] 🟢 `then` 은 와일드카드 계획서 — 「사람 판단」으로 표시된다
- [x] 🟢 회귀 시험 **3건** — 정탐 · **침묵(판정선)** · 이행
- [x] 🟢 **검사기 코드 0줄** — 선례(`design-to-implementation`)와 같은 형태다

### 빠진 것은 장치가 아니라 `then` 한 덩어리였다

`work-task-updated` 는 `v8.38` 부터 **같은 트리거를 이미 갖고 있었다**.
그런데 `then` 이 `Project_Task.md` 하나뿐이라, Phase 를 고치면
*"현황 한 줄을 보라"* 만 말하고 그 Feature 계획서는 말하지 않았다.

**새 장치를 만들 필요가 없었다** — 있는 규칙이 절반만 이어져 있었다.

### 그 규칙을 넓히지 «않고» 따로 연 근거

`work-task-updated` 에 `then` 한 줄을 더하면 `Works/*/Work_Task.md` 에서도 발화한다.
`Works/` 에는 Feature 계획서가 **없으므로** 그것은 전부 노이즈다.
헛 발화가 붙으면 곧 무시된다([체계 §7]<!--r276227597986-->) — 그래서 트리거를 Phase 파일로 좁힌 새 규칙을 열었다.

**침묵 시험을 판정선으로 둔 이유가 이것이다.**

### 신선도로는 못 푼다

`source:` 에 `Work_Task.md` 를 넣자는 안이 있었다.
**그 파일은 생성물(색인)이다** — Phase 를 하나 더하면 내용과 무관하게 재생성되어
*"근거가 바뀌었다"* 가 **늘 참**이 된다. 실측에서도 Feature 계획서 일곱의 `source:` 는
전부 손으로 쓰는 문서였다 → [`Analysis`](../../../../Analysis/feature_plan_coverage.md)<!--r200769091492--> §5.

**조율 있음** — 계획서 정비는 `doc_checker` [Phase 79](../../doc_checker/feature_task/phase_79.md)<!--r177797834885--> 가 맡았다.
