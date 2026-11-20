---
type: work_plan
updated: 2026-11-20
status: draft
tag: t797597550677
---

# 묶음 Q-509-2-4a — 검사 지적을 표시 언어로 · 도구 사이 결합에 언어와 무관한 표지 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-4a 만 · 2-4b(표면 검사기 · 결합 셋 · 답변 측정 알림)는 [짝 계획서](../multilingual_surface_notices/work_plan.md)<!--r269014180164--> · 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `scripts/check_docs.py`(지적 `Finding` 에 알림 이름과 값 · 지적 문장을 사전에서 · 화면 알림 · `[판 거름]` 줄에 표지) |
| **변경 대상** | `scripts/check_all.py`(`HELD_LINE` 을 표지로 찾는다) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `D6.*` 처럼 검사 코드 + 갈래 — en 도 이 묶음) |
| **변경 대상** | 위 도구의 시험 — 지적 문장을 단언하던 줄(68 파일 · 한글 든 `.message` 단언 117 줄 · 2026-11-20 셈 · 2-4b 몫이 섞인 하한)을 이름 단언으로 |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/260_display_language.md`([DD-RM-89]<!--r100471352443--> 표 «다시 찾는 표지» 행을 «hook 이나 도구가 다른 hook · 도구의 출력을 다시 읽는 자리» 로 넓힌다 — 물음 2 가) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` — 사슬 · 멈춘다 |
| **변경 대상** | `documents/Implementation/rule_monitoring/display_language/feature_task/`(새 Phase 한 편 — 번호는 작업 단계에서 장부) · `documents/Implementation/rule_monitoring/display_language/feature_plan.md`(만드는 차례 2 의 진행) |
| **변경 대상** | `documents/Works/multilingual_checker_notices/work_plan.md` · `documents/Works/multilingual_checker_notices/work_task.md` · `documents/Works/multilingual_checker_notices/walkthrough.md` |
| **고치지 않는 것** | `scripts/check_surface.py` · `hooks/surface_check_notice.py` · `scripts/measure/count_c2_target.py` · `scripts/check_answer.py`(2-4b) · 검사가 «무엇을» 짚는지(판정 · 문턱 · 검사 코드) · 경고 기준선(검사 코드로 센다 — [DD-RM-89]<!--r100471352443--> 표 «검사의 지적») · 문서 낱말을 찾는 정규식 · 표면 검토자에게 보내는 물음(물음 4 가 — 묶음 3) · `argparse` 도움말(2-5) · 규격 문서(한국어 — 결정) |
| **차례** | 2-4a 먼저 들인다 — 사슬 멈춤(설계 `260` 행)이 이 묶음에 있고 2-4b 의 결합 셋이 그 규범을 따른다 |
| **짝 묶음과 겹치는 변경 대상** | **겹친다** — `scripts/messages/ko.json` · `en.json`(둘 다 이름을 더한다) · `display_language/feature_plan.md`(둘 다 진행을 적는다) · 들이기 공유 파일(`Project_Task.md` · `.doc_provenance.json` · `.ledger/root/`) · **겹칠 수 있다** — `check_docs` 와 `check_surface` 를 함께 부르는 시험 몇(`test_check_surface.py` · `test_head_table_region.py` · `test_device_config.py` · `tests/mutate.py` — 2026-11-20 `grep`) · **안 겹친다** — 도구 파일(`check_surface` 는 `check_docs` 의 함수 둘만 가져다 쓰고 이 묶음은 그 함수를 고치지 않는다) |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Implementation/rule_monitoring/display_language/feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 검사 지적이 표시 언어로 · 도구 사이 결합 넷이 표지로 · 필요 — 묶음 2-1 의 `display_language.bind` · `t` · 2-3a 의 표지 꼴 · `tests/message_assert.py` |
| **사슬 항목** | 새 번호 없음 — 설계 `DD-RM-88` ~ `90` 을 Feature `rule_monitoring/display_language` 가 이미 받는다 · 설계 한 행을 고친다(번호 없음 · 멈춤 «Q-509 묶음 2-4a SDD 260») |
| **새 Feature** | 없음 |
| **판 올림 예측** | 안 올림(추정) — 검사가 짚는 대상 · 검사 코드 · 문턱 · 설정 열쇠가 그대로다. 지적의 «문장» 은 규격이 아니다(규격 [체계 §5.6]<!--r111260224460--> 은 검사 코드와 뜻을 갖는다). `--json` 출력에 알림 이름 칸이 «더해지면» 따르는 쪽이 쓸 수 있는 것이 는다 — 그 칸을 두는지는 작업 단계에서 정하고 들이기 때 판을 다시 판정한다 |
| **검사 무게** | 무거움 — `check_docs` 의 지적 자리 187(검사 코드 101) · 시험 최대 68 파일 · 회귀 전체 · `check_all` · 영어 저장소 실행 |

