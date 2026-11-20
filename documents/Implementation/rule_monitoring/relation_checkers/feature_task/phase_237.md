---
type: phase
updated: 2026-11-20
status: closed
tag: t883285126725
---

## Phase 237 — 계약 `phase-to-feature-plan` 의 링크 항목이 Phase 색인을 본다 `Q-513` (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 앞 Phase [236](phase_236.md)<!--r802208338995--> · 경위: 조율형 — [Q-513 계획서](../../../../Works/feature_plan_phase_lines_q513/work_plan.md)<!--r618721517033--> |
| **대기열** | `Q-513` |
| **이행** | 감시 설계 [DD-RM-05]<!--r442485736559-->(「대상을 트리거에서 끌어낸다」 — 예의 대상이 Phase 색인) |
| **변경 대상** | `documents/change_contract.common.yaml`(`phase-to-feature-plan`) · 시험 `tests/test_change_contract.py`(`PhaseToFeaturePlan`) · 안내서 `Reference/change_contract_internals.md` |
| **상태** | 닫았다(2026-11-20) — 완료 790차 · `v8.316` · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-i` |

### 조정 기록

조정 기록은 [진척](../../../../Works/feature_plan_phase_lines_q513/work_task.md)<!--r136178743921--> 이 갖는다.

### 1. 무엇을 했나

- **링크 항목의 대상** — `from_trigger` 를 목록(계획서 · 짝 `CHANGELOG.md`)에서 `"{dir}/../feature_task.md"`(Phase 색인) 하나로 · `has` 는 그대로 `feature_task/{name}` · `what` 은 «색인을 다시 짓는다».
- **frontmatter 항목** — `what` 의 «`updated` 가 방금 더한 변경이력 날짜와 맞나» 를 «이 Phase 를 닫은 날짜와 맞나» 로.
- **`note`** — 2026-11-20 문단 하나(왜 옮겼나 · 무엇이 남나).
- **엔진은 고치지 않았다** — 목록 `from_trigger` 는 계속 받는다. 지금 공통 계약에서 그것을 쓰는 항목은 없다.
- **시험** — `test_V2_*` · `test_V3_*` · `test_V4_*` · `test_V5_*` 를 색인 대상으로 · `test_V2b_plan_link_no_longer_clears`(계획서 링크는 안 접힌다) · `test_V6_changelog_sibling_link_no_longer_clears`(짝 파일 링크는 안 접힌다 · 보고는 색인) · 옛 `test_V7_*` 은 그 시험에 합쳤다. `tests/test_change_contract.py` 82 통과 · 1 기대된 실패(2026-11-20 · 이 가지).
- **안내서** — `Reference` 예시의 대상을 지금 공통 계약에 맞췄다.
  `Guide/system_internals.md` 는 고치지 않았다 — 한 줄을 더하자 `검사 D69` 문턱(103,000 B)을 214 B 넘었고, 그 문단(«대상이 목록이면 하나라도 가리킬 때 접힌다» · 2026-09-26 경위)은 엔진 사실이라 지금도 참이다.

## 변경이력

- **2026-11-20 (닫음)** — 들이기 · 완료 790차 · `v8.316`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `from_trigger` | 계약 대상 경로를 트리거 파일마다 짓는 키 |
| `has` | 대상 파일의 지금 내용에 그 글자가 있으면 접는 키 |
| Phase 색인 | `feature_task.md` — 생성기가 Phase 파일마다 한 행을 쓰는 목록 |
