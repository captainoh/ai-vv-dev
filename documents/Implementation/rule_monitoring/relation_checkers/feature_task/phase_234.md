---
type: phase
updated: 2026-11-12
status: closed
tag: t336724388657
---

## Phase 234 — 신선도 `--source` 는 어느 모드든 `--file` 과 함께다 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 앞 Phase [233](phase_233.md)<!--r500569820113--> · 묶음 [`W4` 계획서](../../../../Works/checker_alignment/work_plan.md)<!--r272097034433--> 5.1 · 5.2 절 |
| **대기열** | `Q-410` |
| **이행** | 감시 설계 [DD-RM-06]<!--r317732756789--> — 요구 [SR-34]<!--r548586679669--> |
| **변경 대상** | `scripts/check_doc_staleness.py` · `tests/test_doc_staleness.py` |
| **상태** | 닫았다(2026-11-12) — 완료 693차 · 판 v8.291 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/checker_alignment/work_task.md)<!--r842486082505--> 이 갖는다.

### 1. 무엇을 했나

- `--source` 를 `--file` 없이 주면 거절(2)하는 검사를 `--who-uses` · `--all-roots` 갈래 «앞» 으로 옮겼다 — 종전에는 그 갈래가 먼저 돌아 `--source` 를 버렸고, `--all-roots --update` 와 섞이면 모든 루트를 찍었다(거짓 신선).
- 시험 `test_doc_staleness.py::MigrateBaseline::test_source_without_file_is_refused_in_every_mode` — 고치기 전 코드에서 실패했다 · 기준선이 그대로인지도 본다.

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — 묶음 `W4` 마감 · 판 v8.291 · 완료 693차.
- **2026-11-12** — 열었다 · 구현.