---

## 1. 배경 · 목적

묶음 2-1 ~ 2-3 이 바탕 · 설치 안내 · 도구 · hook 의 알림을 표시 언어로 옮겼다(완료 793 · 795 · 797 · 798차).
남은 화면 문장의 큰 덩어리는 **검사기**다 — `check_docs` 의 지적 문장은 hook 되먹임(`H2`)과 `check_all` 이 그대로 싣는다.
영어 저장소에서 hook 은 영어로 말하는데 그 아래 지적 본문만 한국어로 나온다(2026-11-20 실행 확인).

이 묶음은 그 문장과, 2-3 이 찾아 넘긴 **글자로 묶인 결합 넷**을 다룬다.

| 결합 | 읽는 쪽 | 읽히는 쪽 |
|---|---|---|
| `HELD_LINE` | `check_all` — «[판 거름] 거른 지적 N건 …» 을 정규식으로 | `check_docs` 의 판 거름 줄 |
| `SUMMARY` | `measure/count_c2_target` — «[표면] … 물음 N · 지적 N» | `check_surface` 의 회차 줄 |
| «건너뛴다» 거르기 | `hooks/surface_check_notice` | `check_surface` 의 건너뜀 줄 |
| `FINDING` | 같은 hook — «지적 [1-9]» 로 재진입 때 말할지 | `check_surface` 의 회차 줄 |

넷 다 읽히는 쪽 문장을 사전으로 옮기는 순간 조용히 꺼진다 — 2-3a 가 hook 에 세운 규범(언어와 무관한 표지)을 도구 사이로 넓혀 막는다(물음 2 가).
**이 묶음은 첫 줄 `HELD_LINE` 과 그 규범을 맡는다** — 나머지 셋은 [짝 계획서](../multilingual_surface_notices/work_plan.md)<!--r269014180164--> 가 맡는다(물음 1 가).

## 2. 범위

| 포함 | 제외 |
|------|------|
| `check_docs` 의 지적 문장 · 화면 알림(한글 든 지적 자리 186 · 출력 33 · 2026-11-20 셈) | 검사가 짚는 대상 · 문턱 · 검사 코드 |
| `HELD_LINE` 을 표지로 · 설계 `260` 의 규범 한 행 | `check_surface` · 결합 셋 · `check_answer` — 2-4b |
| 그 문장의 ko · en | 검토자에게 보내는 물음 · 기록 파일 문장 — 묶음 3 · `argparse` 도움말 — 2-5 |

**셈의 근거**: AST 로 `Finding(...)` 호출과 그 안의 한글 문자열을 셌다 — 지적 자리 187 중 186 이 한글 문장을 담는다.

## 3. 설계 판단(설계를 따른다)

