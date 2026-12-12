---
type: phase
updated: 2026-12-12
status: closed
tag: t214657630095
---

## Phase 23 — 박제 지도 색인의 표 머리 · «알 수 없음» 을 구조 낱말표에 둔다 (2026-12-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [22](phase_22.md)<!--r709391254878--> |
| **조율** | [en_code_map_heads_q593 계획서](../../../../Works/en_code_map_heads_q593/work_plan.md)<!--r180245800404--> — 병렬 묶음 다(들이기 순서 셋째) · 짝 Phase 는 `doc_checker` 332 |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> 의 «생성기가 쓰고 다시 찾는 표 머리»(박제 지도 색인) · «생성기가 쓰기만 하는 낱말»(칸 값) — 대기열 `Q-593` |
| **변경 대상** | `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py`(`TABLE_HEADS` 한 행) · 이 파일 · 진입점 색인(생성기) |
| **상태** | 닫았다(2026-12-12 · 작업 단계 마침) — 판 `v8.344`(예상)은 판 걸음에서 · 완료 차수는 들이기에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261212-4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_code_map_heads_q593/work_task.md)<!--r361160872829--> 이 갖는다.

### 무엇을 하나 — 고치기 전에 적는다(2026-12-12)

- **까닭**: 박제 지도 색인 생성기가 표 머리 여섯과 칸 값 «알 수 없음» 을 한국어 글자로 박아 쓴다 — en 루트에서도 한국어로 나온다(계획서 2.1 재현).
- **고칠 것**: 낱말을 구조 낱말표 두 벌에 두고, 표의 열 차례를 `struct_words.TABLE_HEADS` 에 한 행으로 둔다 — 생성기 쪽(쓰기 · 두 꼴로 다시 찾기)은 짝 Phase `doc_checker` 332 가 같은 커밋에서 맡는다.
- **바꾸지 않는 것**: 기존 낱말의 꼴 · 다른 표 머리 갈래 · 한국어 루트의 생성물(바이트 그대로).

### 무엇을 바꿨나

- 구조 낱말표 두 벌에 표 머리 갈래 `table_head.code_map_index.*` 여섯(`unit` · `topic` · `latest` · `earlier` · `basis` · `changed`)과 칸 값 `value.code_map.unknown` 을 더했다 — 줄만 더하고 기존 줄의 꼴은 그대로다.
- 영어 낱말(2026-12-12 · 사람의 원문 «다 SDD 승인» · 낱말 권고대로): `Unit · Topic · Latest · Earlier · Base commit · Covered files changed since` · `unknown`.
- `struct_words.TABLE_HEADS` 에 `code_map_index` 의 열 차례 — 코드 줄은 그 표 한 행뿐이다.

### 시험

- `tests/test_struct_words.py` — «모든 표의 모든 칸이 두 언어에 있다» 가 새 갈래를 저절로 받는다(손대지 않고 통과).
- `tests/test_struct_vocab.py` — 두 표의 이름 집합이 같다(손대지 않고 통과).
- 생성기 쪽 시험은 짝 Phase 332 가 적는다.

## 변경이력

- **2026-12-12** — 열었다 · 낱말표 · 코드 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-documentation_system.seed_tool-23` · 조정자 전달)(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 표 머리 갈래 | 표 머리 행 «전체» 가 그 표의 한국어 머리와 같을 때만 바꾸는 이름 묶음 |
| 박제 지도 색인 | 코드 읽기 지도(박제)마다 «읽은 뒤 바뀐 근거 파일 수» 를 세어 두는 생성물 표 |
