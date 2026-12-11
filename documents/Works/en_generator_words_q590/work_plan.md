---
type: work_plan
updated: 2026-12-11
status: closed
tag: t601331370697
---

# 생성기 넷이 en 루트에 한국어 구조 낱말을 쓴다 `Q-590` — 계획

> **닫았다(2026-12-11)** — 계획 승인 «Q-590 계획 승인 · Q-582 계획 승인 — 모두 권고대로 · Q-582 겹침 허용» · «Q-590 SDD 승인 · 영어 낱말 · 계획 밖 둘 추가» · «Q-590 계획 밖 둘 추가 승인» · «Q-590 계획서 둘 추가 승인» — 완료 [880차](../../Project_Task/completed_871_900/entry_2026-12-11_q590_en_generator_words.md)<!--r317952866141--> · 결과는 [walkthrough](walkthrough.md)<!--r694661762635--> 가 갖는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-590` — 착수 때(2026-12-11) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `b34e64eb9` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 닫았다(2026-12-11 · 들이기 단계 · 조정자 «들이기 단계 시작») — 닻은 완료 항목 파일이 이었다 |
| **승인** | 2026-12-11 · 사람의 원문 «Q-590 계획 승인 · Q-582 계획 승인 — 모두 권고대로 · Q-582 겹침 허용»(조정자 전달) — 물음 1 ~ 4 권고대로 · 함께 열린 묶음 마 `Q-582`(겹침 허용 · 들이기 순서 라 → 마) |
| **변경 대상** | 계획 단계 — `documents/Works/en_generator_words_q590/work_plan.md` · `documents/Works/en_generator_words_q590/work_task.md` · `documents/Works/en_generator_words_q590/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 지움).<br>작업 단계 — `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py` · `scripts/gen_tags.py` · `scripts/gen_undecided.py` · `scripts/gen_module_task.py` · `scripts/gen_traceability.py` · `scripts/gen_completed_index.py`(물음 3 «넣는다») · `scripts/seed_docs.py`(심는 `Traceability.md` 표 머리가 `localize` 로 바뀌는지 작업 단계에서 확인 — 안 바뀌면 고친다) · 시험 `tests/test_struct_words.py` · `tests/test_gen_traceability.py` · `tests/test_gen_tags.py` · `tests/test_file_anchor.py` · `tests/test_undecided.py` · `tests/test_gen_module_task.py` · `tests/test_seed_language.py` · 설계 `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md`(`DD-RM-91`) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 안내 `documents/Guide/system_internals/043_generator_deep_dive.md`(생성기 그림의 표 머리 문장) · Phase 셋 `documents/Implementation/tag_tool/gen_tags/feature_task/phase_64.md` · `documents/Implementation/documentation_system/seed_tool/feature_task/phase_21.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_330.md` 과 그 진입점 색인 `documents/Implementation/tag_tool/gen_tags/feature_task.md` · `documents/Implementation/documentation_system/seed_tool/feature_task.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/.doc_provenance.json`(쌍마다 판정 뒤 하나씩).<br>작업 단계에 더함(2026-12-11 · 사람의 원문 «Q-590 SDD 승인 · 영어 낱말 · 계획 밖 둘 추가») — `documents/metrics.md`(«미정» 목록 생성물 — 설계 «미정» 한 줄을 걷어 다시 짓는다) · `scripts/messages/ko.json` · `scripts/messages/en.json`(열쇠 `gen_module_task.table_hint` 만 — 묶음 마도 고치는 파일이다).<br>작업 단계에 더함(2026-12-11 · 사람의 원문 «Q-590 계획 밖 둘 추가 승인») — `tests/test_gen_completed_index.py`(`gen_completed_index.py` 의 짝 시험) · `documents/Guide/system_internals.md`(변경이력 한 줄만 — 검사 코드 표는 묶음 마 몫).<br>들이기 단계에 더함(2026-12-11 · 사람의 원문 «Q-590 계획서 둘 추가 승인») — `documents/Implementation/tag_tool/gen_tags/feature_plan.md`(`implements` 에 `DD-RM-91` · `updated`) · `documents/Implementation/documentation_system/seed_tool/feature_plan.md`(`updated`).<br>판 올림(2026-12-11 · 사람의 원문 «Q-590 판 올림 (가)») — `documents/documentation_system/Changelog/change_log_2026-12-11_v8.341_generator_doc_language.md` · `.doccheck.json` · `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/migration_table.md`.<br>들이기 단계 — `documents/Project_Task.md`(«진행 중» 줄 지움 · «예정» 에 `Q-592` 한 행 — 물음 4) · 완료 항목 하나 · `documents/Project_Task/completed_871_900/entry_2026-12-10_q579_en_seed_residue.md`(`Q-590` 닻을 가리키는 곳 — 닫기에서 그 닻이 완료 항목 파일 닻이 되면 `--sync-refs` 가 경로를 붙인다 · 2026-12-11 `--context` 조회 1 파일) · 생성물(`documents/Works/README.md` 색인 · Tag 사전 두 벌 · 완료 색인) |
| **제공 · 필요** | 제공 — 구조 낱말표 갈래 `table_head.*`(표 머리 «행 전체» 가 맞을 때만 바꾸는 이름 묶음) · 이름 `label.covers` · `label.not_covers` · `value.traceability.*` · 함수 `struct_words.table_head` · 필요 — `struct_words.written` · `struct_words.localize` · `struct_words.bind_root` · `check_docs.bind_languages`(이미 있다) |
| **사슬 층** | 설계(`SDD`) 한 층 — `DD-RM-91` 의 두 행을 넓히고 한 행을 더한다(3 절) · 요구 · 운용 · 시험 계획은 고치지 않는다(권고 · 9 절 물음 1) |
| **사슬 항목** | 고치는 것 `DD-RM-91` · 신설 없음 |
| **판 올림 예측** | 안 올림 — 규격 문장과 검사기가 바뀌지 않는다 · 확신도: 추정이다(6 절) · 닫기 판정은 `v8.341`(사람의 원문 «Q-590 판 올림 (가)» · [결과 보고](walkthrough.md)<!--r694661762635--> 1.7) |
| **검사 무게** | 무거움 — 생성기 넷(다섯) · 구조 낱말 모듈 · 시험 일곱 파일 · 설계 문서 하나 · `check_all` 13단계(회귀 시험)가 돈다 |
| **필요한 번호** | 장부 발급(2026-12-11 · 조정자) — `Phase-tag_tool.gen_tags-64` · `Phase-documentation_system.seed_tool-21` · `Phase-rule_monitoring.doc_checker-330` · `Q-592`(물음 4 의 새 대기열 행) · 완료 차수 1(들이기 때) · 요구 · 시나리오 · 설계 항목 · 시험 항목 신설 0 |
| **겹침** | 묶음 마 `Q-582` 와 `documents/Guide/system_internals.md` — 같은 파일 다른 자리(라는 변경이력 한 줄 · 마는 검사 코드 표 `D` 범위) · 라가 먼저 들어감(2026-12-11 조정자 확인) · 그 밖에는 이 묶음 혼자다 — `scripts/number_ledger.py` 가 `gen_tags` 의 `alias_issued` · `scan` · `dict_rows` · `history_closed` 를 import 하나 이 묶음은 그 함수를 고치지 않는다(머리글 판 `HEADER` · `EXT_HEADER` 만) · 장부 시험은 회귀 대상으로만 돈다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261211-4` · 가지 `aas-worker-20261211-4` · 바탕 `b34e64eb9`(원래 작업 폴더 `main` 과 같다) · 병렬 가지(둘째 물결 · 이 묶음 혼자) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r991265647452--> · 결과는 [walkthrough](walkthrough.md)<!--r694661762635--> |
| **작성** | 2026-12-11 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261211_4 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-590` — 무엇을 바라나

