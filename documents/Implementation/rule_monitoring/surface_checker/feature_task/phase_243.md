---
type: phase
updated: 2026-12-11
status: closed
tag: t719161316555
---

## Phase 243 ✅ — 표면 검토가 바뀐 자리 밖 좌표를 «옛 줄» 로 갈라 지적으로 세지 않는다 (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [242](phase_242.md)<!--r172150082804--> · 조율: [surface_c2_old_lines_q578 계획서](../../../../Works/surface_c2_old_lines_q578/work_plan.md)<!--r476517118534--> |
| **지킬 요구** | [SR-43]<!--r150995637068-->(위반은 어느 줄인지와 함께) — 요구는 그대로다 |
| **설계** | [DD-RM-17]<!--r286005509756-->(«줄 하나 — 증분 된다» 는 지적 좌표를 바뀐 줄로 좁힌다) · [DD-RM-18]<!--r507957193423-->(옛 줄 가르기) |
| **변경 대상** | `scripts/check_surface.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_surface_old_lines.py`(새) · `tests/test_surface_hook.py` · `skills/doc-work/references/worker_side.md` · `skills/doc-coordinate/SKILL.md` · 이 파일 |
| **상태** | **닫았다**(2026-12-11) — 완료 879차 · 판 그대로 · 사람 «Q-578 SDD 승인» · 조정자 «들이기 단계 시작» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261211-2` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_c2_old_lines_q578/work_task.md)<!--r911273676455--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-11)

- 검토자는 본문 전체를 받아 손대지 않은 옛 문장을 짚을 수 있다. 그 좌표가 지적으로 세어져, 멈춤 보고마다 «이 묶음에서 고치지 않음» 을 가려 읽었다(대기열 `Q-578`).
- 범위 칸이 «줄» 인 물음의 `Yes` 좌표를 그 회차의 바뀐 줄 집합 안과 밖으로 가른다 — 사람 «Q-591 · Q-578 · Q-589 계획 승인 — 모두 권고대로.»(갈래 (2-나) · 답을 받은 «뒤» 에 가른다).
- 옛 줄은 버리지 않는다 — 화면 한 줄 · 회차 표지 · 기록에 남긴다.
- 전수 회차와 «절» · «문서» 범위 물음은 가르지 않는다.

### 무엇을 바꿨나

- `scripts/check_surface.py`
  - `run_one` — 바뀐 줄 집합을 «자르기 전» 에 잡아 둔다(`changed`) · 프롬프트 줄 목록은 종전처럼 `SPOT_MAX` 에서 자른다.
  - `split_old` — `verify` 뒤에 «줄» 범위 물음의 `Yes` 좌표를 가른다. 안이 있으면 안 좌표만으로 다시 대조하고, 밖만 있으면 `(물음, 통과, 옛 줄)` 이 되어 지적 수에서 빠진다. 좌표를 안쪽만 남긴 «보일 답» 을 함께 돌려준다.
  - `asked_scopes` · `SCOPE` — 프롬프트의 물음 줄 `ID  (<범위> 범위)` 에서 범위 칸을 읽는다.
  - 회차 표지 — 옛 줄이 있을 때만 지적 칸 뒤에 ` old=K` 를 붙인다(`OLD_FIELD` · K 는 서로 다른 옛 줄 수). 0 이면 옛 꼴 그대로라 측정 스크립트 · 기존 시험이 그대로 읽는다.
  - 화면 — 물음마다 `[옛 줄] <물음> <좌표>` 한 줄(«지적» 낱말 없음). 지적 줄의 절 접기는 «보일 답» 을 읽는다.
  - `keep_answer` — 좌표는 «보일 답» 에서, 원문은 그대로. 증분 회차면 `changed`(접은 꼴 `3,336-338`) · `old`(물음별 좌표)를 싣는다(`line_ranges`).
  - 상태의 «앞서 지적한 줄» 도 «보일 답» 에서 센다 — 옛 줄은 지적이 아니다.
- `scripts/messages/ko.json` · `en.json` — `check_surface.old_lines`.
- 안내 두 곳 — `worker_side.md` «사슬 문서에서 멈췄다» 행 · `doc-coordinate` 5 절 · 6 절에 `[옛 줄]` 줄 · `old=K` 를 읽는 법.

### 고치지 않은 것

- `scripts/measure/count_c2_target.py` — 전수 회차의 출력만 읽는데 전수는 가르지 않아 `old=` 칸이 생기지 않는다.
- `hooks/surface_check_notice.py` — `FINDING` 은 `findings=[1-9]` 를 찾으므로 옛 줄 칸이 붙어도 그대로다.

### 시험

- 새 `tests/test_surface_old_lines.py` — 계획서 10 절 검증의 앞 다섯을 `run_one` 을 거쳐 잰다(검토자 · git 답 · 프롬프트만 바꿔 친다).
  - 안 · 밖 가르기 · 자르기 전 집합 · «절» 범위와 전수는 안 가른다 · 옛 줄만 있는 회차를 hook 이 지적으로 안 읽는다 · 기록 키와 두 언어 알림 이름.
- `tests/test_surface_hook.py` — `TestOldLinesAreNotFindings` 한 갈래.

## 변경이력

- **2026-12-11** — 닫았다 — 완료 879차 · 판 그대로 · 조정자 «들이기 단계 시작»(Claude Opus 5.5).

- **2026-12-11** — 코드 · 시험 · 안내 두 곳(Claude Opus 5.5).

- **2026-12-11** — 열었다 — 장부 번호(Phase 243) · 설계 층 승인 사람 «Q-591 SDD 승인 · Q-589 OCD 승인 · Q-578 SDD 승인»(Claude Opus 5.5).
