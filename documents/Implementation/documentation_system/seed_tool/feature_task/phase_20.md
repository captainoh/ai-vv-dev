---
type: phase
updated: 2026-12-10
status: closed
tag: t581189916446
---

## Phase 20 — en project 의 머리글 표 머리 줄 · Works 색인 표 머리를 문서 언어로 심고, 찾기 명령을 둔다 ✅ (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [19](phase_19.md)<!--r908507313112--> · 설계 [DD-RM-91]<!--r358318052856--> «심기만 하는 낱말» · «생성기가 쓰고 다시 찾는 표 머리» · «낱말을 찾는 길» |
| **조율** | [en_seed_residue_q579 계획서](../../../../Works/en_seed_residue_q579/work_plan.md)<!--r303193979443--> — 병렬 묶음 나(들이기 순서 셋째) |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> · 문서 체계 설계 [DD-DS-13]<!--r612952399365--> «작성예시 항목의 번호» — 대기열 `Q-583` · `Q-588` · `Q-579`(seed 알림) |
| **변경 대상** | `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json`(`head_table.*` · `column.works_index.*`) · `scripts/struct_words.py`(`HEAD_TABLE_MARK` · `_localize_head_row` · `lookup` · `main`) · `scripts/seed_docs.py`(`category_tables` 의 알림) · `scripts/gen_works_index.py`(`table_head` · `split_head`) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `skills/doc-language/SKILL.md` · `skills/doc-work/references/queue_closing.md` · 시험 다섯 · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-10) — 완료 876차 · 판 `v8.339` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261210-7` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_seed_residue_q579/work_task.md)<!--r743270831052--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-10)

- en 으로 심은 project 에 한국어 구조 낱말이 셋 남았다 — 머리글 표 머리 줄 `| 항목 | 내용 |`(`Q-583`)
  · `Works/README.md` 색인 표 머리 `| issue | 무엇을 했나 | 마감 |`
  · 완료 항목 작성예시의 머리 칸(`Q-588`).
- 셋 다 구조 낱말표에 이름이 없어 `localize` 가 못 바꿨다.
  머리 줄은 «항목» 이 다른 표에서는 본문 낱말이라 통째로 바꿀 수 없다.
- 고칠 길: 표지 `<!--tag:head_table-->` 바로 아래 행만 바꾼다
  · 색인 표 머리는 열 이름 갈래로 심고 생성기가 문서 언어로 쓰고 두 꼴로 자른다
  · 완료 항목은 사람이 쓰므로 낱말을 찾는 명령을 둔다.
- seed 가 «작성예시 번호는 `D70` 이 운다» 고 알리던 것은
  `D70` 이 골격을 안 재게 되어(같은 묶음의 [doc_checker Phase 327](../../../rule_monitoring/doc_checker/feature_task/phase_327.md)<!--r223951220749-->) 걷는다.

### 무엇을 바꿨나

- 구조 낱말표 두 벌에 `head_table.key`(항목 · Item) · `head_table.value`(내용 · Content) 
  · `column.works_index.issue` · `.summary`(무엇을 했나 · What was done) · `.closed`(마감 · Closed)
  — 영어 낱말은 설계 멈춤에서 조정자(위임)가 받았다.
- `struct_words.localize` — 펜스 밖에서 앞줄이 표지이고 이 줄이 표 행이면 `head_table.*` 낱말만 바꾼다.
- 찾기 명령 `python scripts/struct_words.py --root <루트> --word <낱말>`
  — 어느 언어 · 병기 꼴로 줘도 이름과 그 루트의 낱말을 답한다(exit 0)
  · 표에 없으면 «옮기지 않는다» (exit 1).
- `gen_works_index` — 문서 루트로 묶고(`SW.bind_root`) 표 머리를 문서 언어로 쓴다.
  자를 때 문서 언어 꼴과 한국어 꼴 중 먼저 나오는 머리에서 자른다.
  `TABLE_HEAD` 는 한국어 꼴로 남겨 옛 색인 · 시험이 쓴다.
- seed 알림 `seed.category_example_ids` 와 그 셈(`planted`)을 걷었다.
- skill 둘에 찾기 명령 한 구절.

### 시험

- `tests/test_struct_words.py` — 머리 줄은 표지 아래 행만 · 한국어면 그대로 · 펜스 안 표지는 예시
  · 찾기는 네 꼴(한국어 · 영어 · 소문자 · 병기)이 한 이름
  · 표에 없으면 빈 목록 · 명령의 exit 0 / 1.
- `tests/test_gen_works_index.py` — en 루트는 영어 표 머리 · 한국어로 만든 색인을 en 으로 다시 돌려도 표 한 벌 · `--check` 통과.
- `tests/test_seed_language.py` — en seed 의 표지 아래 머리 줄이 `Item · Content` · 색인 표 머리 영어 · ko seed 는 한국어.
- `tests/test_seed_category_table.py` — 켠 채 심으면 `D70` 이 하나도 안 운다 · 알림이 없다.
- 재현(2026-12-10): 스크래치에 en · ko 로 새로 심어 — 
  en 은 표지 아래 머리 줄 8 파일이 `Item · Content` · 색인 머리 영어 · `D70` 0 · 다른 지적 집합은 옛 seed 와 같다.
  ko 는 머리 줄 · 색인 머리 한국어 그대로.
  en 의 `MRS` 작성예시 표 둘(`| 항목 | 내용 |` · 표지 없음)은 본문이라 그대로다.

## 변경이력

- **2026-12-10 (2차)** — 닫았다 — 완료 876차 · 판 `v8.339`(Claude Opus 5.5).

- **2026-12-10** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-documentation_system.seed_tool-20` · 조정자 전달)(Claude Opus 5.5).
