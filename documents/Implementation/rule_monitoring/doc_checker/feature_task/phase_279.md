---
type: phase
updated: 2026-11-12
status: closed
tag: t619000473426
---

## Phase 279 — 문서 검사기를 규범에 맞춘다(묶음 `W4`) (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [278](phase_278.md)<!--r842925761002--> · 묶음 [`W4` 계획서](../../../../Works/checker_alignment/work_plan.md)<!--r272097034433--> 5.1 · 5.2 절 |
| **대기열** | `Q-410` · `Q-399` · `Q-371` |
| **이행** | 감시 설계 [선언대조]<!--r743178289787--> · [DD-RM-48]<!--r296132464827--> · [경고기준선]<!--r571050023468--> · [DD-RM-14]<!--r566646774720--> · [SDD_RM §13.12]<!--r718614984227--> · [DD-RM-07]<!--r297807378910--> · 규격 `W3` · `W6` 행 |
| **변경 대상** | `scripts/check_docs.py` · 시험 넷 · 닫힌 작업 폴더의 표 문서 하나의 `type` |
| **상태** | 닫았다(2026-11-12) — 완료 693차 · 판 v8.291 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/checker_alignment/work_task.md)<!--r842486082505--> 이 갖는다.

### 1. 무엇을 했나

시험을 먼저 썼다 — 고치기 전 코드에서 `D33` 하나 · `D51` 하나 · 기준선 둘 · `D36` 둘 · `W6` 둘(하나는 고치는 김에 문턱을 바로잡음) · `D12` 하나가 실패했다.

| 항목 | 고친 것 | 시험 |
|---|---|---|
| `D33` | 차집합에서 `boundary` 요구를 뺀다(`_boundary_reqs`) | `test_check_d33.py::test_boundary_requirement_is_left_out_both_ways` |
| `D51` | 후보마다 자리(파일:줄)를 메시지에 싣는다 · 셋을 넘으면 «외 N» · 지적은 저장소마다 한 건 | `test_check_d51_ref_mark_gap.py::test_자리를_메시지에_싣는다` |
| 깨진 기준선 | «깨졌다 — 읽지 못했다» 를 «없다» 와 따로 낸다 · 종료 코드 0 | `test_check_docs.py::TestWarningBaseline::test_broken_baseline_is_told_apart_from_none` |
| 루트 전부 · `--json` 의 갱신 요청 | «이 모드는 기준선을 재지 않는다» 를 표준 오류로 낸다 · 아무것도 안 쓴다 · 종료 코드 그대로 | `test_check_docs.py::TestWarningBaseline::test_update_request_in_all_roots_and_json_is_told` |
| `D12` 처방 | 근거를 `DD-RM-14`(감시 설계 `§2.4`)로 | `test_w4_checker_alignment.py::test_d12_empty_cell_note_cites_the_design_item` |
| `D36` | `no_check` 줄과 인라인 코드 안은 세지 않는다 | `test_w4_checker_alignment.py::test_d36_skips_inline_code` · `::test_d36_skips_no_check_line` |
| `W6` | 표 행은 «넘친 줄» 로 세지 않는다 · 분모에는 남긴다 | `test_w4_checker_alignment.py::test_w6_table_rows_do_not_overflow` |
| `W3` | 코드는 그대로 — 규격 행이 코드에 맞춰졌다 · 시험으로 못 박음 | `test_w4_checker_alignment.py::test_w3_reports_module_task_skeleton` · `::test_w3_exempts_work_folder_progress` |
| `D19`(`Q-399`) | 코드는 그대로 — 울린 문서(`Works/spec_repo_sdd_normative_rm_top/tables_09_rm_overview.md`)의 `type` 을 `analysis` 로 · 그때의 사실이다 | 이 저장소 `D19` 2 → 0 |

- 이 저장소 경고: `D19` 2 → 0 · `W6` 4 → 2(작업공간 축은 2 → 0) — 줄기만 했다.
- 내가 쓴 코드 주석의 절 참조 둘에 숨은 번호를 붙였다(`검사 D52` 가 짚었다).

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — 묶음 `W4` 마감 · 판 v8.291 · 완료 693차.
- **2026-11-12** — 열었다 · 구현.
