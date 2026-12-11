---
type: changelog_entry
updated: 2026-12-11
status: reviewed
tag: t313198677318
---

# 2026-12-11 · v8.341 — 생성기가 표 머리 · 머리글 열쇠 · 값을 문서 언어로 쓴다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 구조 낱말표(`scripts/struct_vocab/*.json` — 갈래 `table_head.*` · 이름 `label.covers` · `label.not_covers` · `value.traceability.*`) · `struct_words.py`(표 머리 «행 전체» 가 맞을 때만 바꾼다) · 생성기 `gen_tags` · `gen_traceability` · `gen_module_task` · `gen_completed_index` · `gen_undecided` · 설계 `DD-RM-91` · 규격 조각은 고치지 않았다 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [en_generator_words_q590](../../Works/en_generator_words_q590/work_plan.md)<!--r601331370697--> · 완료 880차 · 설계 [DD-RM-91]<!--r358318052856--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «검사가 새로 울 수 있다» 가 «예» 다.

- 문서 언어가 한국어가 아닌 project 에서 생성기가 다음에 돌면 표 머리 · 머리글 열쇠 · 값을 그 언어로 다시 쓴다.
- 그 전까지는 `check_all` 의 생성물 대조(Tag 사전 · 사슬 집계 · module 발췌 · 완료 색인 · «미정» 목록)가 «어긋난다» 로 운다 — 이미 쓰인 한국어 꼴이 새 생성 결과와 다르기 때문이다.
- 한국어 project 는 생성 결과가 바이트까지 같아 아무것도 달라지지 않는다.

**코드 표(`STEP_SINCE` · `CODE_SINCE`)는 고치지 않았다** — 우는 것은 새 검사가 아니라 이미 있는 생성물 대조 단계다.
그 단계를 판으로 거르면 이 변경과 무관한 어긋남까지 숨는다. 생성기를 한 번 돌리면 그친다(아래).

## 무엇이 바뀌었나

| 자리 | 바뀐 것 |
|---|---|
| Tag 사전 | 머리글 표 머리 줄을 문서 언어 낱말로 쓴다 |
| 사슬 집계(`Traceability.md`) | 두 표의 머리와 값(«안 받음» · «끊김 없음»)을 문서 언어로 쓴다 · 다시 찾을 때는 고를 수 있는 모든 언어 꼴을 받는다 |
| module 발췌 · `Project_Task` «완료» 표 | 표 머리를 문서 언어로 쓴다 · 진입점 «완료» 표는 한국어 꼴도 받는다 |
| `metrics.md` «미정» | 머리글 열쇠(«받는다» · «받지 않는다»)를 문서 언어로 쓴다 |
| 구조 낱말 | 표마다 이름 묶음 `table_head.<표>.<칸>` — 표 머리 줄의 칸이 모두 그 표의 한국어 머리와 같을 때만 바꾼다(«항목» 이 다른 표에도 있어서) |

## 따르는 쪽이 할 일

이행 있음 — 문서 언어(`.doccheck.json` 의 `doc_language`)가 한국어가 아닌 project 만.

- 생성기를 한 번 돌린다 — `gen_tags.py` · `gen_traceability.py` · `gen_module_task.py` · `gen_completed_index.py` · `gen_undecided.py`(그 project 에 있는 것만). 옛 한국어 머리는 생성기가 찾아 바꾸므로 표가 두 벌이 되지 않는다.
- 한국어 project(칸이 없으면 한국어다)는 할 일이 없다.
- 2026-12-11 조정자 확인 — 그날 따르는 저장소 넷(`triangle_game` · `cloudflare_proj` · `md_to_video` · `energy_tower`)은 모두 한국어였다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 문서 언어 | `.doccheck.json` 의 `doc_language` — 구조 낱말을 어느 언어로 쓰나 |
| 생성물 대조 | 생성기를 `--check` 로 돌려 파일이 새 생성 결과와 같은지 보는 `check_all` 단계 |
| 표 머리 | 표의 첫 줄 — 열 이름이 적힌 줄 |