| 판단 | 근거 |
|------|------|
| 지적은 검사 코드와 함께 알림 이름을 갖는다 — 기준선은 검사 코드로 센다 | [DD-RM-89]<!--r100471352443--> 표 «검사의 지적» |
| 이름은 검사 코드 + 갈래(`D6.closed_queue`) | 같은 표 «이름의 꼴» · 묶음 2 계획 결정 |
| 언어는 `display_language.bind` · `t` — 검사를 시작할 때 한 번 | [DD-RM-88]<!--r640568254027--> · 묶음 2-3b 의 꼴 |
| 한국어 문장은 글자 그대로 | 설정이 없는 저장소의 출력이 바뀌지 않는다 |
| 받는 Feature 는 `rule_monitoring/display_language` | 그 계획서 «만드는 차례» 2 |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `hooks/doc_check_notice.py` | `Finding.message` 를 그대로 싣는다 | 고치지 않는다 — 문장이 사전에서 와도 같은 칸이다 |
| `check_all` 의 `HELD_LINE` | 판 거름 줄을 글자로 찾는다 · 못 찾으면 거른 지적이 요약에서 빠져 «거짓 통과»(지키는 시험 `TestCodeMarkInSummary`) | 물음 2 |
| 시험 68 파일 | 지적 문장을 글자로 단언한다 | 이름 단언으로(`tests/message_assert.py`) |
| `export_public` | `check_all` 출력을 기준 사본과 줄 단위로 맞댄다 | 두 쪽이 같은 언어로 돌아 그대로 |

## 5. 물음 — 사람이 정했다(2026-11-20 · 넷 다 가 · 아래 «결정»)

| # | 물음 | 권고(채택) | 다른 안 |
|:-:|---|---|---|
| 1 | **묶음을 나누나** — `check_docs` 지적 자리 187 · 시험 68 파일이 한 덩어리로 크다 | **가)** 2-4a `check_docs` 지적과 `HELD_LINE` · 2-4b `check_surface` · 결합 셋(`SUMMARY` · «건너뛴다» · `FINDING`) · `check_answer` 화면 알림 | 나) 한 번에 |
| 2 | **도구 사이 결합도 표지로** — 2-3a 의 규범은 «hook 이 대본에서 다시 찾는» 자리만 말한다. 결합 넷은 «도구가 다른 도구의 출력을 읽는» 자리라 설계에 규칙이 없다 | **가)** 설계 `260` [DD-RM-89]<!--r100471352443--> 표 «다시 찾는 표지» 행을 «hook 이나 도구가 다른 hook · 도구의 출력을 다시 읽는 자리» 로 넓힌다(사슬 — 멈춘다) | 나) 설계를 고치지 않고 그 자리들이 기계용 출력(`--json`)을 읽게 바꾼다 — `check_surface` 에 그 출력이 없어 새로 만든다 |
| 3 | **답변 측정(`check_answer`)** — 알림 일곱은 옮기기 쉽다. 그러나 그 «형식 규칙»(지칭어 표지 · 볼드 예산 등)은 한국어 답변을 전제로 한다 — 영어 답변에 무엇을 잴지는 요구 · 설계에 없다 | **가)** 이 묶음은 알림 일곱만 옮기고, 언어별 형식 규칙은 대기열에 새 항목(사슬부터) | 나) 이 묶음에서 사슬부터 세운다(요구 · 설계 · 시험 계획 층 멈춤) |
| 4 | **표면 검토자에게 보내는 물음**(`gen_surface_prompt` · `surface_candidates` — 외부 검토 모델이 읽는 문장 · 규칙 문서를 인용) | **가)** 이 묶음 밖 — 사람이 읽는 화면 문장이 아니고 규칙 문서(한국어)를 인용하므로 문서 언어(묶음 3)와 함께 | 나) 이 묶음에서 사전으로 |

### 5.1 대기열에 등록할 후보(물음 3 가) — 번호는 조정자 AI 세션이 장부로 발급한다

**아직 등록하지 않았다.** 들이기 때 조정자 AI 세션이 번호를 주면 `Project_Task.md` 에 올린다.

