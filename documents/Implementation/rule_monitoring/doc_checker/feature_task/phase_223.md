---
type: phase
updated: 2026-09-12
status: closed
tag: t598132812239
---

## Phase 223 — `metrics` 를 생성물 면제에 넣었다 🟢 (2026-09-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` — `GENERATED_INDEX_TYPES` 에 `metrics` |
| **계기** | [`generated_metrics_exemption`](../../../../Works/generated_metrics_exemption/work_plan.md)<!--r695039837631--> · `Q-114` |
| **상위** | [체계 §5.2.0]<!--r227778700382--> · [체계 §5.5]<!--r486376480671--> 이행 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 · **되고 있음**은 🟢

---

## 무엇이 달라지나

`검사 D44`(머리글표 선언)가 `metrics.md` 에 **침묵한다** — 생성기가 그 선언을 안 내기 때문이다.
그 자리를 채우는 것은 **생성기의 몫**이 됐다([체계 §5.3.1]<!--r813540782699--> `v8.128`).

## 🔴 `module_task` 는 «안» 넣었다

`Q-114` 는 둘을 함께 적었으나 **실측에서 갈렸다** —
`gen_module_task.py --check` 가 **「이미 최신」** 이다. 열쇠가 붙어 있는데도 조용하다.

**미검증 추정을 사실처럼 다뤘다면 없는 문제에 코드를 넣었을 것이다.**

## 짝 변경

`gen_tags.GENERATED` 를 함께 고쳤다 —
[Phase 39](../../../tag_tool/gen_tags/feature_task/phase_39.md)<!--r456634008383-->.
