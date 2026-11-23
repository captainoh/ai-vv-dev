---
type: phase
updated: 2026-11-23
status: closed
tag: t810482728515
---

## Phase 9 ✅ — 알림이 가리키는 정의 밖 낱말을 자리표시로 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 앞 Phase [8](phase_08.md)<!--r977347636274--> · 설계 [DD-RM-92]<!--r997882335865--> |
| **지킬 요구** | [SR-233]<!--r318142195569--> — 정의 밖 낱말을 가리키는 알림은 그 project 문서 언어의 낱말을 쓴다 |
| **조율** | [Q-521 계획서](../../../../Works/out_of_definition_words/work_plan.md)<!--r788719572744--> — 이 Phase 는 그 작업의 알림 몫이다 |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **시험** | [IT-52]<!--r158644599342--> — `tests/test_out_of_definition_words.py` |
| **상태** | 닫았다(2026-11-23) — 조정자 위임 승인 «Q-521 작업 멈춤» · [완료 808차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> · 판 `v8.324` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-2` |

### 조정 기록

조정 기록은 [진척](../../../../Works/out_of_definition_words/work_task.md)<!--r326025102912--> 이 갖는다.

### 1. 무엇을 했나

다국어 지원 구현 묶음 3-3 이 남긴 31 이름(3-3 계획서 4.2 절 (가))을 이름마다 다시 봤다.

| 갈래 | 이름 수 | 처리 |
|---|:-:|---|
| 표로 옮긴 낱말을 가리킨다 | 19 | 낱말 자리를 `{@<이름>}` 로 — ko · en 둘 다 · en 의 영어 풀이 괄호는 남긴다 |
| 비밀 등급 정책 값(«커밋 안 함» · «내보냄») | 3 | 남긴다 — 정의 밖 갈래 8(남은 몫) |
| Tag 사전 «문서명» 열 | 3 | 남긴다 — 갈래 9(남은 몫) |
| 진척 «부딪힘 풀이» 표 | 1 | 남긴다 — 갈래 10(남은 몫) |
| 표에 없는 낱말(skill 절 이름 · 배너 문구 · 칸 차례로 읽는 시험 표의 «요구» 칸) | 5 | 남긴다 |

- 자리표시로 옮긴 19: `D26.missing_fields_fix` · `D26.unlabeled_table_fence_fix` · `D34.no_kind_fix` · `D48.missing_fields_fix` · `D49.require_has_means` · `D49.verify_unmeasurable` · `W8.blocker_forms` · `W8.blocker_head_invalid` · `D5.write_none_with_reason` · `D56.desc` · `D56.stale_section_number` · `D67.desc` · `D67.empty_deliverable_cell` · `D67.empty_deliverable_cell_fix` · `D10.no_declaration_unknown_design` · `D10.no_declaration_zero_rows` · `D10.use_file_name` · `gen_undecided.skipped_owner` · `gen_undecided.stale`.
- en 문장의 한국어 자리표시 값(`<무엇>` · `<조건>` · «이유»)은 영어로 바꿨다 — 한국어 문서 project 를 영어 화면으로 볼 때 가리키는 낱말만 한국어로 남는다.

### 2. 확인(2026-11-23)

- 표시 언어 · 문서 언어 세 짝(영 · 영 / 영 · 한 / 한 · 한)에서 19 이름 모두 자리표시가 남지 않고, 영 · 영 문장에는 한국어가 없다.
- 표시 언어가 한국어이고 문서 언어도 한국어면 문장이 바꾸기 전과 같다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 자리표시 | 알림 사전 문장 안의 `{@<이름>}` — 꺼낼 때 그 project 문서 언어의 낱말로 채운다 |
| 표시 언어 | 알림 문장의 언어 — 문서 언어와 따로 정한다 |
