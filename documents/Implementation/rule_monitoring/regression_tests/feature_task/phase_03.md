---
type: phase
updated: 2026-08-09
status: closed
tag: t546097252774
---

## Phase — `SR` ID 자릿수 회귀 ✅ (2026-08-09)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`feature_task`](../feature_task.md)<!--r782192031005--> — Phase 색인은 그쪽이 갖는다 |
| **성격** | **박제** — 2026-08-09 의 사실이다 |

- [x] 🟢 **`SrIdWidth` 2건 신설** — `tests/test_change_contract.py`.
      4자리(`SR-0001`)와 2자리(`SR-99`)를 **짝으로** 본다
- [x] **왜 필요했나** — 체계 **v8.33** 이 새 프로젝트에 `SR-NNNN` 을 권한다.
      이 저장소는 2자리라 **여기서 재지 않으면 4자리를 아무도 확인하지 않는다**
- [x] 🔴 **처음 만든 시험이 틀렸다** — `design-header-to-syrs` 를 겨냥했는데
      그 규칙은 **설계**를 고쳤을 때 발화한다. `SyRS` 요구 표를 보는 것은
      `syrs-to-design` 이고 `**SR-`(**볼드**)를 본다
- [x] 🟢 **실물 뮤테이션** — 패턴을 `**SR-9`(2자리 전용)로 좁히자
      **4자리 시험만** 붉어졌다. 자릿수 차이를 실제로 가른다
- [x] **[IT-18]<!--r206838184275--> 에 등재** — 「`SR` ID 자릿수」 한 줄

경위: [`Works/ocd_and_id_scheme/`](../../../../Works/ocd_and_id_scheme/walkthrough.md)<!--r742006396062-->
