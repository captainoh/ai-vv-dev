---
type: phase
updated: 2026-12-04
status: closed
tag: t672124437481
---

## Phase 59 — `--suggest-refs` 가 링크 표시 글자 안의 추적 ID 를 후보로 내지 않는다 (2026-12-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [58](phase_58.md)<!--r868091105669--> |
| **이행** | 감시 설계 [DD-RM-102]<!--r498806328453-->(`SDD_RM §13.14` — 고치는 도구는 그 자리를 후보로 내지 않는다) · 문서 체계 설계 [DD-DS-11]<!--r549198146629--> 는 그대로 |
| **변경 대상** | `scripts/gen_tags.py`(`trace_candidates`) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_check_body_trace_id.py`(`gen_tags` 갈래 둘) |
| **상태** | **닫았다**(2026-12-04) — [완료 849차](../../../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049--> · 판 `v8.337` |
| **작업** | 조율형 [작업 폴더](../../../../Works/link_text_trace_id_q562/work_plan.md)<!--r623557227189--> — 대기열 [Q-562](../../../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049--> · 검사기 몫은 `doc_checker` Phase 319 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261204-5` |

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-04)

- **까닭**: 링크 표시 글자 안의 `` `SR-17` `` 을 후보로 내고 `--apply-refs` 로 그대로 적용하면 표시 글자 안에 Tag 가 생겼다 — 도구가 `검사 D15` 의 지적을 만들었다(2026-12-04 시험 저장소로 재현). <!--tag:no_check-->
- **차례**: 실패 시험 먼저 → 후보에서 뺌 → 회귀.

### 1. 무엇을 했나

- `trace_candidates` — `check_docs.trace_body_hits` 가 «링크 표시 글자 안» 이라 표시한 자리는 후보로 내지 않고, 표준 오류로 자리와 처방을 알린다(낱말 `gen_tags.trace_in_link_text`).
  판독은 검사와 한 벌 그대로다 — 이 Phase 는 그 표시를 읽기만 한다.

### 2. 시험

`tests/test_check_body_trace_id.py` 의 `gen_tags` 갈래 둘 — 링크 밖 ID 만 후보 · 링크 안 자리는 까닭만 알림 / 후보를 다 적용해도 링크 표시 글자 안에 Tag 가 없다(2026-12-04 재현의 회귀 시험).

## 변경이력

- **2026-12-04 (2차)** — 닫았다 — 완료 849차 · 판 `v8.337` · 조정자 «규격 · 판 마감 승인»(사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안). Claude (Opus 5.5).

- **2026-12-04** — 열었다(작업 단계 · 조정자 «Q-562 설계 승인»). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 후보 행 | 파일 · 줄 · 지금 글자 · 붙일 표기를 탭으로 이은 한 줄 — AI 가 남길지 지울지 고른다 |
| 회귀 시험 | 고친 결함이 다시 생기지 않는지 지키는 시험 |
