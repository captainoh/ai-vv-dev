---
type: phase
updated: 2026-08-16
status: closed
tag: t239263396918
---

## Phase 03 — `normalize_frontmatter` 의 `status` 집합화 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `normalize_frontmatter.py` |
| **계기** | 조율형 [`type_status_enforcement`](../../../../Works/type_status_enforcement/work_plan.md)<!--r261064129284--> — **B-2** |
| **성격** | `VALID_STATUS` 사본이 여기 있다 — 한쪽만 고치면 두 도구가 다른 것을 받는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 할 것

- [x] `withdrawn` 제거
- [x] 값 판정 2곳을 **원소마다** 로
- [x] 🔴 **목록 값을 다시 쓰지 않는다** — 정규화가 `[a, b]` 를 펴면 규격이 깨진다
