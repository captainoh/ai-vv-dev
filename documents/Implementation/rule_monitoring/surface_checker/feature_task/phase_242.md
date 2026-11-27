---
type: phase
updated: 2026-11-27
status: closed
tag: t172150082804
---

## Phase 242 ✅ — 흩기 부모가 «검토자 안» 을 한 번 판정한다 · 형제에 문서별 상한 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [241](phase_241.md)<!--r693115955529--> · 조율: [surface_reviewing_marker_pileup 계획서](../../../../Works/surface_reviewing_marker_pileup/work_plan.md)<!--r432201198277--> 3 · 6 절 |
| **지킬 요구** | [SR-44]<!--r587004512699-->(그 작업 안에서 돈다) · [SR-45]<!--r779814695026-->(못 돌면 그 사실이 남는다) · [SR-27]<!--r239583953602-->(막지 않는다) — 요구는 그대로다(2026-11-27 `doc-syrs §0` 재확인) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/031_hook_doc.md`(설계 [DD-RM-51]<!--r518019415053--> · [DD-RM-17]<!--r286005509756-->) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 코드 · 시험은 설계 승인 뒤(`scripts/check_surface.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_surface_reviewer_guard.py` · `tests/test_surface_fanout.py` · 계획 밖 — 조정자 승인(2026-11-27) `tests/test_surface_sweep_parallel.py` · `tests/test_surface_marker_pileup.py`) · 이 파일 · `documents/Implementation/rule_monitoring/surface_checker/feature_plan.md`(변경이력 한 줄) |
| **상태** | **닫았다**(2026-11-27) — 완료 828차 · 판 그대로 · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-2` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_reviewing_marker_pileup/work_task.md)<!--r827050885850--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **흩기 부모가 띄우기 «전» 에 `reviewing_now` 를 한 번 묻는다** — 참이면 문서마다 «다른 검토가 도는 중» 건너뜀 행만 남기고 형제를 띄우지 않는다(계획서 6 절 물음 1 · 사람 «여섯 모두 권고대로»).
- 사람이 직접 부른 전수(`--all`)는 묻지 않는다(물음 2).
- 직접 회차의 «건너뛴다» 줄에 살아 있는 표지 수와 가장 오래된 나이를 덧붙인다(물음 3 · 문구 사전 두 언어).
- 흩기 형제에도 문서별 시간 상한을 주고, 넘으면 트리째 끊는다(물음 4의 검사기 몫).
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 `SDD` 031 의 두 설계 항목이다.

### 무엇을 바꿨나

- `scripts/check_surface.py`
  - `reviewing_state` — 살아 있는 남의 표지 수와 가장 오래된 나이 · 죽은 표지는 이때 치운다 · `reviewing_now` 는 그 위의 한 줄이 됐다.
  - `reviewing_line` — «건너뛴다» 줄에 표지 수 · 나이를 붙인다 · `run_one` 의 건너뜀과 흩기 부모의 건너뜀이 같은 줄을 쓴다.
  - `fan_out` — 띄우기 «전» 에 `reviewing_now` 를 한 번 묻는다(전수 `sweep` 은 묻지 않는다) · 참이면 문서마다 건너뜀 행(`skipped`)만 남기고 형제를 띄우지 않는다.
  - `fan_out` — 형제를 `run_tree` 로 띄우고 상한(검토자 상한 + `SIBLING_SLACK`)을 넘으면 트리째 끊어 «검토 없이 지나갔다» 로 남긴다.
  - `run_tree` — `subprocess.run` 과 같은 꼴 · 시간 상한에서 `_kill_tree` 로 트리째 끊는다(hook 도 이것을 쓴다 — [Phase 175](../../hooks/feature_task/phase_175.md)<!--r674336327635-->).
- `scripts/messages/ko.json` · `en.json` — `check_surface.reviewing_who`.

### 시험

- 새 `tests/test_surface_marker_pileup.py` — 표지 수 · 나이 · 건너뜀 줄 · 흩기 부모의 물음(검토자 안 · 표지 없음 · 전수) · 형제 상한 · `run_tree` 가 손자까지 끊는다 · hook 이 `run_tree` 를 거친다 · 재현.
- **재현**(가짜 검토자가 답을 마치면 «자기 Stop hook» 처럼 검사기를 문서 둘로 다시 부른다 · 깊이 2 에서 멈춘다) — 고치기 전(`ca4a36ef` 의 검사기) 검토자 호출 13번 · 고친 뒤 2번(문서마다 한 번).
- 기존 시험 — 흩기 시험 둘(`test_surface_fanout.py` · `test_surface_sweep_parallel.py`)이 바꿔 끼우던 `subprocess.run` 을 `run_tree` 로 옮겼다.

## 변경이력

- **2026-11-27** — 닫았다 — 완료 828차 · 사람 «들이기 진행»(Claude Opus 5.5).

- **2026-11-27** — 코드 · 시험(Claude Opus 5.5).

- **2026-11-27** — 열었다 — 장부 번호(`Phase-rule_monitoring.surface_checker-242`) · 설계 층(Claude Opus 5.5).
