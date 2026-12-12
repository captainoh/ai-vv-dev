---
type: phase
updated: 2026-12-12
status: closed
tag: t341298890662
---

## Phase 333 — Feature 계획서 변경이력에 새로 쓰인 Phase 줄을 알린다 · `검사 W18` (2026-12-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [332](phase_332.md)<!--r430056863589--> · 경위: 조율형 — [`Q-597` 계획서](../../../../Works/feature_plan_phase_line_check_q597/work_plan.md)<!--r542519463357--> |
| **대기열** | `Q-597` |
| **이행** | 감시 설계 [DD-RM-105]<!--r930071486202-->(`검사 W18` — 날짜 머리 바로 뒤 첫 글이 Phase 링크인 항목 · 섞인 항목도 운다 · 기준일 당일과 앞은 세지 않는다 · 항목 단위 경고) — 요구 [SR-266]<!--r349123054243--> |
| **변경 대상** | `scripts/check_docs.py`(`check_feature_plan_phase_line` · 기준일 상수 · 머리꼴 정규식 · 코드 등재 넷 — 계열 지도 · `CODE_ORDER` · 코드가 선 판 · 두 진입점) · `scripts/messages/ko.json` · `scripts/messages/en.json` · 새 시험 `tests/test_check_feature_plan_phase_line.py` · skill `doc-verify` 의 [doc-verify §3]<!--r210846598718--> 코드 표 · `Guide/system_internals.md` 코드 표 · 규격 `050_format.md` §5.1 문단 · `051_checks.md` 코드 행 · 계획서 `implements` |
| **상태** | 닫았다(2026-12-12 · 작업 단계 마침) — 판 걸음 · 들이기는 [진척](../../../../Works/feature_plan_phase_line_check_q597/work_task.md)<!--r647616958378--> 이 잇는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261212-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/feature_plan_phase_line_check_q597/work_task.md)<!--r647616958378--> 이 갖는다.

### 1. 무엇을 했나

- **`check_feature_plan_phase_line`**(항목 단위 · 경고) — `type: feature_plan` 의 변경이력 구역(`Doc.in_changelog`)과, 같은 폴더에 `feature_plan.md` 를 둔 짝 `CHANGELOG.md`(`type: changelog`) 본문에서 항목마다 머리꼴을 본다.
  날짜 머리 바로 뒤(` — ` 를 건넌) 첫 글이 `feature_task/phase_` 로 가는 링크이면 `W18` 을 낸다.
- **기준일 상수 `PHASE_LINE_SINCE`** — 판 `v8.345` 변경로그 날짜다. 그 날과 앞 항목은 세지 않는다(문자열 견줌 `날짜 > 기준일`).
  저장소 설정으로 바꾸지 않는다 — 설계가 정한 값이다.
- **섞인 항목** — 머리가 Phase 링크이고 꼬리에 계획서 고침을 함께 적은 항목은 운다.
  계획서 고침만 적고 Phase 를 머리 «뒤» 에서 가리키면 침묵한다.
- **빼는 것** — 박제 · `generated_by` 를 단 생성물 · Feature 계획서가 아닌 문서 · 짝이 아닌 `CHANGELOG.md` · 코드 펜스.
  날짜 없는 항목은 머리꼴에 걸리지 않아 `W17` 몫으로 남는다.
- **두 진입점** — `run_one`(편집 순간)과 `run`(일괄) 둘 다 `W17` 다음에 부른다.
- **판 거름** — 코드가 선 판 `v8.345` — 따르는 저장소는 그 판을 밟기 전까지 울지 않는다.

### 2. 시험

`tests/test_check_feature_plan_phase_line.py` — 요구 [SR-266]<!--r349123054243--> 의 검증 칸을 짝으로 둔다.

| 시험 | 무엇 |
|---|---|
| 뜬다 | 기준일 뒤 Phase 줄(줄 번호를 짚는다) · 항목마다 하나씩 · 섞인 항목 · 볼드 없는 날짜와 `./` 링크 · 짝 `CHANGELOG.md` 본문 |
| 침묵 | 기준일 당일과 앞 · 머리 뒤에서 Phase 를 가리키는 고침 · 짝이 아닌 `CHANGELOG.md` · Feature 계획서가 아닌 문서 · 박제 · 생성물 · 코드 펜스 · 변경이력 밖 |
| 두 진입점 | `run_one` 과 `run` 이 같은 답 |
| 등재 | `CODE_DESC` · `CODE_ORDER` · 코드가 선 판 |

**실물에 견줘 봤다** — 이 저장소 `documents/` 에 기준일만 `2026-11-20` 으로 바꿔 돌리면 계획 단계 재현과 같은 수가 나오고(머리꼴 항목 전부), 실제 기준일로는 0 건이다.

**박제 시험은 지킴 갈래를 직접 잰다** — Feature 계획서는 `status: closed` 여도 갱신형이라(체계 §4.5) 박제가 되는 길이 없다.

## 변경이력

- **2026-12-12** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-rule_monitoring.doc_checker-333` · 조정자 전달). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| Phase 줄 | Feature 계획서 변경이력에 «Phase N 을 열고 닫았다» 를 적은 항목 — 머리에 `feature_task/phase_` 링크가 온다 |
| 머리꼴 | 날짜 머리 바로 뒤 첫 글이 무엇인지로 가르는 판정 |
| 기준일 | 그 날과 앞 항목은 세지 않는 날 — 판 `v8.345` 변경로그 날짜 |
| 짝 `CHANGELOG.md` | 계획서가 커서 변경이력만 같은 폴더로 떼어 둔 파일 |