| 칸 | 문장 |
|---|---|
| 무엇 | 답변 측정(`check_answer`)의 형식 규칙을 표시 언어마다 정한다 — 사슬(요구 → 설계 → 시험 계획)부터 |
| 지금 깨지는 것 | 측정 규칙이 한국어 답변을 전제로 한다 — 지칭어 표지 사전(`체계` · `SyRS` …) · 볼드 예산 · 한글 2칸 폭 셈. 영어 답변에 무엇을 잴지는 요구 · 설계에 없어, 영어 저장소에서는 맞지 않는 잣대로 재거나 재야 할 것을 못 잰다(확신도: 추정 — 영어 답변으로 돌려 보지 않았다) |
| 트리거 | 사람이 영어(`display_language: en`) 저장소에서 답변 측정을 쓰기 시작할 때 · 또는 `Q-509` 묶음 3(문서 언어)을 열 때 |

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 설정 없음 | 이 저장소(→ 한국어)에서 회귀 전체 통과 — 지적 문장이 바뀌지 않는다 · 경고 기준선이 그대로다 |
| V2 | 영어로 | 임시 저장소에 `display_language: en` — `check_docs` · hook 되먹임 · `check_all` 요약의 지적이 영어 |
| V3 | 결합 | 영어 출력에서도 `check_all` 이 거른 지적을 요약에 싣는다(`TestCodeMarkInSummary`) |
| V4 | 사전 대조 · 이름 단언 | 2-1 의 대조 시험 통과 · 바꾼 시험이 이름으로 단언(`IT-47`) |

## 7. 되돌리기

커밋을 되돌린다 — 설정이 없는 저장소는 한국어 그대로다. 표지가 사라지면 결합은 옛 글자로 돌아간다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| (2-4a) | `check_docs` 지적 · `HELD_LINE` · 설계 `260` 한 행 | `rule_monitoring/display_language` 의 새 Phase(번호는 작업 단계에서 장부) |
| (2-4b) | `check_surface` · 결합 셋 · `check_answer` 알림 | 〃 — [짝 계획서](../multilingual_surface_notices/work_plan.md)<!--r269014180164--> |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 AI 세션이 전함) «2-4 계획 열기» | 이 계획서를 썼다 · 물음 넷을 조정자 AI 세션에게 보고 |
| 2026-11-20 | 사람의 원문(조정자 창 · 조정자가 전함) «2-4 물음 1 가 (권장)» · «2-4 물음 2 가 (권장)» · «2-4 물음 3 가 (권장)» · «2-4 물음 4 가 (권장)» | 계획서를 2-4a(이 문서) · 2-4b(짝 계획서)로 나눴다 · 사슬 멈춤을 2-4a 에 두었다 · 물음 3 의 대기열 후보를 적었다(등록은 조정자) · 작업 단계는 사람이 다시 연다 |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «2-4 물음 1 가 (권장)» | 둘로 나눈다 — 2-4a `check_docs` 지적 + `HELD_LINE` / 2-4b `check_surface` · 결합 셋 · `check_answer` 알림 |
| 2026-11-20 | «2-4 물음 2 가 (권장)» | 설계 `260` [DD-RM-89]<!--r100471352443--> 표 «다시 찾는 표지» 행을 «hook 이나 도구가 다른 hook · 도구의 출력을 다시 읽는 자리» 로 넓힌다 — 사슬 · 멈춘다 |
| 2026-11-20 | «2-4 물음 3 가 (권장)» | `check_answer` 는 알림만 옮긴다(2-4b) · 언어별 형식 규칙은 대기열 새 항목(사슬부터 · 위 «대기열에 등록할 후보» 절) |
| 2026-11-20 | «2-4 물음 4 가 (권장)» | 표면 검토자에게 보내는 물음은 이 묶음 밖 — 묶음 3 과 함께 |
| 2026-11-20 | «2-4 계획 열기» | `Q-509` 칸 트리거(사람이 구현 묶음 2-4 계획을 열 때)가 찼다 |

## 변경이력

- **2026-11-20 (2차)** — 물음 넷을 정하고 2-4a 로 좁혔다 · 2-4b 는 짝 계획서로 나눴다 · 대기열 후보를 적었다(Claude Opus 5.5).

- **2026-11-20** — 최초 작성(계획 단계 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 지적 | 검사기가 문서에서 짚은 한 건 — 검사 코드 · 자리 · 문장을 갖는다 |
| 글자로 묶인 결합 | 한 도구가 다른 도구의 사람용 문장을 글자 그대로 찾아 판정하는 자리 — 번역하면 깨진다 |
| 거짓 통과 | 실제로는 걸러진 지적이 있는데 요약에서 사라져 «통과» 로 보이는 상태 |