**대기열 행의 요지**(행 전문은 커밋 `b34e64eb9` 의 `documents/Project_Task.md`):

- 생성기 넷이 문서 언어와 상관없이 en 루트에 한국어 구조 낱말을 쓴다 — `gen_tags`(`Tag.md` 머리글 머리 줄 · 열쇠 «진입점 · 성격») · `gen_undecided`(metrics 머리글) · `gen_module_task`(발췌 머리글) · `gen_traceability`(생성 구역 표 머리 · 칸 값).
- 읽기는 맞고 검사도 울지 않는 겉모습이다.
- 열쇠 둘은 구조 낱말표에 이름이 있는데(`label.entry_point` · `label.nature`) 생성기가 `SW.written` 을 안 부른다.
- `gen_traceability` 의 표 머리는 생성기가 다시 찾는 표지라 `Works` 색인과 같은 꼴(쓰기는 문서 언어 · 자르기는 두 꼴)로 고친다.
- 잰 표: [en_seed_residue_q579 계획서](../en_seed_residue_q579/work_plan.md)<!--r303193979443--> 2.4 둘째 표.
- 트리거: en project 를 실제로 심어 쓰는 장치가 생길 때 · 또는 이 생성기 중 하나를 다른 일로 고칠 때(사건 트리거).

