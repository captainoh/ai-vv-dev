---
type: phase
updated: 2026-09-12
status: closed
tag: t456634008383
---

## Phase 39 — `metrics` 를 생성물 목록에 넣었다 🟢 (2026-09-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `gen_tags.py` — `GENERATED` 에 `metrics` |
| **계기** | [`generated_metrics_exemption`](../../../../Works/generated_metrics_exemption/work_plan.md)<!--r695039837631--> · `Q-114` |
| **상위** | [체계 §5.2.0]<!--r227778700382--> 이 `metrics` 를 「갱신(생성기)」로 정했다 — 그 이행 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 · **되고 있음**은 🟢

---

## 무엇이 없었나

`metrics.md` 는 **매번 통째로 다시 쓰이는데** 목록에 없어 `--sync-refs`·`--convert-links`
가 열쇠를 붙였다. 다음 생성이 지우고 다시 붙는 **왕복**이다.

## 측정 — 음성 대조로 갈랐다

`md_to_video` 의 `metrics.md` 에 **열쇠 없는 링크**를 심고 두 번 돌렸다.

| 면제 | 결과 |
|---|---|
| **있을 때** | 안 붙는다 |
| **없을 때** | `<!--r511262426955-->` 가 붙는다 |

**첫 심은 결함은 부적절했다** — 목적지(`README.md`)에 닻이 없어 **양쪽 다 안 붙었다.**
닻이 있는 문서로 바꿔야 대조가 갈렸다.

## 짝 변경

`check_docs.GENERATED_INDEX_TYPES` 를 함께 고쳤다 —
[Phase 223](../../../rule_monitoring/doc_checker/feature_task/phase_223.md)<!--r598132812239-->.
**두 목록은 같아야 한다** — 주석이 그렇게 못 박는다.
