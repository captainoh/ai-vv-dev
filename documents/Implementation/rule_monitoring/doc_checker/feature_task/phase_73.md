---
type: phase
updated: 2026-08-14
status: closed
tag: t812658191267
---

## Phase 73 — 검사 `L4` 신설: 파일명 ↔ `type` ✅ (2026-08-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`feature_task`](../feature_task.md)<!--r344324237103--> — Phase 색인은 그쪽이 갖는다 |
| **성격** | **박제** — 2026-08-14 의 사실이다 |

- [x] 🟢 `FILENAME_TYPES` — 이름이 규격으로 **고정된 셋만** 본다
- [x] 🟢 **정탐 7건 · 오탐 0** — 다른 저장소 넷에서 **전부 0건**
- [x] 🟢 `검사 D3` 세 곳 등재 · 회귀 시험 **5건**

**`L1` 을 넓히지 않고 새 코드를 만든 근거는 축이 다르다는 것이다** —
저쪽은 **폴더 ↔ type**, 이쪽은 **파일명 ↔ type**. 합치면 출력으로 어느 축인지 갈리지 않는다.

**계기는 `templates.md` 였다.** walkthrough 예시가 `type: plan` 이라
2026-08-14 하루에 **6건**이 같은 값으로 복제됐다. `L1` 은 `Works` 가 넷을
다 받으므로(`{plan, log, report, reference}`) **폴더만으로는 영영 못 잡는다.**

**실측이 검사를 정당화했다**(6개 저장소):

| 파일명 | 규격 | 예외 |
|---|---|---|
| `implementation_plan.md` | `plan` **53/53** | 없다 |
| `Work_Task.md` | `log` **53/53** | 없다 |
| `walkthrough.md` | `report` **46** | `plan` 6 · `log` 1 |

**V4 가 계획을 한 번 뒤집었다** — `triangle_game` 에서 **9건**이 떴다.
전부 `Implementation/` 아래의 `walkthrough.md` 이고, 그쪽은 `report` 로 **고칠 수 없다** —
`FOLDER_TYPES["Implementation"]` 이 `{plan, log}` 라 **`L1` 과 `L4` 가 서로 반대를 요구**한다.
**`walkthrough.md` 만 `Works/` 안으로 한정했다**([체계 §5.5.5]<!--r569348331303--> 좁게 시작한다).
그 배치가 옳은가는 **다른 판단**이다 — 체계는 `Implementation/` 을 2종으로 규정한다.

**조율은 짝 작업이 갖는다** →
[`Works/walkthrough_type_integrity`](../../../../Works/walkthrough_type_integrity/work_plan.md)<!--r374091521888--> Phase C.