**사람의 원문**(2026-12-11 · 조정자 AI 세션 창 · 조정자 전달): «Q-578 에서 Q-591을 묶음으로 병렬진행할 후보들을 분석해줘.» → (첫 물결 가 · 나 · 다 들어감) → «Q-590 열기».

**조정 쪽 판단**(사람의 원문이 아니다): `Q-590` 은 둘째 물결 — 묶음 가 `Q-591` 이 들어간 뒤(`gen_tags` 의존) · 이 묶음 혼자 · 위임 없음 · 사슬 층은 이 계획서에서 판정해 권고한다.

**목적이 살아 있나** — 살아 있다 · 약하다.

- 트리거 둘은 아직 서지 않았다 — en project 를 실제로 심어 쓰는 장치가 없고, 이 생성기를 고치는 다른 일도 없다.
  사람이 그것을 알고 «Q-590 열기» 로 연 것으로 읽는다(조정 쪽 읽기 · 사람의 원문이 아니다).
- 지금 깨지는 것은 겉모습뿐이다 — 읽기는 맞고 검사도 울지 않는다.
  다만 `gen_traceability` 의 표 머리는 «다시 찾는 표지» 라, en 낱말로 바꾸려는 사람이나 AI 가 손으로 옮기면 다음 생성이 `gen_trace.no_head` 로 멈춘다(2.2).
- 대기열 행의 일부는 이미 풀렸다 — 876차(`Q-583`)가 `localize` 에 머리글 표 머리 줄을 넣은 뒤로 생성기 셋의 열쇠 «진입점 · 성격» 은 이미 영어로 나온다(2 절). 행이 적힌 때(2026-12-10 · 바탕 `721ff69b9`)는 그 고침 «앞» 이었다.

## 2. 재현 — 지금 무엇이 남았나

스크래치 폴더에 `.doccheck.json`(`doc_language` 를 `en`)을 두고 `seed_docs.py --type product` 로 심은 뒤 생성기 넷을 돌렸다(2026-12-11 · 바탕 `b34e64eb9`).
`gen_module_task` 는 module 이 없는 루트라 출력이 없어 코드로 읽었다.

### 2.1 생성기별로 남은 한국어

| 생성기 | 이미 영어로 나오는 것 | 아직 한국어인 것 | 왜 남았나 |
|---|---|---|---|
| `gen_tags` | 열쇠 `Entry Point` · `Nature` | `Tag.md` · `Tag_external.md` 머리 줄 «항목 · 내용» | 판(`HEADER` · `EXT_HEADER`)에 표지 `<!--tag:head_table-->` 가 없어 `localize` 가 머리 줄을 안 바꾼다 |
| `gen_undecided` | 머리 줄 `Item · Content` · 열쇠 `Nature` | 열쇠 «다루는 것 · 다루지 않는 것» | 구조 낱말표에 그 이름이 없다 |
| `gen_module_task` | 발췌 색인의 머리 줄 · 열쇠(표지가 있다 · `localize` 를 부른다) | 발췌 색인의 표 머리 «날짜 · 항목» · 진입점 «완료» 표 머리 «구간 · 기간 · 항목 · 파일» 을 한국어 꼴로만 찾는다(`DONE_COLS`) | 표 머리를 글자로 박았다 · 진입점 표는 «다시 찾는 표지» 다 |
| `gen_traceability` | 절 제목(`Status by Stage` · `Breaks` — 심을 때 `localize`) | 표 머리 «단 · 항목 · 이어짐 · 끊김» · «항목 · 어디서 멎나» · 칸 값 «아래가 받지 않았다» · «끊긴 자리가 없다» | 표 머리를 글자로 박았다(`HEAD_STAGE` · `HEAD_BROKEN`) · 그 머리를 찾아 표를 자른다 · 심는 판(`templates.md` «Traceability» 절)도 같은 한국어 머리를 심는다 |

