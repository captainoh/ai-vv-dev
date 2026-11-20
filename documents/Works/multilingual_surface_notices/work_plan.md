---
type: work_plan
updated: 2026-11-20
status: closed
tag: t269014180164
---

# 묶음 Q-509-2-4b — 표면 검사기 · 답변 측정의 알림을 표시 언어로 · 결합 셋을 표지로 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-4b 만 · 2-4a(검사 지적 · `HELD_LINE` · 설계 `260` 한 행)는 [짝 계획서](../multilingual_checker_notices/work_plan.md)<!--r797597550677--> · 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `scripts/check_surface.py`(화면 알림 · 회차 줄과 건너뜀 줄에 표지) |
| **변경 대상** | `hooks/surface_check_notice.py`(«건너뛴다» 거르기 · `FINDING` 을 표지로) · `scripts/measure/count_c2_target.py`(`SUMMARY` 를 표지로) |
| **변경 대상** | `scripts/check_answer.py`(화면 알림 일곱만 — 물음 3 가) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `check_surface.*` · `check_answer.*` — en 도 이 묶음) |
| **변경 대상** | 위 도구의 시험 — 자기 출력을 단언하던 줄을 이름 단언으로(`tests/message_assert.py`) · `tests/test_check_surface.py` · `tests/test_surface_fanout.py` · `tests/test_surface_reviewer_guard.py` · `tests/test_surface_coord_shape.py` · `tests/test_surface_log_judged.py` · `tests/test_surface_log_recheck.py` · 새 `tests/test_surface_refind_markers.py` |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 작업 단계에서 장부) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(만드는 차례 2 의 진행) |
| **변경 대상** | `documents/Works/multilingual_surface_notices/work_plan.md` · `documents/Works/multilingual_surface_notices/work_task.md` · `documents/Works/multilingual_surface_notices/walkthrough.md` |
| **고치지 않는 것** | `scripts/check_docs.py` · `scripts/check_all.py`(2-4a) · 설계 문서(규범은 2-4a 가 세운다 — 이 묶음은 따른다) · 답변 «형식 규칙»(대기열 새 항목 — 짝 계획서 «대기열에 등록할 후보» 절) · 표면 검토자에게 보내는 물음(`gen_surface_prompt.py` · `surface_candidates.py` — 물음 4 가 · 묶음 3) · 표면 검토 기록 파일에 쓰는 실패 문장과 등급 값(파일 내용 — 묶음 3) · `argparse` 도움말(2-5) |
| **차례** | 2-4a 가 들어간 뒤 들인다 — 결합 셋이 2-4a 의 사슬 멈춤(설계 `260` 행)이 세운 규범을 따른다 |
| **짝 묶음과 겹치는 변경 대상** | 짝 계획서의 같은 행이 정본이다 — 사전 `ko.json` · `en.json` · `feature_plan.md` · 들이기 공유 파일은 겹치고, 시험 몇은 겹칠 수 있다 |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 표면 검사기 · 답변 측정의 화면 알림이 표시 언어로 · 도구 사이 결합 셋이 표지로 · 필요 — 2-4a 의 규범 · 묶음 2-1 의 `display_language.bind` · `t` · `tests/message_assert.py` |
| **사슬 항목** | 없음 — 설계 `DD-RM-88` ~ `90` 을 Feature `rule_monitoring/display_language` 가 이미 받는다 · 설계 · 시험 계획을 고치지 않는다 |
| **새 Feature** | 없음 |
| **판 올림 예측** | 안 올림(추정) — 검사가 짚는 대상 · 문턱 · 설정 열쇠가 그대로다 · **결과(2026-11-21 들이기)**: 안 올렸다 — 규격 · 검사 판정 · 설정 열쇠 · 기계용 출력 칸이 그대로다(화면 줄 끝에 표지가 붙었을 뿐 · `check_surface` 에는 `--json` 이 없다) |
| **검사 무게** | 중간 — `check_surface` 화면 알림 19 · `check_answer` 7 · 결합 셋 · 표면 시험(20 파일 남짓 · 2026-11-20 `grep`) · 회귀 전체 · `check_all` |

