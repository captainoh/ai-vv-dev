---
type: work_task
updated: 2026-09-19
status: draft
tag: t668398397798
---

# 진척 — 절이 없는 문서는 판 번호를 어디 적나

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 1 대기 |
| **다음 작업** | 체계 §13.4 에 예외 조항을 넣는다 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r111036472212--> |

## Phase 1 — 규격 수정 ⬜

- [ ] [판올림절차](../../documentation_system/130_edition.md)<!--r544098354409--> 둘째 걸음에
      「적을 절이 없으면 항목에 적는 것으로 갈음한다」를 넣는다
- [ ] 조건을 **구조**로 적는다 — `type` 값이 아니라 「절이 없다」
- [ ] `doc-edition` §A 의 「본문 표기」 걸음에 그 갈래를 한 줄

## Phase 2 — 판 올림 ⬜

- [ ] `doc-edition` §A 를 밟는다 — 변경로그 · 본문 표기 · 이행표 차례로
- [ ] 이행표는 **마지막**이다([판올림절차](../../documentation_system/130_edition.md)<!--r544098354409-->)
- [ ] 「이행 없음」인지 판정해 채운다 — 빈 칸으로 두지 않는다

## Phase 3 — 검증·마감 ⬜

- [ ] `check_all.py --root .` — V1~V4
- [ ] `walkthrough.md` 작성
- [ ] `work_plan`·`work_task` 를 `closed` 로 · `Project_Task.md` 「완료」로

> **`walkthrough` 채우는 시점**(형식 골격 조건 4 ·
> [체계 §5.6.1](../../documentation_system/051_checks.md)<!--r337233200915-->)
> — **Phase 2 에서 판이 서는 때**다.

## 변경이력

- **2026-09-19** — 최초 작성.
