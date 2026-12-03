---
type: phase
updated: 2026-12-03
status: draft
tag: t409799896155
---

## Phase 315 — 사슬 ID 분류 번호를 켠 project 에서 번호 꼴을 알린다 · `검사 D70` (2026-12-03)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [314](phase_314.md)<!--r566307058248--> · 경위: 조율형 — [`Q-553` 계획서](../../../../Works/chain_id_category_q553/work_plan.md)<!--r491671465137--> |
| **대기열** | `Q-553` |
| **이행** | 감시 설계 [DD-RM-97]<!--r908782207240-->(설정 열쇠 `chain_id_scheme`) · [DD-RM-98]<!--r315226277865-->(분류표와 선언 표지) · [DD-RM-99]<!--r502980351306-->(`검사 D70`) · [DD-RM-100]<!--r209476241043-->(`hook H2` 가 `D70` 을 되먹인다) |
| **변경 대상** | `scripts/check_docs.py`(새 검사 · `CONFIG_EXTRA_KEYS` · 코드 등재) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `hooks/doc_check_notice.py`(`FEEDBACK_PREFIX`) · 새 시험 `tests/test_check_chain_id_scheme.py` · 규격 `041_chain.md` · `051_checks.md` · `980_glossary.md` · `templates.md` · 판 올림(`CHANGELOG.md` · `Changelog/` · `migration_table.md` · `.doccheck.json`) · `Guide/invocation_map.md`(`OC-0049` 행) |
| **상태** | 열었다(2026-12-03) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261203-3` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_id_category_q553/work_task.md)<!--r356492420316--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-03)

- **까닭**: 사람의 말(2026-12-03 · 조정자 전달) — 사슬 번호의 앞 두 자리를 큰 분류, 뒤 두 자리를 그 분류 안의 순번으로 쓰고, 켤지를 project 저장소 파일에 두고, 켜져 있으면 지켰는지 환기한다.
- **규칙**: 감시 설계 [DD-RM-97]<!--r908782207240--> ~ [DD-RM-100]<!--r209476241043--> 그대로 — 열쇠가 없으면 끈 것 · 켠 루트에서만 `D70` · 정의처(제목)만 · 경고 · 갈래 넷(네 자리 아님 · 분류표에 없음 · 분류표 없음 · 순번 문턱 `90` 이상) · 편집 직후 `hook H2` 가 되먹인다.
- **차례**: 실패 시험 먼저 → 구현 → 회귀 → 판 올림.

## 변경이력

- **2026-12-03** — 열었다(코드 층) · 신선도 STALE 16 중 13 을 읽고 찍었다 — 새 설계 조각 · `031_hook_doc` 한 줄과 어긋나는 문장이 없다 · `invocation_map` 셋은 `OC-0049` 행을 쓴 뒤 찍는다. Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 분류 번호 | 사슬 항목 번호의 앞 두 자리는 큰 분류, 뒤 두 자리는 그 분류 안의 순번으로 쓰는 꼴 |
| 분류표 | 사슬 문서마다 한 절 — 큰 분류 두 자리와 그 뜻의 표 |
| 되먹임 | hook 이 알림을 AI 에게 돌려보내 그 자리에서 고치게 하는 것 |
