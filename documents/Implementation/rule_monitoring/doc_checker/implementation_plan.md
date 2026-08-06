---
type: plan
updated: 2026-08-06
status: draft
implements: [SR-32]
source:
  - documents/System_Design/rule_monitoring_design.md
---

# 문서 상태 검사기 — `check_docs.py` — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | **결과물의 상태**를 본다 — 서식·frontmatter·링크·밀도. 절차나 판단은 보지 않는다. |
| **상위** | [`SDD` §2](../../../System_Design/rule_monitoring_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **Unit** | [rule_monitoring](../implementation_plan.md) — 층 전체의 설계 판단은 그쪽과 `SDD` 가 갖는다 |

> **세부 설계는 여기 두지 않는다** — 정본은 [`SDD`](../../../System_Design/rule_monitoring_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

---

## 1. 지금 상태

- 🟢 검사 **E·F·W·L·R·D 계열** — 전수 목록은 체계 §4.6 이 갖는다
- 🟢 `--all-roots` — subtree 흡수 저장소의 문서까지(체계 §1.2)
- 🟢 `--file` — hook `H2` 가 그 파일 하나만 본다
- 🟡 임계값은 **저장소마다 다르다** — `<root>/.doccheck.json`

## 2. 이 Feature 를 볼 때 알아야 할 것

**「검사는 넓게, 수정은 좁게」**(체계 §1.2) — 하위 Unit 은 검사만 한다.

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
