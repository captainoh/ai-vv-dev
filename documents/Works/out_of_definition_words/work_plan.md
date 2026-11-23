---
type: work_plan
updated: 2026-11-23
status: closed
tag: t788719572744
---

# Q-521 — 구조 낱말 정의 밖인데 검사가 낱말 그대로 찾는 말을 문서 언어로 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-521을 진행하고자 함.» · «위임(사슬 승인 포함)»(2026-11-23 · 조정자 물음 «Q-521 에 위임을 줄까요?» 의 답) — 계획 물음과 사슬 층 승인은 조정자 AI 세션 · 끝에 «최종 평가 — Q-521» 로 사람에게 |
| **대기열** | [Q-521](../../Project_Task/completed_781_810/entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> 전체 |
| **변경 대상** | (물음 1 가)) `documents/SyRS/000_SyRS_ai_agent_skills/015_chain_seed.md`(새 요구 하나 — [SR-227]<!--r572360175051--> 곁 · 넓히지 않고 신설) · `documents/SyRS/CHANGELOG.md` · `documents/Traceability.md`(§4.1 · §4.2 행) |
| **변경 대상** | (물음 1 가)) `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md`([DD-RM-91]<!--r358318052856--> 표에 «정의 밖 낱말» 갈래 · 새 설계 항목 하나 또는 [DD-RM-91]<!--r358318052856--> 의 한 행) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring.md`(`implements`) · `documents/Integration_Test/Integration_Test.md`(새 시험 항목 하나) |
| **변경 대상** | (구현 — 물음 2 가) · 4 가)) `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json`(새 갈래 이름) · `scripts/check_docs.py`(`검사 D26` · `D34` · `D48` · `D49` · `D61` · `D10` · `D56` · `D67` · `W8` · `D5` 가 표의 낱말을 받게) · `scripts/gen_common.py`(«미정» 표지) · `scripts/surface_candidates.py`(같은 낱말을 찾는 자리) · `scripts/seed_docs.py`(심을 때 문서 언어 낱말) · `scripts/messages/ko.json` · `scripts/messages/en.json`(31 이름의 낱말을 자리표시로 — 3-3 꼴 `{@<이름>}`) |
| **변경 대상** | (구현 — 시험) `tests/test_struct_vocab.py` · 새 `tests/test_out_of_definition_words.py` · `tests/test_message_catalog.py`(자리표시가 늘면) · `tests/test_seed_language.py`(심는 낱말) |
| **변경 대상** | (구현 — 문서) `skills/doc-language/SKILL.md`(«옮기지 않는다» 줄을 «표에 있으면 옮긴다» 로 · 84 · 88행) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase) · `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase — 알림 31) · `documents/Implementation/documentation_system/seed_tool/feature_task/`(새 Phase — 물음 4 에 따라) |
| **변경 대상** | (들이기 단계 — 판 올림 걸음) `.doccheck.json` · `documents/documentation_system/Changelog/`(새 변경로그) · `documents/documentation_system/migration_table.md` · `documents/documentation_system/CHANGELOG.md`(생성 색인) |
| **변경 대상** | `documents/Works/out_of_definition_words/work_plan.md` · `documents/Works/out_of_definition_words/work_task.md` · `documents/Works/out_of_definition_words/walkthrough.md` |
| **고칠 안만** | 물음 1 나) 면 `documents/SyRS/000_SyRS_ai_agent_skills/030_boundary.md`(«정의 밖 낱말은 한국어 하나» boundary 요구 하나)만 · 구현 없음 · 물음 2 나) 면 비밀 등급 정책 값 · Tag 사전 칸 · 부딪힘 풀이 표(8 ~ 10 갈래)의 읽는 자리 `scripts/doc_scope.py` · `scripts/export_public.py` · `scripts/gen_tags.py` · 장부 · 물음 3 의 운용 층이 나) 면 `documents/OCD/000_OCD_ai_agent_skills/060_adopt_publish.md`([OC-0038]<!--r602379296595--> 한 줄) · 물음 5 가) 면 `scripts/struct_vocab/*.json` 의 `label.*` · `section.*` 두 이름(정의 «안») |
| **고치지 않는 것** | 규격 문서 문장(한국어 하나 — [SR-144]<!--r110601899456-->) · 한국어 문서의 판정(한국어 낱말은 계속 받는다) · 폴더 이름 어휘([ADR-0023](../../Decisions/0023_reject_externalizing_spec_vocabulary.md)<!--r266369460375-->) · 다른 저장소 |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · Phase 색인 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-521` 칸 닫기) · `documents/Project_Task/` 완료 기록 · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 낱말표의 새 갈래 이름(안: `value.*` · `line.*` · `column.*` · `marker.*`) · 필요 — `scripts/struct_words.py`(`words` · `alt` · `written` · `localize`) · `scripts/display_language.py`(`{@…}` 자리표시) · skill `doc-syrs` · `doc-sdd` · `doc-edition` |
| **사슬 항목** | (물음 1 가)) 요구 새 `SR` 하나 · 설계 새 `DD-RM` 0 ~ 1 · 고침 [DD-RM-91]<!--r358318052856--> · [DD-RM-60]<!--r590342272312-->(«받는 낱말» 행) · 시험 새 `IT` 하나 · 운용 그대로(물음 3) |
| **판 올림 예측** | 올림(추정) — 문서 언어가 `ko` 가 아닌 루트에서 검사가 영어 값 · 줄머리 · 열 이름을 받고 seed 가 그 낱말로 심는다 · 이행은 «없음»(한국어 낱말은 그대로 받는다) · 사슬 층은 안 올림 · 물음 1 나) 면 안 올림 |
| **검사 무게** | 사슬 층은 가벼움 · 구현은 무거움 — 회귀 전체 · 사전 대조 · `check_all` · `sync_all`(skill `doc-language` 를 고친다) |
| **조율** | 자리가 여럿이다(`rule_monitoring/doc_checker` · `rule_monitoring/display_language` · `documentation_system/seed_tool`) — 조율형([체계 §4.8.8]<!--r135776853986-->) · 계획 단계는 `Works/<issue>/` |
| **재료** | [Q-521](../../Project_Task/completed_781_810/entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> 칸 · [3-2 계획서](../multilingual_seed_language/work_plan.md)<!--r738344412240--> 물음 2 · [3-3 계획서](../multilingual_notices_records/work_plan.md)<!--r617364178245--> 4.2 절 · 요구 [SR-227]<!--r572360175051--> · 설계 [DD-RM-91]<!--r358318052856--> · skill `doc-language` 84 · 88행 |
| **진척** | [work_task.md](work_task.md)<!--r326025102912--> · 결과는 [walkthrough](walkthrough.md)<!--r116553522273--> |

**최종 업데이트:** 2026-11-23 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-2`

