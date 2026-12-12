---
type: changelog_entry
updated: 2026-12-12
status: reviewed
tag: t437980295447
---

# 2026-12-12 · v8.343 — 심는 도구가 진입 문서의 표 머리 · 절 이름을 문서 언어로 심고 Phase 색인이 표 머리를 문서 언어로 쓴다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 구조 낱말표(`scripts/struct_vocab/*.json` — 표 머리 갈래 일곱 `table_head.queue_running` · `queue_planned` · `doc_map_find` · `doc_map_ssot` · `declaration_market` · `declaration_scenario` · `phase_index` · 이름 `section.judgement`) · `struct_words.py`(`TABLE_HEADS`) · 생성기 `gen_work_task_index` · 심는 도구 `seed_docs`(예정 표 머리를 두 꼴로 찾는다) · 설계 `DD-RM-91` · 규격 조각은 고치지 않았다 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [en_seed_words_q592](../../Works/en_seed_words_q592/work_plan.md)<!--r661898296302--> · 설계 [DD-RM-91]<!--r358318052856--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «검사가 새로 울 수 있다» 가 «예» 다.

- 문서 언어가 한국어가 아닌 project 에서 Feature 진척 진입점(`feature_task.md`)이 한국어 Phase 목록 머리(`| # | Phase | 상태 |`)를 가지면, Phase 색인 생성기가 다음에 돌 때 머리를 그 언어로 다시 쓴다.
- 그 전까지는 `check_all` 5단계(Phase 색인)가 «어긋난다» 로 운다 — 이미 쓰인 한국어 머리가 새 생성 결과와 다르기 때문이다.
- 한국어 project 는 생성 결과가 바이트까지 같아 아무것도 달라지지 않는다.
- 심는 도구의 변경(진입 문서 `Project_Task.md` · `README.md` · `Traceability.md` 의 표 머리 · 절 «판단»)은 새로 심을 때만 달라진다 — 아무 검사도 그 낱말을 읽지 않아 이미 심은 문서에서는 울지 않는다.

**코드 표(`STEP_SINCE` · `CODE_SINCE`)는 고치지 않았다** — `v8.341` 과 같은 판단이다. 우는 것은 새 검사가 아니라 이미 있는 생성물 대조 단계이고, 그 단계를 판으로 거르면 이 변경과 무관한 어긋남까지 숨는다.
이 판단은 `doc-edition` 함정 6(«검사가 새로 울 수 있으면 판을 코드 표에 적는다»)의 문장과는 어긋나고 선례(`v8.341` · `STEP_SINCE` 에 생성물 꼴 변경 단계가 없다)를 따른다 — 2026-12-12 사람의 원문 «Q-592 판 올림 (가)».

## 무엇이 바뀌었나

| 자리 | 바뀐 것 |
|---|---|
| Phase 색인(`feature_task.md`) | Phase 목록 표 머리를 문서 언어 낱말로 쓴다 · 다시 찾을 때 문서 언어 꼴과 한국어 꼴을 모두 받는다 |
| 심는 진입 문서 | `Project_Task.md` 의 «진행 중» · «예정» 표 머리 · `README.md` 의 두 표 머리 · `Traceability.md` 의 두 이행 선언 표 머리와 절 «판단» 을 문서 언어로 심는다 — 표 머리 행 «전체» · 절 이름은 번호 뒤 «전체» 가 맞을 때만 |
| 심는 도구의 예정 줄 | 사슬 골격의 예정 줄을 붙일 때 예정 표 머리를 문서 언어 꼴과 한국어 꼴 모두로 찾는다 |

## 따르는 쪽이 할 일

이행 있음 — 문서 언어(`.doccheck.json` 의 `doc_language`)가 한국어가 아닌 project 만.

- Feature 진척(`feature_task.md`)이 있으면 `gen_work_task_index.py` 를 한 번 돌린다 — Phase 목록 표 머리가 문서 언어로 바뀐다. 돌리기 전까지 `check_all` 5단계가 운다.
- 이미 심은 진입 문서의 한국어 표 머리 · 절 «판단» 은 검사가 읽지 않아 할 일이 없다 — 새로 심는 문서부터 문서 언어다.
- 한국어 project(칸이 없으면 한국어다)는 할 일이 없다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 문서 언어 | `.doccheck.json` 의 `doc_language` — 구조 낱말을 어느 언어로 쓰나 |
| Phase 색인 | Feature 진척 진입점의 Phase 목록 표 — `gen_work_task_index.py` 가 짓는 생성물 |
| 진입 문서 | 모든 project 가 받는 `Project_Task.md` · `README.md` · `Traceability.md` |
