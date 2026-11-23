---
type: work_plan
updated: 2026-11-23
status: closed
tag: t738344412240
---

# 묶음 Q-509-3-2 — 심는 도구와 skill 이 문서 언어의 구조 낱말을 쓴다 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)»(2026-11-23) — 위임은 구현 3-1 ~ 3-3 을 포함한다 · 계획 물음과 멈춤 승인은 조정자 AI 세션 |
| **대기열** | `Q-509 의 일부` — 구현 묶음 3-2 만 · 3-3(알림 · 변경 계약 · 표면 검토 기록)은 이 계획 밖 |
| **변경 대상** | `scripts/seed_docs.py`(심은 블록의 구역 제목 · 머리글 열쇠를 문서 언어 표의 «쓰는 낱말» 로 바꾸는 마지막 걸음 · 표에 그 언어가 없으면 한국어 그대로 · 알림 한 줄) |
| **변경 대상** | `tests/test_seed_output.py`(한국어 심기는 글자 그대로) · 새 `tests/test_seed_language.py`(영어로 심기 — 구조 낱말은 표의 첫째 · 본문은 한국어 작성예시 · 지적이 한국어로 심은 것과 같다 · 표에 없는 언어면 한국어) |
| **변경 대상** | `skills/doc-language/SKILL.md`(머리 · 6 · 8 · 30 · 70 · 80 · 88 ~ 99 · 124 · 125 · 135 · 145 행 — «구조 낱말은 그대로 · 병기만» 을 «구조 낱말은 심을 때 이미 그 언어 · 표의 낱말만 · 병기는 덧붙일 수 있다» 로) · `skills/doc-adopt/SKILL.md`(문서 언어 갈래 한 문단) · `skills/doc-work/references/skeleton.md`(33행 «본문 언어» 행) |
| **변경 대상** | `documents/documentation_system/042_non_chain.md`(본문 언어 표 `doc_language` «누가 읽나» 칸의 «seed 는 읽지 않는다» · 그 아래 «seed 가 한국어 작성예시로 심은 뒤에 옮긴다» 줄) · `documents/documentation_system/980_glossary.md`(«본문 언어» 행의 seed 구절) · 판 올림 걸음의 파일(`doc-edition`) |
| **변경 대상** | `documents/Implementation/documentation_system/seed_tool/feature_plan.md`(`implements` 에 `DD-DS-30` · 변경이력) · `documents/Implementation/documentation_system/seed_tool/feature_task/`(새 Phase — 번호는 장부) · `documents/Implementation/skills/doc_procedure/feature_task/`(새 Phase — skill 셋 · 번호는 장부) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력) · `documents/Implementation/documentation_system/doc_rules/feature_task/`(새 Phase — 규격 문장 · 판 · 번호는 장부) · `documents/Implementation/documentation_system/doc_rules/feature_plan.md`(변경이력) |
| **변경 대상** | (물음 1 · 3 «가)» 의 몫 — 작업 단계에서 더했다) `scripts/struct_words.py`(`localize`) · `scripts/messages/ko.json` · `scripts/messages/en.json`(`seed.struct_language_missing`) · `scripts/gen_tags.py` · `scripts/gen_undecided.py` · `scripts/gen_module_task.py` · `scripts/gen_work_task_index.py` · `scripts/normalize_frontmatter.py`(쓰는 구조 낱말) · `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/number_ledger.py` · `tests/test_number_ledger.py`(장부가 읽는 행 이름) |
| **변경 대상** | `documents/Works/multilingual_seed_language/work_plan.md` · `documents/Works/multilingual_seed_language/work_task.md` · `documents/Works/multilingual_seed_language/walkthrough.md` |
| **고칠 안만** | 물음 1 가) 면: `scripts/gen_tags.py` · `scripts/gen_undecided.py` · `scripts/gen_module_task.py` · `scripts/gen_completed_index.py` · `scripts/gen_common.py` · `scripts/gen_traceability.py` · `scripts/gen_work_task_index.py` · `scripts/normalize_frontmatter.py`(도구가 문서에 «쓰는» 구조 낱말 — 3-1 진척의 자리 표 «다» 갈래 · 규격 저장소에만 쓰는 `gen_migration_table.py` · `export_public.py` 는 뺀다) |
| **고칠 안만** | 물음 3 가) 면: `scripts/number_ledger.py` · `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json`(장부가 읽는 계획서 머리글 행 이름을 표의 `label.*` 로) · 알림이 필요하면 `scripts/messages/ko.json` · `scripts/messages/en.json`(3-3 과 같은 파일) |
| **고치지 않는 것** | 알림 사전 안의 구조 낱말 자리표시 · 변경 계약 · 표면 검토 기록 — 3-3 · 작성예시(`templates.md`) 번역 — [SR-144]<!--r110601899456--> · 사슬 문서의 요구 · 설계 본문(묶음 3 사슬 층이 끝냈다) · 본문 번역 — 지금처럼 `doc-language` 가 AI 몫으로 |
| **들이기 단계에서 생성기가 맞출 파일** | 각 Feature 의 `feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · `documents/metrics.md` · `documents/documentation_system/Changelog/` 색인 · `documents/documentation_system/migration_table.md` |
| **변경 대상** | (들이기 단계 — 판 올림 걸음과 신선도 판정으로 고친 곳) `.doccheck.json` · `documents/documentation_system/Changelog/change_log_2026-11-23_v8.321_seed_doc_language.md` · `documents/documentation_system/migration_table.md` · `documents/Guide/system_internals.md` · `documents/Guide/invocation_map.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 심는 도구의 문서 언어 구조 낱말(`seed_docs.py`) · skill 셋의 새 규칙 · 필요 — `struct_words.py`(`written` · `bind_root` · `available`) · `scripts/struct_vocab/` · skill `doc-edition` |
| **사슬 항목** | 없음(새 번호) — 요구 [SR-228]<!--r792114348500--> · 설계 [DD-DS-30]<!--r821061272031--> 을 «받는다»(`seed_tool` 의 `implements`) · 물음 2 가 나) 면 설계 [DD-RM-91]<!--r358318052856--> 개정(사슬 문서 멈춤) |
| **판 올림 예측** | 올림(추정) — 문서 언어가 `ko` 가 아닌 project 에서 심는 도구의 산출물이 바뀐다 · 규격 문장(본문 언어 표 · 용어집)이 바뀐다 · 이행은 «없음»(이미 심은 문서는 그대로 읽힌다 · `doc_language` 가 없거나 `ko` 면 산출물이 글자 그대로) |
| **검사 무게** | 무거움 — 회귀 전체(`scripts/` · `tests/` · `skills/` 를 고친다) · 심기 시험 · `check_all` · `sync_all`(skill 셋을 고친다 — copy 배포 `skills-gemini` 대조) |
| **조율** | 자리가 셋이라 조율형이다([체계 §4.8.8]<!--r135776853986-->) — `documentation_system/seed_tool` · `skills/doc_procedure` · `documentation_system/doc_rules` · 아래 «조율표» |
| **재료** | [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430-->(6 절 3-2 행 · «고칠 안만») · [3-1 결과 보고](../multilingual_structural_words/walkthrough.md)<!--r814088765990-->(«남은 것») · 3-1 진척 «89 자리 가르기» · 요구 [SR-228]<!--r792114348500--> · 설계 [DD-DS-30]<!--r821061272031--> · 시험 [IT-49]<!--r640883089997--> |
| **진척** | [work_task.md](work_task.md)<!--r888940535202--> · 결과는 [walkthrough](walkthrough.md)<!--r257388897872--> |

**최종 업데이트:** 2026-11-23 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123`

---

## 1. 배경 · 목적

3-1(완료 803차)이 구조 낱말표와 «읽는 쪽» 을 세웠다 — 검사기와 생성기가 문서 언어 낱말을 받는다.
지금(2026-11-23) «쓰는 쪽» 은 그대로다 — 심는 도구는 문서 언어가 영어여도 한국어 구조 낱말로 심고, skill 셋은 «구조 낱말은 그대로 · 병기만» 을 가르친다.

**목적은 심는 도구가 문서 언어 표의 «쓰는 낱말» 로 구조 낱말을 심고, skill 과 규격 문장이 그 흐름을 가르치게 하는 것이다** — 요구 [SR-228]<!--r792114348500--> · 설계 [DD-DS-30]<!--r821061272031-->.

## 2. 범위

| 포함 | 제외 |
|------|------|
| `seed_docs.py` 가 문서 언어의 구조 낱말로 심는다(표의 첫째 · 옛 꼴은 쓰지 않는다) | 작성예시 번역 — `SR-144` |
| skill `doc-language` · `doc-adopt` · `doc-work`(골격) 의 문장 | 알림 · 변경 계약 · 표면 검토 기록 — 3-3 |
| 규격 본문 언어 표 · 용어집의 seed 구절 · 판 올림 | 본문 번역 — AI 몫 그대로 |
| 남은 몫 셋의 받을 곳(물음 1 · 2 · 3) | — |

## 3. 다시 본 것(2026-11-23 · HEAD `a3bea87f`)

| 무엇 | 셈 · 사실 | 확신도 |
|---|---|---|
| `seed_docs.py` 의 «마» 7 자리 | 제외 행 셋(98 · 99 · 109) · 상위 행 둘(123 · 132) · 변경이력 제목(291) · `Project_Task` 변경이력 한 줄(320) — 모두 **한국어 작성예시를 고치는 자리**다 | 사실 — 자리마다 코드를 읽었다 |
| 심는 흐름 | 작성예시(`templates.md` · 한국어)에서 블록을 떼어 → 고침(위 7 자리) → 쓴다 | 사실 |
| `seed_tool` 의 `implements` | `DD-DS-13` · `14` · `15` — `DD-DS-30` 은 `doc_procedure` 만 받는다 | 사실 — 이 묶음이 `seed_tool` 에 더한다 |
| skill `doc-language` 의 «구조 낱말은 그대로» 문장 | 6 · 8 · 30 · 70 · 80 · 88 ~ 99 · 124 · 125 · 135 · 145 행 | 사실 — `grep` |
| 구조 낱말 정의(구역 제목 · 머리글 열쇠 · 대기열 절 이름) 밖인데 검사가 낱말 그대로 찾는 말 | `제외` 칸의 값 «정의상 · 범위상 · 조건부 · 트리거»(`검사 D34`) · 운용 시나리오 줄머리 라벨 «행위자 · 전제 · 흐름 · 어긋날 때»(`검사 D26`) · 장부가 읽는 계획서 머리글 행 이름(«제공 · 필요» · «들이기 단계에서 고칠 공유 파일» 등) | 사실 — 코드의 상수를 읽었다 · 라벨이 더 있는지는 추정 |

## 4. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 심기의 **마지막 걸음**으로 구조 낱말을 바꾼다 — 7 자리의 한국어 고침은 그대로 둔다 | 7 자리를 표의 이름으로 옮긴다 | 작성예시는 늘 한국어다(`SR-144`) — 고침은 한국어 작성예시에 걸고, 그 뒤 한 번에 바꾸면 자리마다 언어를 다루지 않는다 · 설계 [DD-DS-30]<!--r821061272031--> «심을 때 고른다» |
| 바꾸는 것은 표에 있는 낱말이 **줄 전체의 제목 · 머리글 열쇠 칸** 일 때만 | 문장 안의 낱말까지 | 본문 낱말은 AI 가 옮긴다 · 글자로 짐작해 바꾸면 본문을 깬다 |
| 쓰는 낱말은 표의 **첫째** | 옛 꼴 | 설계 [DD-RM-91]<!--r358318052856--> «옛 꼴» 행 — 옛 꼴은 받기만 한다 |
| 표에 그 언어가 없으면 한국어로 심고 **한 줄 알린다** | 조용히 한국어 | 요구 [SR-228]<!--r792114348500--> «그 언어의 낱말이 없으면 한국어» · 조용하면 사람이 영어로 심겼다고 믿는다 |

## 5. 받을 번호(예측 · 아직 받지 않는다)

| 종류 | 수 | 어디 |
|---|---|---|
| Phase | 3 — `documentation_system/seed_tool` 하나 · `skills/doc_procedure` 하나 · `documentation_system/doc_rules` 하나(규격 · 판) · 물음 1 가) 면 생성기 쪽이 `seed_tool` Phase 에 함께 든다(추정) | 작업 단계 |
| 요구 · 설계 · 시험 항목 · 대기열 | 0 — 물음 2 · 3 이 «대기열» 이면 대기열 1 ~ 2 | 들이기 단계 |
| 판 | 하나(`v8.321` 추정) | 들이기 단계 |

## 6. 3-3 과 겹치는 파일

| 파일 | 3-2 | 3-3 | 어떻게 |
|---|---|---|---|
| `scripts/messages/*.json` | 심기 알림 한 이름(표에 그 언어가 없음) | 구조 낱말 자리표시 · 변경 계약 · 표면 기록 까닭 | 3-2 가 먼저 들어가면 3-3 이 기준 가지를 합친다 · 이름이 겹치지 않는다(`seed.*` 대 `D*` · `check_surface.*` · `contract.*`) |
| `scripts/number_ledger.py` | 물음 3 가) 면 머리글 행 이름 | — | 3-3 은 손대지 않는다(추정) |
| `scripts/struct_vocab/*.json` | 물음 2 · 3 가 나) · 가) 면 이름 더함 | 알림 자리표시가 이름을 읽는다 | 3-3 은 읽기만 |

- **차례 권고**: 3-2 → 3-3. 근거: 겹치는 사전 파일을 3-3 이 뒤에서 합치면 3-2 의 이름이 이미 서 있다.

## 7. 물음 — 작업 단계 전에 정한다

**결정과 멈춤 승인은 위임에 따라 조정자 AI 세션이 한다.**

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **정함 — 가)**(조정자 위임 2026-11-23 · 물음 2 ~ 4 도 가)) · **(a) 도구가 문서에 «쓰는» 구조 낱말 21**(3-1 진척의 자리 표 «다» 갈래) — 어디서 받나 | **가)** 3-2 에서 받는다 — 생성기가 그 루트의 문서 언어 «쓰는 낱말» 로 쓴다(규격 저장소에만 쓰는 둘은 뺀다) · 근거: 설계 [DD-RM-91]<!--r358318052856--> 이 «검사기 · 생성기 · 심는 도구가 그 표로 낱말을 고른다» 고 이미 정했고, 3-2 가 «쓰는 쪽» 이라 심기와 같은 시험으로 잰다 | 나) 묶음 3 뒤 대기열(한국어 낱말이 읽히므로 깨지지는 않는다 · 영어 project 의 생성물이 한국어 머리를 갖는다) · 다) 3-3 |
| 2 | **(b) 구조 낱말 정의 밖 낱말** — `제외` 칸 값 넷 · 시나리오 줄머리 라벨 다섯 | **가)** 묶음 3 뒤 대기열로 보낸다 + 3-2 의 `doc-language` 에 «이 낱말들은 옮기지 않는다» 한 줄(지금 검사가 낱말 그대로 찾으므로 옮기면 `검사 D34` · `D26` 이 운다) · 근거: 표에 넣으면 요구 [SR-227]<!--r572360175051--> 의 «구조 낱말» 정의를 넓힌다 — 넓히지 않고 신설해야 해 사슬 층이 다시 열린다 | 나) 3-2 에서 표에 `value.*` · `scenario.*` 갈래를 더하고 설계 [DD-RM-91]<!--r358318052856--> 을 개정한다(사슬 문서 멈춤 · 요구 신설이 필요한지 그 층에서 판정) · 다) 3-3 |
| 3 | **(c) 장부가 읽는 계획서 머리글 행 이름**(«변경 대상» 은 3-1 이 옮겼다 · 나머지 «제공 · 필요» · «들이기 단계에서 고칠 공유 파일» · «사슬 항목» 등) | **가)** 3-2 에서 표의 `label.*` 로 더하고 장부가 표로 읽는다 — 머리글 표 열쇠라 구조 낱말 정의 안이다 | 나) 묶음 3 뒤 대기열(계획서는 AI 가 쓰고 그 이름을 지킨다 · 영어 계획서면 장부가 그 행을 못 읽는다) |
| 4 | 표에 그 언어가 없을 때의 알림 | **가)** 심기 출력에 한 줄(알림 사전에 `seed.*` 한 이름) | 나) 알리지 않는다(요구는 «한국어로 심는다» 만 말한다) |

## 8. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 한국어 심기 | `doc_language` 가 없거나 `ko` 면 산출물이 바이트 그대로(`test_seed_output`) |
| V2 | 영어 심기 | 구조 낱말이 표의 영어 첫째 낱말 · 본문은 한국어 작성예시 · 지적이 한국어로 심은 것과 같다(`IT-49` 의 심기 몫) |
| V3 | 표에 없는 언어 | 한국어로 심고 알림 한 줄 |
| V4 | skill | `doc-language` · `doc-adopt` · `doc-work` 의 문장이 «심을 때 이미 그 언어 · 표의 낱말만» 을 가르친다 · 표면 검토(skill 몫) |
| V5 | 회귀 · 배포 | 회귀 전체 · `check_all` · `sync_all` 뒤 copy 배포(`skills-gemini`) 대조 |

## 9. 되돌리기

커밋을 되돌린다(`git revert`) · 판 올림 커밋을 함께 되돌린다 · 원래 작업 폴더에서 `sync_all` 을 다시 돈다.

## 결과

- **완료 804차** · 판 `v8.321`(이행 없음) — Phase [seed_tool 15](../../Implementation/documentation_system/seed_tool/feature_task/phase_15.md)<!--r548476110429--> · [doc_procedure 278](../../Implementation/skills/doc_procedure/feature_task/phase_278.md)<!--r843690894960--> · [doc_rules 209](../../Implementation/documentation_system/doc_rules/feature_task/phase_209.md)<!--r288102977509--> · 새 대기열 `Q-521`.
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r257388897872--> 가 갖는다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (3-2 가) | 심는 도구 · 심기 시험 · (물음 1 가) 면) 생성기가 쓰는 낱말 · (물음 3 가) 면) 장부 | `documentation_system/seed_tool` 의 새 Phase(장부 발급) |
| (3-2 나) | skill `doc-language` · `doc-adopt` · `doc-work` | `skills/doc_procedure` 의 새 Phase(장부 발급) |
| (3-2 다) | 규격 문장 · 판 올림 | `documentation_system/doc_rules` 의 새 Phase(장부 발급) |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-11-23 | 조정자 «Q-509 묶음 3-2(seed 와 skill) — 이번 걸음은 «Q-509 3-2 계획 멈춤» 까지» — 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)» 아래 조정자가 3-2 를 연다 · 남은 몫 둘의 받을 곳을 물음으로 · 장부 가지는 닫혔고 계획을 마치면 3-2 계획서로 새로 연다 | 이 계획서 · 진척 · 결과 보고 골격을 썼다(커밋하지 않음) · 물음 넷(7 절) · 정의 밖 낱말 셋 갈래를 찾았다(3 절) · 조정자에게 보고 |
| 2026-11-23 | 조정자 «물음 1 ~ 4 모두 «가)» 로 승인합니다(위임).» · «작업 단계 시작» — 장부 가지를 3-2 계획서로 새로 엶 · 번호 `Phase-documentation_system.seed_tool-15` · `Phase-skills.doc_procedure-278` · `Phase-documentation_system.doc_rules-209` · 이번 걸음은 «Q-509 3-2 작업 멈춤» 까지 | 결정 표 · 계획 커밋 · 작업 단계 |
| 2026-11-23 | 조정자 ««Q-509 3-2 작업 멈춤» 승인(위임) — 이어서 «들이기 단계 시작»» — 판 `v8.321` 올림 예측 · 대기열 `Q-521` · 늦게 더한 «변경 대상» 행 받음 · 장부 설계 238행 안 고침 · 들이기 차례 1 ~ 7 | 판 `v8.321` · `Q-521` 칸 · 신선도 쌍 판정(Guide 두 줄 고침) · Phase 셋과 작업 문서 셋 닫음 · 완료 804차 |

## 결정

**앞선 결정은 다시 묻지 않는다** — 정본은 [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430--> · [3-1 계획서](../multilingual_structural_words/work_plan.md)<!--r409426803102--> 결정 표와 진척의 최종 평가 목록이다.

| 날짜 | 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-23 | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)» | 구현 3-1 ~ 3-3 의 결정과 멈춤 승인은 조정자 AI 세션 |
| 2026-11-23 | 조정자 위임 결정(3-1 «Q-509 3-1 SDD 층» · «낱말표 멈춤» 승인) | 도구가 쓰는 구조 낱말 21 · 머리글 칸 값 낱말은 3-1 밖 — 받을 곳은 3-2 계획 때 정한다 |
| 2026-11-23 | 조정자 «물음 1 ~ 4 모두 «가)» 로 승인합니다(위임).» | 생성기 21 은 3-2 에서(문서 언어가 없거나 `ko` 면 생성물 바이트 그대로 — 이 저장소에서 diff 0 확인) · 정의 밖 낱말은 묶음 3 뒤 대기열(들이기 단계에서 등록) + `doc-language` 한 줄 · 장부가 읽는 머리글 행 이름은 표 `label.*`(ko · en 둘 다) · 표에 그 언어가 없으면 심기 출력에 한 줄 |

## 변경이력

- **2026-11-23 (2차)** — 닫았다 — «결과» 절 · 조정 기록 한 행(Claude Opus 5.5).

- **2026-11-23** — 최초 작성(계획 단계 · 커밋하지 않음 — 조정자 지시: «Q-509 3-2 계획 멈춤» 까지)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 심는 도구 | 새 project 에 문서 골격을 작성예시로 만들어 넣는 도구 — `seed_docs.py` |
| 쓰는 낱말 | 구조 낱말표의 값 목록 가운데 첫째 — 도구가 문서에 쓸 때 고른다 |
| 옛 꼴 | 표가 받기만 하고 쓰지 않는 다른 표기 |
| 줄머리 라벨 | 운용 시나리오의 줄 앞 굵은 이름(«행위자» · «전제» 등) — 검사가 낱말 그대로 찾는다 |
| 조율형 | 한 작업의 몫이 둘 이상의 자리에 갈려 계획을 한곳에 두고 각 자리로 잇는 꼴 |
