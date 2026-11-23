---
type: work_plan
updated: 2026-11-23
status: closed
tag: t409426803102
---

# 묶음 Q-509-3-1 — 문서 언어의 바탕(구조 낱말표 · 검사기와 생성기가 표로 읽기) · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)»(2026-11-23) — 위임은 구현 3-1 ~ 3-3 을 포함한다 · 계획 물음과 멈춤 승인은 조정자 AI 세션 |
| **대기열** | `Q-509 의 일부` — 구현 묶음 3-1 만 · 3-2(seed · skill) · 3-3(알림 · 변경 계약 · 표면 검토 기록)은 이 계획 밖 |
| **변경 대상** | `scripts/struct_words.py`(구조 낱말표를 읽고 문서 언어로 받을 낱말을 고르는 함수 — 병기 떼기와 같은 줄기) · `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json`(새 구조 낱말표 — 물음 1) |
| **변경 대상** | `scripts/check_docs.py`(구조 낱말을 찾는 자리가 표의 이름으로 고른다 · `검사 R1` 의 언어 갈래 — 물음 3) |
| **변경 대상** | `scripts/gen_completed_index.py` · `scripts/gen_module_task.py` · `scripts/gen_undecided.py` · `scripts/gen_works_index.py` · `scripts/gen_work_task_index.py` · `scripts/gen_traceability.py` · `scripts/gen_migration_table.py` · `scripts/gen_common.py` · `scripts/gen_tags.py` · `scripts/number_ledger.py` · `scripts/check_all.py` · `hooks/session_close_notice.py`(문서의 구조 낱말을 찾는 자리만 — 물음 2) |
| **변경 대상** | `scripts/gen_code_map_index.py`(씨앗 문서의 «변경이력 · 용어 요약표» 제목을 찾아 표 자리를 가르는 자리 — 89 자리 가르기에서 나온 계획 밖 파일 · 조정자 위임 결정 (1)) |
| **변경 대상** | `tests/test_struct_words.py`(표 고르기) · `tests/test_structural_gloss.py`(영어 낱말 한 벌 · 표에 없는 말) · 새 `tests/test_struct_vocab.py`(낱말표 대조 — 중립 이름 집합이 언어마다 같다) |
| **변경 대상** | `documents/documentation_system/050_format.md`([체계 §5.1]<!--r682374265893--> 의 «병기는 덧붙여도 된다 · 낱말 자체를 바꾸지는 않는다» 문단) · `documents/documentation_system/042_non_chain.md`(«본문 언어와 번역어 구역» 표의 `doc_language` «누가 읽나» 칸 · 583행 «옮기는 것은 본문뿐이다 — 구조 낱말은 그대로») · `documents/documentation_system/980_glossary.md`(«본문 언어» 행) · 판 올림 걸음의 파일(변경로그 새 파일 · `.doccheck.json` · 이행표 — `doc-edition`) |
| **변경 대상** | `documents/Guide/invocation_map.md`(«검사는 병기를 떼고 읽는다» — 문서 언어 낱말도) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(용어 «문서 본문 언어» → «문서 언어») |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(`implements` 에 `DD-RM-91` · 만드는 차례) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase 한 편 — 번호는 장부) · `documents/Implementation/documentation_system/doc_rules/feature_task/`(새 Phase 한 편 — 규격 문장 · 판 · 번호는 장부) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/220_structural_words.md`(`DD-RM-60` 의 «미정» 을 정한 대로 닫는다 — 물음 3 · 조정자 승인 뒤) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` |
| **변경 대상** | `documents/Works/multilingual_structural_words/work_plan.md` · `documents/Works/multilingual_structural_words/work_task.md` · `documents/Works/multilingual_structural_words/walkthrough.md` · `documents/Works/multilingual_doc_language/work_task.md`(닫힌 문서 — 최종 평가 목록 6행 커밋 칸 한 칸 · 사유 한 줄) |
| **고칠 안만** | `scripts/messages/ko.json` · `scripts/messages/en.json` — 새 지적 이름이 필요할 때만(물음 4) · 3-3 과 같은 파일 |
| **고치지 않는 것** | `scripts/seed_docs.py` 와 그 시험 — 3-2 · skill(`doc-language` · `doc-adopt` · `doc-work`) — 3-2 · 알림 사전의 구조 낱말 자리표시 · 변경 계약 · 표면 검토 기록 — 3-3 · 표면 검토 물음(`gen_surface_prompt.py` · `surface_candidates.py` — skill 본문의 낱말이다) · 폴더 이름 어휘 — ADR-0023 · 사슬 문서의 요구 · 설계 항목 본문(묶음 3 사슬 층이 끝냈다 — `DD-RM-60` «미정» 닫기만 예외) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/Implementation/documentation_system/doc_rules/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · `documents/metrics.md` · `documents/documentation_system/Changelog/` 색인 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 구조 낱말표(`scripts/struct_vocab/`) · 표로 받을 낱말을 고르는 함수(`struct_words.py`) — 3-2(seed)와 3-3(알림 자리표시 · 변경 계약)이 쓴다 · 필요 — `display_language.py` 의 설정 읽기(`doc_language` 값) · skill `doc-edition` |
| **사슬 항목** | 없음(새 번호) — 설계 `DD-RM-91` 을 «받는다»(`doc_checker` 의 `implements`) · `DD-RM-60` 의 «미정» 하나를 닫는다(물음 3 · 설계 본문 고침 — 사슬 문서 멈춤이 든다) |
| **판 올림 예측** | 올림(추정) — 검사와 생성기가 받는 구조 낱말이 넓어지고 규격 [체계 §5.1]<!--r682374265893--> 문장이 바뀐다 · 이행은 «없음»(표에 한국어 낱말이 그대로 있어 따르는 저장소의 문서가 그대로 읽힌다) |
| **검사 무게** | 무거움 — 회귀 전체(`scripts/` · `tests/` 를 고친다) · 관문 시험 두 벌 · `check_all` · `sync_all` 은 skill 을 안 고치므로 판정대로 |
| **조율** | 자리가 둘이라 조율형이다([체계 §4.8.8]<!--r135776853986-->) — `rule_monitoring/doc_checker` 와 `documentation_system/doc_rules` · 아래 «조율표» |
| **재료** | [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430-->(6 절 3-1 행 · «고칠 안만») · 설계 [DD-RM-91]<!--r358318052856--> · [DD-RM-59]<!--r789832679673--> · [DD-RM-60]<!--r590342272312--> · [ADR-0046](../../Decisions/0046_document_language_structural_words.md)<!--r175151561383--> · 시험 [IT-49]<!--r640883089997--> |
| **진척** | [work_task.md](work_task.md)<!--r618863599372--> · 결과는 [walkthrough](walkthrough.md)<!--r814088765990--> |

**최종 업데이트:** 2026-11-23 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123`

---

## 1. 배경 · 목적

묶음 3 사슬 층(완료 802차)이 «구조 낱말은 규격이 언어마다 정한 표에서 고른다» 를 운용 · 요구 · 설계 · 시험 계획으로 세웠다 — 코드는 아직 없다.
지금(2026-11-23) 검사기와 생성기는 한국어 구조 낱말과 그 뒤의 병기만 알아본다 — 영어로만 쓴 `## Change History` 는 못 찾는다.

**목적은 구조 낱말표와 그것을 읽는 함수를 세우고, 검사기와 생성기가 구조 낱말을 찾는 자리를 그 함수로 모으는 것이다.**
3-2(seed 가 그 언어 낱말로 심기)와 3-3(알림 안의 구조 낱말 · 변경 계약)이 이 표를 쓴다 — 그래서 3-1 이 먼저다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 구조 낱말표(ko · en) · 표를 읽는 함수 · 표 대조 시험 | seed 가 심는 낱말 — 3-2 |
| 검사기 · 생성기 · 장부가 문서의 구조 낱말을 찾는 자리 | 알림 사전 안의 구조 낱말 · 변경 계약 · 표면 검토 기록 — 3-3 |
| 관문 시험을 영어 낱말 한 벌 · 표에 없는 말로 넓힘 | 영어 문서의 본문 판정 — 이미 본문 언어와 무관하다(`DD-RM-60`) |
| 규격 문장([체계 §5.1]<!--r682374265893--> · 본문 언어 표 · 용어집) · 판 올림 | 규격 문서 번역 — `SR-144` |
| `DD-RM-60` 의 «미정»(영어 문서의 지칭어 표지) 닫기 | 답변 측정의 표지 — `Q-519` |

## 3. 다시 센 것(2026-11-23 · HEAD `c2015a42`)

| 무엇 | 셈 | 어떻게 셌나 · 확신도 |
|---|---|---|
| 구조 낱말이 든 코드 문자열(주석 · docstring 제외) | **89 · 21 파일** — `check_docs.py` 40 · `check_all.py` 7 · `seed_docs.py` 7 · `gen_module_task.py` 6 · `gen_undecided.py` 5 · `gen_completed_index.py` 3 · 그 밖 15 파일 21 | `ast` 로 문자열 상수만 · 관문 시험의 낱말 23 을 `\s*` 를 받는 꼴로 찾았다 — «생성» · «완료» 처럼 흔한 낱말은 구조 낱말이 아닌 글에도 걸려 **상한이다**(추정) · 사슬 계획 3 절의 626 은 한국어 문자열 전부였다 |
| 공용 함수를 이미 지나는 자리 | 3 파일 — `check_docs.py` · `doc_scope.py` · `gen_completed_index.py` | `struct_words` 를 가져오는 파일 |
| 그때의 자리 목록 | 박제 지도 [checks 2026-11-08 22.2 절](../../Analysis/code_map/020_rule_monitoring/checks_2026-11-08.md)<!--r676488795941--> — 네 자리(`STRICT_CHANGELOG` · `UPSTREAM_LABEL` · `ROW_LABEL` · `DONE_HEAD`) | 설계 때 쓴 지도라 코드와 대조하지 않은 것이다 |
| 관문 시험이 아는 낱말 | 23 — 구역 제목 8 · 머리글 열쇠 15 | `tests/test_structural_gloss.py` |

- **자리 목록이 전부라고 단정하지 않는다** — 작업 단계 첫 걸음에서 89 자리를 하나씩 «문서의 구조 낱말을 찾는가» 로 가르고, `gen_tags --context` 로 그 자리를 가리키는 설계 · 시험까지 훑는다. 가른 표는 진척에 남긴다.
- **seed 의 7 자리는 3-2 몫이다** — 이 묶음은 표와 함수만 내준다.

## 4. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 표는 언어마다 한 파일 `scripts/struct_vocab/<언어>.json`(«중립 이름 → 낱말») | `scripts/struct_words/<언어>.json` · 한 파일에 언어 모두 | 사슬 층 물음 4 가(알림 사전과 따로 · 언어별 파일)를 따르되, 같은 이름의 모듈 `struct_words.py` 와 폴더가 겹치면 가져오기가 헷갈린다 — 물음 1 |
| 받을 낱말 = 문서 언어 낱말 · 한국어 낱말 · 병기 | 문서 언어 낱말만 | 설계 `DD-RM-91`(사슬 층 물음 2 가) |
| 문서 언어는 그 문서 루트의 `doc_language` 를 한 함수로 읽는다 | 자리마다 설정을 읽는다 | `display_language.py` 가 이미 `doc_language` 를 읽는다 — 같은 읽기를 쓴다 |
| 표에 없는 말을 짚는 일은 기존 검사가 한다 | 새 지적을 하나 둔다 | 구조 낱말을 못 찾으면 이미 «구역이 없다»(`검사 W14` · `D12` · `L2`)로 운다 — `IT-49` 의 «그 자리를 짚는다» 를 채운다(물음 4) |
| 영어 낱말은 AI 가 쓰고 표본을 조정자가 본다 | 사람이 전부 | 관문 시험의 병기 낱말이 이미 있다 · 묶음 2 의 «en 문장은 AI 가 쓰고 사람이 표본 확인» 과 같은 꼴(물음 5) |

## 5. 영향 범위(연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `check_docs.py` 의 구역 경계 · 머리글 행 · 대기열 절 | 받는 낱말이 넓어진다 — 경계를 잘못 넓히면 엉뚱한 절에서 운다 | 관문 시험 두 벌(영어 · 병기)이 지적 수를 견준다 |
| 생성기 쓰기 거부 | 완료 절 · Phase 목록 절을 못 찾으면 쓰기를 거부한다 | 영어 낱말 한 벌에서도 거부하지 않는지 시험 |
| 장부의 «변경 대상» 행 | 계획서 머리글 행 이름을 낱말 그대로 읽는다 | 표의 이름으로 — 한국어 행은 그대로 읽혀야 한다 |
| 따르는 저장소 | `doc_language` 가 없거나 `ko` | 동작이 그대로여야 한다 — 회귀 전체 |
| copy 배포(Antigravity) | 새 폴더 `scripts/struct_vocab/` 가 실리나 | `sync_all` 뒤 `check_all` 13 단계 · 배포 매트릭스 |

## 6. 3-2 · 3-3 과 겹치는 파일

| 파일 | 3-1 | 겹치는 묶음 | 어떻게 |
|---|---|---|---|
| `scripts/struct_vocab/*.json` · `struct_words.py` | 만든다 | 3-2 · 3-3 이 읽는다 | 3-1 이 들어간 뒤 연다 |
| `documents/documentation_system/042_non_chain.md` | `doc_language` «누가 읽나» 칸 · 583행 | 3-2(seed 가 읽는다는 말) | 3-1 은 검사기 · 생성기 몫만 적고 seed 는 3-2 가 더한다 |
| `documents/documentation_system/980_glossary.md` | «본문 언어» 행 | 3-2(«seed 는 읽지 않는다» 구절) | 같다 |
| `scripts/messages/*.json` | 새 이름이 필요할 때만(물음 4) | 3-3 | 3-1 이 이름을 더하면 3-3 이 기준 가지를 합친다 |
| `documents/Implementation/rule_monitoring/display_language/feature_plan.md` | 용어 한 낱말 | 3-3(Phase) | 3-1 은 용어 행만 |

## 7. 받을 번호(예측 · 아직 받지 않는다)

| 종류 | 수 | 어디 |
|---|---|---|
| Phase | 2 — `rule_monitoring/doc_checker` 하나(표 · 함수 · 자리 · 시험) · `documentation_system/doc_rules` 하나(규격 문장 · 판) | 작업 단계 |
| 요구 · 설계 · 시험 항목 · 대기열 | 0 | — |
| 판 | 하나(`v8.320` — 추정 · 들일 때 기준 가지의 다음 판으로 다시 본다) | 들이기 단계 |

## 8. 물음 — 작업 단계 전에 정한다

**결정과 멈춤 승인은 위임에 따라 조정자 AI 세션이 한다.**

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **정함 — 가)**(조정자 위임 2026-11-23 · 물음 2 ~ 5 도 가)) · 낱말표 파일의 자리 | **가)** `scripts/struct_vocab/<언어>.json` — 언어별 파일(사슬 층 물음 4 가의 꼴) · 폴더 이름만 모듈과 다르게 | 나) `scripts/struct_words/<언어>.json` 그대로(모듈 `struct_words.py` 와 이름이 겹친다) · 다) 한 파일 `scripts/struct_words.json` 에 언어 모두(대조는 쉽지만 알림 사전과 꼴이 갈린다) |
| 2 | 3-1 이 옮길 자리의 범위 | **가)** 문서의 구조 낱말을 찾는 자리 전부 — 검사기 · 생성기 · 장부 · `check_all` · hook 하나(seed 는 3-2 · 표면 물음은 밖) | 나) 검사기와 관문 시험이 닿는 생성기만 — 나머지(장부 · `check_all` · hook)는 대기열로 |
| 3 | `DD-RM-60` «미정» — 영어 문서의 지칭어 표지 낱말 | **가)** 문서 언어가 `ko` 가 아니면 `검사 R1` 을 돌리지 않는다 — 영어 표지를 쓰는 사람이 아직 없고 답변 측정(`Q-519`)이 같은 사전을 쓴다 · 표에 갈래 자리만 둔다 · 되돌리기 쉽다 | 나) 영어 표지 낱말을 표 갈래에 정한다(`framework §` 류 — en 사전의 «system §» 와 맞춰야 한다) · 다) 미정으로 둔다(3-1 밖) |
| 4 | 표에 없는 말 — 새 지적을 두나 | **가)** 두지 않는다 — 기존 검사가 «구역이 없다» 로 짚는다 · 알림 사전을 고치지 않아 3-3 과 안 겹친다 | 나) «구조 낱말이 아닌 말로 쓴 구역 제목» 지적을 새로 둔다(새 알림 이름 · 3-3 과 같은 파일) |
| 5 | 영어 낱말을 누가 쓰나 | **가)** AI 가 쓴다(관문 시험의 병기 낱말이 출발) · 조정자가 표 전부를 본다(23 안팎이라 표본이 아니라 전수) | 나) 사람이 전부 고른다 |

