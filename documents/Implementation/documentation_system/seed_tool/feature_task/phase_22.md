---
type: phase
updated: 2026-12-12
status: closed
tag: t709391254878
---

## Phase 22 — 진입 문서의 표 머리와 절 이름 «판단» 을 문서 언어로 심는다 (2026-12-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [21](phase_21.md)<!--r618693529403--> |
| **조율** | [en_seed_words_q592 계획서](../../../../Works/en_seed_words_q592/work_plan.md)<!--r661898296302--> — 이 묶음 혼자 · 짝 Phase 는 `doc_rules` [218](../../doc_rules/feature_task/phase_218.md)<!--r633680004502--> |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> 의 «심기만 하는 낱말» · «생성기가 쓰고 다시 찾는 표 머리»(Phase 목록) — 대기열 `Q-592` |
| **변경 대상** | `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py` · `scripts/seed_docs.py`(계획 밖 승인 2026-12-12) · `tests/test_struct_words.py` · `tests/test_seed_language.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-12) — 완료 [882차](../../../../Project_Task/completed_871_900/entry_2026-12-12_q592_en_seed_words.md)<!--r917197921722--> · 판 `v8.343` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261212` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_seed_words_q592/work_task.md)<!--r956066003531--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-12)

- en 으로 심은 진입 문서(`Project_Task.md` · `README.md` · `Traceability.md`)가 영어 머리 줄 아래에서 한국어 표 머리 여섯과 절 «판단» 으로 이어진다 — 아무 도구도 읽지 않는 «심기만 하는 낱말» 이다.
- «상태» · «항목» 처럼 다른 표의 열 이름과 겹치는 낱말이 있어 Phase 21 의 표 머리 갈래(행 «전체» 가 맞을 때만)로 둔다 · 절 이름은 `section.*` 이름 하나.
- 심는 도구는 모든 작성예시를 `localize` 에 통과시키므로 `seed_docs.py` 는 고치지 않는다.
- **고침(2026-12-12 · 작업 중)** — 위 줄이 틀렸다. `seed_docs.py` 의 예정 줄을 붙이는 함수가 예정 표 머리를 한국어 글자 `| 번호 |` 로 다시 찾아, en 으로 심으면 사슬 골격의 예정 줄이 0 줄이 되었다(회귀 시험 `test_out_of_definition_words` 가 잡음). 그 함수가 두 꼴을 받게 고친다 — 계획 밖 승인(사람의 원문 «권고대로 승인»).

### 무엇을 바꿨나

- 구조 낱말표 두 벌에 표 머리 갈래 일곱(`table_head.queue_running` · `queue_planned` · `doc_map_find` · `doc_map_ssot` · `declaration_market` · `declaration_scenario` · `phase_index`)과 이름 `section.judgement` 를 더했다 — 줄만 더하고 기존 줄의 꼴은 그대로다.
- 영어 낱말(2026-12-12 · 사람의 원문 «SDD 승인 · 낱말 권고대로»): `Task · Status · Link` · `No. · Purpose · Blocker` · `What you want to know · Where to look` · `Information · Source of truth` · `Market requirement · Fulfilled by these scenarios` · `Scenario · Fulfilled by these requirements` · `# · Phase · Status` · `Judgement`.
- `struct_words.TABLE_HEADS` 에 일곱 표의 열 차례 — 코드 줄은 그 표뿐이다.
- `seed_docs.py` 의 예정 줄을 붙이는 함수가 예정 표 머리를 `struct_words.table_heads("queue_planned")`(문서 언어 꼴 → 한국어 꼴)로 찾는다.
- Phase 목록 표 머리를 바꿔 심으면 생성기가 옛 표를 못 찾으므로, 생성기 쪽(두 꼴 받기)은 짝 Phase `doc_rules` 218 이 같은 커밋에서 맡는다.

### 시험

- `tests/test_struct_words.py` — 진입 문서 표 머리 일곱 · 절 «판단» 이 영어로 · 같은 낱말이 한 칸 · 문장 · 다른 제목에 오면 그대로.
- `tests/test_seed_language.py` — en 씨앗(도구형 + Feature 하나)에 표 머리 · 절 이름이 영어 · Phase 목록 표가 한 벌 · ko 씨앗은 한국어 그대로.
- `tests/test_seed_language.py` — 예정 표 머리를 두 꼴 모두 찾는다: en 씨앗에 «Trigger:» 예정 줄이 있고, 한국어 머리로 바꾸고 예정 줄을 지운 en 루트를 다시 심으면 줄이 다시 붙는다.
- `tests/test_seed_output.py` — ko 씨앗이 바이트로 그대로(손대지 않고 통과).
- 손 재현(2026-12-12 · 스크래치) — 세 유형 en · ko 를 다시 심고 생성기 넷을 두 번 · `--check` 조용 · en 진입 문서의 한국어 표 머리 0 · 남은 한국어 제목은 문서 제목과 부제 붙은 절 제목뿐(설계가 대상 밖으로 둔 것).

## 변경이력

- **2026-12-12 (닫기)** — 닫았다 — 판 `v8.343` · 완료 차수는 들이기에서 882차로 붙였다(Claude Opus 5.5).

- **2026-12-12 (2차)** — `seed_docs.py` 의 예정 표 머리 찾기를 두 꼴로 · 시험 하나 — 회귀 시험이 잡은 결함(계획 밖 승인 · Claude Opus 5.5).

- **2026-12-12** — 열었다 · 낱말표 · 코드 · 시험 — 번호는 `gen_work_task_index.py --next`(장부는 병렬 가지에만 준다 · 조정자 지시)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 심기만 하는 낱말 | 도구가 읽지 않지만 심는 도구가 문서 언어로 심어야 하는 낱말(`DD-RM-91`) |
| 표 머리 갈래 | 표 머리 행 «전체» 가 그 표의 한국어 머리와 같을 때만 바꾸는 이름 묶음 |
