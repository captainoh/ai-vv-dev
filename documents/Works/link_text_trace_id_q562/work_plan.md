---
type: work_plan
updated: 2026-12-04
status: closed
tag: t623557227189
---

# 링크 표시 글자 안의 추적 ID — `검사 D15` 와 `D72` 의 충돌을 푼다(Q-562) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-562](../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049--> — 닫을 때 «예정» 칸을 지우고 완료로 옮긴다 |
| **이 걸음** | 닫았다(2026-12-04) — 완료 849차 · 판 `v8.337` · 멈춤 «들이기 앞» · 결과는 [walkthrough](walkthrough.md)<!--r221383422326--> |
| **상위** | 없다 — 착수 판정은 «변경 대상»(설계를 고친다 · [doc-work §1.5]<!--r402430726297--> 차례 1) · 고칠 설계는 4 절 |
| **변경 대상** | 계획 단계 — `documents/Works/link_text_trace_id_q562/work_plan.md` · `documents/Works/link_text_trace_id_q562/work_task.md` · `documents/Works/link_text_trace_id_q562/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄).<br>작업 단계(안 B · 2026-12-04 승인 뒤 경로로 풀어 적음) — 설계 `documents/SDD/020_SDD_rule_monitoring/130_tag_integrity.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 검사기 `scripts/check_docs.py` · 알림 낱말 `scripts/messages/ko.json` · `scripts/messages/en.json` · 도구 `scripts/gen_tags.py` · 시험 `tests/test_check_body_trace_id.py` · 규격 `documents/documentation_system/051_checks.md` · `documents/documentation_system/052_reference.md` · 판 `documents/documentation_system/Changelog/` 새 파일 · `.doccheck.json` · `documents/documentation_system/migration_table.md` · skill `skills/doc-verify/SKILL.md` · `skills/doc-work/references/tag_generators.md` · Phase 파일 넷(`documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_319.md` · `documents/Implementation/tag_tool/gen_tags/feature_task/phase_59.md` · `documents/Implementation/documentation_system/doc_rules/feature_task/phase_216.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_314.md`)과 그 Feature 의 `feature_task.md` 색인(생성물) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · [Q-562](../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049--> 닫기) · 완료 이력 새 항목과 색인 · `documents/documentation_system/CHANGELOG.md`(생성물) · `documents/Works/README.md`(생성물) · `documents/Traceability.md`(생성물) · Tag 사전(생성물) |
| **손대지 않는 것** | 박제 — 변경로그 · 변경이력 · 완료 이력 · `Decisions/` · `Analysis/` · 시험 결과 · 이행표의 지난 판 칸 · 다른 저장소(`triangle_game` 의 그 줄 포함) · 원래 작업 폴더 |
| **제공 · 필요** | 제공 — `check_docs.trace_body_hits` 의 «링크 표시 글자 안» 판정(6.1 의 답에 따라 조용히 하거나 처방을 가른다) · `gen_tags.py --suggest-refs` 가 그 자리를 후보에서 뺀다 / 필요 — `check_docs.link_text_spans`(이미 있다 · `검사 D15` 가 쓴다) |
| **필요한 번호** | 받음(2026-12-04 · 장부 · 조정자 발급) — Phase `rule_monitoring/doc_checker` 319 · `tag_tool/gen_tags` 59 · `documentation_system/doc_rules` 216 · `skills/doc_procedure` 314 · 요구 · 설계 항목 · 시험 항목 · 대기열 새 번호 0 — 필요해지면 멈추고 묻는다 |
| **사슬 항목** | 고친다 — 설계 [DD-RM-102]<!--r498806328453-->(`SDD_RM §13.14`) / 고치지 않는다 — 요구 [SR-259]<!--r407809822659-->(안 B) / 새로 — 없다 |
| **사슬 층 · 멈출 자리** | 멈춤 «계획 승인»(지남) → 멈춤 «설계» → 구현(검사기 · 도구 · 시험) → 시험 계획 판정(고치지 않음 예측) → 규격 · 판 마감 → 멈춤 «들이기 앞» |
| **승인** | 계획 승인(2026-12-04) — 조정자 «Q-562 계획 승인 — 6.1 안 B, 6.3 v8.337» · 사람의 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안에서 조정자 AI 세션이 승인 · 6.2 는 해당 없음(안 B) |
| **판 올림 예측** | 올린다 — `v8.337`(6.3 · 마감 때 `doc-edition` 으로 다시 판정) |
| **검사 무게** | 보통 — 검사 코드 하나의 판정 갈래 · 도구 후보 한 갈래 · 사슬 한두 층 · 회귀 시험(`check_all` 13단계가 돈다) |
| **계획 점검 물음 둘** | 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 — 있다: `skills/doc-verify/SKILL.md` 의 `D72` 행(처방) · `skills/doc-work/references/tag_generators.md`(본문 추적 ID 를 고치는 차례) — 처방이 바뀌는 안 B 에서만 고친다(5 절) / 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 — 없다: `tests/test_check_body_trace_id.py` 는 fixture 저장소로 실물을 돌린다 |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 검사기 · Tag 도구 · 규격은 끝난 뒤에도 고쳐 나가는 Feature 가 키운다 · 이 폴더는 한 번 끝나는 묶음과 조율표를 갖는다 |
| **자리 판정** | `doc-place` 의 차례대로 — 자리가 넷(`doc_checker` · `gen_tags` · `doc_rules` · 이 폴더)이라 조율형 · 검사기와 규격을 고쳐 작은 지시([작은지시]<!--r330907604190-->)가 아니다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261204-5` · 가지 `aas-worker-20261204-5` · 바탕 `8182e321`(`v8.336`) · 병렬 가지가 아니다(세션 시작 hook) |
| **진척** | [work_task.md](work_task.md)<!--r958977885426--> · 결과는 [walkthrough](walkthrough.md)<!--r221383422326--> |
| **작성** | 2026-12-04 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 무엇을 바라나

**사람의 원문**(2026-12-04 · 조정자 AI 세션 창 · 조정자 전달): «Q-562 지금 열어줘».
대기열 등록 때의 원문: 물음 «검사기 후보 둘(D15·D72 충돌, 줄임꼴 ID)을 aas 대기열에 올릴까요?» 에 «둘 다 올림».
위임: «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» — 계획 승인과 사슬 층 승인은 조정자 AI 세션이 한다.

**문제** — 링크의 표시 글자 안에 적은 추적 ID 에서 두 검사가 반대를 요구한다.

- `검사 D72` 는 사슬 문서 본문의 맨 추적 ID 를 참조 Tag `[ID]<!--r번호-->` 로 쓰라 한다(체계 [본문인용]<!--r964247790710-->).
- `검사 D15` 는 링크 표시 글자 «안» 에 Tag 를 두지 말라 한다(판정 갈래 `D15.tag_in_link_text`).
- 실례: `triangle_game` 의 `documents/Integration_Test/Integration_Test.md:454` — 시험 결과로 가는 링크의 표시 글자 안 `` `SR-0136` `` 이다. <!--tag:no_check-->
  그쪽 작업자는 백틱으로 두고 경고 기준선이 받게 했다(`triangle_game` 커밋 `0cbeb9f1`).

**조정 쪽 기울기**: 방안 (가) + (나) — 검사와 제안 도구가 같은 자리를 보게.

## 2. 범위

| 포함 | 제외 |
|------|------|
| `검사 D72` 의 «링크 표시 글자 안» 판정 · `--suggest-refs` 후보 · 그 판정을 적은 설계 · 규격 · 시험 · 판 마감 | `검사 D15` 의 판정(그대로 둔다) · 줄임꼴 ID([Q-563](../../Project_Task/completed_841_870/entry_2026-12-04_q563_short_form_trace_id.md)<!--r714202368572--> 는 이 일 밖) · 따르는 저장소의 따라가기 · `gen_tags --convert-links` |

## 3. 관련 자리를 훑은 결과 (2026-12-04)

**사실** — 코드와 문서에서 직접 확인했다.

- **(나) 는 (가) 의 결과로 저절로 따라온다** — `gen_tags.py` 의 `trace_candidates()` 는 `check_docs.trace_body_hits()` 를 그대로 부른다(`gen_tags.py` 1834 행 주석 «읽는 자리는 하나다»).
  - 결과: `trace_body_hits` 에서 그 자리를 빼면 `검사 D72` 와 `--suggest-refs` 가 함께 조용해진다. (나) 만 따로 하려면 판독을 두 벌로 갈라야 한다.
  - 확신도: 확인했다(코드).
- **지금의 도구 사슬이 `검사 D15` 위반을 «만든다»** — fixture 로 재현했다.
  - 링크 표시 글자 안 `` `SR-17` `` → `--suggest-refs` 가 후보로 낸다 → `--apply-refs` 가 `[회귀 20회차 · [SR-17]<!--r…--> 실제 기기](r.md)` 로 바꾼다 → 링크 표시 글자 안 Tag(`D15.tag_in_link_text`). <!--tag:no_check-->
  - 결과: (나) 는 «하면 좋은 것» 이 아니라 도구의 결함 고침이다. 어느 안을 고르든 든다.
  - 재현 스크립트: 세션 scratchpad `repro_q562.py`(저장소 밖 · 남기지 않는다).
- **링크 표시 글자를 가르는 정본이 이미 있다** — `check_docs.link_text_spans()`(`검사 D15` 와 `gen_tags` 가 함께 쓴다 · DD-TT-07).
  - 결과: 새 판독을 만들지 않고 그것을 재사용한다(작업 원칙 [WP-3.7]<!--r599264244146-->).
- **이 저장소의 시험 계획은 이미 «링크 뒤 Tag» 꼴을 쓴다** — `documents/Integration_Test/Integration_Test.md` §3 결과 색인: `[결과](results/…)<!--r…--> — [IT-53]<!--r…-->(…)`. <!--tag:no_check-->
  - 결과: 같은 자리를 두 검사가 모두 조용한 꼴로 쓰는 본보기가 있다 — 안 B 의 근거다(6.1).
- **요구 [SR-259]<!--r407809822659--> 의 문장** — «사슬 문서의 본문에서 추적 ID 를 가리키면 그 자리에 참조 Tag 가 있고 …» · «가리킴이 아닌 자리는 대상이 아니다 — 본보기 · 변경이력 · 원문 인용 · 이미 Tag 와 나란히 보이는 자리 · 번호 구간 · 생성물».
  - 결과: 링크 표시 글자 안의 ID 는 그 목록에 없다. 그 자리를 «가리킴이 아니다» 로 빼려면(안 A) 요구 문장을 고칠지부터 판정해야 한다.
  - 확신도: 문장은 확인했다 · «링크 표시 글자 안의 ID 가 가리킴인가» 는 판단이다.

## 4. 고칠 자리

| 층 | 자리 | 안 A | 안 B |
|---|---|---|---|
| 요구 | `SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md` [SR-259]<!--r407809822659--> | «가리킴이 아닌 자리» 에 한 구절(6.2) | 고치지 않는다 |
| 설계 | `SDD/020_SDD_rule_monitoring/130_tag_integrity.md` 13.14 · 13.14.1 | 조용한 자리 «열째» 한 행 | 규칙 한 줄 — 처방 갈래 · 링크 뒤 Tag 면 조용 · 후보 밖 |
| 검사기 | `scripts/check_docs.py` `trace_body_hits` · `check_trace_id_body` | 링크 표시 글자 안을 건너뛴다 | 짚되 처방을 가르고, 링크 뒤에 같은 ID 의 Tag 가 있으면 조용 |
| 알림 낱말 | `scripts/messages/ko.json` · `en.json` | 고치지 않는다 | 새 낱말 하나(링크 뒤로 옮기는 처방) |
| 도구 | `scripts/gen_tags.py` `trace_candidates` | 고치지 않는다(판독이 하나라 따라온다) | 그 자리를 후보에서 빼고 까닭을 표준 오류로 알린다 |
| 시험 | `tests/test_check_body_trace_id.py` | 조용함 · 후보 없음 시험 | 처방 · 조용함 · 후보 없음 시험 |
| 규격 | `documentation_system/051_checks.md` `D72` 행 · `052_reference.md` [본문인용]<!--r964247790710--> 표 | «대상 밖» · 조용한 자리 수 | «처방» 한 줄 |
| 판 | 변경로그 새 파일 · `.doccheck.json` · `migration_table.md` 새 칸 | 6.3 | 6.3 |
| skill | `skills/doc-verify/SKILL.md` `D72` 행 · `skills/doc-work/references/tag_generators.md` | 고치지 않는다(예측) | 처방 한 구절 |

**시험 계획**(`Integration_Test/Integration_Test.md`)은 고치지 않는다(예측) — `검사 D72` 를 재는 시험 항목이 없다.
**`검사 D15`** 는 어느 안에서도 고치지 않는다 — 그쪽 규칙(경로는 링크 안 · 열쇠는 링크 밖)이 이미 옳다.

## 5. 차례

| # | 걸음 | 멈춤 |
|---|---|---|
| 1 | 계획 승인 — 6 절의 답 | 여기 |
| 2 | (안 A) 요구 [SR-259]<!--r407809822659--> 한 구절 · SyRS 변경이력 | 멈춤 «요구» |
| 3 | 설계 13.14 · 13.14.1 · SDD 변경이력 | 멈춤 «설계» |
| 4 | 검사기 · 알림 낱말 · 도구 · 시험 — Phase `doc_checker` · `gen_tags` | 회귀 시험 통과 |
| 5 | 규격 `051` · `052` · (안 B) skill 두 자리 — Phase `doc_rules` (· `doc_procedure`) | — |
| 6 | 판 마감 `v8.337` — `doc-edition` 여덟 걸음 · 이행표 칸은 마지막 | — |
| 7 | 닫기 — walkthrough · 진척 · [Q-562](../../Project_Task/completed_841_870/entry_2026-12-04_q562_link_text_trace_id.md)<!--r534670422049--> 완료로 · `check_all` | 멈춤 «들이기 앞» |

## 6. 정할 것

### 6.1 방안 — 안 A 인가 안 B 인가 (권고: 안 B)

| | 안 A — (가) + (나) | 안 B — 처방을 가르고 + (나) |
|---|---|---|
| 무엇 | `검사 D72` 가 링크 표시 글자 안을 건너뛴다(조용한 자리 열째) · 판독이 하나라 후보도 따라 빠진다 | `검사 D72` 가 그 자리를 계속 짚되 처방을 «링크 뒤에 `[ID]<!--r번호-->`» 로 보인다 · 같은 줄 그 링크 뒤에 같은 ID 의 Tag 가 있으면 조용하다 · 후보는 내지 않는다 |
| 가리킨 요구의 내용이 마우스로 보이나 | 안 보인다 — 맨 글자 그대로 남는다 | 보인다 — 링크 뒤 Tag 가 보인다 |
| 요구 층 | [SR-259]<!--r407809822659--> 의 «가리킴이 아닌 자리» 를 고칠지 판정 — 멈춤 하나 더 | 고치지 않는다 — 요구 문장 그대로 |
| 따르는 저장소 | 할 일 없다 — 경고가 줄기만 한다 | 원하면 그 줄을 «링크 뒤 Tag» 로 옮긴다 — 안 해도 기준선이 받는다 |
| 크기 | 작다 | 조금 크다 — 알림 낱말 · 조용함 판정 한 갈래 · skill 두 구절 |

- **권고: 안 B**
  - 근거: [SR-259]<!--r407809822659--> 의 목적이 «마우스를 올리면 그 내용이 보이게» 다(사람의 원문 · 2026-12-04). 링크 표시 글자 안의 ID 도 요구를 가리키므로 안 A 는 그 목적을 그 자리에서 버린다.
  - 근거: 두 검사가 모두 조용한 꼴(링크 뒤 Tag)이 이미 있고 이 저장소 시험 계획이 그 꼴을 쓴다(3 절). `검사 D15` 의 처방도 «열쇠는 링크 밖» 이라 두 처방이 한 방향이 된다.
  - 근거: 요구를 고치지 않아 사슬 멈춤이 하나 준다.
  - 조건: 링크 표시 글자가 결과 파일의 제목을 옮긴 것이라 그 글자를 바꾸기 싫은 경우가 있다 — 그래서 «ID 를 빼라» 가 아니라 «링크 뒤에 Tag 를 더하면 조용» 으로 한다.
  - 확신도: 중간 — 조정 쪽 기울기(안 A)와 다르다. 안 A 가 값이 싸고 따르는 쪽 할 일이 없다는 장점은 그대로다.
- **어느 안이든 (나) 는 든다** — 지금 도구가 `검사 D15` 위반을 만든다(3 절 재현).

### 6.2 (안 A 일 때만) 요구 [SR-259]<!--r407809822659--> 를 고치나

- 권고: 고친다 — «가리킴이 아닌 자리» 목록에 «링크의 표시 글자(그 링크의 이름)» 를 한 구절로 더한다.
  - 근거: 요구가 «어느 자리를 어떻게 가르는지는 설계가 갖는다» 고 하지만, 그 앞의 목록이 «가리킴이 아닌 자리» 의 종류를 열거한다. 종류가 하나 느는데 요구가 모르면 요구와 설계가 갈린다.
  - 확신도: 중간 — 설계만 고쳐도 된다고 볼 여지가 있다.

### 6.3 판 — `v8.337` 을 낸다

- 판정: 올린다([판올림판정]<!--r822839541044--> «쓸 수 있는 것이 늘거나 줄었다»).
  - 안 A: 링크 표시 글자 안의 맨 ID 가 «허용된 꼴» 이 된다.
  - 안 B: 링크 뒤 Tag 로 조용해지는 꼴이 새로 생기고, 그 자리의 처방이 바뀐다.
  - «새로 울 수 있다» 는 어느 안에서도 아니다 — 경고가 늘지 않는다. 코드 표의 `D72` 판은 `v8.336` 그대로 둔다.
- 따르는 쪽 이행: 밟을 것은 없다 — 이행표 칸은 «알아야 할 것» 만 적는다.
  - 안 A: 그 자리가 조용해진다 · 기준선이 줄면 `--update-baseline` 은 사람이 읽은 뒤.
  - 안 B: `triangle_game` 의 그 줄은 «링크 뒤 `[SR-0136]<!--r번호-->`» 로 옮기면 조용해진다 — 안 옮겨도 기준선이 받는다. <!--tag:no_check-->
  - `triangle_game` 의 줄을 Tag 꼴로 «되돌리는» 것(링크 표시 글자 안에 Tag)은 어느 안에서도 하지 않는다 — `검사 D15` 오류다.
  - 따르는 저장소의 따라가기는 이 일 밖이다(지시서).

### 6.4 필요한 번호

| 종류 | 개수 | 용도 |
|---|---|---|
| Phase `rule_monitoring/doc_checker` | 1 | 검사기 · 알림 낱말 · 시험 |
| Phase `tag_tool/gen_tags` | 1 | `--suggest-refs` 후보에서 뺌(안 A 는 시험만 · 안 B 는 코드와 시험) |
| Phase `documentation_system/doc_rules` | 1 | 규격 `051` · `052` · 판 `v8.337` |
| Phase `skills/doc_procedure` | 안 B 면 1 | `doc-verify` · `tag_generators.md` 처방 구절 |
| 요구 · 설계 항목 · 시험 항목 · 대기열 | 0 | [SR-259]<!--r407809822659--> · [DD-RM-102]<!--r498806328453--> 를 고친다 · 새 항목 없음 |

완료 이력 차수는 닫을 때 생성기가 정한다.

## 7. 검증 계획

| # | 항목 | 통과 기준 |
|---|---|---|
| V1 | 충돌 자리 | 사슬 문서 본문의 링크 표시 글자 안 ID — 안 A: `D72` 0 · 안 B: `D72` 1 이고 처방이 «링크 뒤» |
| V2 | 안 B 의 조용함 | 같은 줄 그 링크 뒤에 같은 ID 의 Tag 가 있으면 `D72` 0 · `D15` 0 |
| V3 | 도구 | 그 자리가 `--suggest-refs` 후보에 없고 `--apply-refs` 뒤에 `D15.tag_in_link_text` 가 없다 |
| V4 | 다른 자리 무영향 | 기존 `tests/test_check_body_trace_id.py` 전부 통과 |
| V5 | 이 저장소 | `check_all` — `D72` 0 유지 · 경고 기준선이 «늘었다» 없음 |

## 8. 되돌리기

검사기 한 갈래 · 도구 한 갈래 · 문서 구절이라 커밋을 되돌리면 원복된다.
판 `v8.337` 을 낸 뒤 되돌리면 판을 하나 더 내 걷는다(판 번호는 다시 쓰지 않는다).

## 변경이력

- **2026-12-04 (3차)** — 닫았다 — 완료 849차 · 판 `v8.337`(Claude Opus 5.5 · 작업자 AI 세션).

- **2026-12-04 (2차)** — 계획 승인(안 B · `v8.337`) — 머리글의 이 걸음 · 변경 대상(경로) · 번호 · 사슬 항목 · 멈출 자리 · 승인 행을 맞췄다(Claude Opus 5.5).

- **2026-12-04** — 최초 작성 — 관련 자리 훑음 · 재현 · 정할 것 넷(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 링크 표시 글자 | `[글자](경로)` 에서 대괄호 안 — 화면에 보이는 링크의 이름 |
| 참조 Tag | `[ID]<!--r번호-->` — 마우스를 올리면 가리킨 절의 내용이 보이는 표기 |
| 처방 | 검사 알림이 «이렇게 고치라» 고 보이는 길 |
| 기준선(baseline) | 지금 있는 경고 수를 굳혀 두고 늘어날 때만 알리는 장치 |
| 조용한 자리 | 검사가 일부러 보지 않는 자리 |
