---
type: phase
updated: 2026-11-11
status: closed
tag: t572032170937
---

## Phase 247 — 표면 검토를 누가 맡나 · 들이기 끝의 «켤지» (2026-11-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-11]<!--r341076145645--> · 앞 Phase [246](phase_246.md)<!--r397305279791--> |
| **조율** | [Q-370 진척](../../../../Works/repo_session_plugin_scope/work_task.md)<!--r201572661529--> «단계 5» |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` · `skills/doc-work/references/worker_side.md` · `skills/doc-seed/SKILL.md` · `skills/doc-migrate/SKILL.md` · `skills/doc-adopt/SKILL.md` |
| **상태** | **닫았다**(2026-11-11) — 구현 승인(위임) · `2e12e8b2` · 판 `v8.289` |

---

### 무엇을 바꿨나

- [x] `doc-coordinate` — «저장소 폴더로 연 세션에는 안 실린다» 한 줄을 «꾸러미가 켜져 있나로 갈린다» 로 — 지시서를 쓸 때 `repo_plugin.py status` 로 직접 보고, 켜졌으면 사슬 멈춤은 턴 끝 hook · 같은 턴 커밋만 턴 안 · 꺼졌으면 턴 안
- [x] `worker_side.md` — «작업 폴더가 저장소인 세션이다» 행을 같은 갈래로
- [x] `doc-seed` · `doc-migrate` · `doc-adopt` — 끝에 «이 저장소에서 꾸러미를 켤지» 묻는 한 줄(미리보기 → 사람 허락) · `doc-adopt` 는 «켜기는 장치의 로컬 설정이라 따라오지 않는다»

### 판

판 판정은 계획서 단계 6 이 한 번에 한다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
