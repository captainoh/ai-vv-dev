---
type: phase
updated: 2026-12-04
status: closed
tag: t249604224768
---

## Phase 313 — 사슬 문서 본문의 추적 ID 는 참조 Tag 로 · 안내서와 skill 다섯 (2026-12-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [312](phase_312.md)<!--r851376251347--> |
| **이행** | 스킬 층 — 체계 [본문인용]<!--r964247790710--> 과 `검사 D72` 를 안내서 · skill 의 자리에 잇는다 |
| **변경 대상** | `documents/Guide/system_internals.md`(`D` 행 범위) · `documents/Guide/invocation_map.md`(`OC-0006` 행 · `gen_tags` 모드 표) · `skills/doc-verify/SKILL.md`(`D72` 행) · `skills/doc-work/references/tag_generators.md`(고치는 차례 한 문단) · `skills/doc-sdd/SKILL.md`(기계 표의 `D54` 행) · `skills/doc-ocd/SKILL.md` · `skills/doc-syrs/SKILL.md`(기계 표 `D72` 한 줄) |
| **상태** | **닫았다**(2026-12-04) — [완료 848차](../../../../Project_Task/completed_841_870/entry_2026-12-04_body_trace_id_tag_edition.md)<!--r526315463439--> · 판 `v8.336` |
| **작업** | 조율형 [작업 폴더](../../../../Works/body_trace_id_tag_edition/work_plan.md)<!--r882608932318--> — 계획서 5 절 21~22 행과 skill 둘(`검사 D28` 이 요구하는 짝 줄 · 2026-12-04 조정자 승인) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261204-4` |

### 무엇을 하나 — 쓰기 전에 적는다(2026-12-04)

- **까닭**: 새 검사 코드는 안내서 · `doc-verify` 코드 표와 그 계열 층 skill 의 기계 표에 함께 서야 한다(`검사 D3` · `D28`).
  고치는 도구(`--apply-refs`)가 새로 생겨 부르는 자리 지도와 생성기 차례에도 적는다.

### 1. 무엇을 했나

- 안내서 둘 — `D` 행 범위를 `D72` 까지 · `OC-0006` 진입점에 `--suggest-refs` · `--apply-refs` · `검사 D72` · `gen_tags` 모드 표에 «고른 행 적용».
- `doc-verify` 코드 표에 `D72` 행 — 왜 · 어떻게 고치나.
- 층 skill 셋의 기계 표 — `doc-ocd` · `doc-syrs` 는 `D72` 한 줄 · `doc-sdd` 는 `D54` 행에 합쳤다.
  `doc-sdd` 는 한 번 읽기 상한(`검사 D64`)까지 7 바이트만 남아 새 줄을 둘 수 없었다 · 쓰지 않는 것 2 행의 «ID 로 가리킨다» 는 그대로 둔다 — 그 낱말이 참조 Tag 라는 것은 체계 `041_chain.md` 의 한 줄이 갖는다.
- `tag_generators.md` — 후보를 내고 고른 행만 바꾸는 차례 한 문단.

## 변경이력

- **2026-12-04 (2차)** — 닫았다 — 완료 848차 · 판 `v8.336` · 조정자 «판 마감 승인» · «들이기 단계 시작»(사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)» 안). Claude (Opus 5.5).

- **2026-12-04** — 열었다(작업 단계). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 기계 표 | 층 skill 이 «기계가 잡는 자리» 를 모은 표 — 새 검사 코드가 그 계열을 보면 한 줄이 선다 |
| 고른 행 적용 | 후보 목록에서 AI 가 남긴 행만 문서에 반영하는 일 |
