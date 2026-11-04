---
type: phase
updated: 2026-11-04
status: closed
tag: t476869953201
---

## Phase 269 — 박제 지도 색인 · «미정» 목록 · 새 필드 둘을 도구에 들였다 ✅ (2026-11-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **이행** | 설계 [DD-DS-33]<!--r441646677868-->(박제 지도 색인) · [DD-DS-34]<!--r852962784319-->(«미정» 목록) — 요구 [SR-185]<!--r807655830860--> · [SR-186]<!--r223299247868--> |
| **경위** | 조율형 [`sdd_normative_restructure`](../../../../Works/sdd_normative_restructure/work_plan.md)<!--r599674560721--> Phase C |
| **변경 대상** | `scripts/check_docs.py`(`F3` 새 필드 · `code_map_index` type) · `scripts/gen_tags.py`(생성물 목록) · `scripts/gen_common.py`(«미정» 공용 함수) · 새 `scripts/gen_code_map_index.py` · 새 `scripts/gen_undecided.py` · 새 시험 둘 · 규격 한 줄씩(`050_format` §5.2.0 · §5.2.4 · §5.5.6 · `042_non_chain` §4.11.1 · 용어집) |
| **상태** | **닫았다**(2026-11-04) — 판 올리지 않음(조율형 Phase E) · 사슬 문서 변경 없음 |

> **이 문서가 쓰는 기호**: **끝남**은 ✅

---

### 무엇을 했나

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | `검사 F3` 이 `basis_commit` · `covers` 를 받는다 | `check_docs.VALID_FIELDS` |
| 2 | 새 type `code_map_index` — 박제 지도 색인. `works_index` 와 같은 자리 다섯(type 목록 · `Analysis/` 자리 · 생성 색인 · 수명주기 «갱신» · `gen_tags` 생성물) | `check_docs` · `gen_tags` · 규격 §5.2.0 · §5.2.4 |
| 3 | **지도 색인 생성기** — 지도마다 `basis_commit` 뒤에 바뀐 `covers` 파일 수 · 기준 커밋을 못 찾으면 «알 수 없음» · 씨앗이 있는 루트에서만 · 머리글 보존형 | `scripts/gen_code_map_index.py` |
| 4 | **«미정» 공용 함수** — `collect_undecided(루트)` · `undecided_section(루트, 기준일)` · `undecided_basis_date(글)`. 표지만 센다(낱말 · 코드 블록 · 인라인 코드 · 변경이력 · `type: sdd` 밖 · 비밀 폴더는 빼고) · 오래된 것부터 · 루트마다 제 목록 | `scripts/gen_common.py` |
| 5 | **공용 생성기** — metrics 생성기가 없는 루트의 `metrics.md` 를 «미정» 절 하나로 쓴다 · 다른 생성기의 파일은 건드리지 않는다 · `SDD` 가 없으면 만들지 않는다 · 견주기는 적힌 기준일로 | `scripts/gen_undecided.py` |
| 6 | 회귀 시험 23 — 요구 [SR-185]<!--r807655830860--> · [SR-186]<!--r223299247868--> 의 검증 문장을 그대로 옮겼다 | `tests/test_gen_code_map_index.py` · `tests/test_undecided.py` |

### 계획과 달라진 것

- **`check_all` 단계를 이번에 더하지 않았다** — 계획서 4.3절 4 는 C 의 몫이었다.
  단계를 더하면 `검사 D4` 가 `doc-work` §2.7 · `doc-verify` 의 단계 목록에서 빠졌다고 운다 — 그 목록은 skill 이라 Phase D 의 몫이다.
  그래서 단계 둘(지도 색인 · «미정» 목록)과 이 저장소의 첫 `metrics.md` 생성은 Phase D 에서 함께 한다.
- **새 type 하나가 들었다** — 지도 색인에 맞는 type 이 규격에 없었다. `works_index` 의 선례대로 `code_map_index` 를 세웠다(규격 한 줄씩 · 조정자 AI 세션에 보고).

### 판

올리지 않았다 — 조율형 Phase E 에서 한 번 올린다(사용자 결정 2026-11-04 «판의 단위: 한 판»).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 박제 지도 색인 | 지도마다 «읽은 시점 뒤로 그 코드가 얼마나 바뀌었나» 를 세는 생성 색인 |
| «미정» 공용 함수 | 설계 문서의 «미정» 표지를 모아 목록 절을 짓는 함수 — 파일에 쓰는 것은 그 파일의 생성기다 |
| 기준일 | «지난 날수» 를 센 날 — 견주기는 이 날로 다시 지어 표지만 바뀌었나를 본다 |
