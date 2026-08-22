---
type: phase
updated: 2026-08-16
status: closed
---

## Phase 88 — `§1 진행 중` 의 범위를 좁혔다 ✅ (2026-08-16 · 체계 v8.56)

> **정정 (2026-08-16)** — 아래 **두 곳이 틀렸다**(취소선으로 표시했다).
> (1) **축을 «폴더» 로 잡은 것** (2) *"`검사 W11` 은 고치지 않았다"*.
> `Implementation/…/Work_Task/phase_NN.md` 는 **닫히는 단위**라 「진행 중」에 둘 수 있다.
> 맞는 축은 **«그 링크가 닫히는가»** 다 — [Phase 89](phase_89.md) 가 `v8.57` 로 바로잡았다.
> **결과(그 행을 내린 것)는 유지된다** — 그때 열린 Phase 가 0개였다.
> `status` 는 `closed` 로 둔다(색인 생성기가 `corrected` 를 미착수로 표시한다).

| 항목 | 내용 |
|------|------|
| **변경 대상** | 체계 §3.12.1<!--r989667223799--> — `Project_Task` 양식 표의 §1 행 |
| **되는 항목** | `Project_Task.md` §1 「규칙 준수 감시」 — 조율표 **Phase A** |

**경위**: 조율형 [`Works/running_section_scope`](../../../../Works/running_section_scope/work_plan.md) Phase A

> **이 문서가 쓰는 기호**([체계 §0.2]<!--r786734686802-->): 🟢 **통과·되고 있음** — 상태 표시 전용

---

- [x] 🟢 §3.12.1 양식 표 아래에 단서 — **§1 에는 「끝나는 작업」만**
- [x] 🟢 판 `v8.55` → `v8.56` · [변경이력 파일](../../../../documentation_system/Changelog/change_log_2026-08-16_v8.56_running_section_finite_only.md) 한 편
- [x] 🟢 색인 재생성(`gen_changelog_index.py`)

### 규칙을 새로 만들지 않았다

[체계 §3.8.7]<!--r336404081098--> 이 *"`Implementation/…/<Feature>/` 는 마감 시점이 없다"* 를 이미 갖고 있었고,
§3.12.1 이 *"§1 진행 중 · 표만 · 각 행에 `Work_Task.md` 링크"* 를 갖고 있었다.

**빠진 것은 둘 사이의 한 줄이다** — *"어느 `Work_Task` 인가"*.
두 규칙이 각각 옳은데 만나는 자리에 구멍이 났다.
~~`Works/` 것과 `Implementation/` 것은 수명주기가 «정반대» 인데 같은 칸에 들어갈 수 있었다.~~
→ **정정**: 폴더가 아니라 **진입점(색인) 과 Phase** 가 갈린다.
`Implementation/` 안에서도 `Work_Task/phase_NN.md` 는 닫힌다 — [Phase 89](phase_89.md).

### 검사를 붙이지 않았다

**표본이 1건이다.** [체계 §1.1]<!--r675127520621--> 과 §4.5.5 가 같은 방향으로 막는다 —
사례가 모이기 전에 검사를 만들면 규칙보다 좁거나 넓은 것이 굳는다.

~~`검사 W11` 은 «고치지 않았다». 대상이 바로잡히면 그대로 값을 한다.~~
→ **정정**: 고쳐야 했다. `_closed_while_running` 이 `endswith("Work_Task.md")` 로 걸러
**Phase 링크를 아예 안 봤다** — 규칙만 넓히면 감시가 0인 채로 남는다.
[`doc_checker` Phase 89](../../../rule_monitoring/doc_checker/feature_task/phase_89.md) 가 넓혔다.

### 이 판이 자기 사례를 갖는다

새 규칙의 **첫 정답 사례**는 이 작업 자신이다 —
조율형 `Works/running_section_scope` 는 끝나는 작업이라 §1 에 들어갔고,
`walkthrough.md` 를 쓰면 닫혀 §3 으로 옮겨진다.
**첫 반례**는 지운 그 행이고, 변경이력 파일이 박제로 갖는다.
