---
type: phase
updated: 2026-11-14
status: closed
tag: t478134968074
---

## Phase 08 ✅ — Claude 가 아닌 CLI 의 전역 지침 조각에 «저장소 루트의 `CLAUDE.md` 를 먼저 연다» 한 줄 (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `directives/gemini.partial.md` · `directives/codex.partial.md` |
| **상위** | [DD-TM-13]<!--r820958177023--> 이행 — [SR-206]<!--r840698201847--> |
| **경위** | 묶음 `W16` · 대기열 `Q-430` — [W16 계획서](../../../../Works/repo_session_entry_w16/work_plan.md)<!--r950872858992--> |

---

### 무엇이 바뀌었나

- [x] 두 조각의 «전용» 절 첫 항목에 «저장소 길» 한 줄 — 세션을 열면 그 저장소 루트의 `CLAUDE.md` 를 먼저 연다 · 그 안에 진입 문서 · 할 일별 안내 · 멈출 자리 · 자주 틀리는 지점이 있다 · Claude 는 저절로 읽지만 이 CLI 는 읽지 않는다.
- [x] Codex 조각의 자리 표시 줄(«필요 시 … 추가»)을 걷었다 — 실제 항목이 생겼다.
- [x] 배포 코드는 고치지 않았다 — `directives` 의 merge-block 배포가 그대로 놓는다.

### 검증

- `sync_all` 뒤 배포본에 그 한 줄이 실렸나 — 결과는 이 묶음의 [결과 보고](../../../../Works/repo_session_entry_w16/walkthrough.md)<!--r580180511327--> 가 갖는다.
- 그 CLI 의 세션이 지시를 따르는지는 재지 않았다 — 설계가 밝힌 한계다.

> **이 문서가 쓰는 기호**: ✅ **끝남**
