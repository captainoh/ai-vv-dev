---
type: phase
updated: 2026-08-30
status: closed
tag: t735525552206
---

## Phase 174 — `W15` 를 skill 두 곳에 등재 🟢 (2026-08-30)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `skills/doc-verify/SKILL.md` §3 · `skills/doc-work/SKILL.md` §3 |
| **경위** | 조율형 [`task_staleness_check`](../../../../Works/task_staleness_check/work_plan.md)<!--r848056311167--> — **C단** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 볼드로 · ⬜ **미착수**

### 왜 별도 Phase 인가

**`검사 D3` 가 등재처 전부를 대조한다** — `체계 §5.6` · `doc-verify` 의 검사 표 · `doc-work` 의 「검사 결과 읽는 법」 표.
하나라도 빠지면 **두 skill 이 서로 다른 부분집합**을 갖게 된다(2026-07-30 실사고).

### 할 일

- [x] `doc-verify` 의 **검사 표**에 `W15` 한 행
- [x] `doc-work` 의 **「검사 결과 읽는 법」 표**에 `W15` 한 행
- [x] **두 표의 문구를 맞췄다** — 정본은 `체계 §5.6` 이고 여기는 「무엇부터 고치나」다
- [x] `검사 D3` 침묵 확인
- [x] 🔴 **등재처가 «넷» 이었다** — 계획서가 셋이라 적었으나 `Guide/system_internals.md` 의
      코드 표도 대상이었다. `검사 D3` 가 그 자리에서 짚었다
- [x] 🔴 **배포 사본을 다시 돌렸다** — skill 을 고치면 `install/sync_all.ps1` 이 필요하다.
      시험 `test_copy_deployments_match_the_repo` 가 잡았다

### 되돌리기

두 행을 지운다. 다만 `검사 D3` 가 그 자리에서 운다.
