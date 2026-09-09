---
type: phase
updated: 2026-08-30
status: closed
tag: t844545237076
---

## Phase 150 — transcript 를 tail 로 읽는다 (60MB 사각지대) 🟢 (2026-08-30)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/session_close_notice.py` — `edited_paths()` · `unfollowed_placement()` |
| **경위** | 조율형 [`work_closure_checks`](../../../../Works/work_closure_checks/work_plan.md)<!--r200678564301--> — **A단** |
| **상위** | [SR-31]<!--r987475076542--> · [SR-41]<!--r659844952337--> — 요구 신설이 아니라 **구현이 못 미친 것**이다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **통과** · ⬜ **미착수**

### 무엇이 문제인가

지금은 `size > MAX_BYTES` 면 `return []` 로 **조용히** 건너뛴다.
[SR-31]<!--r987475076542--> 이 *"AI 맥락에 도달해야 한다"* 고 요구하는데 그 세션에서는 도달하지 않고,
**건너뛴 사실조차 남지 않는다.**

### 실측 (2026-08-30 스냅샷)

세션 50개 중 60MB 초과 **1건(2%)** · 중앙값 5.5MB · 30~60MB 구간은 **비어 있다**.

### 할 일

- [x] `_iter_lines()` 공용 헬퍼 — 상한 이하는 스트리밍, 초과는 뒤에서 `TAIL_BYTES`(8MB)
      `edited_paths()` 와 `unfollowed_placement()` 가 **같은 헬퍼**를 쓴다
- [x] **범위가 둘로 갈린다** — `hook H3` 은 «이 턴» 이라 tail 로 **완전해진다**
      (보는 범위가 파일 끝에 있다). `H7`·`H4` 는 세션 전체라 **부분 판정**이 되며,
      `is_truncated()` 가 그 사실을 알린다
- [x] **조용한 실패를 없앴다** — `mode_stop` 은 «이미 말하는 턴에만» 덧붙이고
      (조용한 턴을 깨뜨리지 않는다), `mode_end` 는 세션당 1회라 조건 없이 알린다
- [x] 회귀 시험 **6건** 신설 — 상한 이하/초과 · 깨진 첫 줄 · `TAIL_BYTES` 역전 ·
      빈 파일 · `mode_end` 알림. 전체 **988 통과**
- [x] 🔴 **낡은 시험 하나를 뒤집었다** — `test_oversized_is_skipped` 가 빈 목록을
      기대하고 있었다. 그 기대가 곧 이 Phase 가 없앤 동작이라 이름과 뜻을 바꿨다
      (`test_oversized_reads_the_tail`)
- [x] **실기록 실증** — 63.4MB 기록에서 `edited_paths` **17건**(종전 동작이면 0건) ·
      `is_truncated` **True**

### 되돌리기

`MAX_BYTES` 분기를 원래 `return []` 로 되돌린다.
