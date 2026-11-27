---
type: phase
updated: 2026-11-27
status: closed
tag: t694482220054
---

# Phase 197 — `type: sdd_top` 을 회수했다 (2026-09-06 · `v8.184`)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **조율** | [`entrypoint_declaration`](../../../../Works/entrypoint_declaration/work_plan.md)<!--r802616511092--> Phase 6 |
| **변경 대상** | `check_docs.py` 열여덟 자리 · `gen_traceability.py` · 시험 넷 |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · `8c8c31f0` 에서 했고 코드에 남은 `sdd_top` 은 «걷었다» 는 주석뿐이다.

---

## 무엇을 바꿨나

**값 하나가 사라지고 열여덟 자리가 한 값으로 줄었다.**

| 자리 | 전 | 후 |
|---|---|---|
| `VALID_TYPE`·`TYPE_LIFECYCLE`·`FOLDER_TYPES` | 둘 | 하나 |
| `DESIGN_TYPES`·`IMPL_TABLE_TYPES`·`UPSTREAM_CHAIN_TYPES` | 둘 | 하나 |
| `CHAIN_SERIES`·`DOWN_DOCS`·`_code_types` | 둘 | 하나 |
| `STRICT_CHANGELOG_TYPES` | `CHAIN_TYPES \| {sdd_top}` | `CHAIN_TYPES` |
| 인라인 `in ("sdd", "sdd_top")` 다섯 | 둘 | 하나 |

`_is_entry()` 하나를 세워 「형태」 요구와 `검사 D10` 형태 대조가 그것을 읽는다.

## 조건을 한 번 좁혔다

**첫 판정은 `_is_entry(doc)`(선언이 있으면)였고 넓었다.**
`SDD_deploy.md`·`SDD_rule_monitoring.md` 가 `entrypoint: directory` 라
「형태」 행을 요구받아 `검사 D12` 가 둘 울었다.

**좁힌 뒤**: `entrypoint: file` 만이다.
「형태」는 **계열의 진입점**(사슬형/지도형)이 밝히는 것이고,
폴더가 된 설계의 진입점은 그 갈림을 갖지 않는다.

## 검증

| # | 항목 | 결과 |
|:-:|---|---|
| V7 | 회수 안전 | `검사 D12`·`D31` 이 타 저장소에서 그대로 돈다 |
| V8 | **결함 셋 해소** | `triangle_game` 의 `W14` **480 → 481** — 뜨는 것이 통과다 |
| — | 회귀 시험 | **1,210 통과** |
| — | 경고 증가 | 다섯 저장소에서 **0** |

**V8 이 이 Phase 의 값이다.** `sdd_top` 이 `CHAIN_TYPES` 에 없어
필수 구역 목록에서 빠져 있었고, 그 탓에 `triangle_game` 의 `SDD_Top` 에
변경이력이 없는 것이 **아무 소리도 내지 않았다**. 값을 걷자 저절로 드러났다.

## 함께 고친 시험 넷

`chain()` 헬퍼가 진입점을 선언하게 하고,
`test_sdd_top_lifecycle_is_update` → `test_sdd_top_value_is_retired` 로 축을 바꿨다.

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-09-06** — 작성. Phase 6 의 코드 몫이다.
