---
type: phase
updated: 2026-11-27
status: closed
tag: t707646838818
---

# Phase 182 — 진입점 선언을 skill 셋에 반영했다 (2026-09-06 · `v8.181`)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> |
| **조율** | [`entrypoint_declaration`](../../../../Works/entrypoint_declaration/work_plan.md)<!--r802616511092--> Phase 2 |
| **변경 대상** | `doc-sdd/SKILL.md` · `doc-work/SKILL.md` · `doc-place/SKILL.md` |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · `e04e2723` 에서 했고 세 skill 에 반영이 실재한다 · 조율 Works `entrypoint_declaration` 닫힘(완료 444).

---

## 무엇을 바꿨나

| skill | 무엇 |
|---|---|
| `doc-sdd` | 경로 표를 **「설계가 여럿인가」** 기준으로. `type` 표의 `sdd` 행도 새 꼴로 |
| `doc-work` | 골격 생성 목록에 **`entrypoint`** 한 줄 — 진입점이면 적고 아니면 안 적는다 |
| `doc-place` | 진입점을 **선언이 정한다**는 한 줄 |

## `doc-verify` 는 «안» 고쳤다

새 검사가 아직 없어 **자기검사 표에 적을 코드가 없다**.
지금 적으면 `검사 D3`(전수 목록)가 없는 코드를 가리키게 된다.
그 자리는 Phase 5 다 — 검사 셋을 세울 때 함께 적는다.

## 변경이력

- **2026-11-27** — 닫음(`status: closed`) — `Works/old_open_units_cleanup` · Claude Opus 5.5.

- **2026-09-06** — 작성. 조율형 `Works` 의 Phase 2 몫이다.
