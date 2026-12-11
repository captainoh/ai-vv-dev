---
type: phase
updated: 2026-12-11
status: closed
tag: t685133297083
---

## Phase 330 — 완료 · 발췌 · «미정» 생성기가 문서 언어 낱말을 쓴다 ✅ (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [329](phase_329.md)<!--r105369511933--> |
| **조율** | [en_generator_words_q590 계획서](../../../../Works/en_generator_words_q590/work_plan.md)<!--r601331370697--> — 병렬 묶음 라(들이기 순서 첫째) |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> 의 «생성기가 쓰고 다시 찾는 표 머리» · «생성기가 쓰기만 하는 낱말» — 대기열 `Q-590` |
| **변경 대상** | `scripts/gen_module_task.py` · `scripts/gen_completed_index.py` · `scripts/gen_undecided.py`(고침 없음 — 확인만) · `scripts/messages/ko.json` · `scripts/messages/en.json`(열쇠 `gen_module_task.table_hint` 만) · `tests/test_gen_module_task.py` · `tests/test_gen_completed_index.py` · `tests/test_undecided.py` · `documents/metrics.md`(다시 짓기) · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-11) — 완료 880차 · 판 `v8.341` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261211_4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_generator_words_q590/work_task.md)<!--r991265647452--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-11)

- en 루트에서 module 발췌 색인 표 머리(`| 날짜 | 항목 |`)와 `Project_Task.md` «완료» 표 머리(`| 구간 | 기간 | 항목 | 파일 |`)가 한국어로 써진다.
- module 진입점 «완료» 표 머리는 한국어만 받아 영어로 심은 진입점에서 생성이 멈춘다.
- `metrics.md` 머리글 열쇠 «다루는 것 · 다루지 않는 것» 이 한국어로 남는다.

### 무엇을 바꿨나

- `gen_module_task` — 발췌 색인 머리를 `table_head.module_excerpt.*` 로 쓴다 · 진입점 «완료» 표 머리는 문서 언어 꼴과 한국어 꼴(`table_head.completed_sections.*`)을 다 받는다 · 못 받으면 문서 언어 꼴을 안내한다.
- `gen_completed_index` — «완료» 표 머리를 `table_head.completed_sections.*` 로 쓴다(절을 통째로 다시 쓰므로 찾는 자리는 없다).
- `gen_undecided` — 코드를 고치지 않았다. 새 이름 `label.covers` · `label.not_covers` 가 표에 들어 이미 부르던 `localize` 가 받는다.
- 메시지 `gen_module_task.table_hint` — 표 머리를 구조 낱말 자리표시 넷으로. 한국어 표시 · 한국어 문서의 문장은 종전과 같다.

### 시험

- `tests/test_gen_module_task.py` — en 발췌 머리 · en 루트가 한국어 «완료» 머리도 받는다 · ko 발췌 머리 그대로.
- `tests/test_gen_completed_index.py` — en 머리를 쓰고 `--check` 가 조용하다 · ko 머리 그대로.
- `tests/test_undecided.py` — en 루트의 `metrics.md` 머리글 열쇠가 영어다.

## 변경이력

- **2026-12-11 (2차)** — 닫았다 — 완료 880차 · 판 `v8.341`(Claude Opus 5.5).

- **2026-12-11** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-rule_monitoring.doc_checker-330` · 조정자 전달)(Claude Opus 5.5).
