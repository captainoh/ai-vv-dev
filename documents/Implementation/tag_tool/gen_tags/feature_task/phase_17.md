---
type: phase
updated: 2026-08-22
status: closed
tag: t248278085249
---

## Phase 17 — 갱신 제외를 `fixed` 로 이름 지었다 🟢 (2026-08-22)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/gen_tags.py` — `SKIP_MARK` 상수를 지시 판정으로 바꿨다 |
| **경위** | 조율형 [`tag_directive_layer`](../../../../Works/tag_directive_layer/work_plan.md)<!--r205349603384--> — **단계 C** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 볼드로 적는다 · 🟢 **통과**

---

### 무엇을 바꿨나

`--sync-refs` 가 건너뛸 줄을 **`fixed` 로만** 가른다. `no_check` 는 보지 않는다 —
이 도구는 **갱신** 축이고 검사 축은 `check_docs.py` 가 갖는다.

옛 이름 `tag:skip` 은 `no_check,fixed` 로 풀리므로 **`fixed` 를 포함해** 그대로 걸린다.

### 검증

`--sync-refs` 를 돌린 뒤 표시가 달린 줄이 **하나도 안 바뀌었다** 🟢
