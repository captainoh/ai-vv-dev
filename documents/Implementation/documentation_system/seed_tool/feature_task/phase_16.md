---
type: phase
updated: 2026-11-23
status: closed
tag: t264341611623
---

## Phase 16 ✅ — seed 가 정의 밖 낱말도 문서 언어 표의 낱말로 심는다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [15](phase_15.md)<!--r548476110429--> · 설계 [DD-DS-30]<!--r821061272031--> |
| **지킬 요구** | [SR-232]<!--r196314130291--> — 심는 도구는 정의 밖 낱말을 문서 언어로 심고, 그 언어의 낱말이 없으면 한국어로 심는다 |
| **조율** | [Q-521 계획서](../../../../Works/out_of_definition_words/work_plan.md)<!--r788719572744--> — 이 Phase 는 그 작업의 심기 몫이다 |
| **변경 대상** | `scripts/struct_words.py`(`localize`) · `scripts/seed_docs.py`(예정 행의 차단 칸 값) |
| **시험** | [IT-52]<!--r158644599342--> — `tests/test_out_of_definition_words.py` |
| **상태** | 닫았다(2026-11-23) — 조정자 위임 승인 «Q-521 작업 멈춤» · [완료 808차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> · 판 `v8.324` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-2` |

### 조정 기록

조정 기록은 [진척](../../../../Works/out_of_definition_words/work_task.md)<!--r326025102912--> 이 갖는다.

### 1. 무엇을 했나

- `localize` 가 정의 밖 낱말도 바꾼다 — 줄 머리의 굵은 줄머리(시나리오 · 요구 · «미정» 표지) · 머리글 줄(다음 줄이 구분 줄)의 열 이름 칸(이행 선언 넷 · «차단 요소») · 칸 첫머리의 차단 값 · 제외 행의 제외 값.
- 예정 행(`Project_Task.md` 의 «채운다» 행)은 `localize` 뒤에 쓰여서 차단 칸 값을 표에서 직접 고른다(`SW.written("value.blocker.trigger")`).
- 작성예시 본문(한국어 문장)은 그대로 둔다 — 옮기는 것은 `doc-language` skill 의 몫이다.

### 2. 확인(2026-11-23)

- 한국어로 심은 project 셋(제품형 · 도구형 · module형)이 바꾸기 전과 바이트 같다 — 무작위로 뽑는 Tag 번호만 다르다.
- 영어 project 에 «Actors» · «Requirement» · «Trigger:» · «Blocker» · «Deliverable» · «by definition» 이 심기고 한국어 낱말은 남지 않는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 심기(seed) | 새 project 에 문서 골격을 만들어 넣는 일 |
| 예정 행 | 골격 문서마다 «채운다» 를 대기열 예정에 올린 줄 — 차단 칸이 «트리거: …» 로 시작한다 |
