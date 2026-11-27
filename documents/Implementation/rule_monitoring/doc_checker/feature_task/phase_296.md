---
type: phase
updated: 2026-11-27
status: closed
tag: t358692176177
---

## Phase 296 — `OCD` 도 «진입 파일 + 조각» 으로 읽는다 · 사슬 층 읽기 도우미를 한 짝으로 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [295](phase_295.md)<!--r930285660257--> · 경위: 조율형 — [`OCD` 나누기 계획서](../../../../Works/ocd_split/work_plan.md)<!--r992749364366--> |
| **대기열** | 없다 — 조정자 AI 세션이 추천해 사람이 고른 묶음(«권고안으로 선택») |
| **이행** | 감시 설계 [DD-RM-87]<!--r448901216770-->(`OCD` 를 이루는 문서들을 읽는다 · 도우미는 층 이름과 `type` 을 받는 한 짝 · 같은 답 · `검사 D25` 는 진입 파일에) · 그 짝이 [DD-RM-58]<!--r631566135488--> 의 `SyRS` 읽기도 받는다 |
| **변경 대상** | `scripts/check_docs.py`(`layer_entry` · `layer_docs` 신설 · `syrs_entry` · `syrs_docs` 는 그것을 부른다 · `ocd_entry` · `ocd_docs` 신설 · `_scenarios` · `검사 D25` 의 짚는 자리) · `scripts/gen_traceability.py`(`MRS` 단의 `OCD` 진입) · 새 시험 `tests/test_ocd_split_readers.py` · `tests/test_edition_commit_delegation.py`(실물 `OCD` 를 이루는 문서들을 읽는다) |
| **상태** | 닫았다(2026-11-27) — 열 때(2026-11-17)는 코드 층이었고 `OCD` 는 아직 한 파일이었다 · 옮김은 그 뒤 조율 Works `ocd_split` 이 마쳤다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-12` |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · 코드 층은 `404b83e6` 에서 했고 `OCD` 는 그 뒤 나뉘었다 · 조율 Works `ocd_split` 닫힘(완료 757) · 다음 Phase 297 닫힘.

### 조정 기록

조정 기록은 [진척](../../../../Works/ocd_split/work_task.md)<!--r122526891766--> 이 갖는다.

### 1. 무엇을 했나

- **한 짝으로 일반화** — `layer_entry(root, docs_dir, layer, kind)` · `layer_docs(...)` 가 «층 폴더의 `file` 진입점, 없으면 그 폴더에서 `directory` 를 선언한 `kind`» 와 «진입 파일 + 짝 폴더의 `type: <kind>` 조각(이름순)» 을 정한다.
  `syrs_entry` · `syrs_docs` 의 본문을 옮긴 것이다 — 두 이름은 그것을 부르는 한 줄로 남았다.
- **`OCD` 쪽** — `ocd_entry` · `ocd_docs` 가 같은 짝을 부른다.
- **읽는 자리** — `_scenarios` 가 `ocd_docs` 의 문서마다 시나리오 제목을 모은다(취소선 · 울타리 안은 그대로 뺀다) · `검사 D25` 의 시나리오 지적은 `ocd_entry` 에 찍는다 · `gen_traceability` 의 `MRS` 단이 `ocd_entry` 를 쓴다.
  `_known_ids` 의 `OC-` 와 사슬 집계의 `OCD` 단은 `_scenarios` 를 쓰므로 따라온다.
- **실물을 읽는 시험** — `test_edition_commit_delegation` 이 진입 파일 하나 대신 `ocd_docs` 의 문서들을 읽는다 — 시나리오가 조각으로 간 뒤에도 흐름 문장을 찾는다(함정 2).

### 2. 시험

`tests/test_ocd_split_readers.py` — 같은 시나리오를 한 파일과 «진입 파일 + 조각» 에 심고 답을 맞댄다. 고치기 전 10 건 모두 실패했다.

| 시험 | 무엇 |
|---|---|
| 진입 찾기 | `file` 선언 · `directory` 선언 둘 다 같은 진입 파일 · `OCD` 가 없으면 `None` 과 빈 목록 |
| 조각 | 이름순 · `type: ocd` 가 아닌 파일(시나리오 제목이 있어도)은 뺀다 · 한 파일이면 진입 파일 하나 |
| 한 짝 | `layer_*` 가 `SyRS` · `OCD` 에 각 층 도우미와 같은 답 |
| 같은 답 | 시나리오 정의(철회는 뺀다) · 알려진 ID 의 `OC-` · `검사 D25`(같은 시나리오를 진입 파일에) · 사슬 집계 `OCD` 단의 항목과 받은 것 |

**회귀**: 2918 passed · 2 skipped · 1 xfailed(2026-11-17 · 이 가지 · 새 시험 열을 더한 수).

**돌연변이 여섯 — 모두 잡혔다**: 조각을 안 읽는다 · 층 폴더 진입점만 본다 · `_scenarios` 가 진입 파일만 읽는다 · `검사 D25` 자리를 옛 길로 · `type` 거름 없음 · `ocd_*` 가 `SyRS` 층을 읽는다.

### 3. 고치기 전 · 뒤 같은 답(2026-11-17 · 읽기만)

시나리오 수와 해시 · 알려진 ID 수(`OC-` · `SR-` · `DD-`) · `검사 D25` 지적 · 사슬 집계 전체 해시와 단별 항목 수를 고치기 전 코드와 뒤 코드로 재 맞댔다 — **세 저장소 모두 글자까지 같다.**

| 저장소 | `OCD` · `SyRS` 꼴 | 시나리오 | 요구(`SR-`) | 사슬 집계 단 |
|---|---|---:|---:|---|
| `ai_agent_skills`(이 가지) | 한 파일 · **나뉜** `SyRS` | 46 | 218 | `OCD` 46 · `SyRS` 212 · `SDD` 158 · `Impl` 19 · `Test` 44 |
| `triangle_game` | 한 파일 · 한 파일 | 21 | 152 | `MRS` 21 · `OCD` 21 · `SyRS` 151 · `SDD` 75 · `Impl` 54 · `Test` 34 |
| `md_to_video` | 한 파일 · 한 파일 | 6 | 29 | `OCD` 6 · `SyRS` 29 · `SDD` 29 · `Impl` 38 |

- 나뉜 `SyRS` 를 읽는 길이 일반화 뒤에도 같은 답을 낸다는 것이 첫 행이다 — 나뉜 `OCD` 의 같은 답은 다음 멈춤(옮김)에서 실물로 잰다.

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-11-17** — 열었다(코드 층). Claude (Opus 5.5).