---

## 1. 배경 · 목적

**대기열 칸 전문**(2026-11-23 · `Project_Task.md` 예정 표 그대로):

> **구조 낱말 정의 밖인데 검사가 낱말 그대로 찾는 말을 문서 언어로 쓸 수 있게 할지 정한다** — `제외` 칸의 값 넷(«정의상 · 범위상 · 조건부 · 트리거» — `검사 D34`) · 운용 시나리오 줄머리 라벨 다섯(«행위자» · «전제» · «흐름» · «어긋날 때» 등 — `검사 D26`) · 요구 SR-227 의 구조 낱말 정의(구역 제목 · 머리글 표 열쇠 · 대기열 절 이름) 밖이라 사슬부터(요구 신설 판정) · 다국어 지원(완료 805차) 구현 묶음 3-2 에서 묶음 밖으로 두었다 — `doc-language` 가 «옮기지 않는다» 로 가르친다 · **알림 쪽도 같은 갈래다** — en 사전에서 이 낱말들을 한국어로 남긴 31 이름(검사가 글자로 읽는 값 · 칸 이름 · 줄머리 라벨)은 문서 쪽 낱말이 표로 옮겨질 때 함께 자리표시가 된다(다국어 지원 구현 묶음 3-3 물음 3 가 · 3-3 계획서 4.2 절)
>
> **트리거: 사람이 영어 문서 project 에서 이 낱말을 옮기려 할 때 · 또는 다국어 지원 묶음 3 이 끝난 뒤(2026-11-23 · 완료 805차) 사람이 정할 때**.
> **지금 깨지는 것**: `doc_language` 가 `en` 인 project 에서도 `제외` 칸의 값과 시나리오 줄머리 라벨은 한국어로 써야 검사가 읽는다 — 영어로 옮기면 `검사 D34` · `D26` 이 그 자리를 못 찾는다 · 한국어로 쓰면 동작 결함은 없다.
> **정한 것**(2026-11-23 위임 결정): 3-2 물음 2 «가)» — 묶음 3 뒤 대기열 + `doc-language` 한 줄

