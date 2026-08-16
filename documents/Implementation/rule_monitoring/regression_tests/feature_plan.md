---
type: plan
updated: 2026-08-06
status: draft
implements: [SR-30, SR-34]
source:
  - documents/System_Design/rule_monitoring_design.md
---

# 회귀 시험 — `tests/` — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | **감시하는 기계를 감시한다.** 약 2,400줄이 매 턴 도는데 안전망이 `py_compile` 뿐이었다. |
| **상위** | [`SDD` §4](../../../System_Design/rule_monitoring_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **Unit** | [rule_monitoring](../implementation_plan.md) — 층 전체의 설계 판단은 그쪽과 `SDD` 가 갖는다 |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../System_Design/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

---

## 1. 지금 상태

- `tests/` — 대부분이 **실제로 났던 결함**을 시험으로 굳힌 것
- `mutate.py` — **시험 자신을 확인**한다(검사기를 무력화하면 붉어지는가)
- `IT-02`·`IT-12`·`IT-13` 자동화 · `IT-06` 은 배포 실행이 필요해 남았다

## 2. 이 Feature 를 볼 때 알아야 할 것

**시험 개수를 문서에 적지 않는다**(작업 원칙 `[21]`) — 늘 때마다 낡는다.

---

## 변경이력

- **2026-08-15 (2차)** — **`IT-22`·`IT-23` 신설**([Phase 64](Work_Task/phase_64.md)).
  `SR-34`·`SR-39` 시험 **21건**이 이미 매번 돌고 있었는데 **덮는 항목이 없었다** —
  빠진 것은 «실행» 이 아니라 **«적힌 자리»** 였고 그래서 아무 검사도 울리지 않았다.
  🔴 **선례를 규칙으로 올렸다** — `IT-17`·`IT-18` 이 이미 「대상 하나 = 항목 하나」로
  열려 있었는데 **그 축이 글로 적힌 적이 없어** 검사기가 둘 늘어도 아무도 세지 않았다.

- **2026-08-06** — 신설. `Implementation/rule_monitoring/` 을 **Unit / Feature 두 단**으로
  가르면서 만들었다(경위: [분할 작업](../../../Works/rule_monitoring_feature_split/walkthrough.md)).
  **골격이 아니라 최소 실물로 썼다**(체계 §4.6.1) — 내용은 `SDD` 와 진척에서 모았다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| Feature | 끝난 뒤에도 **계속 고쳐 나갈 산출물** 하나. 계획서와 진척서를 짝으로 갖는다 |
| 최소 실물 | 골격(빈 틀)이 아니라 **아는 만큼 채운 것**. 원천이 있으면 골격을 쓰지 않는다 |
