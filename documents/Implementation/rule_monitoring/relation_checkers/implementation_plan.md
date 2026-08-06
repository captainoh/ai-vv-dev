---
type: plan
updated: 2026-08-06
status: draft
implements: [SR-30, SR-34]
source:
  - documents/System_Design/rule_monitoring_design.md
---

# 관계 검사기 — 변경 계약 · 신선도 — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | **문서 사이**와 **문서↔근거** 를 본다. 상태 검사기가 한 파일 안만 보는 것과 다르다. |
| **상위** | [`SDD` §4](../../../System_Design/rule_monitoring_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **Unit** | [rule_monitoring](../implementation_plan.md) — 층 전체의 설계 판단은 그쪽과 `SDD` 가 갖는다 |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../System_Design/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

---

## 1. 지금 상태

- 🟢 변경 계약 `check_change_contract.py` — 공통/고유 2층
- 🟢 신선도 `check_doc_staleness.py` — 사다리 **3단**(추적·규격·거짓 신선)
- 🟢 `STALE` 이 «`source:` 도 보라» 고 함께 말한다(v8.17)
- ⬜ 2단 — 같은 문서 **N회 연속** 감지. **사건 트리거**로 남겼다

## 2. 이 Feature 를 볼 때 알아야 할 것

**hook 이 될 수 없다** — 같은 상태를 반복해 보고, 커밋 직전 이벤트가 없다.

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
