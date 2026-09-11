---
type: phase
updated: 2026-08-14
status: closed
tag: t162733014527
---

## Phase 12 — `templates.md` walkthrough 예시의 `type` 정정 ✅ (2026-08-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`feature_task`](../feature_task.md)<!--r208720507971--> — Phase 색인은 그쪽이 갖는다 |
| **성격** | **박제** — 2026-08-14 의 사실이다 |

- [x] 🟢 `type: plan` → **`report`** · `status: reviewed` → **`closed`**
- [x] 🟢 왜 그런지 **예시 위에 한 문단** — 값만 고치면 다시 틀린다

**한 번의 오류가 여섯 번 복제됐다.** 템플릿은 SSOT 이므로 **틀리면 곱해진다** —
2026-08-14 하루에 만든 walkthrough **6건이 전부** 이 예시를 따라 `type: plan` 이었다.

**`report` 가 옳은 근거는 [체계 §5.2.2]<!--r724679467044--> 다.** `plan` 은
*"`Works/` 는 종료 시 박제 — `status: closed` 로 가른다"* 로 정의된 값인데,
**walkthrough 는 처음부터 박제**라 그 가름이 필요 없다.
`plan` 을 쓰면 `closed` 가 붙기 전까지 **갱신형으로 오판**된다.

**값만 고치지 않고 근거를 함께 적었다** — 값은 다음 사람이 *"왜 report 지"* 라 물을 때
근거가 없으면 **되돌려 놓는다.** 검사 `L4` 가 그때 잡지만, 잡히기 전에 한 번 더 복제된다.

**재발 차단은 짝 Phase 가 갖는다** →
[`doc_checker` Phase 73](../../../rule_monitoring/doc_checker/feature_task/phase_73.md)<!--r812658191267-->.
