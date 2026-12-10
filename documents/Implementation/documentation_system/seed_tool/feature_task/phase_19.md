---
type: phase
updated: 2026-12-10
status: closed
tag: t908507313112
---

## Phase 19 — seed 가 `Works/README.md` 에 견본 행 · 표 머리 꼬리를 심지 않는다 (2026-12-10)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 앞 Phase [18](phase_18.md)<!--r940578175865--> · 설계 [DD-DS-13]<!--r612952399365--> «운영 문서의 본문 예시는 걷는다» |
| **조율** | [mac_round_20261210_fixes 계획서](../../../../Works/mac_round_20261210_fixes/work_plan.md)<!--r522437342963--> — Mac 회차(2026-12-10) 지적 `R2` · 병렬 묶음(들이기 순서 둘째) |
| **변경 대상** | `scripts/seed_docs.py` · `documents/documentation_system/templates.md`(`works_index` 견본) · `tests/test_seed_works_index.py` · 이 파일 · 진입점 색인 |
| **상태** | **닫았다**(2026-12-10) — 완료 873차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261210-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/mac_round_20261210_fixes/work_task.md)<!--r934112868200--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-10)

- Mac 회차(2026-12-10) 지적 `R2` — 빈 저장소에 seed 하면 `Works/README.md` 에 견본 행(`alias_target_mismatch`)과 «← 여기부터 생성기가 쓴다» 꼬리가 붙은 표 머리가 심겼다.
  이어 `gen_works_index.py` 가 꼬리 없는 표 머리를 찾다 못 찾아 표를 하나 더 붙였다 — 표 둘.
- 원인 둘:
  - 예시 걷기 `strip_examples` 가 «첫 `##` 앞의 표 = 머리글 표» 로만 갈랐다 — `works_index` 본보기에는 `##` 절이 없어 견본 표까지 머리글 표로 읽혔다.
  - 견본의 표 머리 끝에 꼬리 글이 붙어 있었다 — 생성기가 글자 그대로 찾는 표지다.
- 고칠 길: 표지 `<!--tag:head_table-->` 가 있는 본보기에서는 그 바로 아래 표만 머리글 표로 남긴다 · 견본의 꼬리는 표 위 HTML 주석 줄로 옮긴다(같은 파일의 다른 생성물 견본과 같은 꼴).

### 무엇을 바꿨나

- `scripts/seed_docs.py` `strip_examples` — 머리글 표 판정이 «첫 `##` 앞» **이고** (표지가 있으면) «표지 바로 아래» 다.
  표지는 판정을 «좁히기만» 한다 — 넓히면 `##` 뒤의 표지 아래 표(`phase` · `test_result` 본보기)의 예시 행이 새로 남는 것을 맞대 보고 알았다.
- 본보기 26 유형을 옛 · 새 함수로 맞대 보았다 — 달라지는 것은 `works_index` · `changelog_entry` 둘이고, 심는 길에 드는 것은 `works_index` 하나다.
- `documents/documentation_system/templates.md` `works_index` 견본 — «여기부터 생성기가 쓴다» 를 표 위 `<!-- … -->` 줄로 옮겼다.

### 시험

- `tests/test_seed_works_index.py` — 빈 저장소에 도구형으로 심고 → 견본 행 · 꼬리 없음 · 표 머리 하나 → issue 하나를 더하고 생성기 → 표 하나 · `--check` 통과.
  `Project_Task.md` · `Traceability.md` · `Works/README.md` 의 머리글 표는 그대로 남는다 · 걷기 규칙 자체를 표지 있음 · 없음으로 잰다.
- 재현: 고침(코드 · 견본)을 뺀 채 돌리면 다섯 중 셋이 실패한다 · 고친 뒤 다섯 통과(2026-12-10).
- 회귀: seed · 색인 · 견본 관련 시험 통과(2026-12-10).

## 변경이력

- **2026-12-10 (2차)** — 닫았다 — 완료 873차(Claude Opus 5.5).

- **2026-12-10** — 열었다 · 코드 · 견본 · 시험 — 번호는 장부(`Phase-documentation_system.seed_tool-19` · 조정자 전달)(Claude Opus 5.5).
