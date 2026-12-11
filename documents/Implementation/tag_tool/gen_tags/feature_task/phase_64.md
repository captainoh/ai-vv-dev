---
type: phase
updated: 2026-12-11
status: closed
tag: t121539271493
---

## Phase 64 — 사전 머리글 표 머리와 사슬 집계 표 머리를 문서 언어로 쓴다 ✅ (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [63](phase_63.md)<!--r317537767994--> |
| **조율** | [en_generator_words_q590 계획서](../../../../Works/en_generator_words_q590/work_plan.md)<!--r601331370697--> — 병렬 묶음 라(들이기 순서 첫째) |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> 의 «생성기가 쓰고 다시 찾는 표 머리» · «생성기가 쓰기만 하는 낱말» — 대기열 `Q-590` |
| **변경 대상** | `scripts/gen_tags.py`(사전 머리글 표 머리 줄) · `scripts/gen_traceability.py`(두 표 머리 · 두 값 · 루트마다 묶기) · `tests/test_gen_tags.py` · `tests/test_gen_traceability.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-11) — 완료 880차 · 판 `v8.341` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261211_4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_generator_words_q590/work_task.md)<!--r991265647452--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-11)

- en 루트에서 Tag 사전 두 벌의 머리글 표 머리 줄이 `| 항목 | 내용 |` 로 남는다 — 사전 머리에는 `head_table` 표지가 없어 `localize` 가 받지 않는다.
- 사슬 집계(`Traceability.md`)의 두 표 머리와 값 둘(«아래가 받지 않았다» · «끊긴 자리가 없다»)이 한국어로 써진다.
- 사슬 집계 표 머리는 생성기가 «다시 찾는» 표지라 영어로 바꾸면 옛 한국어 머리를 못 찾아 생성이 멈춘다 — 찾을 때 두 꼴을 다 받아야 한다.

### 무엇을 바꿨나

- `gen_tags` — 사전 두 벌의 머리 글을 `localize` 한 뒤 머리글 표 머리 줄을 문서 언어 낱말(`head_table.key` · `head_table.value`)로 바꾼다. 한국어 루트는 바이트가 같다.
- `gen_traceability` — 표 머리를 구조 낱말표 `table_head.traceability_stages.*` · `table_head.traceability_breaks.*` 로 쓰고, 찾을 때는 묶인 언어 꼴 · 한국어 꼴 · 고를 수 있는 모든 언어 꼴을 받는다(`gen_tags` 가 여러 루트를 한 언어로 묶은 채 읽는다). 값 둘은 `value.traceability.*`. 루트마다 `SW.bind_root`.
- 한국어 꼴 상수 `HEAD_STAGE` · `HEAD_BROKEN` 은 그대로 둔다 — 옛 표 · 시험이 쓴다.

### 시험

- `tests/test_gen_tags.py` — en 루트 사전 머리 `| Item | Content |` · ko 루트 그대로.
- `tests/test_gen_traceability.py` — en 루트가 한국어 씨앗 머리를 영어 머리로 갈아 끼우고 다시 돌려도 표가 하나 · 다른 언어로 묶인 채 생성 구간을 찾는다 · ko 루트 머리는 종전 글자.

## 변경이력

- **2026-12-11 (2차)** — 닫았다 — 완료 880차 · 판 `v8.341`(Claude Opus 5.5).

- **2026-12-11** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-tag_tool.gen_tags-64` · 조정자 전달)(Claude Opus 5.5).
