---
type: phase
updated: 2026-08-16
status: closed
tag: t937082262623
---

## Phase 96 — 옛 `type` 값 넷을 회수한다 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` |
| **계기** | 조율형 [`type_attachment`](../../../../Works/type_attachment/work_plan.md)<!--r473572991257--> — **4단계** |
| **성격** | 🔴 **부착이 끝난 «뒤에만» 한다** — 먼저 걷으면 남은 문서가 그 자리에서 막힌다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 할 것

- [x] `VALID_TYPE` 에서 `index`·`log`·`plan`·`report` 를 뺀다
- [x] `TYPE_LIFECYCLE`·`TRANSITIONAL`·`LEGACY_TYPE` 정리
- [x] `FILENAME_TYPES`·`FOLDER_TYPES` 에서 옛 값 제거 · `Implementation` 에 `reference` 추가
- [x] `NAME_LIFECYCLE`(`glossary.md`) **폐기** — `glossary` 값이 붙었다
- [x] 시험 — 옛 값이 이제 `검사 F4` 로 «걸리는가»

**회수는 «지우기» 가 아니라 «옮기기» 다** — 개명 때 배운 것이다.
옛 값을 그냥 빼면 판정하지 않고 통과시켜 **검사 없는 자리**가 된다.
