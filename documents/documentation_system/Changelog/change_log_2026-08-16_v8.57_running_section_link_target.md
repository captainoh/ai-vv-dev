---
type: changelog_entry
updated: 2026-08-16
status: reviewed
---

# 2026-08-16 · v8.57 — `§1 진행 중` 의 축을 「닫히는가」로 바로잡았다

| 항목 | 내용 |
|------|------|
| **대상** | 체계 §3.12.1 — `Project_Task` 「진행 중」 행의 링크 대상 |
| **계기** | 사용자 지적 — *"Phase 가 그 작업의 상태를 갖는다"* |
| **수명주기** | **[박제]** — 그때의 사실이다 |

> **이 판은 `v8.56` 의 정정이다**(체계 §5.3 (c) 오류 정정).

---

## 1. `v8.56` 이 축을 잘못 잡았다

전날 판은 이렇게 적었다.

> *"`Implementation/<Unit>/<Feature>/` 는 여기 두지 않는다 — 그 진척은 §3 완료가 Phase 단위로 갖는다."*

**두 문장 다 과하다.**

| 무엇이 문제인가 |
|---|
| Feature 는 계속 살지만 **그 작업의 상태는 Phase 가 갖는다** — Phase 는 `status: closed` 로 닫힌다 |
| 진행 중인 Phase 를 §3 완료에 두라는 뜻이 되어 **모순**이다 |

**진짜 결함은 폴더가 아니라 «걸린 대상» 이었다** — Unit 진입점 `Work_Task.md` 다.
그것은 하위 Phase 를 비추는 **색인**이라 `status` 가 영영 `draft` 이고,
그래서 `검사 W11` 이 울 수 없었다.

**폴더로 가르면 Phase 를 통째로 잃는다.** 축은 **«그 링크가 닫히는가»** 다.

## 2. 무엇을 정했나

| 걸 수 있는 것 | 왜 |
|---|---|
| `Works/<issue>/Work_Task.md` | issue 가 종료된다(체계 §3.7.7) |
| `Implementation/…/Work_Task/phase_NN.md` | **Phase 가 닫힌다**(체계 §3.7.7 · §3.12.3) |

**Unit·Feature 의 `Work_Task.md` 진입점은 걸지 않는다.**
**열린 Phase 는 「진행 중」에, 닫힌 Phase 는 「완료」에 간다.**

## 3. 검사기를 함께 넓혔다 — 이것이 이 판의 절반이다

`check_docs.py` 의 `_closed_while_running` 첫 줄이 판정 대상을 좁히고 있었다.

```python
if not target.endswith("Work_Task.md"):
    continue
```

**규칙만 고쳤다면 감시는 0인 채로 남았다.** `검사 W8` 은 통과한다 —
`Work_Task/phase_07.md` 에도 `Work_Task` 문자열이 있어 「링크 없음」으로 잡히지 않는다.
**규격은 맞아지고 기계는 아무것도 안 보는 상태**가 됐을 것이다.

`v8.56` 이 바로 그 형태의 결함을 고치던 판이다. **하루 만에 같은 함정을 다시 팔 뻔했다.**

> **진입점은 검사기가 가르지 않는다.** `status` 가 늘 `draft` 라 판정이 조용히 넘어간다.
> *"걸지 마라"* 는 규칙이 막고, 검사는 *"걸린 것이 닫혔으면 알린다"* 만 한다.
> 두 판정을 한 검사에 넣으면 새 축이 되는데, 표본이 1건이라 아직 만들지 않는다(체계 §1.1).

## 4. `v8.56` 의 «결과» 는 유지된다

`Project_Task.md` 「진행 중」에서 「규칙 준수 감시」 행을 내린 것은 **그대로 옳다** —
그 시점에 `rule_monitoring` 에 **열린 Phase 가 0개**였다(Phase 19 까지 전부 `closed`).

**결과는 맞았고 규칙 문장이 과했다.** 그래서 완료 등재(159·160차)는 고치지 않는다 —
누적 구역이고 그때의 사실이다(작업 원칙 `[21]`).

## 5. 계획대로 되지 않은 것

**정정 대상이 규칙 하나인 줄 알았는데 검사기가 따라왔다.**
축을 「폴더」에서 「닫히는가」로 옮기는 순간, 종전 검사기의 한 줄이 **침묵 조건**이 된다.
규칙을 바꿀 때 **그 규칙을 기계가 어떻게 읽고 있었는지** 함께 봐야 한다는 것이 이번 교훈이다.

## 6. 경위

- 조율형 작업: [`Works/running_section_link_target`](../../Works/running_section_link_target/walkthrough.md)
- 규칙 판: [`documentation_system` Phase 89](../../Implementation/documentation_system/feature_task/phase_89.md)
- 검사기: [`doc_checker` Phase 89](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_89.md)
- 정정 대상: [`v8.56` 로그](change_log_2026-08-16_v8.56_running_section_finite_only.md)

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 닫히는 단위 | 언젠가 `status: closed` 가 되는 대상. issue 와 Phase 가 그렇다 |
| 진입점(색인) | 하위 파일 목록을 비추는 문서. 자기 상태를 갖지 않는다 |
| 침묵 조건 | 검사가 대상을 만나지 못해 영영 발화하지 않게 만드는 코드 조건 |
| 박제 정정 | 덮어쓰지 않고 취소선·배너·변경이력으로 덧붙이는 절차(체계 §5.3) |