확신도: en 셋은 재현했다 · `gen_module_task` 는 코드로 읽었다(module 루트를 꾸며 돌리는 것은 작업 단계 시험).

### 2.2 함정 — 표 머리의 «항목» 은 열 이름 갈래에 둘 수 없다

- `localize` 는 열 이름 갈래(`column.*`)의 낱말을 «모든 표 머리 행» 에서 바꾼다(`struct_words._localize_out_of_definition`).
- «항목» 은 심는 다른 표의 열 이름이기도 하다 — `Project_Task.md` 완료 표 «구간 · 기간 · 항목 · 파일» · `SyRS` 골격 «항목 · 왜 아직 없나» · 머리글 표 «항목 · 내용»(876차가 같은 까닭으로 `head_table.*` 를 따로 두었다).
- 그래서 `Traceability` 의 «항목» 을 `column.*` 에 넣으면 그 표들의 «항목» 까지 바뀐다 — 뜻이 다르면 틀린 낱말이 된다.
- **표 머리 «행 전체» 가 한 표의 한국어 머리와 같을 때만 그 행을 바꾸는 갈래**가 맞다(3 절 · 9 절 물음 2).

### 2.3 함께 본 것 — 대기열 행 밖

| 관찰 | 판정 |
|---|---|
| `gen_completed_index` 도 `Project_Task.md` 완료 표 머리 «구간 · 기간 · 항목 · 파일» 을 한국어로 쓴다 — `gen_module_task` 진입점 «완료» 표와 같은 표다 | 물음 3 — 같은 이름 묶음 하나로 둘을 함께 받는 것을 권고 |
| 심은 en 문서의 다른 표 머리(`Project_Task.md` «작업 · 상태 · 링크» · «번호 · 목적») · `Traceability.md` 절 제목 «판단» 이 한국어다 | 생성기가 아니라 심는 도구의 잔재 — 이 묶음 밖 · 물음 4 |
| `gen_migration_table` · `export_public` | 규격 저장소 전용 산출물이라 해당 없음(876차 판정 그대로) |

## 3. 사슬 판정

**판정 한 줄 — 이 작업이 끝나면 시스템이 «하는 일» 이 달라지나**([doc-work §1.3]<!--r194771593753-->).

| 고침 | 요구 | 설계 |
|---|---|---|
| `Traceability` · 완료 표의 표 머리(다시 찾는 표지) | [SR-231]<!--r558831521414--> · [SR-232]<!--r196314130291--> 가 받는다 — 생성기가 글자 그대로 찾는 표 열 이름이고 심는 도구가 심는다 · 876차 `Works` 색인 표 머리와 같은 판정 | `DD-RM-91` «생성기가 쓰고 다시 찾는 표 머리» 행에 두 표를 더하고, 이름의 꼴을 «행 전체가 맞을 때만» 으로 적는다 |
| 생성기만 쓰는 낱말(`Tag.md` 머리 줄 · metrics 열쇠 · 발췌 표 머리 · 칸 값) | 검사 · 생성기가 읽지 않는 낱말이라 `SR-231` 의 정의 밖이다 — 876차 «심기만 하는 낱말»(`head_table.*`)과 같은 결로 설계 층만 고친다(권고 · 물음 1) | `DD-RM-91` 에 «생성기가 쓰기만 하는 낱말» 행 — 생성물은 그 루트의 문서 언어 낱말로 쓴다 · «정의 밖 낱말의 범위» 의 «생성물은 두지 않는다» 의 예외 |
| metrics 열쇠 «다루는 것 · 다루지 않는 것» | [SR-227]<!--r572360175051--> — 머리글 표 열쇠는 구조 낱말이다 · 이미 받는다 | `DD-RM-91` 표에 이름 둘을 더한다(표 파일 · 설계 문장은 그대로) |