**근거**:
- [3-2 계획서](../multilingual_seed_language/work_plan.md)<!--r738344412240--> 물음 2 가) — 표에 넣으면 요구 [SR-227]<!--r572360175051--> 의 정의를 넘으므로 묶음 3 뒤 대기열.
- [3-3 계획서](../multilingual_notices_records/work_plan.md)<!--r617364178245--> 4.2 절 (가) — en 사전의 31 이름이 이 낱말들을 한국어로 남겼다.
- 요구 [SR-227]<!--r572360175051--> — «규격이 정해 두지 않은 말은 구조 낱말로 읽지 않는다».
- 설계 [DD-RM-91]<!--r358318052856--> «옛 꼴» 행 — 낱말표 앞 코드가 받던 꼴은 목록 뒤에 두고 받기만 한다.
- skill `doc-language` 84 · 88행 — *«검사나 생성기가 이 글자를 찾아 읽는가.» 그렇다면 옮기지 않는다.*

**트리거**: 사람이 «Q-521을 진행하고자 함.» 으로 열었다(2026-11-23) — 칸 트리거의 둘째(«묶음 3 이 끝난 뒤 사람이 정할 때»)다.

**목적은 영어 문서 project 의 작성자가 사슬 · 작업 문서를 끝까지 영어로 쓸 수 있게 할지 정하는 것이다** — 정하면 그 낱말의 영어를 규격이 정한다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 검사 · 생성기가 글자 그대로 읽는 «정의 밖» 낱말을 다시 세고 갈래로 나눈다 | 규격 문서 번역 — [SR-144]<!--r110601899456--> |
| 사슬 판정(신설 · 닫음 · 미룸) | 구조 낱말(정의 «안») 자체 — 묶음 3 이 끝냈다 · 빠진 둘은 물음 5 |
| 낱말표 갈래 이름과 영어 낱말 안 | 폴더 이름 어휘 · 검사 코드 |
| en 사전 31 이름의 자리표시 | 다른 저장소 |

## 3. 다시 센 것(2026-11-23 · HEAD `952b9592`)

**셈의 규칙**: (1) 3-3 계획서 4.2 절 (가) 의 31 이름이 en 문장 안에 한국어로 남긴 낱말 · (2) 그 낱말을 코드가 글자 그대로 찾는 자리(`grep` — 주석 · 알림 문장은 빼고 상수 · 정규식만 본다) · (3) 작성예시(`seed_docs.py` · `templates.md`)에서 그 낱말이 쓰인 줄.

