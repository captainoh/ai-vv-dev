---
type: phase
updated: 2026-12-11
status: closed
tag: t105369511933
---

## Phase 329 — `검사 D35` 가 경고 기준선의 빠짐을 알리되 세지 않는다 (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [327](phase_327.md)<!--r223951220749--> · 328 은 같은 날 다른 묶음 몫 |
| **조율** | [seed_warning_baseline_q589 계획서](../../../../Works/seed_warning_baseline_q589/work_plan.md)<!--r277826535632--> — 병렬 묶음 다(들이기 순서 둘째) |
| **이행** | 감시 설계 [DD-RM-26]<!--r806728040674--> 다섯째 자리 · «경고 기준선의 «빠짐» 도 알리되 기준선이 세지 않는다» — 요구 [SR-264]<!--r986835077039--> · 대기열 `Q-589` |
| **변경 대상** | `scripts/check_docs.py`(`REQUIRED_CONFIGS` · `WARNING_BASELINE` · `check_config_presence` · `count_warnings`) · `scripts/messages/ko.json` · `en.json`(`D35.missing_baseline` 셋) · `tests/test_check_docs.py` · 규격 `051_checks.md`(`D35` 행) · 이 파일 · 진입점 색인(생성기) |
| **상태** | **닫았다**(2026-12-11 · 작업 단계 마침) — 들이기(2026-12-11) 판 `v8.340` · 완료 878차 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261211-3` |

### 조정 기록

조정 기록은 [진척](../../../../Works/seed_warning_baseline_q589/work_task.md)<!--r467094488451--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-11)

- skill 길(`doc-adopt` → `doc-seed`)로 심은 project 에는 경고 기준선이 서지 않아, `hook H8` · `H9` 의 «늘었나» 판정이 조용히 멎었다(2026-12-11 재현).
  `check_all --quiet` 은 «기준선이 없다» 한 줄을 숨겼다.
- 설계 [DD-RM-26]<!--r806728040674--> 가 기준선을 `검사 D35` 의 다섯째 자리로 받았다 — 없으면 알린다.
- 함정 하나: 기준선을 쓰는 순간 그 지적을 세면 한 건이 굳고, 쓴 뒤에는 사라져 «줄었다» 가 뜬다 — 장치 설정의 빠짐과 같은 자리에서 뺀다.

### 무엇을 바꿨나

- `REQUIRED_CONFIGS` 에 `documents/.doc_warnings.json`(사슬 게이트 없음 · 장치 설정 아님) 한 행 · 그 자리를 `WARNING_BASELINE` 으로 이름 붙이고 `BASELINE_NAME` 곁의 assert 로 같은 파일임을 묶었다.
- `check_config_presence` — 그 자리가 빠지면 알림 이름 `D35.missing_baseline` 으로 내고, 고칠 길에 «첫 결과를 읽고 고친 뒤 `--update-baseline` 으로 굳힌다» 를 붙인다.
- `count_warnings` — `D35` 가운데 장치 설정과 함께 `WARNING_BASELINE` 도 세지 않는다.
- 알림 셋(`D35.missing_baseline` · `D35.missing_baseline_fix` · `D35.why_warning_baseline`)을 두 언어에 더했다.
- 규격 `D35` 행에 다섯째 자리와 «세지 않는다» 한 구절 — 판은 들이기 단계에서 올린다.
- 이 저장소는 기준선을 갖고 있어 새 지적이 뜨지 않는다(`check_docs` «경고가 늘지 않았다»).

### 시험

- `tests/test_check_docs.py` — 없으면 `D35.missing_baseline` · 있으면 침묵 · 계수에서 빠진다 · 쓰기 전과 뒤의 계수가 같다 · `skills` 축에서는 묻지 않는다.

## 변경이력

- **2026-12-11 (2차)** — 들이기 — 상태 행에 완료 878차를 적었다(Claude Opus 5.5).

- **2026-12-11** — 열었다 · 코드 · 시험 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-rule_monitoring.doc_checker-329` · 조정자 전달)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 경고 기준선 | 경고가 «늘었는지» 견주는 기록 — `documents/.doc_warnings.json` |
| 굳힌다 | 지금의 경고 수를 기준선으로 적는다(`--update-baseline`) |
| 장치 설정 | 장치마다 두는 git 밖 설정 — 새 clone 이면 늘 빠져 있다 |