**`doc-syrs §0` 을 열고 판정했다** — «상위 요구가 없다» 가 아니라 «`SR-227` · `SR-231` · `SR-232` 가 이미 받고, 생성기만 쓰는 낱말은 876차가 같은 결을 설계로 받았다» 다.
다른 안은 요구 신설 «생성기는 그 루트의 문서 언어 낱말로 쓴다» — 9 절 물음 1.

**멈출 자리** — 설계 층 한 번: «Q-590 SDD 멈춤». 영어 낱말(`table_head.*` 의 열 이름 · 칸 값)은 그 멈춤에서 사람이 본다.

## 4. 무엇을 바꾸나

| # | 고침 | 자리 |
|:-:|---|---|
| 1 | 구조 낱말표 두 벌에 이름을 더한다 — `table_head.traceability_stages.*`(단 · 항목 · 이어짐 · 끊김) · `table_head.traceability_breaks.*`(항목 · 어디서 멎나) · `table_head.completed_sections.*`(구간 · 기간 · 항목 · 파일 — 물음 3) · `table_head.module_excerpt.*`(날짜 · 항목) · `label.covers`(다루는 것) · `label.not_covers`(다루지 않는 것) · `value.traceability.not_taken`(아래가 받지 않았다) · `value.traceability.no_breaks`(끊긴 자리가 없다) — 영어 낱말은 설계 멈춤에서 | `struct_vocab/*.json` |
| 2 | `struct_words.table_head(name, lang)` — 그 언어의 표 머리 두 줄(열 이름 행 · 구분 행)을 돌려준다 · `localize` 는 표 머리 행이 어떤 `table_head.<표>` 의 한국어 열 이름과 «행 전체로» 같을 때만 그 행을 그 언어로 바꾼다 — 다른 표의 같은 낱말은 그대로 | `struct_words.py` |
| 3 | `gen_traceability` — 묶은 문서 언어로 표 머리 · 칸 값을 쓴다 · 표를 찾을 때 문서 언어 꼴과 한국어 꼴을 모두 받는다(`_span` · `splice` · `generated_lines`) · `HEAD_STAGE` · `HEAD_BROKEN` 상수는 한국어 꼴로 남긴다(옛 표 · 시험 · `gen_tags.PARTIAL` 이 쓴다 — `gen_works_index.TABLE_HEAD` 와 같은 꼴) | `gen_traceability.py` |
| 4 | `gen_tags` — `HEADER` · `EXT_HEADER` 의 머리 줄을 `SW.written("head_table.*")` 로 쓴다 · 표지를 더하지 않는다 — ko 출력이 바이트로 그대로다(더하면 따르는 저장소마다 `Tag.md` 한 줄이 는다) | `gen_tags.py` |
| 5 | `gen_undecided` — 열쇠 둘이 표에 들어오면 이미 부르는 `localize` 가 바꾼다 · 코드는 확인만 | `gen_undecided.py` |
| 6 | `gen_module_task` — 발췌 색인 표 머리를 `table_head.module_excerpt` 로 쓴다 · 진입점 «완료» 표 머리(`DONE_COLS`)를 문서 언어 꼴과 한국어 꼴 모두로 받는다 | `gen_module_task.py` |
| 7 | (물음 3 이 «넣는다» 일 때) `gen_completed_index` — 완료 표 머리를 문서 언어로 쓰고 두 꼴을 받는다 | `gen_completed_index.py` |
| 8 | 심는 `Traceability.md` 표 머리 — 2 의 `localize` 가 바꾸는지 확인 · 안 바뀌면 `seed_docs.py` | `seed_docs.py` |
| 9 | 안내 — 생성기 그림의 표 머리 문장에 `Traceability` · 완료 표를 더한다 | `043_generator_deep_dive.md` |

