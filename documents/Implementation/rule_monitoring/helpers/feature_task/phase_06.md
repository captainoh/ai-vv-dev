---
type: phase
updated: 2026-09-14
status: closed
tag: t526401009672
---

## Phase 06 — 정규화가 회수된 `session` 키를 남기지 않는다 (2026-09-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/normalize_frontmatter.py` — `SPEC_ORDER` |
| **상위** | [체계 §2.4]<!--r531007037728--> 이행 — `체계 v8.169` 가 `session:` 을 회수했다 |
| **조율** | [`semantic_drift_residue`](../../../../Works/semantic_drift_residue/work_plan.md)<!--r634557332341--> 단계 E |
| **대기열** | `Q-252` |

---

### 한 것

- [x] `SPEC_ORDER` 에서 `session` 을 걷었다 — 검사기의 허용 키(`doc_checker` Phase 227)와 **같은 날 함께** 걷었다

### 왜 둘을 함께 걷나

정규화는 규격 필드만 남기고 나머지를 버린다.
검사기만 걷으면 정규화가 `session:` 을 **규격 필드로 되살려** 검사기가 울고, 정규화만 걷으면 검사기가 조용하다.
**같은 목록의 두 벌이라 한쪽만 고치면 서로를 되돌린다.**

### 원래 있던 것 — 기록만

`VALID_TYPE` 에 회수된 `type` 값(`plan` · `test` 등)이 남아 있다. 이 작업의 범위(`session` 키) 밖이다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 정규화 | 옛 frontmatter 를 규격 필드만 남기는 꼴로 다시 쓰는 도구의 일 |
| 회수 | 옛 값 · 옛 이름을 규격과 검사기에서 걷어내는 일 |
