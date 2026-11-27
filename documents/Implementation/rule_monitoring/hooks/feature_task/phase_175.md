---
type: phase
updated: 2026-11-27
status: closed
tag: t674336327635
---

## Phase 175 ✅ — 표면 검토 hook 이 검사기를 끊을 때 트리째 끊는다 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [174](phase_174.md)<!--r160057060077--> · 조율: [surface_reviewing_marker_pileup 계획서](../../../../Works/surface_reviewing_marker_pileup/work_plan.md)<!--r432201198277--> 3 · 6 절 |
| **지킬 요구** | [SR-44]<!--r587004512699--> · [SR-45]<!--r779814695026--> · [SR-27]<!--r239583953602--> — 요구는 그대로다(2026-11-27 `doc-syrs §0` 재확인) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`(설계 [DD-RM-17]<!--r286005509756--> «여러 문서는 흩는다») · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 코드 · 시험은 설계 승인 뒤(`hooks/surface_check_notice.py` · hook 시험 `tests/test_surface_hook.py` · `tests/test_surface_reviewer_guard.py`) · 이 파일 · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄) |
| **상태** | **닫았다**(2026-11-27) — 완료 828차 · 판 그대로 · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-2` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_reviewing_marker_pileup/work_task.md)<!--r827050885850--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **hook `H10` 이 검사기를 시간 상한에서 끊을 때 자식 · 손자까지 트리째 끊는다** — 지금은 바로 아래 검사기만 끊겨 검토자 `agy` 가 고아로 남아 몫을 쓰고, 자기 Stop hook 으로 고리를 다시 돌렸다(계획서 2.3 절 · 6 절 물음 4 · 사람 «여섯 모두 권고대로»).
- 끊는 함수는 새로 짓지 않는다 — `check_surface._kill_tree` 를 다시 쓴다.
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 `SDD` 031 의 [DD-RM-17]<!--r286005509756--> 한 문단이다.

### 무엇을 바꿨나

- `hooks/surface_check_notice.py` — `run_checker` 가 검사기를 `check_surface.run_tree` 로 부른다(문서 하나 · 여럿 두 자리) · 검사기를 못 읽으면 종전 `subprocess.run` 으로 부른다(막지 않는다).

### 시험

- `tests/test_surface_marker_pileup.py` 의 `TestHookUsesTree` — `run_checker` 가 `run_tree` 를 거친다 · 손자까지 끊는 것은 같은 파일의 `TestRunTree`.
- 기존 hook 시험 셋(`test_surface_hook.py` · `test_surface_fanout.py` · `test_surface_reviewer_guard.py`)이 `subprocess.run` 과 함께 `run_checker` 도 바꿔 끼운다.

## 변경이력

- **2026-11-27** — 닫았다 — 완료 828차 · 사람 «들이기 진행»(Claude Opus 5.5).

- **2026-11-27** — 코드 · 시험(Claude Opus 5.5).

- **2026-11-27** — 열었다 — 장부 번호(`Phase-rule_monitoring.hooks-175`) · 설계 층(Claude Opus 5.5).
