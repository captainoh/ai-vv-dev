---
type: phase
updated: 2026-08-17
status: closed
tag: t739452043450
---

## Phase 14 — `doc-place`·`doc-work` 의 유형 이름을 `module형` 으로 🟢 (2026-08-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `skills/doc-place/SKILL.md` §0 · `skills/doc-work/SKILL.md` §6 |
| **계기** | 조율형 [`unit_module_split`](../../../../Works/unit_module_split/work_plan.md)<!--r180447203959--> — **Phase C** |
| **성격** | 규격(체계 `v8.70`)이 먼저 섰다 — skill 이 그 낱말을 따른다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 할 것

- [x] `doc-place` §0 폴더 채택 표의 열 이름 — `Unit형` → `module형`
- [x] `doc-work` §6 제약 표의 유형 나열 — 같은 낱말
- [ ] **배포 — 사용자가 실행한다.** Antigravity 는 copy 라 `install/sync_all.ps1` 이 필요하다.
      Codex 는 junction 이라 즉시, Claude 는 `/reload-plugins` 로 반영된다

### 왜 skill 을 같은 판에 넣나

**세 CLI 가 이 문서를 읽는다.** 규격만 고치고 skill 을 두면
*"제품형·Unit형·도구형"* 이라는 **없는 유형 이름**을 AI 가 계속 쓴다.
`체계 v7.22` 의 실사고가 그것이었다 — 배치 축을 바꾸고 skill 을 안 고쳐 **네 건**이 어긋났다.
