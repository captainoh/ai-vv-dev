---
type: phase
updated: 2026-12-01
status: closed
tag: t492524333066
---

## Phase 18 ✅ — 공개본 자체 관문의 흔들림과 속도 `Q-539` (2) ~ (5) (2026-12-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r842516628623--> · 앞 Phase [17](phase_17.md)<!--r859074257451--> · 조율 [export_gate_stability 계획서](../../../../Works/export_gate_stability/work_plan.md)<!--r567829341559--> 2.2 ~ 2.5 절 |
| **대기열** | `Q-539` (2) ~ (5) — 조율 계획서가 받는다 |
| **이행** | 설계 [SDD_deploy §14.5]<!--r278285981390--> · [DD-TM-09]<!--r476096065390-->(2026-12-01 사람 «묶음 설계 승인») — 요구 [SR-138]<!--r497011963933--> |
| **변경 대상** | `scripts/export_public.py` · `tests/test_export_public.py` · `documents/Guide/public_export.md` · `scripts/messages/ko.json` · `scripts/messages/en.json`(덧붙이기만 — 묶음 가와 겹침 허용) |
| **상태** | **닫았다**(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로(`v8.330`) |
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

### 한 것 — 2026-12-01

| 할 것 | 무엇을 했나 | 무엇이 지키나 |
|---|---|---|
| 1 | (5) `VOLATILE` — 집계 줄 · `=` 구획 머리만 통째로 버리고 시간 값은 지우기만 · 조각 집계 줄은 알림 전체 꼴로 · 1 분 넘는 집계 줄의 «(0:23:24)» 꼬리 | 시험 일곱 — 고치기 전 실패(`test_5s` 실패 줄 · «3 passed» 메시지 · 꼬리) |
| 2 | (3) 측정 — 같은 커밋 두 벌 · 한 프로세스 꼴: 동시 1406 초 · 차례 2533 초 · 두 방식 모두 흔들림 0(2 회차는 멈춤) | 조정자 결정 «동시에 · 각자 조각 실행» · 설계 §14.5 |
| 3 | 관문의 시험을 `check_all --tests` 로(`SELF_CHECKS` 하나 · `SIDE_BY_SIDE`) | 관문 한 번 — 여섯 다 통과 · 878 초 · 한쪽에만 있는 줄 0 |
| 4 | (2) 기준 결과 — 원본 커밋 + 환경 지문(`env_fingerprint` · 규칙 밖) · `<out_root>/baseline_cache/` · `--push` 는 다시 안 씀 | 시험 넷(처음엔 두 쪽 · 다음엔 사본만 · `--push` 는 두 쪽 · 규칙이 열쇠 밖) |
| 5 | (4) `--retry <앞 회차>` — 관문 기록 `work/gates.json` · 원본 커밋 · 규칙 지문이 같을 때만 · 실패 관문만 · `--push` · `--verify` 와 함께면 거부 | 시험 셋 |
| 6 | 안내서 `Guide/public_export.md` 관문 표 · `--retry` · `baseline_cache/` 줄 | — |

- 관문 한 번의 출력 `<data>\0.export_outputs\20261201-204352_export` 는 남겼다 — 지우기(`--clean`)는 사람에게 이름으로 묻는다(조정자).
- 닫았다(2026-12-01) — [완료 833차](../../../../Project_Task/completed_811_840/entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518--> · 판 그대로.
