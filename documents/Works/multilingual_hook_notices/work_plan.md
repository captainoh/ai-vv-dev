---
type: work_plan
updated: 2026-11-20
status: closed
tag: t942323487127
---

# 묶음 Q-509-2-3a — hook 의 알림을 표시 언어로 · 다시 찾는 알림에 언어와 무관한 표지 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-3a 만 · 2-3b(장부 · 생성기 · 도구)는 [짝 계획서](../multilingual_tool_notices/work_plan.md)<!--r920518014889--> · 2-4 · 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `hooks/doc_check_notice.py` · `hooks/session_close_notice.py` · `hooks/session_handoff_notice.py` · `hooks/surface_check_notice.py` · `hooks/stdin_python_guard.py` · `hooks/agy_notice_drain.py` · `hooks/harness.py`(알림 문장을 사전 이름으로 · 표시 언어는 `display_language.resolve(root)` · 다시 찾는 알림에 표지) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `H2.*` · `H3.*` · `H7.*` 같은 hook 식별자 — en 문장도 이 묶음) |
| **변경 대상** | hook 시험 — 자기 출력을 단언하던 줄을 이름 단언으로 · 대본 재생 시험에 영어 알림 대본을 더한다(`tests/message_assert.py`) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/033_hook_code.md`(«남의 문자열 셋에 묶여 있다» 절 — 표지로 찾는다) · `documents/SDD/020_SDD_rule_monitoring/260_display_language.md`([DD-RM-89]<!--r100471352443--> 표 한 행 — 다시 찾는 표지는 사전 밖) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(한 항목 — 작업 단계에서 더함) — 사슬 · 멈춘다 |
| **변경 대상** | `documents/Guide/system_internals.md`(진입 파일 — 문자열 결합 설명 한 자리 · 나누기 전 375 행) · `documents/Guide/system_internals/041_hook_deep_dive.md`(나누기 전 473 · 632 행의 두 자리) — `Q-517` 이 나눴다(완료 796차) |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 장부) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(만드는 차례 2 의 진행) |
| **변경 대상** | `documents/Works/multilingual_hook_notices/work_plan.md` · `documents/Works/multilingual_hook_notices/work_task.md` · `documents/Works/multilingual_hook_notices/walkthrough.md` |
| **고치지 않는 것** | 장부 · 생성기 · 도구(2-3b) · `scripts/check_docs.py` · `scripts/check_answer.py` · `scripts/check_surface.py`(2-4) · `[표면:물었다]` 같은 상태 표지(기계가 읽는 낱말 — 사전 밖) · `argparse` 도움말(2-5) · `install/` · `adapters/`(2-2) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — hook 알림이 표시 언어로 · 언어와 무관한 다시 찾기 표지 · 필요 — 묶음 2-1 의 `display_language.resolve` · 사전 · `tests/message_assert.py` · **`Q-517`(안내서 나누기)이 먼저 들어간다** |
| **사슬 항목** | 새 번호 없음 — 설계 `DD-RM-88` ~ `90` 을 Feature `rule_monitoring/display_language` 가 이미 받는다 · 설계 두 파일에 규범 한 줄씩(번호 없음) |
| **새 Feature** | 없음 |
| **판 올림 예측** | 안 올림(추정) — 규격 · 검사기 · 설정 열쇠를 고치지 않는다 · 설계 규범은 규격이 아니다 |
| **검사 무게** | 중간 — 일곱 파일 · 대본 재생 시험 · 회귀 전체 · `check_all` |
| **차례** | `Q-517` 이 들어간 뒤 작업 단계를 연다 · 들이기는 2-3b 보다 먼저(사람 «권고대로 모두 가» · 조정자 의견) |

---

## 1. 배경 · 목적

묶음 2-1 이 고르는 함수와 사전 틀을, 묶음 2-2 가 설치 안내를 옮겼다(완료 793차 · 795차).
이 묶음은 **hook** 의 알림을 옮긴다 — project 안에서 돌므로 설계 [DD-RM-88]<!--r640568254027--> 의 차례(개인 덮어쓰기 → project `display_language` → `doc_language` → 한국어)를 `display_language.resolve(root)` 로 따른다.

**묶음 2-2 의 어댑터와 갈리는 자리** — 어댑터는 설치 때 배포기가 고른 언어를 «인자로» 받았다(project 밖).
hook 은 «project 안» 에서 돌므로 인자를 받지 않고 그 루트의 차례를 구한다.
설정이 없는 저장소에서는 끝 차례가 한국어라 지금 출력이 그대로다.

**이 묶음만의 일 — 다시 찾는 알림.** 몇몇 hook 은 대본(transcript)에서 지난 알림을 한국어 문장으로 다시 찾는다(`H7` 이 `H2` 의 «이 폴더의 첫 문서다» 를 · `H7` · `H11` 이 자기 출력 머리를 · 새 문서 알림 `[doc_check] … — 새 문서다` 를).
알림이 다른 언어로 나오면 이 판정이 조용히 깨진다. 다시 찾을 알림에는 **언어와 무관한 표지**를 붙이고 그 표지로 찾는다(사람 «권고대로 모두 가» — 물음 1 가).

## 2. 범위

| 포함 | 제외 |
|------|------|
| hook 일곱 파일의 알림(hook 알림 상수 약 100 · 2026-11-20 추정) | 장부 · 생성기 · 도구 — 2-3b |
| 다시 찾는 알림의 표지와 그 찾기 | `[표면:물었다]` 같은 상태 표지 — 이미 기계용이라 그대로 |
| 그 이름의 ko · en 문장 | `argparse` 도움말 — 2-5 |
| 자기 출력 시험 · 대본 재생 시험을 이름 · 표지 단언으로 | 문서에 쓰는 내용 — 묶음 3 |

## 3. 설계 판단

| 판단 | 근거 |
|------|------|
| 언어는 `display_language.resolve(root)` 하나로 | [DD-RM-88]<!--r640568254027--> «고르는 함수는 하나» |
| 이름은 hook 식별자 + 갈래(`H7.unfollowed_placement`) | [DD-RM-89]<!--r100471352443--> 이름 꼴 |
| 다시 찾는 표지는 사전 밖 · 언어와 무관 · 알림 줄에 함께 낸다(예 `[H2:new_dir]`) | 사람 «권고대로 모두 가»(물음 1 가) · 조정자 의견 «사전의 언어가 늘 때마다 찾는 쪽이 늘면 [SR-225]<!--r303428930019--> 과 부딪힌다» — 설계 규범으로 적는다(사슬 멈춤) |
| 받는 Feature 는 `rule_monitoring/display_language` | 그 계획서 «만드는 차례» 2 «출력 자리 옮기기(뒤 묶음)» |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `session_close_notice.py` 의 `NEW_DIR_MARK` · `H7_HEAD` · `H11_HEAD` · `NOTICE_RE` | 한국어 문장으로 찾는다 | 표지로 찾는다 · 옛 한국어 문장도 한동안 함께 받는다(이미 대본에 남은 지난 알림 — 작업 단계에서 판단해 계획서에 적는다) |
| `doc_check_notice.py` 의 `CLOSING_HEAD` «[마감] {rel} —» | 같은 hook 이 «이미 냈나» 를 찾는 머리 | 표지로 |
| 설계 `033_hook_code` «남의 문자열 셋에 묶여 있다» | 묶임만 적었다 | 규범 한 줄(사슬 멈춤 «Q-509 묶음 2-3a SDD 033 + 260») |
| `Guide/system_internals.md` | 문자열 결합을 세 자리에서 설명 · 문턱(103,000 B)까지 72 B | `Q-517` 이 나눈 뒤 그 조각을 고친다 |
| hook 대본 재생 시험 | 대본에 든 한국어 알림을 다시 읽는다 | 영어 알림 대본을 더해 같은 판정을 잰다 |

## 5. 물음 — 정함(2026-11-20)

| # | 물음 | 정함 |
|:-:|---|---|
| 1 | hook 이 대본에서 알림을 다시 찾는 자리 | **가)** 언어와 무관한 표지로 찾는다 · 설계 `033` 과 [DD-RM-89]<!--r100471352443--> 표에 한 줄씩(사슬 — 멈춘다) |
| 2 | `Guide/system_internals.md` 를 먼저 나눌지 | **가)** `Q-517` 을 먼저 들인다 — 조정자가 따로 연다 |
| 3 | 묶음을 나누나 | **가)** 2-3a hook(이 계획) · 2-3b 장부 · 생성기 · 도구([짝 계획서](../multilingual_tool_notices/work_plan.md)<!--r920518014889-->) · 들이기는 2-3a 먼저 |
| 4 | `argparse` 도움말 | **가)** 2-5 와 함께 |
| 5 | 변경 계약 문장 | **가)** 묶음 3 과 함께 — 2-3b 는 엔진 머리 문장만 |
| 6 | `scripts/check_surface.py` | **가)** 검사라 2-4 로 · `scripts/measure/*` 는 2-3b |

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 설정 없음 | 이 저장소(→ 한국어)에서 회귀 전체 통과 — hook 알림 문장이 바뀌지 않는다(표지만 더해진다) |
| V2 | 영어로 | 임시 저장소에 `display_language: en` — hook 알림이 영어(시험 `IT-46` 의 몫) |
| V3 | 대본 재생 | 영어 알림이 든 대본에서도 `H7` · `H11` · 새 문서 알림 판정이 같다 |
| V4 | 사전 대조 · 이름 단언 | 2-1 의 대조 시험 통과 · 바꾼 시험이 이름 · 표지로 단언(`IT-47`) |

## 7. 되돌리기

커밋을 되돌린다 — 설정이 없는 저장소는 한국어 그대로다. 표지가 사라지면 찾기는 옛 문장으로 돌아간다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (2-3a) | hook 일곱 파일 · 다시 찾는 표지 · 대본 재생 시험 | `rule_monitoring/display_language` 의 Phase 3(장부 발급 `Phase-rule_monitoring.display_language-3`) |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 AI 세션이 전함) «Q-509 구현묶음 2-3 계획을 진행해줘.» | 한 계획서를 썼다(커밋하지 않음) · 설계 빈자리(물음 1)를 조정자 AI 세션에게 보고 |
| 2026-11-20 | 사람의 원문(조정자 창 · 조정자가 전함) «권고대로 모두 가» | 계획서를 2-3a(이 문서) · 2-3b 로 나눴다 · 작업 단계는 `Q-517` 뒤 |
| 2026-11-20 | 사람의 원문(조정자가 전함) «2-3a 지금 열기» · 조정자 «작업 단계 시작» | 작업 단계를 열었다 · 설계 두 곳에 규범을 쓰고 멈춤 «Q-509 묶음 2-3a SDD 033 + 260» 에서 멈췄다 |
| 2026-11-20 | 조정자 «들이기 단계 시작»(en 여섯의 «체계 §» 를 «system §» 로 — 조정 쪽 판단 · 위임 «권고대로 모두 가» 안) | en 여섯 고침 · Phase 3 닫기 · 완료 798차 · 장부 `land` · fast-forward · push |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «Q-509 구현묶음 2-3 계획을 진행해줘.» | `Q-509` 칸 트리거(사람이 구현 묶음 2-3 계획을 열 때)가 찼다 |
| 2026-11-20 | «권고대로 모두 가»(조정자 창 · 물음 여섯과 조정자 의견 «답변-47» 에 대한 답) | 물음 1 ~ 6 모두 가) — 위 «물음 — 정함» 절 |
| 2026-11-20 | «2-3a 지금 열기»(조정자 창) | 2-3a 작업 단계를 지금 연다 — 조정자 물음 «2-3a 작업 단계를 _5 와 폴더 e 로 지금 열까요?» 에 대한 답 |
| 2026-11-20 | «2-3a 사슬 승인 · 괄호 고침 (권장)»(조정자 창) | 사슬 멈춤 «Q-509 묶음 2-3a SDD 033 + 260» 승인 — `033` 규범의 괄호를 «hook 이 대본에서 자기 · 남의 알림을 다시 찾는 모든 자리 — 위 표 · `H11` 의 자기 출력 · `[마감]` 의 «이미 냈나»» 로 고치고 다시 멈추지 않고 커밋 |

## 변경이력

- **2026-11-20 (4차)** — 닫았다 · 완료 798차(Claude Opus 5.5).

- **2026-11-20 (3차)** — 판을 올리지 않는다 — hook 알림 문장을 사전으로 옮기고 다시 찾기를 표지로 바꿨을 뿐, 설정이 없는 따르는 저장소의 hook 출력은 한국어 그대로이고 규격 · 검사 판정 · 설정 열쇠를 고치지 않았다(Claude Opus 5.5).

- **2026-11-20 (2차)** — 물음 여섯을 정하고 2-3a(hook)로 좁혔다 · 2-3b 는 짝 계획서로 나눴다(Claude Opus 5.5).

- **2026-11-20** — 최초 작성(계획 단계 · 커밋하지 않음 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 대본(transcript) | 세션의 대화 기록 — hook 이 지난 알림을 찾으려고 다시 읽는다 |
| 언어와 무관한 표지 | 어떤 언어로 나오든 같은 글자로 붙는 기계용 꼬리표 |
| 상태 표지 | 사람용 문장이 아니라 기계가 읽으려고 붙이는 고정된 꼬리표 |
