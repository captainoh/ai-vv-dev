---
type: phase
updated: 2026-08-16
status: closed
tag: t255324896133
---

## Phase 89 — 「진행 중」의 축을 「닫히는가」로 바로잡았다 ✅ (2026-08-16 · 체계 v8.57)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | 체계 §3.12.1<!--r989667223799--> · `templates.md` §1 예시 · 판 `v8.57` |
| **되는 항목** | [Phase 88](phase_88.md)<!--r435803299210--> 의 과잉 — 조율표 **Phase A** |

**경위**: 조율형 [`Works/running_section_link_target`](../../../../Works/running_section_link_target/work_plan.md)<!--r581297573198--> Phase A

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과·되고 있음** — 상태 표시 전용

---

- [x] 🟢 §3.12.1 에 「진행 중 행이 «무엇을» 링크하나」 절 — **닫히는 단위** 둘
- [x] 🟢 `templates.md` §1 예시에 **Phase 링크 형태**를 더했다
- [x] 🟢 판 `v8.56` → `v8.57` · [변경이력 파일](../../../../documentation_system/Changelog/change_log_2026-08-16_v8.57_running_section_link_target.md)<!--r674675317809--> 한 편
- [x] 🟢 [Phase 88](phase_88.md)<!--r435803299210--> 에 정정 배너 — `status` 는 `closed` 유지

### 축이 「폴더」였던 것이 원인이다

[Phase 88](phase_88.md)<!--r435803299210--> 은 *"`Implementation/` 은 두지 않는다"* 로 적었다.
그러면 **도는 Phase 까지 막힌다** — 진행 중인 것을 「완료」에 두라는 뜻이 되어 모순이다.

**Feature 는 계속 살지만 그 작업의 상태는 Phase 가 갖는다.**
폴더로 가르면 폴더 «안에서» 닫히는 단위를 통째로 잃는다.

### 결과는 유지되고 규칙만 좁혔다

`Project_Task.md` 에서 「규칙 준수 감시」 행을 내린 것은 그대로 옳다 —
그 시점에 `rule_monitoring` 에 **열린 Phase 가 0개**였다.
완료 등재(159·160차)는 누적 구역이라 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->).

### `status: corrected` 를 안 붙인 이유

[체계 §6.3]<!--r667619027834--> (4)는 정정된 박제에 `status: corrected` 를 요구한다.
**Phase 파일에는 붙이지 않았다**(사용자 결정) — `gen_work_task_index.py` 의
`MARK` 에 그 값이 없어 **`FALLBACK = "⬜"`(미착수)로 표시**되기 때문이다.
완료된 Phase 가 색인에서 미착수로 읽히면 배너보다 큰 오해를 낳는다.

**대신 배너를 달았다.** `검사 L3` 는 `corrected` 일 때만 배너를 요구하므로 위반이 아니다.
