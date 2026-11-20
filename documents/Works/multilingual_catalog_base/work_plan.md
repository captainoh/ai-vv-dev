---
type: work_plan
updated: 2026-11-20
status: closed
tag: t782950509173
---

# 묶음 Q-509-2-1 — 표시 언어의 바탕(언어 고르기 · 알림 사전 틀 · 대조 시험) · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-1 만 · 2-2 ~ 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `scripts/display_language.py`(새 모듈 — 표시 언어를 고르는 함수 하나 · 알림 이름으로 문장을 꺼내는 함수 하나 · 표준 라이브러리만) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(새 사전 틀 — 이 모듈 자신의 알림부터 담는다) |
| **변경 대상** | `scripts/device_config.py`(장치 설정에서 열쇠 하나를 읽는 자리 — 찾는 함수는 그대로) |
| **변경 대상** | `tests/test_display_language.py`(새 시험 — 차례 · 모르는 값) · `tests/test_message_catalog.py`(새 시험 — 사전 대조) · `tests/message_assert.py`(새 시험 도우미 — 이름 단언) |
| **변경 대상** | `documents/documentation_system/042_non_chain.md`(«본문 언어와 번역어 구역» 표 — `display_language` 행 · `doc_language` 행의 «누가 읽나» 칸) · `documents/documentation_system/980_glossary.md`(용어 한 행) · 판 올림 걸음의 파일(변경로그 새 파일 · `.doccheck.json` 의 `doc_system_version` · `documents/documentation_system/migration_table.md`) |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(새 Feature) · `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 장부) |
| **변경 대상** | `documents/Implementation/documentation_system/doc_rules/feature_task/`(새 Phase 한 편 — 규격 한 행 · 번호는 장부) |
| **변경 대상** | `documents/Works/multilingual_catalog_base/work_plan.md` · `documents/Works/multilingual_catalog_base/work_task.md` · `documents/Works/multilingual_catalog_base/walkthrough.md` |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring.md`(진입 «Feature 표» 에 `display_language` 한 행 — 계획 밖 · 사람 승인) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(한 항목) · `documents/Integration_Test/Integration_Test.md`(`implements` 에 새 Feature · `IT-46` · `IT-47` 의 «검증 대상» 칸 · 변경이력 — 계획 밖 · 사람 승인) |
| **고칠 안만** | 출력 자리를 사전으로 옮기는 일과 그 시험의 이름 단언 — 구현 묶음 2-2(설치 · 어댑터) · 2-3(hook · 생성기 · 장부) · 2-4(검사 · 답변 측정)가 자기 출력과 함께(물음 1 가) |
| **고치지 않는 것** | 사슬 문서(운용 · 요구 · 설계 · 시험 계획) — 묶음 2 사슬 층이 끝냈다 · 설계 [DD-RM-88]<!--r640568254027-->~[DD-RM-90]<!--r368846094551--> 를 다시 열지 않는다 · `scripts/check_docs.py` 의 `Finding`(묶음 2-4 · 묶음 3 과 같은 파일) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md` · `documents/Implementation/documentation_system/doc_rules/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/Works/README.md` · 판 올림 생성물(변경로그 색인) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 표시 언어를 고르는 함수 · 알림을 꺼내는 함수 · 시험의 이름 단언 도우미 · 설정 열쇠 `display_language` · 필요 — `device_config.find`(장치 설정 찾기) · skill `doc-edition` |
| **사슬 항목** | 없음 — 사슬은 묶음 2 사슬 층(완료 792차)이 세웠다 · 이 묶음은 설계 항목 `DD-RM-88` ~ `90` 을 «받는다»(새 Feature `implements`) |
| **판 올림 예측** | 올림(추정) — 규격 표에 설정 열쇠 `display_language` 가 생긴다 · 이행은 «없음»(열쇠가 없으면 본문 언어 · 그것도 없으면 한국어라 따르는 저장소의 동작이 그대로) |
| **검사 무게** | 중간 — 새 시험 셋 · 회귀(`scripts/` · `tests/` 를 고친다) · `check_all` · `sync_all` 은 skill 을 안 고치므로 판정대로 |
| **조율** | 자리가 둘이라 조율형이다([체계 §4.8.8]<!--r135776853986-->) — 새 Feature `rule_monitoring/display_language` 와 규격 Feature `documentation_system/doc_rules` · 아래 «조율표» |
| **진척** | [work_task.md](work_task.md)<!--r283719880560--> · 결과는 [walkthrough](walkthrough.md)<!--r690325845710--> |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e`

