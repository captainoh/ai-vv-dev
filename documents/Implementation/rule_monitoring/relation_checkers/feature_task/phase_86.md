---
type: phase
updated: 2026-08-16
status: closed
---

## Phase 86 — 박제 판정이 `status` 목록을 받는다 🟢 (2026-08-16)

| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_doc_staleness.py` |
| **계기** | 조율형 [`type_status_enforcement`](../../../../Works/type_status_enforcement/work_plan.md) — **B-3** |
| **성격** | 🔴 **침묵 쪽으로 깨진다** — 목록이면 `closed` 를 못 읽어 **박제가 추적 대상이 된다** |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 할 것

- [x] `st == "closed"` → **포함** 판정
- [x] 박제 문서는 추적하지 않는다(체계 §4.4)