## 9. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 관문 시험 — 영어 낱말 한 벌 | 한국어 · 영어 · 병기 세 벌의 지적이 같다 · 생성기가 쓰기를 거부하지 않는다(`IT-49` 의 3-1 몫) |
| V2 | 표에 없는 말 | 구조 낱말 하나를 표에 없는 영어로 바꾸면 그 자리를 짚는다 |
| V3 | 낱말표 대조 | 언어마다 중립 이름 집합이 한국어 표와 같다 · 하나를 지우면 짚는다 |
| V4 | 따르는 저장소 | `doc_language` 가 없거나 `ko` 인 저장소에서 지적이 그대로 — 회귀 전체 통과 |
| V5 | 사슬 | `doc_checker` 가 `DD-RM-91` 을 받아 `검사 D25` 의 그 항목이 풀린다 · `IT-49` 의 `SR-227` 이 사슬로 되짚어져 `검사 D13` 의 그 요구가 풀린다(추정 — `SR-229` 는 3-3 몫이라 남는다) |
| V6 | 배포 | `sync_all` 뒤 `check_all` 13 단계 · copy 사본에 새 폴더가 실린다 |

## 10. 되돌리기

커밋을 되돌린다(`git revert`) · 판 올림 커밋을 함께 되돌린다 · 원래 작업 폴더에서 `sync_all` 을 다시 돈다.

