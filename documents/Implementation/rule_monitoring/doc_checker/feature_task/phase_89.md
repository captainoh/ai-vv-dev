---
type: phase
updated: 2026-08-16
status: closed
tag: t373613996262
---

## Phase 89 — `검사 W11` 이 Phase 파일을 본다 ✅ (2026-08-16 · 체계 v8.57)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/check_docs.py` `_closed_while_running` · 시험 2건 · `SDD` 02 · skill 2건 |
| **되는 항목** | `v8.56` 의 과잉 정정 — 조율표 **Phase B** |

**경위**: 조율형 [`Works/running_section_link_target`](../../../../Works/running_section_link_target/work_plan.md)<!--r581297573198--> Phase B

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과·되고 있음** — 상태 표시 전용

---

- [x] 🟢 회귀 시험 **2건을 빨간 채로 먼저** 썼다 — 정탐(닫힌 Phase) · 침묵(도는 Phase)
- [x] 🟢 `CLOSING_UNIT` 정규식 신설 — `Work_Task.md` **또는** `Work_Task/phase_NN.md`
- [x] 🟢 `SDD` [020_overview](../../../../SDD/020_SDD_rule_monitoring/020_overview.md)<!--r341432359681--> · `doc-work`·`doc-verify` 의 `W11` 행
- [x] 🟢 회귀 **305건 통과** · 뮤테이션 18종 전부 잡힘

### 한 줄이 침묵 조건이었다

```python
if not target.endswith("Work_Task.md"):
    continue
```

**규칙만 넓혔다면 감시는 0인 채로 남았다.** `검사 W8` 은 통과한다 —
`Work_Task/phase_07.md` 에도 `Work_Task` 문자열이 있어 「링크 없음」으로 잡히지 않는다.
**규격은 맞아지고 기계는 아무것도 안 보는** 상태가 됐을 것이다.

`v8.56` 이 바로 그 형태의 결함을 고치던 판이었다. **하루 만에 같은 함정을 다시 팔 뻔했다.**

### 진입점을 가르지 않았다

`Implementation/<Unit>/<Feature>/Work_Task.md` 진입점도 정규식에는 걸린다.
**갈릴 필요가 없다** — 진입점은 `status` 가 늘 `draft` 라 판정이 조용히 넘어간다.

| 층 | 무엇을 맡나 |
|---|---|
| 규칙([체계 §4.13.1]<!--r498091526149-->) | *"진입점을 «걸지 마라»"* |
| 검사(`W11`) | *"걸린 것이 «닫혔으면» 알린다"* |

**검사기에 두 판정을 넣지 않았다** — 넣으면 *"진입점을 걸었다"* 를 잡는 새 축이 되는데,
그것은 표본이 1건이라 아직 만들지 않는다([체계 §2.1]<!--r675127520621-->).

### 침묵 시험이 정탐보다 중요했다

도는 Phase(`status: draft`)를 잡으면 **전건 오탐**이다 —
새 규칙은 도는 Phase 를 §1 에 **두라고** 하기 때문이다.
정탐만 썼다면 「잡는다」는 확인되고 「안 잡는다」는 확인되지 않은 채 넘어갔을 것이다.