---

## 1. 배경 · 목적

묶음 2 사슬 층(완료 792차)이 «표시 언어» 를 운용 · 요구 · 설계 · 시험 계획으로 세웠다 — 코드는 아직 없다.
이 묶음은 그 설계의 **바탕**을 만든다: 표시 언어를 고르는 함수 하나([DD-RM-88]<!--r640568254027-->) · 알림 사전 틀과 꺼내는 함수([DD-RM-89]<!--r100471352443-->) · 사전 대조 시험과 이름 단언 도우미([DD-RM-90]<!--r368846094551-->).
뒤 묶음(2-2 ~ 2-4)은 이 바탕 위에서 자기 출력과 시험을 함께 옮긴다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 언어 고르기(개인 → project → 본문 언어 → 한국어) · 모르는 값 처리 | 출력 자리 47개 파일의 문장 옮기기 — 2-2 ~ 2-4 |
| ko · en 사전 틀(이 모듈 자신의 알림) · 꺼내는 함수 · 자리표시 | 영어 문장 전부 — 2-5 |
| 사전 대조 시험 · 이름 단언 도우미 | 기존 시험 143개 파일의 단언 옮기기 — 각 출력 묶음(물음 1) |
| 규격 표에 설정 열쇠 한 행 · 판 올림 | `Finding` 의 이름 칸 — 2-4 |

## 3. 설계 판단(설계를 따른다 — 새로 정하지 않는다)

| 판단 | 근거 |
|------|------|
| 개인 덮어쓰기는 `.surface_check.json` 의 `display_language` | SDD 결정 1 가 — 장치 설정 찾기는 `device_config.find` 하나 |
| 사전은 `scripts/messages/` 아래 언어마다 JSON | SDD 결정 2 가 · [DD-RM-89]<!--r100471352443--> |
| 고르는 함수 하나 · 표준 라이브러리만 | [DD-RM-88]<!--r640568254027--> — hook 어댑터도 이것을 부른다(SDD 결정 4 나) |
| 새 Feature `rule_monitoring/display_language` | `doc-impl` 판정(아래) — 출력하는 모든 자리가 쓰는 새 바탕이라 계속 산다 · `helpers` 는 «문서를 맞추는 도구» 자리라 뜻이 다르다 · `doc_checker` 는 검사기 하나의 자리다 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| 규격 «본문 언어» 표 | `doc_language` 행이 «검사기는 읽지 않는다» 고 적는다 — 표시 언어의 셋째 차례로 검사기가 읽게 된다 | 그 칸을 함께 고친다 · 판 올림 |
| 시험 `D13` · `D25` | 새 Feature 가 `DD-RM-88` ~ `90` 을 받으면 요구 `SR-222` ~ `225` 쪽이 풀린다 | `DD-TM-14` · `SR-226`(설치)은 묶음 2-2 까지 남는다(추정) |
| `tests/helpers.py` | 널리 쓰여 겹치기 쉽다 | 이름 단언 도우미는 새 파일 `tests/message_assert.py` 에 둔다 |

## 5. 물음 — 작업 단계 전에 사람이 정한다

