---
type: phase
updated: 2026-11-23
status: closed
tag: t688905268324
---

## Phase 87 ✅ — 답변의 언어 — 표지는 언어마다 낱말을 다 받는다 · 기록 언어 칸 · 지적 문장 사전 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r768323328709--> · 앞 Phase [86](phase_86.md)<!--r765438623786--> · 경위: [Q-519 계획서](../../../../Works/answer_measure_by_language/work_plan.md)<!--r216745567149--> |
| **대기열** | `Q-519` 의 구현 몫 |
| **이행** | 감시 설계 [DD-RM-94]<!--r793592764664--> — 요구 [SR-230]<!--r919976871681--> |
| **변경 대상** | `scripts/check_answer.py` · `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_check_answer.py` |
| **상태** | 닫았다(2026-11-23) — 조정자 위임 승인 «Q-519 작업 멈춤» · 판 `v8.323` · [완료 806차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q519_answer_marker_language.md)<!--r765510127250--> · 배포는 원래 작업 폴더에서 `fast-forward` 뒤 `sync_all` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-2` |

### 조정 기록

조정 기록은 [진척](../../../../Works/answer_measure_by_language/work_task.md)<!--r121542632590--> 이 갖는다.

### 1. 무엇을 했나

조정자 위임 승인 «Q-519 시험 계획 층» 뒤다 — 사슬 층 넷(요구 · 설계 · 시험 계획 · 운용은 고치지 않음)은 같은 가지에 먼저 커밋했다.

- **낱말표** — 두 언어 표에 «지칭어 표지» 갈래 여섯 이름(`mark.section` · `mark.ref.*` 다섯)을 더했다.
  한국어 갈래는 `check_docs` 의 `REF_CLASSES` · `SECTION_MARKS` 와 같은 낱말 · 같은 차례다 — `check_docs` 는 고치지 않았다(두 벌을 시험으로 묶음 · 조정자 위임 결정).
  영어 낱말은 아래 표다 — «체계» 는 `system`(조정자 위임 결정 — en 알림 사전이 이미 «system §» 꼴).
- **`check_answer.py`** — `language_marks` 가 고를 수 있는 모든 언어의 낱말을 표지에 더한다(고르지 않는다).
  `has_mark` 가 새로 더한 라틴 글자 낱말만 낱말 경계로 읽는다 — 한국어 낱말 · 원래 낱말은 종전대로 글자 포함.
  `answer_language` 가 기록 칸 `lang` 을 낸다(한글 든 줄 비율 — 판정에 쓰지 않는다).
  `judge` · `measure` 의 지적 문장 일곱 이름을 사전(`check_answer.finding.*`)으로 옮겼다 · 예시 표지는 `marker_example` 이 표시 언어의 «쓰는 낱말» 로 짓는다.

| 갈래 | 한국어 | 영어 |
|---|---|---|
| `mark.section` | 체계 · SyRS · SDD · MRS · OCD · 계획서 · 명세 · 이 문서 · ADR | system · SyRS · SDD · MRS · OCD · plan · specification · this document · ADR |
| `mark.ref.principle` | 작업 원칙 · 원칙 | principle |
| `mark.ref.check_code` | 검사 · 코드 | check code |
| `mark.ref.hook` | hook · 훅 | hook |
| `mark.ref.variant_sample` | 변종 · 표본 | variant · sample |
| `mark.ref.edition` | 체계 · 설계도 · SDD · 이 문서 | system · blueprint · SDD · this document |

### 2. 계획대로 되지 않은 것 — 흔한 말

조정자 지시는 «흔한 말 시험이 걸리면 `check code` 꼴로 좁히고 보고» 였다.
글자 포함으로 받던 첫 판에서 한국어 문장 일곱 중 여섯이 표지로 읽혀 지적을 놓쳤다(2026-11-23 재 봄) — `checkout` · `explanation` · `filesystem` · `sampled` 처럼 **낱말 안에 든** 경우가 넷, `check` 가 홀로 선 경우가 하나다.

- 대응: 새로 더한 라틴 글자 낱말을 낱말 경계로만 읽게 했다(넷이 풀림) · `check` 를 `check code` 로 좁혔다(하나가 풀림).
- 남은 것: `이번 plan 에서 §2 를` 처럼 `plan` 이 홀로 선 한국어 문장은 여전히 표지로 읽힌다 — 그대로 둔다(조정자 위임 결정 «Q-519 작업 멈춤» (1)).
- 낱말 경계는 설계 [DD-RM-94]<!--r793592764664--> 규범 1 에 한 줄로 올렸다(같은 결정 (2)).

### 3. 확인

| 무엇 | 결과 |
|---|---|
| 새 시험 `AnswerLanguage` 다섯(`tests/test_check_answer.py` — 시험 IT-51) | 통과 |
| 답변 · 사전 대조 · 낱말표 · 지칭어 읽기 묶음 | 통과(71) |
| 회귀 전체 · `check_all` | [진척](../../../../Works/answer_measure_by_language/work_task.md)<!--r121542632590--> 이 갖는다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 지칭어 표지 | 번호 앞에 붙여 «무엇의 번호인지» 밝히는 낱말 |
| 낱말 경계 | 앞뒤가 다른 글자로 이어지지 않는 자리 — `checkout` 안의 `check` 는 경계가 아니다 |
| 두 벌 + 시험 | 같은 낱말을 두 곳에 두되 시험이 차이를 짚게 묶는 것 |
