---
type: phase
updated: 2026-12-03
status: closed
tag: t409799896155
---

## Phase 315 — 사슬 ID 분류 번호를 켠 project 에서 번호 꼴을 알린다 · `검사 D70` (2026-12-03)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [314](phase_314.md)<!--r566307058248--> · 경위: 조율형 — [`Q-553` 계획서](../../../../Works/chain_id_category_q553/work_plan.md)<!--r491671465137--> |
| **대기열** | `Q-553` |
| **이행** | 감시 설계 [DD-RM-97]<!--r908782207240-->(설정 열쇠 `chain_id_scheme`) · [DD-RM-98]<!--r315226277865-->(분류표와 선언 표지) · [DD-RM-99]<!--r502980351306-->(`검사 D70`) · [DD-RM-100]<!--r209476241043-->(`hook H2` 가 `D70` 을 되먹인다) |
| **변경 대상** | `scripts/check_docs.py`(새 검사 · `CONFIG_EXTRA_KEYS` · 코드 등재) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `hooks/doc_check_notice.py`(`FEEDBACK_PREFIX`) · 새 시험 `tests/test_check_chain_id_scheme.py` · 규격 `041_chain.md` · `051_checks.md` · `980_glossary.md` · `templates.md` · 판 올림(`CHANGELOG.md` · `Changelog/` · `migration_table.md` · `.doccheck.json`) · `Guide/invocation_map.md`(`OC-0049` 행) · 계획 밖 둘 — `skills/doc-verify/SKILL.md`(doc-verify 의 검사 코드 표) · `Guide/system_internals.md`(Guide 코드 표) · 신선도 맞춤 셋 — `Guide/system_internals.md` · `Guide/system_internals/041_hook_deep_dive.md`(둘 다 `FEEDBACK_PREFIX` 인용) · `SDD/020_SDD_rule_monitoring/050_thresholds.md`(열쇠 표 한 행) — 조정자 허락 2026-12-03 · 등재처 둘은 검사 D3 가 «등재처 전부» 를 요구한다 · 선례 `Q-548` Phase 313 · 조정자 허락 2026-12-03(조정 쪽 판단 · 위임 «aas 위임 다시 줌» 안) |
| **상태** | **닫았다**(2026-12-03) — [완료 843차](../../../../Project_Task/completed_841_870/entry_2026-12-03_q553_chain_id_category.md)<!--r599183515440--> · 판 `v8.333` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261203-3` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_id_category_q553/work_task.md)<!--r356492420316--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-03)

- **까닭**: 사람의 말(2026-12-03 · 조정자 전달) — 사슬 번호의 앞 두 자리를 큰 분류, 뒤 두 자리를 그 분류 안의 순번으로 쓰고, 켤지를 project 저장소 파일에 두고, 켜져 있으면 지켰는지 환기한다.
- **규칙**: 감시 설계 [DD-RM-97]<!--r908782207240--> ~ [DD-RM-100]<!--r209476241043--> 그대로 — 열쇠가 없으면 끈 것 · 켠 루트에서만 `D70` · 정의처(제목)만 · 경고 · 갈래 넷(네 자리 아님 · 분류표에 없음 · 분류표 없음 · 순번 문턱 `90` 이상) · 편집 직후 `hook H2` 가 되먹인다.
- **차례**: 실패 시험 먼저 → 구현 → 회귀 → 판 올림.

### 1. 무엇을 했나

- **`check_chain_id_scheme`**(문서 단위 · 경고) — 열쇠 `chain_id_scheme` 이 `category2_serial2` 인 루트에서만 돈다. 정의 판정은 `_trace_definition`(`검사 D53`)을 그대로 쓴다 — 계열 넷(`MRS` · `OC` · `SR` · `IT`)의 닻 있는 제목만 잰다 · 철회 제목(`~~`)은 건너뛴다.
- **갈래 넷** — `D70.not_four_digits`(네 자리 아님 · `00`) · `D70.category_not_in_table` · `D70.no_category_table`(문서마다 한 줄) · `D70.serial_threshold`(분류마다 한 줄 · 문턱 `90` 이상). 문턱 알림은 새 분류를 열라고만 한다.
- **분류표 찾기** — 문서가 든 폴더의 짝 진입 파일(`<폴더>.md`)을 가장 가까운 것부터 찾고, 없으면 그 문서 자신이다. 표지 판정은 머리글 표와 같은 함수(`_declares_mark` — `_declares_head_table` 을 일반화했다)라 백틱 안 인용은 선언이 아니다.
- **모르는 열쇠 값** — `check_chain_id_scheme_config` 가 `.doccheck.json` 에 한 줄(`D70.unknown_value`)을 낸다 · 켜지 않는다. 저장소 단위라 `run` 에서만 부른다.
- **두 진입점** — `run_one`(편집 순간)과 `run`(일괄) 둘 다 부른다.
- **열쇠 전수** — `CONFIG_EXTRA_KEYS` 에 `chain_id_scheme` · `--print-config` 가 값과 출처(없으면 «코드 기본값» — 끈 것)를 찍는다.
- **등재** — `CODE_ORDER` · `CODE_SINCE`(`v8.333`) · 계열 지도(`TRACE_DEF_HEAD` 의 넷) · 알림 사전(`ko` · `en`).
- **`hook H2`** — `FEEDBACK_PREFIX` 에 `D70` 을 더했다. 꺼진 project 에서는 `D70` 이 돌지 않아 낼 것이 없다.

### 2. 시험

`tests/test_check_chain_id_scheme.py` — 요구 [SR-252]<!--r985736847875--> · [SR-254]<!--r448108787062--> ~ [SR-257]<!--r859795268584--> 의 검증 칸을 짝으로 둔다.

| 시험 | 무엇 |
|---|---|
| 꺼짐 | 열쇠 없음 → 침묵 · 같은 문서를 끈 저장소와 켠 저장소에서 — 켠 쪽만 운다 · 모르는 값은 켜지 않고 한 줄 알린다 |
| 갈래 넷 | 네 자리 아님(두 · 세 · 다섯 자리) · `00` 둘 · 분류표에 없음 · 분류표 없음(한 줄) · `89` 침묵 / `90` 운다(분류마다 한 줄) |
| 재지 않는 것 | 철회 · 인용 · 본문 언급 · 설계 항목 |
| 분류표 자리 | 폴더가 된 문서의 조각은 진입 파일 표를 쓴다 · 계열마다 따로 · 백틱 안 표지는 선언이 아니다 |
| 두 진입점 · 등재 · 되먹임 | `run_one` 과 `run` 이 같은 답 · 코드 등재 · 열쇠 전수 · `FEEDBACK_PREFIX` 가 `D70` 만 더 받는다 |

## 변경이력

- **2026-12-03 (2차)** — 닫았다 — 완료 843차 · 사람 «Q-553 통과»(조정자 전달 2026-12-03). Claude (Opus 5.5).

- **2026-12-03** — 열었다(코드 층) · 신선도 STALE 16 중 13 을 읽고 찍었다 — 새 설계 조각 · `031_hook_doc` 한 줄과 어긋나는 문장이 없다 · `invocation_map` 셋은 `OC-0049` 행을 쓴 뒤 찍는다. Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 분류 번호 | 사슬 항목 번호의 앞 두 자리는 큰 분류, 뒤 두 자리는 그 분류 안의 순번으로 쓰는 꼴 |
| 분류표 | 사슬 문서마다 한 절 — 큰 분류 두 자리와 그 뜻의 표 |
| 되먹임 | hook 이 알림을 AI 에게 돌려보내 그 자리에서 고치게 하는 것 |