## 결과

- **완료 803차** · 판 `v8.320`(이행 없음) — Phase [doc_checker 305](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_305.md)<!--r266826134152--> · [doc_rules 208](../../Implementation/documentation_system/doc_rules/feature_task/phase_208.md)<!--r184973953619-->.
- 계획대로 되지 않은 것은 [결과 보고](walkthrough.md)<!--r814088765990--> 가 갖는다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (3-1 가) | 구조 낱말표 · 받을 낱말을 고르는 함수 · 검사기 · 생성기 · 장부의 자리 · 시험 | `rule_monitoring/doc_checker` 의 새 Phase(장부 발급) |
| (3-1 나) | 규격 문장 · 용어집 · 판 올림 | `documentation_system/doc_rules` 의 새 Phase(장부 발급) |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-11-23 | 조정자 «Q-509 묶음 3-1(낱말표 바탕) — 이번 걸음은 «Q-509 3-1 계획 멈춤» 까지» — 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)» 아래 조정자가 3-1 을 연다 · 새 Works 에 계획서 셋 · 자리를 다시 센다 · 사슬 층 work_task 의 최종 평가 6행 커밋 칸을 이 계획 커밋에 함께 | 이 계획서 · 진척 · 결과 보고 골격을 썼다(커밋하지 않음) · 자리를 다시 셌다(3 절) · 물음 다섯(8 절) · 사슬 층 진척의 한 칸을 채웠다 · 조정자에게 보고 |
| 2026-11-23 | 조정자 «물음 1 ~ 5 모두 «가)» 로 승인합니다(위임).» · «작업 단계 시작» — 번호 `Phase-rule_monitoring.doc_checker-305` · `Phase-documentation_system.doc_rules-208` · 이번 걸음은 «Q-509 3-1 SDD 층» 까지 | 결정 표 · 조정 기록 · 계획 커밋 · 89 자리 가르기 · `DD-RM-60` «미정» 닫기 |
| 2026-11-23 | 조정자 «Q-509 3-1 SDD 층» 승인(위임) · (1) `gen_code_map_index.py` 더한다(171행이 «가» 갈래 — 빠지면 영어 제목 문서에서 표를 엉뚱한 자리에 끼운다) · (2) 도구가 «쓰는» 구조 낱말 21 은 3-1 에서 바꾸지 않는다(남은 몫 · 받을 자리는 3-2 계획 때) · 이번 걸음은 «Q-509 3-1 낱말표 멈춤» 까지 | «변경 대상» 한 행 · SDD 층 커밋 · 낱말표 ko · en |
| 2026-11-23 | 조정자 «Q-509 3-1 낱말표 멈춤» 승인(위임) — (1) 값 목록 꼴 받음(설계에 «옛 꼴» 행 — 문장 꼴 정함) · (2) 칸 값 낱말은 표 밖 · (3) 셈 바로잡음 받음 · 이번 걸음은 «Q-509 3-1 작업 멈춤»(구현 · 회귀 끝 · 들이기 전)까지 | 낱말표 · 설계 한 행 커밋 · 코드 자리 옮기기 |
| 2026-11-23 | 조정자 «Q-509 3-1 작업 멈춤» 승인(위임) · «들이기 단계 시작» — 표 값 바로잡음 받음 · 설계 «옛 꼴» 행 예시 고침(문장 꼴 정함) · 장부 warning 둘은 가지의 plan 이 사슬 층 계획서라서(조정자 확인) 남김 · 판 `v8.320` · 신선도 51 판정 · land · fast-forward · push · `sync_all` | 진척 «최종 평가 목록» 6 ~ 9행 · 들이기 차례대로 |

