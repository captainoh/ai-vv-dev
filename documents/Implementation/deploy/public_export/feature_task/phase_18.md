---
type: phase
updated: 2026-12-01
status: draft
tag: t492524333066
---

## Phase 18 — 공개본 자체 관문의 흔들림과 속도 `Q-539` (2) ~ (5) (2026-12-01 ~)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r842516628623--> · 앞 Phase [17](phase_17.md)<!--r859074257451--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.2 ~ 2.5 절 |
| **대기열** | `Q-539` (2) ~ (5) — 조율 계획서가 받는다 |
| **이행** | 설계 [SDD_deploy §14.5]<!--r278285981390--> · [DD-TM-09]<!--r476096065390-->(2026-12-01 사람 «묶음 설계 승인») — 요구 [SR-138]<!--r497011963933--> |
| **변경 대상** | `scripts/export_public.py` · `tests/test_export_public.py` · `documents/Guide/public_export.md` · `scripts/messages/ko.json` · `scripts/messages/en.json`(덧붙이기만 — 묶음 가와 겹침 허용) |
| **상태** | 작업 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201-2` |

---

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/export_gate_stability/work_task.md)<!--r704015947217--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

- `VOLATILE` 이 «숫자 뒤 s» · «passed» 가 든 줄을 통째로 버린다 — 진짜 실패 줄도 버릴 수 있다.
- 내보낼 때마다 기준 사본의 검사 · 전체 시험을 다시 돈다.
- 두 쪽의 전체 시험을 한 프로세스씩 스레드 둘로 동시에 돌린다 — 느리고, 같은 사용자 임시 폴더를 함께 써 사본에만 정리 경고가 붙었다.
- 관문 하나가 흔들려도 처음부터 다시 돈다.

### 할 것

1. (5) 시험 먼저 — 이름 끝이 `…5s` 인 실패 줄 · 메시지 안 «passed» 가 «사본에만» 으로 남는다 → `VOLATILE` 을 값 지우기 · 요약 줄 버리기로.
2. (3) 측정 — 지금 코드로 관문만 돌아 (가) 동시에 (나) 차례로 를 견준다 → 결과를 조정자에게 · 판단을 받는다.
3. (3) 관문 쪽 — 시험을 `check_all --tests`(Phase [73](../../../rule_monitoring/regression_tests/feature_task/phase_73.md)<!--r817390519835-->)로.
4. (2) 기준 결과 다시 쓰기 — 원본 커밋 + 환경 지문 · `out_root` 아래 회차 밖 · `--push` 는 다시 안 씀.
5. (4) `--retry <앞 회차>` — 원본 커밋 · 규칙 지문이 같을 때만 · 실패 관문만 · `--push` 와 함께 거부.
6. 안내서 `Guide/public_export.md` 관문 표 · 선택.