## 5. 시험

- **en · ko 양쪽 seed** — 스크래치에서 2 절 차례로 다시 심고 생성기를 돌린다.
  - en: 2.1 표의 «아직 한국어인 것» 이 다 영어 · `gen_traceability` 를 두 번 돌려 표가 하나씩 · 심은 다른 표의 «항목» 열은 그대로.
  - ko: 생성기 출력과 심은 문서가 지금과 바이트로 같다(`test_seed_output.py` · 이 저장소에서 생성기 `--check` 가 조용하다).
  - 문서 언어를 en 으로 바꾼 ko 루트 — 옛 한국어 표 머리를 찾아 한 벌로 갈아 끼운다(두 벌이 되지 않는다).
- `gen_module_task` — en module 루트를 꾸며 진입점 «완료» 표 머리를 영어로 둔 것과 한국어로 둔 것 둘 다 받는다 · 모르는 머리는 지금처럼 `bad_done_head`.
- `gen_tags` 의 `Traceability` 생성 구간(`PARTIAL`) — en 표 머리일 때도 그 줄을 읽지도 쓰지도 않는다(`tests/test_gen_tags.py` · `tests/test_file_anchor.py`).
- 표가 빠짐없나 — 두 언어의 이름 집합이 같다(`tests/test_struct_words.py` 의 기존 대조가 받는다).
- `number_ledger` 시험 — 회귀로만 돈다(고치는 함수가 없다).
- `check_all` 전 단계 — 회귀 시험(13단계)과 장부 대조(20단계).
- 계획 점검(2026-12-11) — 바꾸는 상수 · 함수(`HEAD_STAGE` · `HEAD_BROKEN` · `generated_lines` · `DONE_COLS` · `HEADER`)를 쓰는 시험은 위 일곱 파일이다(바꿔 끼우는 mock 은 없다 · `grep` 으로 셈) · 안내서는 `043_generator_deep_dive.md` 하나를 «변경 대상» 에 넣었다.

## 6. 판 판정 예측

- **안 올림** — 규격 문장(`documents/documentation_system/`)과 검사기가 바뀌지 않는다 · 구조 낱말표 · 생성기 출력은 규격 문장 밖이다(앞 묶음 `Q-560` · 876차의 표 갈래 더하기도 같은 판정이었다).
- 따르는 쪽 영향 — ko 루트는 출력이 그대로라 없다 · en 루트는 다음 생성기 실행에서 표 머리가 영어로 바뀐다(옛 꼴도 받으므로 멈추지 않는다).
- 확신도: 추정이다 — 닫기에서 `doc-edition` 으로 다시 판정한다.

## 7. 차례

1. 착수 들이기 — 끝났다(`944c6b3fe`).
2. 계획 승인 «Q-590 계획 승인» → 장부 번호(Phase 셋 — `tag_tool/gen_tags`(`gen_tags` · `gen_traceability`) · `documentation_system/seed_tool`(`struct_words` · 표 · seed) · `rule_monitoring/doc_checker`(`gen_undecided` · `gen_module_task` · `gen_completed_index` — 그 Phase 이력이 있는 Feature) · 자리는 작업 단계 시작에서 다시 본다).
3. 설계 층 → 멈춤 «Q-590 SDD 멈춤».
4. 코드 · 시험 · 안내 → 닫기(walkthrough · 완료 항목 · 판 판정).
5. 들이기.

## 8. 바꾸지 않는 것 · 되돌리기

- 생성물의 본문 글(`Tag.md` 안내 문단 · 발췌 배너 · 제목 «완료 이력 — …») — 구조 낱말이 아니라 본문이다(`SR-140` 의 축).
- 심는 도구의 다른 표 머리 · 절 제목 «판단» — 물음 4.
- `scripts/number_ledger.py` 와 그것이 import 하는 `gen_tags` 함수.
- 되돌리기 — 커밋 단위 · 더한 이름은 받는 낱말에 한국어가 남아 옛 문서를 짚지 않는다.

