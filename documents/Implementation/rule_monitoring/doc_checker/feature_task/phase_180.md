---
type: phase
updated: 2026-08-30
status: draft
tag: t807640690650
---

## Phase 180 — 검사 `W15` 구현 (진행 중 항목의 경과 일수) ⬜ (2026-08-30)

| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/check_docs.py` — `Thresholds` · `check_project_task` |
| **경위** | 조율형 [`task_staleness_check`](../../../../Works/task_staleness_check/work_plan.md)<!--r848056311167--> — **B단** |
| **상위** | `SR-48` — Phase 169 가 먼저 세운다 |

> **이 문서가 쓰는 기호**([체계 §0.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 볼드로 · ⬜ **미착수**

### 무엇을 잡나

진행 중 구역의 행이 링크한 진척서의 `updated` 가 문턱(**7일**)보다 오래됐다.

**`검사 W11` 과 `status` 가 반대다** — 저쪽은 닫힌 것, 이쪽은 **안 닫힌** 것.
한쪽이 발화하면 다른 쪽은 침묵한다.

### 할 일

- [ ] ⬜ `Thresholds` 에 `task_stale_days: int = 7` — `task_item_chars` 옆
- [ ] ⬜ `check_project_task` 의 **진행 중 구역 순회**에 판정 하나 — **새 순회를 만들지 않는다**
- [ ] ⬜ **`검사 W11` 과 같은 줄에서 갈린다** — 그쪽이 `closed` 를 보고 이쪽은 그 밖을 본다
- [ ] ⬜ `updated` 를 못 읽으면 **침묵한다** — 없는 것과 오래된 것은 다르다
- [ ] ⬜ 회귀 시험 — 문턱 초과 · 문턱 안 · `updated` 없음 · 진행 중이 빔 · 문턱 조절

### 되돌리기

`check_project_task` 에서 그 판정 호출만 지운다.
