---
type: phase
updated: 2026-11-27
status: closed
tag: t972410997927
---

# Phase 196 — 이름 규칙을 회수하고 진입점 검사 셋을 세웠다 (2026-09-06 · `v8.183`)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **조율** | [`entrypoint_declaration`](../../../../Works/entrypoint_declaration/work_plan.md)<!--r802616511092--> Phase 5 |
| **변경 대상** | `check_docs.py` · `04_format.md` §4.7.5 · 등재처 넷 · 시험 1 |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · `v8.183` 은 `54285ca8` 에서 섰고 `check_entrypoint_integrity` 가 코드에 있다.

---

## 무엇을 만들었나

`check_entrypoint_integrity()` 하나가 셋을 낸다 — 같은 자료를 한 번만 훑는다.

| 코드 | 무엇 | 등급 |
|---|---|:-:|
| `D38` | 한 폴더에 `entrypoint: file` 이 둘 이상 | **오류** |
| `D39` | `entrypoint: directory` 인데 짝 폴더가 없다 | **오류** |
| `D40` | 짝 폴더가 있는데 선언이 없다 | 경고 |

`ERROR_CODES` 에 `D38`·`D39` 를 더했다 — 접두가 `E` 가 아닌 오류의 목록이 정본이다.

## 무엇을 걷었나

| 무엇 | 어디 |
|---|---|
| 「진입점은 폴더 이름과 같게」 | `04_format.md` §4.7.5 |
| `SDD_Top.md` 이름 잠금 | `FILENAME_TYPES` |
| `SDD_Top.md` 이름 어휘 | `NAME_VOCAB_FILES` |

**셋 다 `검사 D38` 과 선언이 대신 받는다.** 잠금은 이름 하나를 지켰고
`D38` 은 **모든 폴더**를 지킨다 — 좁은 것을 넓은 것으로 바꿨다.

## 등재처 넷을 함께 고쳤다

`CODE_ORDER` · `04a_checks.md`(체계 §5.6) · `doc-verify` 의 검사 표 · `doc-work` 의 검사 표 ·
`Guide/system_internals.md` 의 검사 코드 범위(검사 `D8`~`D40`).

**`검사 D3` 가 다섯을 한꺼번에 짚어 자리를 알려 줬다** —
목록을 외우지 않아도 되는 것이 그 검사의 값이다.

## 검증

| # | 항목 | 결과 |
|:-:|---|---|
| V4 | 이름 회수 안전 | 다섯 저장소에서 `W10` **증가 0** |
| — | 새 검사 셋 | 시작값 **0** — 부착 뒤에 켰다 |
| — | 회귀 시험 | **1,210 통과** |

## 함께 고친 시험 하나

`test_sdd_top_name_locks_the_type` → `test_sdd_top_name_no_longer_locks_the_type`.
**옛 계약을 그대로 두면 회수한 규칙이 시험에 남는다.**

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-09-06** — 작성. `G5` 검토 대기 상태로 연다.
