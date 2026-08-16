---
type: log
updated: 2026-08-16
status: draft
---

## Phase 08 — skill 이 새 파일 이름을 말하게 한다 🟡 (2026-08-16~)

| 항목 | 내용 |
|------|------|
| **변경 대상** | `doc-work` · `doc-place` · `doc-verify` · `doc-trace` · `subtree-absorb` |
| **계기** | 조율형 [`rename_by_document_kind`](../../../../Works/rename_by_document_kind/work_plan.md) — **Phase C** |
| **성격** | **3단에서만** 한다 — 개명이 덜 끝난 동안 새 이름을 말하면 틀린 지시가 된다 |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 왜 3단인가

`skill` 은 **세 저장소가 다 읽는다.** 어느 하나가 아직 옛 이름이면
새 이름을 말하는 skill 은 **그 저장소에게 틀린 지시**가 된다.

### 할 것

- [ ] `doc-work` — §1.1 3종 표 · §2.2 · §2.3 · §5 자주 틀리는 곳
- [ ] `doc-place` — `Unit_Task` 언급 · `System_Design/` 폴더 표
- [ ] `doc-verify` — 검사 코드 표의 파일 이름
- [ ] `doc-trace` — 추적 대상 파일 이름
- [ ] `subtree-absorb` — `Unit_Task` → `module_task`
- [ ] `install/sync_all.ps1` 로 배포하고 `/reload-plugins`
- [ ] `check_docs.py --docs skills` 통과
