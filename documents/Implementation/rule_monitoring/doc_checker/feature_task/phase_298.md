---
type: phase
updated: 2026-11-19
status: draft
---

## Phase 298 — 추적 ID 판독 주석 · 안 쓰는 등급 기본값 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md) · 앞 Phase [297](phase_297.md) · 경위: [묶음 계획서](../../../../Works/hook_surface_tools_q480/work_plan.md) |
| **대기열** | `Q-483` 의 일부(분석 `C53` · `C72`) |
| **이행** | 동작은 바꾸지 않는다 — 주석을 코드에 맞추고 쓰이지 않는 상수를 걷었다 · 설계는 고치지 않았다 |
| **변경 대상** | `scripts/check_docs.py`(주석만) · `scripts/doc_scope.py` · `tests/test_doc_scope.py` |
| **상태** | 작업 중 — 사슬 층 멈춤 `묶음 1 SDD 층` 에서 조정자 AI 세션의 승인을 기다림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-a` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_surface_tools_q480/work_task.md) 이 갖는다.

### 1. 무엇을 했나

조정자 결정 «묶음 1 계획 — 권고대로»(물음 2 가) 뒤다.

- `scripts/check_docs.py` — `TRACE_ID` 위 주석이 «앞뒤 경계는 영문자·숫자·하이픈·`[`» 라 적었는데, 코드는 앞에 밑줄과 `[` 를, 뒤에 밑줄을 막고 뒤의 `[` 는 막지 않는다 — 주석을 코드에 맞췄다(`C53`).
- `scripts/doc_scope.py` — DEFAULT_GRADE 를 걷었다(`C72`). 쓰는 곳이 없었고, 모르는 등급을 내보내지 않는 것은 호출부(`export_public.py` 의 `policy.get(g)`)다 — 그 사실을 한 줄 주석으로 남겼다.
- `tests/test_doc_scope.py` — 상수 단언을 «없어야 한다» 로 바꿨다.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 바꾼 단언을 고치기 «전» 코드로 | 실패 |
| 고친 뒤 시험 파일 | 통과 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 추적 ID | `SR-17` · `DD-RM-01` 처럼 사슬 문서의 항목을 가리키는 번호 |
| 등급 | 비밀 문서의 공개 정도 — 정책 표가 커밋 · 내보내기를 정한다 |
