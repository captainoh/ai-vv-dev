---
type: completed_entry
updated: 2026-11-05
status: reviewed
tag: t492097092069
---

# 665차 · 2026-11-05 — 작업자 AI 세션의 이름 꼴을 정해 `doc-coordinate` 에 적었다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [661~690차](../completed_661_690.md)<!--r897714356569--> — 색인은 그 문서가 갖는다 |
| **경위** | [doc_procedure Phase 240](../../Implementation/skills/doc_procedure/feature_task/phase_240.md)<!--r546308282908--> — 대기열에 올리지 않고 한 걸음에 닫았다 |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 세션 이름의 일 번호(`q368-feedback3`)를 사람이 대기열 항목으로 읽었다 — 이름을 어떤 꼴로 두나.

**답**(사용자 결정 2026-11-05 *«(2) 작업자 명명법은 [repository_약자]_worker_[날짜] 로 정하고 해당 skill doc-coordinator에 반영한다.»* · *«명명법 — 제 안대로»*):

| 칸 | 값 |
|---|---|
| 꼴 | `<저장소 약자>_worker_<YYYYMMDD>` — 날짜는 세션을 띄운 날 · 같은 날 둘째는 끝에 `_2` |
| 짧은 이름 | 같은 글자에 `-` — 앱이 `[a-z0-9-]` · 24자까지만 받는다 |
| 자리 | 꼴은 [doc-coordinate §4]<!--r464488048096-->, 약자 값은 [약자 표](../../../skills/doc-coordinate/references/worker_names.md) |

판을 올리지 않았고 사슬 문서를 고치지 않았다 — 판정은 Phase 240 이 갖는다.
