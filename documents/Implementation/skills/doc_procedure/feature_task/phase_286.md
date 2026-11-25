---
type: phase
updated: 2026-11-25
status: draft
---

## Phase 286 — 검토 화면 좌우 나란히의 두 칸 폭 조절 (진행 중)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-13](../../../../SDD/030_SDD_skills/0512_chain_review.md)<!--r437301324414--> 경계 규범 |
| **조율** | [계획서](../../../../Works/chain_review_layout_i18n/work_plan.md)<!--r515171758089--> 16 절 — `Q-512` 보완 3 · 차례 286 → 들이기 |
| **요구** | [SR-217]<!--r437315466820--> (요구는 바뀌지 않았다 — 그 수단) |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/engine/layout.ts` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` · `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **상태** | **진행 중**(2026-11-25) |

---

### 무엇을 하나 — 코드를 쓰기 전에 적는다

- **엔진** `layout.ts` — 좌우 칸 최소 폭(이름 붙은 상수 · 나무 최소 폭과 같은 160 px) · 키보드 한 걸음 · 비율 조이기(두 칸 모두 최소 폭 · 칸이 좁아 둘 다 못 지키면 반반 · 비율이 없으면 반반). Obsidian 없이 시험한다.
- **설정** — `splitRatio`(없으면 반반) — 모든 문서에 하나(설계 [DD-SK-13]<!--r437301324414-->).
- **화면** — 좌우 나란히일 때 diff 칸 전체 높이에 세로 경계 하나 · 끌어서 비율을 바꾸고 놓을 때 기억 · 초점을 두고 화살표 키 · Home 은 반반 · 비율은 격자 두 열의 몫으로 · 경계를 옮기면 줄이 다시 접히므로 색 표시도 다시 놓는다.
- **사전** — 경계의 말풍선 · 접근성 이름.
- **시험** — 엔진 시험(비율 조이기 · 반반 · 좁은 칸). 화면은 손 확인.

### 한 것(2026-11-25)

- **엔진** `layout.ts` — `MIN_SPLIT_COLUMN`(= 나무 최소 폭 160 px) · `SPLIT_RATIO_STEP`(0.05) · `clampSplitRatio`(두 칸 최소 폭 · 좁으면 반반 · 없으면 반반).
- **설정** — `splitRatio`(없으면 반반 · 모든 문서에 하나).
- **화면** — 좌우 나란히일 때 diff 칸 전체 높이의 세로 경계 하나(첫 격자의 왼쪽 칸 끝에 놓음) · 끌기 · 놓을 때 기억 · 화살표 키 · Home 은 반반 · 비율은 격자 두 열의 몫(`--cr-split-cols`) · 비율이 바뀌면 경계와 색 표시를 다시 놓음 · 창 크기가 바뀌면 최소 폭을 다시 지킴 · 긴 줄이 칸을 넓히지 못하게 칸의 최소 폭을 0 으로.
- **사전** — 새 이름 2(경계의 접근성 이름 · 말풍선).
- **시험** — 엔진 시험 1(비율 조이기) · 결과 `node --test` 49 통과 · Python 시험 둘 16 통과 · 빌드 성공(`main.js` 108.6 KB).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 폭 비율 | 좌우 두 칸이 diff 칸 폭을 나눠 갖는 몫 — 0.5 가 반반 |
| 최소 폭 | 경계를 끌어도 한 칸이 이보다 좁아지지 않는 폭 |