---

## 1. 배경 · 목적

2-4 계획에서 나눈 뒷몫이다 — 사람 «2-4 물음 1 가 (권장)».
배경과 결합 넷의 표는 [짝 계획서](../multilingual_checker_notices/work_plan.md)<!--r797597550677--> 가 갖는다.
이 묶음은 그중 셋을 맡는다.

| 결합 | 읽는 쪽 | 읽히는 쪽 |
|---|---|---|
| `SUMMARY` | `measure/count_c2_target` — «[표면] … 물음 N · 지적 N» | `check_surface` 의 회차 줄 |
| «건너뛴다» 거르기 | `hooks/surface_check_notice` | `check_surface` 의 건너뜀 줄 |
| `FINDING` | 같은 hook — «지적 [1-9]» 로 재진입 때 말할지 | `check_surface` 의 회차 줄 |

셋 다 읽히는 쪽 문장을 사전으로 옮기는 순간 조용히 꺼진다 — 2-4a 가 설계에 넓힌 규범(도구 사이도 언어와 무관한 표지)대로 막는다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| `check_surface` 의 화면 알림(19 · 2026-11-20 셈) | 검토자에게 보내는 물음 · 기록 파일 문장 — 묶음 3 |
| 결합 셋을 표지로 | `check_docs` · `HELD_LINE` — 2-4a |
| `check_answer` 의 화면 알림(7) | 답변 «형식 규칙» 을 언어마다 — 대기열 새 항목 |
| 그 문장의 ko · en | `argparse` 도움말 — 2-5 |

## 3. 설계 판단(설계를 따른다)

| 판단 | 근거 |
|------|------|
| 언어는 `display_language.bind` · `t` — 실행을 시작할 때 한 번 | [DD-RM-88]<!--r640568254027--> · 묶음 2-3b 의 꼴 |
| 다른 도구가 다시 읽는 줄은 사전 밖의 표지로 찾는다 | 2-4a 가 넓힌 [DD-RM-89]<!--r100471352443--> 표 «다시 찾는 표지» 행 |
| 표지를 달기 전의 한국어 줄도 받는다 | 2-3a 의 `*_OLD` 꼴 — 이미 남은 기록 · 열린 세션의 출력 |
| 한국어 문장은 글자 그대로 | 설정이 없는 저장소의 출력이 바뀌지 않는다 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `measure/count_c2_target` | 지난 회차 기록(대본)의 옛 줄을 다시 센다 | 옛 꼴도 받는다 |
| `hooks/surface_check_notice` | 표면 회차를 놓치면 재진입 때 말하지 않는다 · «건너뛴다» 를 놓치면 건너뜀을 지적으로 읽는다 | 표지로 · 대본 재생 시험 |
| 표면 시험 | 화면 문장을 글자로 단언한다 | 이름 단언으로(`tests/message_assert.py`) |

## 5. 물음

**없다** — 2-4 계획의 물음 넷을 사람이 정했다. 결정 원문은 아래 «결정» 이 갖는다.

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 설정 없음 | 이 저장소(→ 한국어)에서 회귀 전체 통과 — 화면 문장이 바뀌지 않는다 |
| V2 | 영어로 | 임시 저장소에 `display_language: en` — `check_surface` · `check_answer` 화면 알림이 영어 |
| V3 | 결합 | 영어 출력에서도 계측이 회차를 세고 hook 이 회차 · 건너뜀을 읽는다 · 옛 한국어 줄도 읽는다 |
| V4 | 사전 대조 · 이름 단언 | 2-1 의 대조 시험 통과 · 바꾼 시험이 이름으로 단언(`IT-47`) |

## 7. 되돌리기

