---
type: phase
updated: 2026-11-19
status: closed
tag: t987259023023
---

## Phase 204 — 체계 §5.2 frontmatter 규격을 `053_frontmatter.md` 로 뗀다 `Q-495` (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> · 앞 Phase [203](phase_203.md)<!--r320727745733--> · 경위: [묶음 (5) 계획서](../../../../Works/doc_split_q495/work_plan.md)<!--r147527759488--> |
| **대기열** | `Q-495` |
| **변경 대상** | `documents/documentation_system/050_format.md` · `documents/documentation_system/053_frontmatter.md` · `documents/documentation_system/README.md` · `scripts/check_docs.py` · `scripts/normalize_frontmatter.py`(머리 주석만) · 판 걸음(`Changelog/` 새 파일 · `CHANGELOG.md` · `migration_table.md` · `.doccheck.json`) |
| **상태** | 닫았다(2026-11-19) — 판 `v8.312` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-k` |

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_split_q495/work_task.md)<!--r682166359904--> 이 갖는다.

### 1. 무엇을 했나

- **나누기** — [체계 §5.2]<!--r703342184161--> 의 문장을 그대로 `053_frontmatter.md` 로 옮겼다. 절 번호와 닻 일곱은 그대로다.
  - `050_format.md` 에는 «가리킴» 절을 남겼다 — 제목에서 번호를 뺀 것은 [체계 §5.3]<!--r578290112078--> · [체계 §5.6]<!--r111260224460--> 의 선례다.
  - 050 머리글 «이 파일» 행과 체계 `README.md` 의 지도 두 곳을 고쳤다.
- **머리 주석 둘** — `check_docs.py` · `normalize_frontmatter.py` 가 옮긴 절의 파일을 가리키게 했다. 코드는 바뀌지 않았다.

### 2. 계획대로 되지 않은 것

- **표지 커밋이 필요했다** — 준비 때는 «필요 없을 공산이 크다» 고 보았으나, 나눈 뒤 `검사 R1` 셋 · `D22` 하나가 울어 따로 커밋했다.
- **`templates.md` 의 `source:` 에 053 한 줄** — 계획 밖이었으나 체계 §5.2 를 13 번 가리켜 조정자 AI 세션이 받았다.

### 3. 판

**올렸다 — `v8.312`** — 규격 조각의 자리가 바뀌었다. 이행표 «이행 없음».

## 변경이력

- **2026-11-19** — 닫았다 — `v8.312` · 완료 782차(Claude Opus 5.5).

- **2026-11-19** — 최초 작성(Claude Opus 5.5).
