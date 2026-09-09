---
type: phase
updated: 2026-08-29
status: closed
tag: t210739166150
---

# Phase 28 — 닻 자리를 리터럴에서 뺐다 (2026-08-29)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> |
| **조율** | [`unit_scaffold_and_derive`](../../../../Works/unit_scaffold_and_derive/work_plan.md)<!--r418585226780--> |

`ANCHOR_DIRS = (DOCS, "profiles")` 를 지우고 `check_docs.anchor_dirs()` 를 읽는다.

## 🔴 «반쪽» 을 만들지 않았다

한쪽만 고치면 한 도구는 설정을 읽고 다른 도구는 리터럴을 갖는다.
**같은 커밋에서 둘을 고쳤고**, 설정 하나를 바꿔 **둘이 함께 바뀌는 것**을 확인했다.

판정을 베끼지 않는 것은 `doc_roots_or_self` 위임(312차)과 같은 형태다.

## `SYNC_DIRS` 는 함께 빼지 않았다

축이 다르다 — 그쪽은 **«배포되는가»** 가 정한다(`DD-DS-06`).
같이 빼면 두 축이 한 설정에 묶여 한쪽을 고칠 때 다른 쪽이 따라 움직인다.