커밋을 되돌린다 — 설정이 없는 저장소는 한국어 그대로다. 표지가 사라지면 결합은 옛 글자로 돌아간다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (2-4a) | `check_docs` 지적 · `HELD_LINE` · 설계 `260` 한 행 | `rule_monitoring/display_language` 의 새 Phase — [짝 계획서](../multilingual_checker_notices/work_plan.md)<!--r797597550677--> |
| (2-4b) | `check_surface` · 결합 셋 · `check_answer` 알림 | 〃(번호는 작업 단계에서 장부) |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 창 · 조정자가 전함) «2-4 물음 1 가 (권장)» · «2-4 물음 2 가 (권장)» · «2-4 물음 3 가 (권장)» · «2-4 물음 4 가 (권장)» | 2-4 계획에서 이 계획서를 나눠 썼다 · 작업 단계는 사람이 다시 연다 |
| 2026-11-20 | 사람의 원문(조정자 창 · 조정자가 전함) «2-4b 열기» · 조정자 «작업 단계 시작» · 장부 발급 `Phase-rule_monitoring.display_language-5` | 계획을 2-4a 들인 결과(`v8.319` · 알림 이름 꼴 · 표지 꼴 · 사전 이름)와 맞댔다 — 어긋남 없음 · 이름은 `check_surface.*` · `check_answer.*`(2-4a 의 `check_docs.*` 와 같은 도구 이름 꼴) · 작업 단계를 열었다 |
| 2026-11-21 | 사람의 원문(조정자 창 · 조정자가 전함) «2-4b 물음 1 가» · 조정자 «들이기 단계 시작(재개)» | 설계 `031` 은 고치지 않고 신선도 쌍 둘을 «고칠 것 없음» 으로 찍었다 · «변경 대상» 에 시험 파일 이름을 더했다 · Phase 5 닫음 · 완료 800차 · 판 그대로(`v8.319`) |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «2-4 물음 1 가 (권장)» | 둘로 나눈다 — 이 묶음은 `check_surface` · 결합 셋 · `check_answer` 알림 |
| 2026-11-20 | «2-4 물음 3 가 (권장)» | `check_answer` 는 알림만 옮긴다 · 언어별 형식 규칙은 대기열 새 항목 |
| 2026-11-20 | «2-4 물음 4 가 (권장)» | 표면 검토자에게 보내는 물음은 이 묶음 밖 — 묶음 3 과 함께 |
| 2026-11-20 | «2-4b 열기»(조정자 창) | 2-4b 작업 단계를 연다 — 조정자 물음 «다음은 무엇을 열까요?»(선택지 «2-4b 열기» · «v8.319 따라가기») 에 대한 답 · 조정자는 «작업 단계를 연다» 로 읽었다 |
| 2026-11-21 | «2-4b 물음 1 가»(조정자 창) | 설계 `031_hook_doc` 723 · 725줄의 «건너뛴다 줄» 문구는 그대로 둔다 — 그 줄의 이름으로 읽는다 · 신선도 쌍 둘을 판정해 찍는다(사슬 멈춤 없음) |
| 2026-11-20 | «오늘은 진행중인 작업이 마무리 되면 여기서 마무리하고, 내일 재개한다.» | 작업 커밋 · 들이기 전 보고에서 멈추고 들이기는 다음 날 |

물음 2 의 결정(설계 한 행)은 2-4a 의 것이라 [짝 계획서](../multilingual_checker_notices/work_plan.md)<!--r797597550677--> 가 갖는다.

## 변경이력

- **2026-11-21** — 들이기 — 사람 결정 · 판 결과를 적고 닫았다(Claude Opus 5.5).

- **2026-11-20** — 최초 작성 — 2-4 계획에서 나눴다(계획 단계 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 글자로 묶인 결합 | 한 도구가 다른 도구의 사람용 문장을 글자 그대로 찾아 판정하는 자리 — 번역하면 깨진다 |
| 다시 찾는 표지 | 다른 hook · 도구가 지난 출력을 찾을 때 쓰는, 언어와 무관한 꼬리표 |
| 표면 검사기 | 외부 검토 모델에게 문서의 겉 규칙을 물어 회차로 기록하는 검사(`check_surface`) |