| # | 갈래 | 낱말 | 읽는 자리(검사) | 누가 쓰나 |
|:-:|---|---|---|---|
| 1 | 표 칸 값 — `제외` 행 | 성격 «정의상 · 범위상 · 조건부» 셋 + 트리거 «트리거 · 조건이 차 · 조건이 찬» | `check_docs.EXCLUSION_KIND` · `EXCLUSION_TRIGGER`(`검사 D34`) | 작성자 — 진입 문서 머리글 |
| 2 | 줄머리 라벨 — 운용 시나리오 | «행위자» · «Trigger» · «전제» · «흐름» · «어긋날 때» + 배경 «어떤 상황인가» + 건너뜀 «case» · «예시항목» | `check_docs.SCEN_MUST` · `SCEN_CTX` · `SCEN_SKIP`(`검사 D26`) · `surface_candidates` | 작성자 — `OCD` |
| 3 | 줄머리 라벨 — 요구 소제목 | «요구» · «검증» · «근거» | `check_docs`(`검사 D48` · `D49` · `D61`) · `surface_candidates` | 작성자 — `SyRS` |
| 4 | 표 열 이름 · 값 — 이행 선언 | «요구» · «어느 설계» · «절» · «이행물» 열 · 값 «미충족» | `check_docs`(`검사 D10` · `D56` · `D67`) · `surface_candidates` | 작성자 — `Traceability` |
| 5 | 표지 — 설계의 «미정» | `**미정**(날짜)` | `gen_common.UNDECIDED_MARK`(«미정» 목록) · `check_all` | 작성자 — `SDD` |
| 6 | 머리글 칸 값 — 진척 «차단 요소» | «차단 없음» · «차단: …» · «트리거: …» | `check_docs`(`검사 W8`) | 작성자 — `Project_Task` · 진척 |
| 7 | 칸 값 — 완료 등재 | «없음 + 이유» | `check_docs`(`검사 D5`) | 작성자 — 완료 항목 |
| 8 | 정책 표 값 — 비밀 등급 | «커밋 안 함» · «내보냄» | `check_docs`(`검사 D57` ~ `D59`) · `doc_scope` · `export_public` | 작성자 — 정책 문서(드물다) |
| 9 | 표 열 이름 — Tag 사전 | «문서명» | `check_docs`(`검사 D53`) · `gen_tags` | 생성기 — 사전은 생성물 |
| 10 | 표 이름 — 진척 «부딪힘 풀이» | «부딪힘 풀이» | 장부 · hook(`H1.ledger_landing` 이 가리킨다 · 코드 자리는 `grep` 으로 못 찾았다) | 병렬 작업자 |

- 확신도: 1 ~ 4 · 6 은 상수를 읽었다(사실) · 5 · 7 ~ 10 은 `grep` 과 알림 문장으로 찾았다 — 자리마다 코드를 끝까지 읽지 않았다(추정).
- **칸의 «값 넷» 은 «성격 셋 + 트리거 낱말 셋» 이다** — 코드가 두 상수로 가른다.
- **31 이름 가운데 위 갈래와 묶이지 않는 것**: `D21.owner_only` · `D28.no_self_check_section` · `D55.closed_fix` · `D69.doc_large_enough_to_split_fix` · `L3.place_banner` — 낱말이 skill 절 이름 · 배너 문구 쪽이라 이 표 밖으로 두었다(추정 — 작업 단계에서 이름마다 다시 본다).
- **정의 «안» 인데 표에 없는 둘**(추정 — 3-1 이 뺀 기록을 못 찾았다): 진척 머리글 열쇠 «차단 요소»(구조 낱말 정의의 «머리글 표 열쇠») · `Traceability` 의 구역 제목 «이행 선언»(«구역 제목») — 물음 5.

## 4. 사슬 판정 — 물음 1

| 무엇 | 가) 새 요구 하나 | 나) 옮기지 않기로 정하고 닫는다 | 다) 대기열에 둔다 |
|---|---|---|---|
| 요구 | [SR-227]<!--r572360175051--> 곁에 신설 — «검사 · 생성기가 글자 그대로 읽는 정의 밖 낱말 가운데 규격이 정해 둔 것은 문서 언어의 낱말로도 쓸 수 있다 · 정해 두지 않은 말은 읽지 않는다» | `boundary` 에 신설 — «정의 밖 낱말은 한국어 하나다» | 고치지 않는다 |
| [SR-227]<!--r572360175051--> | 넓히지 않는다 — 가르는 문장(«저쪽은 구역 제목 · 머리글 열쇠 · 절 이름, 이쪽은 값 · 줄머리 · 열 이름 · 표지») | 그대로 | 그대로 |
| 영어 문서 작성자 | 사슬 · 작업 문서를 끝까지 영어로 쓸 수 있다 | 정의 밖 낱말만 한국어로 남는다 — 영어 문서 안에 한국어 라벨 | 지금과 같다 |
| 비용 | 사슬 층 셋 + 구현 — 검사 열 자리 · 생성기 · seed · 알림 31 | 요구 한 줄 · `doc-language` 그대로 | 없음 |
| 판 | 올림(구현) | 안 올림 | — |

