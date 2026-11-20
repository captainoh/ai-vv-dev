---
type: phase
updated: 2026-11-20
status: closed
tag: t802208338995
---

## Phase 236 — 계약의 `from_trigger` 가 `has` 와 함께면 목록을 받는다 `Q-510` (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 앞 Phase [235](phase_235.md)<!--r344495083498--> · 경위: 조율형 — [Q-510 계획서](../../../../Works/feature_plan_changelog_q510/work_plan.md)<!--r940224524584--> |
| **대기열** | `Q-510` |
| **이행** | 감시 설계 [DD-RM-05]<!--r442485736559-->(「대상을 트리거에서 끌어낸다」 — 목록은 `has` 와 함께만) |
| **변경 대상** | `scripts/check_change_contract.py`(`_templates` · `_trigger_items` · `contract_health`) · `documents/change_contract.common.yaml`(`phase-to-feature-plan`) · 시험 `tests/test_change_contract.py` |
| **상태** | 닫았다(2026-11-20) — 완료 787차 · `v8.315` · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-f` |

### 조정 기록

조정 기록은 [진척](../../../../Works/feature_plan_changelog_q510/work_task.md)<!--r969690755984--> 이 갖는다.

### 1. 무엇을 했나

- **`from_trigger` 가 목록을 받는다** — `has` 와 함께일 때만이다. 목록의 대상 가운데 하나라도 지금 내용에 그 글자가 있으면 `done_has` 로 접는다.
  없는 대상은 건너뛰고, 어느 것도 안 가리키면 첫 대상을 `todo` 로 보고한다.
- **모양 검사** — 목록인데 `has` 가 없으면 알린다. 자리표시 · 글로브 검사는 목록의 틀마다 본다.
  종전처럼 `str()` 로 보면 목록의 대괄호를 글로브로 읽어 멀쩡한 규칙이 울었을 것이다.
- **공통 계약 `phase-to-feature-plan`** 의 링크 항목이 `["{dir}/../feature_plan.md", "{dir}/../CHANGELOG.md"]` 를 본다.
- 엔진 판 번호(`ENGINE_VERSION`)는 올리지 않았다 — 키를 늘리지 않고 값의 꼴만 넓혔다.
- 안내서 둘에 목록 꼴 한 마디 — `documents/Reference/change_contract_internals.md`(흐름도 · 완료 판정 표 · 예시) · `documents/Guide/system_internals.md`(완료 판정 문단). 계획 밖이었고 조정자 «Q-510 계획 밖 안내서 — 고침» 으로 들이기 전에 더했다.

### 2. 시험

| 시험 | 무엇 | 고치기 전 |
|---|---|---|
| `PhaseToFeaturePlan.test_V6_changelog_sibling_link_clears` | 짝 `CHANGELOG.md` 가 가리키면 접힌다 · 보고 경로가 짝 파일 | 실패 — 계획서만 봤다 |
| `PhaseToFeaturePlan.test_V7_neither_points_reports_plan` | 둘 다 안 가리키면 `todo` · 보고는 계획서 | 통과(지킴) |
| `…test_from_trigger_목록과_has_는_안_잡는다` | 목록 + `has` 는 조용하다 | 실패 — 대괄호를 글로브로 읽었다(추정 — 고친 뒤에 썼다) |
| `…test_from_trigger_목록에_has_가_없으면_잡는다` | 목록 홀로는 알린다 | 실패 |
| `…test_from_trigger_목록_안의_글로브를_잡는다` | 목록 안의 글로브를 알린다 | 통과 |

고친 뒤 — 계약 시험 82 통과 · 1 기대된 실패(2026-11-20 · 작업 단계).

## 변경이력

- **2026-11-20 (닫음)** — 들이기 · 완료 787차 · `v8.315`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `from_trigger` | 바뀐 파일마다 함께 볼 대상 경로를 짓는 계약 키 |
| `has` | 그 대상의 지금 내용에 특정 글자가 있는지 보는 계약 키 |
| 접힌다 | 변경 계약의 물음이 «이미 함께 고쳤다» 로 판정되어 조용해지는 것 |
| 지킴 시험 | 고치기 전에도 통과하고, 고친 뒤에도 통과해야 하는 시험 |
