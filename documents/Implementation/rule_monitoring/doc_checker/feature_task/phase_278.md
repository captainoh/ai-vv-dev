---
type: phase
updated: 2026-11-12
status: draft
tag: t842925761002
---

## Phase 278 — 시험 표본 루트 거르기 · `검사 D61` · 떼어 낸 작업 폴더의 `D6` (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [277](phase_277.md)<!--r324124697650--> · 묶음 [W1 계획서](../../../../Works/worktree_first_snags/work_plan.md)<!--r843744718730--> |
| **대기열** | `Q-396` · `Q-405` · `Q-373`(worktree 쪽) |
| **이행** | 설계 [다중루트]<!--r679125401804--> · [DD-RM-71]<!--r407229113227--> · [SDD_tag_tool §11.13]<!--r311048614776--> 의 `D6` 몫 — 요구 [SR-198]<!--r550141757537--> · [SR-197]<!--r828456343667--> |
| **변경 대상** | `scripts/check_docs.py` · 시험 |
| **상태** | 진행 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/worktree_first_snags/work_task.md)<!--r789460736314--> 이 갖는다 — 이 Phase 는 그 묶음의 구현 몫이다.

### 1. `Q-396` — `fixtures` 아래 `documents` 를 루트로 잡지 않는다

- `find_doc_roots` — git 갈래와 물러선 `rglob` 갈래 둘 다, `documents` 마디 앞에 `fixtures` 마디가 있으면 거른다(상수 `FIXTURE_PART`).
- 시험 `tests/test_doc_roots_fixtures.py` 셋 — 표본 거름 · `tests/real/documents` 는 그대로 잡음(넓어지지 않음) · git 밖 물러섬도 거름.
  고치기 전 코드로 돌리면 둘이 실패한다(2026-11-12 확인).
- 회귀 `check_all` 13 단계 — 2600 통과.
- 신선도 — `scripts/check_docs.py` · `tests/` 를 근거로 둔 문서 스물다섯 쌍이 STALE 로 떴다. 루트 판정을 말하는 문서를 grep 으로 찾아 읽었고(`040_relation` «다시 구현하지 않는다» · `130_tag_integrity` «루트로 유도») 거름 하나가 그 문장을 바꾸지 않는다 · 시험 파일 목록을 적은 문서는 없다 → 모두 «몫 아님» 으로 찍었다. 이 Phase 의 계획서(`doc_checker`)는 닫을 때까지 STALE 로 둔다.

## 변경이력

- **2026-11-12** — 열었다(`Q-396` 몫).
