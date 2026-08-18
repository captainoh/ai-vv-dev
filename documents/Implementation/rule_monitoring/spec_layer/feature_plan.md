---
type: feature_plan
updated: 2026-08-06
status: draft
source:
  - documents/SDD/rule_monitoring_design.md
---

# 요구·설계 정비와 감사 — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | `SyRS`·`SDD`·체계 문서 **자체를 고치는** 작업들이다. 기능을 만드는 것이 아니다. |
| **상위** | **상위 링크가 없다** — 설계·요구를 «이행» 하지 않고 **고친다**(체계 §4.9[상위링크]<!--r333758366061--> 둘째 경우). 무엇을 고쳤는지는 아래 진척이 갖는다 |
| **진척** | [feature_task.md](feature_task.md) |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../SDD/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3[SSOT]<!--r578290112078-->).

---

## 1. 지금 상태

- 요구 재편 — `SR-31` 분할 · `SR-35` 통합 · `SR-37`~`SR-39` 신설
- `SDD` 를 코드에서 설계로 올렸다(§2.3·§3.4·§3.5·§3.6)
- 정합성 감사 **3회** — 걸린 것은 매번 **검사 밖**이었다
- 문서 이행 — 색 원 985건 · 「경계」→`boundary` 72건 · 절 참조 링크화

## 2. 이 Feature 를 볼 때 알아야 할 것

**여기 모인 Phase 는 체계 §3.7[비기능작업]<!--r255637057060--> 기준으로 `Works/` 성격이다.** 소급해 옮기지 않았다 — 과거 기록을 재배치하면 그때의 사실이 흔들린다. **앞으로 그런 작업은 `Works/` 에 만든다.**

---

## 변경이력

- **2026-08-18** — **Unit 축에 있던 Phase 5건을 받았다** — [85](feature_task/phase_85.md) ·
  [86](feature_task/phase_86.md) · [87](feature_task/phase_87.md) ·
  [88](feature_task/phase_88.md) · [89](feature_task/phase_89.md).
  옛 번호는 `19`·`21`~`24` 이고 **번호가 바뀐 것은 규격이 Feature 별 유일로 정해졌기 때문**이다(체계 `v8.81`).
  다섯 다 「변경 대상」이 `SyRS`·`SDD` 라 **처음부터 이 Feature 의 몫**이었다.
  조율: [`rule_monitoring_unit_dissolution`](../../../Works/rule_monitoring_unit_dissolution/work_plan.md) — Phase B

- **2026-08-16** — **`SDD §2.3` 목록에 `F5`·`W14`**([Phase 84](feature_task/phase_84.md)).
  둘 다 문서 단위다 — 대조가 없다. **옛 `type` 값에서는 건너뛴다**(병행 수용).

- **2026-08-06** — 신설. `Implementation/rule_monitoring/` 을 **Unit / Feature 두 단**으로
  가르면서 만들었다(경위: [분할 작업](../../../Works/rule_monitoring_feature_split/walkthrough.md)).
  **골격이 아니라 최소 실물로 썼다**(체계 §4.6.1[골격문서]<!--r337233200915-->) — 내용은 `SDD` 와 진척에서 모았다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| Feature | 끝난 뒤에도 **계속 고쳐 나갈 산출물** 하나. 계획서와 진척서를 짝으로 갖는다 |
| 최소 실물 | 골격(빈 틀)이 아니라 **아는 만큼 채운 것**. 원천이 있으면 골격을 쓰지 않는다 |