**권고: 가)** — 사람이 열었고(트리거 둘째), 묶음 3 이 «구조 낱말» 만 옮겨 영어 문서 안에 한국어 라벨이 남는 꼴이 지금 규격이 낸 결과다.
- 근거: [SR-227]<!--r572360175051--> 검증 문장 «모든 문서 종류를 … 구조 낱말만 규격의 영어 낱말로 바꾼 한 벌» 은 정의 밖 낱말을 한국어로 남겨 둔 채 통과한다 — 영어 문서 사용자가 보면 반쯤 영어다.
- 대가: 검사 열 자리를 고친다 — 한국어 낱말을 계속 받으므로 한국어 문서의 판정은 바뀌지 않는다(묶음 3 과 같은 꼴 · 추정).
- 다른 안 나) 의 근거: 영어 문서 project 가 아직 없다(2026-11-23) — 쓰는 사람이 생기기 전에 열 자리를 고치는 값이 크다.
- 확신도: 추정 — 영어 문서 project 의 수요는 재지 않았다.

## 5. 낱말표 갈래 이름 · 영어 낱말 안(물음 3 · 가) 일 때)

**이름의 꼴**: 지금 표는 `label.*`(머리글 열쇠) · `section.*`(구역 제목) · `mark.*`(지칭어 표지 — `Q-519`)다. 새 갈래는 무엇을 읽나로 가른다.

| 갈래 | 이름(안) | ko | en(안) |
|---|---|---|---|
| 1 제외 성격 | `value.exclusion.by_definition` · `.by_scope` · `.conditional` | 정의상 · 범위상 · 조건부 | by definition · by scope · conditional |
| 1 제외 트리거 | `value.exclusion.trigger` | 트리거 · 조건이 차 · 조건이 찬 | trigger · when … is met |
| 2 시나리오 줄머리 | `line.scenario.actors` · `.trigger` · `.precondition` · `.flow` · `.when_off` · `.context` · `.example` | 행위자 · Trigger · 전제 · 흐름 · 어긋날 때 · 어떤 상황인가 · 예시항목 | Actors · Trigger · Precondition · Flow · When it goes wrong · What is the situation · Example item |
| 3 요구 소제목 | `line.requirement.requirement` · `.verification` · `.rationale` | 요구 · 검증 · 근거 | Requirement · Verification · Rationale |
| 4 이행 선언 열 · 값 | `column.declaration.requirement` · `.design` · `.section` · `.deliverable` · `value.declaration.unmet` | 요구 · 어느 설계 · 절 · 이행물 · 미충족 | Requirement · Design · Section · Deliverable · unmet |
| 5 «미정» 표지 | `marker.undecided` | 미정 | Undecided |
| 6 차단 칸 값 | `value.blocker.none` · `.blocked` · `.trigger` | 차단 없음 · 차단 · 트리거 | No blocker · Blocked · Trigger |
| 7 완료 등재 | `value.completed.none` | 없음 | None |

- «Trigger» 는 지금도 영어다 — ko 표에도 그대로 둔다.
- 8 ~ 10 은 물음 2 가 «넣는다» 면 더한다.
- 영어 낱말은 계획 단계의 안이다 — 설계 층에서 정한다(묶음 3 의 «구조 낱말 영어» 와 같은 자리).

## 6. 장부에서 받을 번호 — 종류와 수(예측 · 아직 받지 않는다)

