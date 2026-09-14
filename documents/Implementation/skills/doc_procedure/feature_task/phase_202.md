---
type: phase
updated: 2026-09-14
status: closed
tag: t439101802648
---

## Phase 202 — 판을 올린 뒤 보낼 때 «갈렸다» 로 막히는 갈래를 알린다 🟢 (2026-09-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `skills/doc-edition/SKILL.md` «다 밟은 뒤» 절 — 세 줄 |
| **경위** | 조율형 [`roundtrip_contained_divergence`](../../../../Works/roundtrip_contained_divergence/work_plan.md)<!--r350054920577--> Phase 6 |
| **상위** | 없다 — **skill 절차**라 이행할 요구·설계가 없다 |

---

## 무엇이 없었나

그 절은 «판이 앞선 쪽을 보내는 것은 얹기라 막히지 않는다» 로 끝났다.
**단독 저장소에 커밋이 하나라도 있으면 앞선 것이 아니라 갈린 것**이라 막힌다 — 2026-09-14 에 두 module 이 그랬다.
그 갈래가 없어 «판을 올렸으니 보내면 된다» 로 읽혔다.

## 무엇을 넣었나

| 무엇 | 어디로 보내나 |
|---|---|
| 단독 쪽 커밋이 있으면 «갈렸다» 로 막힌다 | — |
| 내용까지 같으면 먼저 당겨 온 뒤 보낸다 | [SR-120]<!--r795137169398--> |
| 어느 쪽인지 가르는 법 | `subtree-absorb` 의 «판이 다르면» 절 · 함정 5 |

**가르는 법을 옮겨 적지 않았다** — `subtree-absorb` 가 갖는다(SSOT).

## 짝 변경

`subtree-absorb` 함정 5·10 — [repo_ops Phase 7](../../repo_ops/feature_task/phase_07.md)<!--r141449996884-->.
