---
type: phase
updated: 2026-12-01
status: closed
tag: t301553169675
---

## Phase 312 ✅ — 깨끗한 clone 의 밖 번호 — `D6` 은 이름 꼴로 떼고 `D37` · `R3` 는 캐시가 없으면 보류 한 줄 `Q-373` (2026-12-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [311](phase_311.md)<!--r455465792467--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.6 절 |
| **대기열** | `Q-373` — 조율 계획서가 받는다 |
| **이행** | 감시 설계 [상태검사집합]<!--r132571989905--> 의 `D6` 줄 · 설계 [SDD_tag_tool §11.5]<!--r877519856652-->(2026-12-01 사람 «묶음 설계 승인») |
| **변경 대상** | `scripts/check_docs.py` · `tests/test_check_docs.py` · `tests/test_check_d15.py` · `tests/test_worktree_workspace.py` · `scripts/messages/ko.json` · `scripts/messages/en.json`(덧붙이기만) · `documents/Guide/support_and_limits.md`(덧붙이기만 — 있으면) |
| **상태** | **닫았다**(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로(`v8.330`) |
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

### 한 것 — 2026-12-01

| 할 것 | 무엇을 했나 | 무엇이 지키나 |
|---|---|---|
| 1 | `D6` — `_strip_cross_repo` 가 «자기 이름이 아니면» 뗀다 · `_own_repo_names`(폴더 이름 + 같은 저장소 worktree 이름 — 설계 «미정» 그대로) | `D6` 시험(모르는 이름도 조용) · worktree 시험(원래 폴더 이름도 자기) |
| 2 | `D23` 은 옛 동작 — 옛 함수를 `_strip_sibling_repo` 로 남김(조정자 결정 · 주석에 까닭) | `tests/test_check_d23.py` 그대로 통과 |
| 3 | `D37` · `R3` — 밖 캐시 파일이 없으면 `*.pending_no_cache` · `split_pending` · `report_pending` 으로 검사마다 한 줄 · 기준선 · 실패에 안 셈 | 시험 넷 · 판정을 재던 시험 다섯 파일에 빈 캐시 파일(조정자 허락) |
| 4 | 알림 낱말 ko · en 덧붙임 | `tests/test_message_catalog.py` |

- 계획 밖이 된 시험 파일(`test_check_r3.py` · `test_check_r3_test_dirs.py` · `test_tag_directive.py` · `test_tag_sibling_roots.py`)은 조정자 허락으로 «변경 대상» 에 더했다.
- 닫았다(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로.
