---
type: phase
updated: 2026-12-04
status: closed
tag: t464412428477
---

## Phase 215 — 사슬 문서 본문의 추적 ID 는 참조 Tag 로 · 판 `v8.336` (2026-12-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> · 앞 Phase [214](phase_214.md)<!--r424674878101--> |
| **이행** | 체계 [본문인용]<!--r964247790710--> — 요구 [SR-259]<!--r407809822659--> · 감시 설계 [DD-RM-102]<!--r498806328453--> |
| **변경 대상** | `documents/documentation_system/052_reference.md` · `documents/documentation_system/041_chain.md` · `documents/documentation_system/051_checks.md` · `documents/documentation_system/980_glossary.md` · `documents/documentation_system/templates.md`(작성예시 — 2026-12-04 조정자 답) · 판 — 변경로그 새 파일 · `.doccheck.json` · 이행표 |
| **상태** | **닫았다**(2026-12-04) — [완료 848차](../../../../Project_Task/completed_841_870/entry_2026-12-04_body_trace_id_tag_edition.md)<!--r526315463439--> · 판 `v8.336` |
| **작업** | 조율형 [작업 폴더](../../../../Works/body_trace_id_tag_edition/work_plan.md)<!--r882608932318--> — 검사기 몫은 `doc_checker` Phase 318 · 고치기 도구 몫은 `gen_tags` Phase 58 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261204-4` |

### 무엇을 하나 — 쓰기 전에 적는다(2026-12-04)

- **까닭**: 규격은 «ID 로 가리킨다» 고만 적어 맨 글자 ID 도 규격 안으로 읽혔다 · 본문 참조의 꼴은 제목에만 섰다.
  사람이 «클릭하거나 마우스를 올리면 내용이 보이게» 를 요구했다(2026-12-04).
- **범위**: 사슬 문서의 본문만 — 사슬 밖 문서의 본문은 대상이 아니다.

### 1. 무엇을 했나

- `052_reference.md` — «본문의 인용» 소절 `[본문인용]` 을 세우고 «대상 밖» 행에서 사슬 문서 본문을 그리로 넘겼다.
- `041_chain.md` — «ID 로 가리킨다» 를 참조 Tag 꼴로 고치고 그 낱말이 맨 글자가 아니라는 한 줄을 더했다.
- `051_checks.md` — 코드 표에 `D72` 행.
- `980_glossary.md` — «인용(추적 ID)» 행이 본문과 `검사 D72` 를 받는다.
- `templates.md` — 사슬 문서 작성예시의 본문 줄이 참조 Tag 꼴을 보인다: `SyRS` 의 «어느 요구가 어느 시나리오를» · «어디서 모았나» 표 · `SDD_sub` 의 동작 절 제목 · 시험 계획 표(정의 칸은 `**IT-01**[IT-01]<!--t번호-->`).
  회차 결과 예시(`test_result` — 박제)와 사슬 밖 예시(`Traceability` · ADR · `Analysis` · `Project_Task`)는 그대로 둔다 — 그 문서들은 이 규칙의 대상이 아니다.

## 변경이력

- **2026-12-04 (2차)** — 닫았다 — 완료 848차 · 판 `v8.336` · 조정자 «판 마감 승인» · «들이기 단계 시작»(사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안). Claude (Opus 5.5).

- **2026-12-04** — 열었다(작업 단계). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 참조 Tag | `[ID]<!--r번호-->` 꼴 — 보는 도구가 그 번호의 정의처 내용을 띄운다 |
| 사슬 문서 | `MRS` · `OCD` · `SyRS` · `SDD` · 시험 계획 — 위층 요구가 아래층으로 이어지는 문서 |
