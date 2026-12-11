---
type: phase
updated: 2026-12-11
status: closed
tag: t618693529403
---

## Phase 21 — 구조 낱말표에 생성기 표 머리 갈래를 더한다 ✅ (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [20](phase_20.md)<!--r581189916446--> |
| **조율** | [en_generator_words_q590 계획서](../../../../Works/en_generator_words_q590/work_plan.md)<!--r601331370697--> — 병렬 묶음 라(들이기 순서 첫째) |
| **이행** | 구조 낱말 설계 [DD-RM-91]<!--r358318052856--> 의 «생성기가 쓰고 다시 찾는 표 머리» — 대기열 `Q-590` |
| **변경 대상** | `scripts/struct_vocab/ko.json` · `scripts/struct_vocab/en.json` · `scripts/struct_words.py` · `tests/test_struct_words.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-11) — 완료 880차 · 판 `v8.341` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261211_4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/en_generator_words_q590/work_task.md)<!--r991265647452--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-11)

- 생성기가 쓰는 표 머리의 «항목» 은 여러 표가 나눠 갖는 낱말이라 `column.*` 에 둘 수 없다 — `localize` 가 모든 표 머리 줄의 `column.*` 낱말을 바꾸므로 사람이 쓴 표(`| 항목 | 왜 아직 없나 |`)까지 바뀐다.
- 그래서 표마다 이름 묶음을 두고 «행 전체» 가 그 표의 한국어 머리와 같을 때만 바꾼다.

### 무엇을 바꿨나

- 구조 낱말표 두 벌에 `table_head.<표>.<칸>` 네 표(사슬 집계 둘 · 완료 구간 · module 발췌)와 이름 `label.covers` · `label.not_covers` · `value.traceability.not_taken` · `value.traceability.no_breaks` 를 더했다 — 줄만 더하고 기존 줄의 꼴은 그대로다.
- `struct_words` — 표 목록 `TABLE_HEADS` 와 `table_head_cells` · `table_head` · `table_heads`(쓰는 꼴 · 받는 꼴). `localize` 는 구분선이 뒤따르는 표 머리 줄이 어느 표의 한국어 머리와 «행 전체» 로 같으면 그 표의 문서 언어 머리로 바꾼다.
- 씨앗(`seed_docs`)은 고치지 않았다 — 심는 `Traceability.md` · `Project_Task.md` 표 머리가 `localize` 로 바뀌는 것을 새 en 씨앗에서 확인했다(2026-12-11).

### 시험

- `tests/test_struct_words.py` — 행 전체가 맞으면 바꾼다 · 낱말을 나눠 가진 다른 표는 그대로 · 구분선이 없으면 표 머리가 아니다 · 한국어면 그대로 · 쓰는 꼴과 받는 꼴 · 모든 표의 모든 칸이 두 언어에 있다.

## 변경이력

- **2026-12-11 (2차)** — 닫았다 — 완료 880차 · 판 `v8.341`(Claude Opus 5.5).

- **2026-12-11** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-documentation_system.seed_tool-21` · 조정자 전달)(Claude Opus 5.5).