| 종류 | 수 | 어디에 |
|---|---|---|
| 요구 `SR-` | 1 | 사슬 층 — 물음 1 가) · 나) 둘 다 하나 |
| 운용 `OC-` | 0 | 물음 3 가) — [OC-0038]<!--r602379296595--> 의 «본문도 구조 낱말도 그 언어로» 가 받는다(추정) |
| 설계 `DD-RM-` | 0 ~ 1 | [DD-RM-91]<!--r358318052856--> 한 행으로 되면 0 |
| 시험 `IT-` | 1 | 같은 문서를 정의 밖 낱말만 한국어 · 영어로 써도 지적이 같다 |
| Phase | 2 ~ 3 | `doc_checker`(검사) · `display_language`(알림 31) · `seed_tool`(심기 — 물음 4) |
| 대기열 `Q-` | 0 | 물음 2 나) 면 8 ~ 10 을 둘 번호 하나 |

## 7. 물음 — 작업 단계 전에 정한다

**정함 — 물음 1 ~ 5 모두 가)**(2026-11-23 조정자 위임 승인 · 아래 «결정» 절).
**위임에 따라 조정자 AI 세션이 정한다**(사람 «위임(사슬 승인 포함)» 2026-11-23). «가)» 로 정할 몫의 파일은 머리글 «변경 대상» 에, 다른 안의 파일은 «고칠 안만» 에 두었다.

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **사슬 판정** | **가)** 새 요구 하나(넓히지 않고 신설) — 4 절 | 나) `boundary` 신설로 «정의 밖은 한국어 하나» 로 닫는다(구현 없음 · 판 안 올림) · 다) 대기열에 둔다(영어 문서 project 가 생길 때) |
| 2 | **범위 — 어느 갈래를 옮기나**(1 가) 일 때) | **가)** 작성자가 사슬 · 작업 문서에 손으로 쓰는 1 ~ 7 | 나) 1 ~ 10 전부(정책 값 · 생성물 칸 · 부딪힘 풀이까지) |
| 3 | **운용 층** | **가)** `OCD` 를 고치지 않는다 — [OC-0038]<!--r602379296595--> 가 이미 «본문도 구조 낱말도 그 언어로» 다 | 나) [OC-0038]<!--r602379296595--> 에 «검사가 읽는 값 · 라벨도» 한 줄 |
| 4 | **구현을 나누나** | **가)** 이 `Works` 에서 사슬 층 뒤 구현 하나 — Phase 둘(`doc_checker` 검사 · 표 · seed 쪽 / `display_language` 알림 31) | 나) 구현을 묶음 셋으로(검사 · seed · 알림 — 묶음 3 꼴 · 각자 계획 단계) |
| 5 | **정의 «안» 인데 표에 없는 둘**(«차단 요소» · «이행 선언») | **가)** 이 일에서 `label.*` · `section.*` 로 더한다 — [SR-227]<!--r572360175051--> 안이라 새 요구가 들지 않는다 | 나) 따로 대기열 — 이 일은 정의 밖만 |

## 8. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 층 차례 | 층마다 멈추고 멈춤 이름으로 승인을 받는다 · [SR-227]<!--r572360175051--> 문장은 그대로 |
| V2 | 한국어 문서 | 지금 시험이 그대로 통과 — 한국어 문서의 판정이 바뀌지 않는다 |
| V3 | 영어 문서 | 문서 언어 `en` 인 임시 project 에서 정의 밖 낱말만 영어로 바꾼 한 벌과 한국어 한 벌의 지적이 같다 · 표에 없는 영어로 바꾸면 그 자리를 짚는다 |
| V4 | 알림 | en 사전 31 이름 가운데 옮긴 갈래가 문서 언어 낱말로 나온다 · 사전 대조 통과 |
| V5 | 문서 검사 | `check_all` 새 지적 0 · 회귀 전체 통과 |

## 9. 되돌리기

사슬 층은 층 커밋을 되돌린다 · 구현은 Phase 커밋을 되돌리고 `sync_all` 로 배포본을 맞춘다 — 한국어 낱말은 그대로 받으므로 되돌려도 한국어 문서는 영향이 없다.

