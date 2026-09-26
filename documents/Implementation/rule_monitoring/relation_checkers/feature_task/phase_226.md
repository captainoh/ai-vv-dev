---
type: phase
updated: 2026-09-26
status: closed
tag: t725337923672
---

# Phase 226 — 변경 계약이 대상을 «트리거에서» 끌어내고 «가리키나» 를 본다 ✅ (2026-09-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 설계 [DD-RM-05]<!--r442485736559--> — `SDD_RM` §4.1 「대상을 트리거에서 끌어낸다」 |
| **변경 대상** | `scripts/check_change_contract.py` — `evaluate()` · `_shape_notes()` · `report()` · `documents/change_contract.common.yaml` 의 `phase-to-feature-plan` · `tests/test_change_contract.py` |
| **조율** | [`phase_plan_link`](../../../../Works/phase_plan_link/work_plan.md)<!--r751056622628--> 단계 2 |
| **대기열** | `Q-280` |

---

## 무엇이 문제인가

규칙 `phase-to-feature-plan` 의 대상이 `documents/Implementation/**/*_plan.md` 라
**아무 Feature 의 계획서**를 고쳐도 접혔고, 파일을 «건드렸나» 만 봐서 **frontmatter 만 고쳐도** 접혔다.
Phase 4건(`gen_tags` 44~46 · `doc_rules` 170)이 그렇게 계획서에 안 실렸다(2026-09-26 STALE 쓸이 2회차).

## 무엇을 하나

| 무엇 | 어디 |
|---|---|
| `then[].from_trigger` — 트리거마다 대상 경로를 짓는다(`{dir}` · `{name}` · `..` 접기) | `evaluate()` |
| `then[].has` — 대상의 **지금 내용**에 그 글자가 있으면 접는다 | `evaluate()` |
| 모양 검사 — 모르는 자리표시 · 글로브가 섞인 `from_trigger` · `from_trigger` 없는 `has` · `path` 와 `from_trigger` 를 함께 적은 것 | `_shape_notes()` |
| 보고 — 끌어낸 항목에 **어느 트리거의 것인지**와 «가리키지 않는다» 를 함께 낸다 | `report()` |
| 규칙 개정 — 항목 둘: **링크 한 줄**(`has`) · **frontmatter 두 칸**(그 Feature 계획서를 고쳤나) | 공통 계약 |

**엔진 판을 올린다** — `0.3.0` → `0.4.0`. 규칙이 쓸 수 있는 키가 늘었다.

## 시험

| # | 무엇 | 기대 |
|---|---|---|
| V1 | 새 Phase + 그 계획서의 frontmatter 만 고침 | 링크 항목이 **남는다** |
| V2 | 새 Phase + 그 계획서에 링크 한 줄 | 링크 항목이 **접힌다** |
| V3 | 새 Phase + **다른** Feature 계획서에만 링크 | 링크 항목이 **남는다** |
| V4 | 이미 링크된 Phase 를 고침 | 링크 항목이 **접힌다** — 조용하다 |
| V5 | 두 Feature 에 새 Phase 하나씩 | 항목이 **트리거마다** 서고 각자 자기 계획서를 본다 |
| V6 | 모양 — 모르는 자리표시 · 글로브 · 홀로 쓴 `has` | `contract_health()` 가 짚는다 |

## 결과 (2026-09-26)

- 시험 V1~V6 이 다 섰다 — `tests/test_change_contract.py` 가 **77 통과**(새 시험 10 · 종전 1 을 V2 로 바꿈 · 기대 실패 1 은 그대로).
- **종전 시험 하나를 뒤집었다** — `test_plan_edited_together_clears` 는 계획서에 «아무 줄» 을 더해도 접히는 것을 «이행» 으로 굳혔다.
  그 성질이 곧 4건이 샌 구멍이라 **V2(그 Phase 링크 한 줄)** 로 바꿨다.
- **첫 실물 발화가 이 Phase 자신이었다** — Phase 파일을 만들자 규칙이 이 계획서를 짚고 *«feature_task/phase_226.md 를 가리키지 않는다»* 를 냈다.
  계획서 변경이력에 링크 한 줄을 더해 접었다.
- 설계 `SDD_RM` §4.1 에 한 줄을 더했다 — *`has` 는 `from_trigger` 와 함께만 · `path` 와 함께 적지 않는다* (모양 검사가 그렇게 재므로).
- 함께 고친 설명서 — `Reference/change_contract_internals.md`(흐름 · 완료 판정 다섯 상태 · 스키마 예) · `Guide/system_internals.md`(완료 판정 · 한계).

> **이 문서가 쓰는 기호**: ✅ **끝남**
