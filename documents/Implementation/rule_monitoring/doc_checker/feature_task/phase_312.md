---
type: phase
updated: 2026-12-01
status: draft
tag: t301553169675
---

## Phase 312 — 깨끗한 clone 의 밖 번호 — `D6` 은 이름 꼴로 떼고 `D37` · `R3` 는 캐시가 없으면 보류 한 줄 `Q-373` (2026-12-01 ~)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [311](phase_311.md)<!--r455465792467--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.6 절 |
| **대기열** | `Q-373` — 조율 계획서가 받는다 |
| **이행** | 감시 설계 [상태검사집합]<!--r132571989905--> 의 `D6` 줄 · 설계 [SDD_tag_tool §11.5]<!--r877519856652-->(2026-12-01 사람 «묶음 설계 승인») |
| **변경 대상** | `scripts/check_docs.py` · `tests/test_check_docs.py` · `tests/test_check_d15.py` · `tests/test_worktree_workspace.py` · `scripts/messages/ko.json` · `scripts/messages/en.json`(덧붙이기만) · `documents/Guide/support_and_limits.md`(덧붙이기만 — 있으면) |
| **상태** | 작업 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201-2` |

---

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/export_gate_stability/work_task.md)<!--r704015947217--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

- 곁 저장소가 없는 clone 에서 `D6` 이 «저장소 이름 + 의 + `Q-n`» 의 번호를 «내 번호» 로 읽는다 — 공개본 1겹 검증에서 +2(2026-11-30).
- 밖 캐시(`Tag_external.md` · git 밖)가 없는 clone 에서 `D37` · `R3` 가 밖 번호마다 운다 — `supabase2` 단독 clone `D37` 66 · `R3` 22(2026-11-05).

### 할 것

1. 시험 먼저 — 곁 폴더 없는 표본에서 그 꼴이 안 운다 · 자기 이름 꼴은 운다 · 캐시 없는 표본에서 `D37` · `R3` 가 보류 한 줄(세지 않음) · 캐시가 있으면(비어도) 번호마다.
2. `check_docs.py` — `_strip_cross_repo` · `D37` · `R3` 판정 · 알림 낱말.
3. «자기 이름의 원천» 은 설계 «미정» 그대로 — 지금 동작(폴더 이름)을 바꾸지 않는다.
