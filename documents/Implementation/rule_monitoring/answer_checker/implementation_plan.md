---
type: plan
updated: 2026-08-06
status: draft
implements: [SR-39]
source:
  - documents/System_Design/rule_monitoring/03b_hook_answer.md
---

# 답변 검사기 — `check_answer.py` — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | **AI 자신의 답변**을 잰다 — 강조 밀도·줄 폭·표 열 수·지칭어 표지. |
| **상위** | [`SDD` §3.2](../../../System_Design/rule_monitoring_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **Unit** | [rule_monitoring](../implementation_plan.md) — 층 전체의 설계 판단은 그쪽과 `SDD` 가 갖는다 |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../System_Design/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

---

## 1. 지금 상태

- 🟢 `H5` 가 `Stop` 에서 부른다
- 🔴 **출력이 모델에 일부러 안 닿는다** — 닿으면 백틱·표 우회가 비용 0으로 성립한다
- 🟡 `--strict` 를 걸지 않았다(사다리 1단) · `--log` 는 기본 꺼짐

## 2. 이 Feature 를 볼 때 알아야 할 것

**재는 대상이 자기 자신이라 설계가 뒤집힌다** — 알리지 않는 것이 기능이다.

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