## 9. 사람에게 물을 것

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 사슬 층 — 설계(`SDD`)만인가 | 설계만 — `SR-227` · `SR-231` · `SR-232` 가 받고, 생성기만 쓰는 낱말은 876차 «심기만 하는 낱말» 과 같은 결로 `DD-RM-91` 이 받는다 | 요구 신설 «생성기는 그 루트의 문서 언어 낱말로 쓴다» — `SyRS` 멈춤이 하나 는다 |
| 2 | `Traceability` 표 머리를 어떤 꼴로 표에 두나 | 새 갈래 `table_head.*` — 표 머리 «행 전체» 가 그 표의 한국어 머리와 같을 때만 바꾼다(2.2) | `column.*` 에 낱말마다 — «항목» 이 다른 표의 열까지 바꾼다(기각 권고) · 또는 생성기만 고치고 심는 쪽은 한국어로 둔다 — 심은 날의 en 문서가 한국어로 시작한다 |
| 3 | `gen_completed_index`(대기열 행 밖 다섯째)를 넣나 | 넣는다 — `gen_module_task` 진입점 «완료» 표와 같은 표라 이름 묶음 하나로 둘을 함께 받는다 · 안 넣으면 en top 의 완료 표는 한국어, module 쪽만 두 꼴이 된다 | 빼고 새 대기열 한 행 |
| 4 | 심는 도구의 다른 한국어 표 머리(`Project_Task.md` «작업 · 상태 · 링크» · «번호 · 목적» 등)와 `Traceability.md` 절 «판단» | 이 묶음에서 고치지 않고 새 대기열 한 행(번호는 장부에서) — 생성기가 아니라 심는 도구의 잔재이고 낱말을 하나씩 갈라야 한다 | 이 묶음에 넣는다 — Phase · 시험이 늘고 `seed_docs` 판정이 커진다 · 또는 등록하지 않는다 |

**사람의 답**(2026-12-11 · 조정자 전달): «Q-590 계획 승인 · Q-582 계획 승인 — 모두 권고대로 · Q-582 겹침 허용» — 물음 1 설계만 · 2 `table_head.*` 행 전체가 맞을 때만 · 3 `gen_completed_index` 넣음 · 4 이 묶음 밖 · 새 대기열 `Q-592`(들이기 때 «예정» 에 등록).

## 변경이력

- **2026-12-11** — 닫았다 — `Q-590` 닻을 완료 880차 파일 닻으로 넘기고 1 절 제목에서 걷었다(Claude Opus 5.5).

- **2026-12-11** — 들이기 단계 «변경 대상» 에 Feature 계획서 둘(사람의 원문 «Q-590 계획서 둘 추가 승인» · Claude Opus 5.5).

- **2026-12-11** — 계획 밖 둘을 «변경 대상» 에 · «겹침» 칸에 묶음 마와 같은 파일 하나(사람의 원문 «Q-590 계획 밖 둘 추가 승인» · Claude Opus 5.5).

- **2026-12-11** — 계획 승인(물음 1 ~ 4 권고대로) · 장부 번호 · Phase 경로를 «변경 대상» 에(Claude Opus 5.5).

- **2026-12-11** — 계획 본문(재현 · 사슬 판정 · 고칠 자리 · 시험 · 판 예측 · 물음 넷) · 멈춤 «Q-590 계획 승인»(Claude Opus 5.5).

- **2026-12-11** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 구조 낱말 | 문서의 뼈대를 이루는 고정 낱말(머리글 열쇠 · 표 머리 · 절 이름) — 문서 언어마다 정해진 낱말이 있다 |
| 구조 낱말표 | 구조 낱말을 언어별로 적은 표(`scripts/struct_vocab/`) — 생성기는 `SW.written` 으로 그 언어 낱말을 받는다 |
| 다시 찾는 표지 | 생성기가 다음 실행에서 글자 그대로 찾아 그 아래를 갈아 끼우는 표 머리 — 바꾸면 생성기가 자리를 잃는다 |
| `localize` | 심을 때 한국어 작성예시의 구조 낱말을 문서 언어 낱말로 바꾸는 함수 |
| en 루트 | `.doccheck.json` 의 `doc_language` 가 `en` 인 문서 루트 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