| # | 물음 | 권고 |
|:-:|---|---|
| 1 | 묶음 2 계획이 2-1 에 둔 «시험 143개 파일을 이름 단언으로» 를 어떻게 하나 — 시험이 이름을 단언하려면 출력 자리가 먼저 이름을 내야 한다(출력을 사전으로 옮기는 일과 떼어 할 수 없다) | **정함** — 사람 «가) 바탕만»(2026-11-20) · 2-1 은 고르기 · 사전 틀 · 대조 · 단언 도우미만 · 시험 옮기기는 2-2 ~ 2-4 가 자기 출력과 함께 |
| 2 | 받는 Feature 자리 | **정함** — 사람 «새 display_language»(2026-11-20) · 새 Feature `rule_monitoring/display_language` |

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 차례 | 개인 → project → 본문 언어 → 한국어 · 사전이 없는 값은 다음 차례 + 한 번 알림(시험 `IT-46` 의 바탕 몫) |
| V2 | 사전 대조 | ko · en 이름 · 자리표시 집합이 같다 · 하나를 지우면 대조가 짚는다(`IT-47` 의 대조 몫) |
| V3 | 기존 동작 | 설정이 없는 이 저장소에서 회귀 시험 전부 통과 — 출력 문장이 바뀌지 않는다 |
| V4 | 사슬 | 새 Feature `implements` 로 `D25` 의 `DD-RM-88` ~ `90` 이 빠진다 |
| V5 | 판 | `doc-edition` 여덟 걸음 · 이행표 «이행 없음» |

## 7. 되돌리기

커밋을 되돌린다 — 새 모듈과 사전을 부르는 곳이 아직 없어 동작이 바뀌지 않는다. 판은 되돌리지 않고 다음 판에서 열쇠를 거둔다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| 1 | 언어 고르기 · 사전 틀 · 대조 시험 · 단언 도우미 | 새 Feature `rule_monitoring/display_language` 의 Phase 1(새 Feature 라 1 · 장부가 «Feature 가 없다» 로 거부해 조정자가 1 로 정함) |
| 2 | 규격 표의 설정 열쇠 한 행 · 판 올림 | `documentation_system/doc_rules` 의 Phase 207(장부 발급 `Phase-documentation_system.doc_rules-207`) |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 AI 세션이 전함) «묶음 2-1 계획 시작» | 이 계획서를 썼다(커밋하지 않음) · 머리를 조정자 AI 세션에게 보고 |
| 2026-11-20 | 조정자 «작업 단계 시작» | 작업 단계를 열었다 · 계획 밖 사슬 문서 세 곳에서 멈춰 보고 |
| 2026-11-20 | 조정자 «들이기 단계 시작» | 판 올림 `v8.317` · Phase 둘 닫기 · 완료 793차 · `Q-518` 등록 · 장부 `land` · fast-forward · push |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «묶음 2-1 계획 시작» | `Q-509` 칸 트리거(사람이 구현 묶음 2-1 계획을 열 때)가 찼다 |
| 2026-11-20 | «가) 바탕만» | 2-1 은 바탕(언어 고르기 · 사전 틀 · 대조 시험 · 이름 단언 도우미)만 · 기존 시험의 이름 단언 옮기기는 2-2 ~ 2-4 가 자기 출력과 함께(계획서 물음 1) |
| 2026-11-20 | «새 display_language» | 받는 Feature 는 새 `rule_monitoring/display_language`(계획서 물음 2) |
| 2026-11-20 | «Q-509 묶음 2-1 사슬 문서 세 곳 — 승인»(조정자 창 · 이 창 둘 다) | 계획 밖이던 사슬 문서 세 곳(SDD Feature 표 한 행 · 시험 계획 `implements` · `IT-46` · `IT-47` «검증 대상» 칸)을 들인다 — 검사 `D63` · `D13` 이 짚은 자리 이음 |

## 변경이력

- **2026-11-20 (2차)** — 닫았다 · 완료 793차(Claude Opus 5.5).

- **2026-11-20** — 최초 작성(계획 단계 · 커밋하지 않음).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 바탕 | 뒤 묶음이 다 쓰는 공용 부분 — 언어 고르기 · 사전 틀 · 대조 시험 |
| 이름 단언 | 시험이 문장 대신 알림 이름이 나왔는지를 확인하는 것 |
| 판 올림 | 규격이 바뀌었음을 번호로 알려 따르는 저장소가 맞추게 하는 일 |
| 조율형 | 몫이 두 자리 이상에 갈려 계획을 한곳에 두고 각 자리로 잇는 꼴 |
