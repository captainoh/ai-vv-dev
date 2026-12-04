---
type: phase
updated: 2026-12-04
status: closed
tag: t558713042521
---

## Phase 315 — 줄임꼴 추적 ID 의 뒤쪽 번호 · skill 두 자리 (2026-12-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [314](phase_314.md)<!--r152359808308--> |
| **이행** | 스킬 층 — 체계 [본문인용]<!--r964247790710--> 의 «줄임꼴의 뒤쪽 번호» 처방(판 `v8.338`)을 skill 자리에 잇는다 |
| **변경 대상** | `skills/doc-verify/SKILL.md`(`D72` 행) · `skills/doc-work/references/tag_generators.md`(고치는 차례 한 줄) |
| **상태** | **닫았다**(2026-12-04) — [완료 850차](../../../../Project_Task/completed_841_870/entry_2026-12-04_q563_short_form_trace_id.md)<!--r714202368572--> · 판 `v8.338` |
| **작업** | 조율형 [작업 폴더](../../../../Works/short_form_trace_id_q563/work_plan.md)<!--r503919180717--> — 대기열 [Q-563](../../../../Project_Task/completed_841_870/entry_2026-12-04_q563_short_form_trace_id.md)<!--r714202368572--> · 규격 몫은 `doc_rules` Phase 217 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261204-6` |

### 무엇을 하나 — 고치기 전에 적는다(2026-12-04)

- **까닭**: `검사 D72` 가 줄임꼴의 뒤쪽 번호를 짚고 `--suggest-refs` 가 구분자부터 바꾸는 후보를 낸다 — 알림을 읽는 skill 과 고치는 차례를 적은 곁 문서가 그 꼴을 모르면 «지금 글자» 칸의 구분자를 지우게 된다.
- **차례**: `doc-verify` `D72` 행 → `tag_generators.md` 한 줄.

### 1. 무엇을 했나

- `skills/doc-verify/SKILL.md` `D72` 행 — 줄임꼴의 뒤쪽 번호는 계열 이름을 붙여 펼쳐 쓴다 · 후보는 구분자부터 · 번호 구간은 그대로.
- `skills/doc-work/references/tag_generators.md` — 줄임꼴 후보는 구분자부터 바꾸니 «지금 글자» 칸에서 구분자를 지우지 않는다.

## 변경이력

- **2026-12-04 (2차)** — 닫았다 — 완료 850차 · 판 `v8.338` · 조정자 «Q-563 규격 · 판 마감 승인»(사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안). Claude (Opus 5.5).

- **2026-12-04** — 열었다(규격 · 판 마감 · 조정자 «Q-563 SDD 층 승인»). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 줄임꼴 | `SR-14·15` 처럼 둘째 번호부터 계열 이름을 뺀 꼴 |
| 지금 글자 | `--suggest-refs` 후보 파일에서 «이 글자를 바꾼다» 를 적는 칸 |
