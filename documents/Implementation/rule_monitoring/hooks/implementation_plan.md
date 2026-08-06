---
type: plan
updated: 2026-08-06
status: draft
implements: [SR-27, SR-28, SR-31, SR-33, SR-38]
source:
  - documents/System_Design/rule_monitoring_design.md
---

# hook 층 — `H1`~`H5` — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | **정해진 시점에 harness 가 자동으로 부르는 다섯**이다. 판정하지 않고 «알리거나 되먹인다». |
| **상위** | [`SDD` §3](../../../System_Design/rule_monitoring_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **Unit** | [rule_monitoring](../implementation_plan.md) — 층 전체의 설계 판단은 그쪽과 `SDD` 가 갖는다 |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../System_Design/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

---

## 1. 지금 상태

- 🟢 `H1`(SessionStart)·`H2`(PostToolUse) — **실전 확인 통과**
- 🟢 `H3`(Stop) — 되먹임형 · 문턱 **1** · 발화율 실측 6.7%
- 🟢 `H4`(SessionEnd) — 판정 **두 열**을 낸다
- 🟢 `H5`(Stop) — 답변 검사기를 부른다. 출력은 **일부러 모델에 안 닿는다**
- ⬜ `H6` — **폐기**(2026-08-04). `SR-33` 을 `H3` 에 흡수했다

## 2. 이 Feature 를 볼 때 알아야 할 것

**hook 은 판단을 못 한다** — 어느 문서인지 고르지 않는 것이 `SR-28` 이다.

---

## 변경이력

- **2026-08-06** — 신설. `Implementation/rule_monitoring/` 을 **Unit / Feature 두 단**으로
  가르면서 만들었다(경위: [분할 작업](../../../Works/rule_monitoring_feature_split/walkthrough.md)).
  **골격이 아니라 최소 실물로 썼다**(체계 §4.6.1) — 내용은 `SDD` 와 진척에서 모았다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| Feature | 끝난 뒤에도 **계속 고쳐 나갈 산출물** 하나. 계획서와 진척서를 짝으로 갖는다 |
| 최소 실물 | 골격(빈 틀)이 아니라 **아는 만큼 채운 것**. 원천이 있으면 골격을 쓰지 않는다 |
