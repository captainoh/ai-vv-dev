---
type: phase
updated: 2026-08-16
status: closed
tag: t316069218889
---

## Phase 08 — skill 이 새 파일 이름을 말하게 한다 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `doc-work` · `doc-place` · `doc-verify` · `doc-trace` · `subtree-absorb` |
| **계기** | 조율형 [`rename_by_document_kind`](../../../../Works/rename_by_document_kind/work_plan.md)<!--r757328101927--> — **Phase C** |
| **성격** | **3단에서만** 한다 — 개명이 덜 끝난 동안 새 이름을 말하면 틀린 지시가 된다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 왜 3단인가

`skill` 은 **세 저장소가 다 읽는다.** 어느 하나가 아직 옛 이름이면
새 이름을 말하는 skill 은 **그 저장소에게 틀린 지시**가 된다.

### 할 것

- [x] `doc-work` — 평문 22곳 · `description` 2곳
- [x] `doc-place` — `module_task` · `SDD/` 폴더 표 9곳
- [x] `doc-verify` — 검사 코드 표 5곳
- [x] `doc-trace` — 대상 없음
- [x] `subtree-absorb` — `Unit_Task` → `module_task`
- [x] `check_docs.py --docs skills` 통과
- [ ] `install/sync_all.ps1` 배포 — **사용자가 실행한다**

**자리가 둘인 곳은 둘 다 적었다** — `진척서(work_task·feature_task)` 처럼.
한쪽만 적으면 다른 자리에서 틀린 지시가 된다.