## 결정

| 날짜 | 무엇 | 누가 · 원문 |
|---|---|---|
| 2026-11-23 | 위임 — 계획 물음 · 사슬 층 승인은 조정자 AI 세션 · 최종 평가 목록 · 끝에 «최종 평가 — Q-521» | 사람 «위임(사슬 승인 포함)»(조정자 물음 «Q-521 에 위임을 줄까요?» 의 답 · 조정자 AI 세션이 전함) |
| 2026-11-23 | 물음 1 ~ 5 모두 «가)» — 새 요구 하나(SR-227 넓히지 않음 · 가르는 문장) · 범위 1 ~ 7(8 · 9 · 10 은 진척 «남은 몫» 에 한 줄씩 · 대기열 없음) · OCD 그대로(SyRS 층 보고에 한 줄로 갈음) · 이 Works 에서 사슬 층 뒤 구현 하나 · Phase 둘 또는 셋 · 들이기는 끝에 한 번 · 정의 안 둘(«차단 요소» · «이행 선언»)을 `label.*` · `section.*` 로 | 조정자 ««Q-521 계획 멈춤» — 물음 1 ~ 5 모두 «가)» 로 승인합니다(위임).» |
| 2026-11-23 | 영어 낱말은 설계 층에서 확정 — «어떤 상황인가» · «어긋날 때» 는 짧은 안(«Situation» · «When it fails» 등)과 함께 · en 알림 사전이 이미 부르는 낱말이 있으면 그 낱말에 맞춘다 | 조정자(위임) |
| 2026-11-23 | 장부 — 가지를 이 계획서로 다시 엶(물결 1) · 번호 `SR-231` · `DD-RM` · `IT` · Phase 는 그 층에서 | 조정자 |

## 결과

**2026-11-23 닫았다** — 사슬 층 셋(`SR-231` ~ `SR-233` · [DD-RM-91] · [DD-RM-92] · [DD-DS-30] · `IT-52`) · 검사 · 심기 · 알림 19 이름 · 시험 `test_out_of_definition_words` · 판 `v8.324`(이행 없음) · 완료 808차.
한국어 project 의 지적 · 심은 문서는 그대로다.
계획과 달라진 것은 [결과 보고](walkthrough.md)<!--r116553522273--> 가 갖는다 — 알림 31 가운데 19 만 표의 낱말을 가리켰고, 설계의 «읽는 자리» 문단을 실물에 맞춰 다듬었다.

## 변경이력

- **2026-11-23 (4차)** — 결과 · 닫음(Claude Opus 5.5).

- **2026-11-23 (3차)** — 물음 1 ~ 5 «가)» 와 영어 낱말 확인 자리를 «결정» 절에(Claude Opus 5.5).

- **2026-11-23 (2차)** — 위임 원문을 «승인» 행과 «결정» 절에 적었다(Claude Opus 5.5).

- **2026-11-23** — 최초 작성 — 계획 단계 · 정의 밖 낱말을 열 갈래로 다시 셌다 · 사슬 판정 셋 · 영어 낱말 안 · 물음 다섯(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말 | 구역 제목 · 머리글 표 열쇠 · 대기열 절 이름 — 요구 `SR-227` 의 정의 |
| 정의 밖 낱말 | 구조 낱말은 아니지만 검사 · 생성기가 글자 그대로 찾는 값 · 줄머리 라벨 · 표 열 이름 · 표지 |
| 줄머리 라벨 | 줄 앞의 굵은 이름(«행위자» · «요구» 등) |
| 낱말표 | 낱말을 중립 이름과 언어마다의 낱말로 둔 표(`scripts/struct_vocab/`) |
| 자리표시 | 알림 사전 문장 안의 `{@<이름>}` — 꺼낼 때 문서 언어 낱말로 채운다 |
| 문서 언어 | 문서 본문과 구조 낱말의 언어(`doc_language`) |