## 결정

**앞선 결정은 다시 묻지 않는다** — 정본은 [사슬 층 계획서](../multilingual_doc_language/work_plan.md)<!--r199304331430--> 결정 표와 진척의 최종 평가 목록이다.

| 날짜 | 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-23 | 사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)» | 구현 3-1 ~ 3-3 의 결정과 멈춤 승인은 조정자 AI 세션 |
| 2026-11-23 | 조정자 위임 결정(사슬 층 물음 2 · 4 가) | 셋을 다 받는다 · 표는 알림 사전과 따로 |
| 2026-11-23 | 조정자 «들이기 W4 — 나)» | 구현 묶음은 각자 새 `Works` 계획서로 연다 |
| 2026-11-23 | 조정자 «물음 1 ~ 5 모두 «가)» 로 승인합니다(위임).» | 낱말표는 `scripts/struct_vocab/<언어>.json` · 옮길 자리는 전부(가른 표를 먼저 · 계획 밖 파일이면 멈춤) · `DD-RM-60` «미정» 은 문서 언어가 `ko` 가 아니면 `검사 R1` 을 돌리지 않는 것으로 닫되 다시 열 조건을 적고 건너뛴 사실을 남긴다 · 새 지적 없음(W14 · D12 · L2 가 짚는지 시험 한 벌로 확인 · 안 짚으면 멈춤) · 영어 낱말은 AI 가 쓰고 조정자가 전수 확인(«Q-509 3-1 낱말표 멈춤») |

## 변경이력

- **2026-11-23 (2차)** — 닫았다 — «결과» 절(Claude Opus 5.5).

- **2026-11-23** — 최초 작성(계획 단계 · 커밋하지 않음 — 조정자 지시: «Q-509 3-1 계획 멈춤» 까지)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말표 | 구조 낱말의 중립 이름마다 그 언어의 낱말을 적은 파일 — 언어마다 한 벌 |
| 중립 이름 | 언어와 무관하게 구조 낱말을 가리키는 이름 — `section.changelog` 꼴 |
| 관문 시험 | 구조 낱말을 바꿔 심고 지적이 그대로인지 보는 시험 |
| 문서 언어 | project 문서의 본문과 구조 낱말을 쓰는 언어 — `doc_language` |
| 조율형 | 한 작업의 몫이 둘 이상의 자리에 갈려 계획을 한곳에 두고 각 자리로 잇는 꼴 |
