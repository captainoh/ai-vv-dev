---
type: phase
updated: 2026-12-10
status: closed
tag: t223951220749
---

## Phase 327 — 검사 D70 이 골격 문서를 재지 않는다 ✅ (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [325](phase_325.md)<!--r719475408598--> · 같은 날 묶음 가가 326 을 쓴다 |
| **조율** | [en_seed_residue_q579 계획서](../../../../Works/en_seed_residue_q579/work_plan.md)<!--r303193979443--> — 병렬 묶음 나(들이기 순서 셋째) |
| **이행** | 감시 설계 [DD-RM-99]<!--r502980351306--> «골격 문서는 재지 않는다» — 대기열 `Q-579` |
| **변경 대상** | `scripts/check_docs.py`(`check_chain_id_scheme`) · `tests/test_check_chain_id_scheme.py` · 규격 `051_checks.md`(`D70` 행) · `templates.md`(분류 번호 문장) · 판 `v8.339` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-10) — 완료 876차 · 판 `v8.339` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261210-7` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_seed_residue_q579/work_task.md)<!--r743270831052--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-10)

- 분류 번호를 켠 project 에 seed 하면 골격 `MRS` · `OCD` · `SyRS` 의 작성예시 번호(`SR-0001` 꼴)를 `D70` 이 곧바로 잡았다(`Q-579`).
- 작성예시 번호는 항목이 아니라 형식 본보기이고, 골격이 남은 것은 `검사 W3` 이 이미 알린다 — 조정자(위임)가 물음 2 의 ㄹ 로 골랐다(종전 `Q-560` 의 ㄱ «옛 꼴 그대로 두고 seed 가 알린다» 를 바꾼다).

### 무엇을 바꿨나

- `check_chain_id_scheme` — 계열 · 켬 판정 뒤 `status` 에 `skeleton` 이 들면 빈 목록. 채우며 `status` 를 걷으면 그때부터 잰다.
- 규격 `D70` 행과 `templates.md` 문장을 같은 결로 고치고 판을 `v8.339` 로 올렸다(«쓸 수 있는 것이 늘었다»). 새로 우는 갈래가 없어 `CODE_SINCE` 는 그대로다.

### 시험

- `tests/test_check_chain_id_scheme.py` — 골격이면 분류표 없음 · 옛 꼴 번호여도 0 · `status` 를 `draft` 로 바꾸면 두 갈래가 돌아온다.
- 재현(2026-12-10): 켠 채 새로 심은 en · ko 사본에서 `D70` 0 · 설계 멈춤 전에 심은 사본도 0.

## 변경이력

- **2026-12-10 (2차)** — 닫았다 — 완료 876차 · 판 `v8.339`(Claude Opus 5.5).

- **2026-12-10** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-rule_monitoring.doc_checker-327` · 조정자 전달)(Claude Opus 5.5).
