---
type: phase
updated: 2026-11-17
status: closed
tag: t643565918802
---

## Phase 264 ✅ — 검토 화면 다듬기 `Q-465` — 수에 단위 · 덩어리 머리의 숨은번호 · 나무 폭 끌기 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [263](phase_263.md)<!--r164434812101--> · 경위: [계획서](../../../../Works/chain_review_units/work_plan.md)<!--r103032588924--> |
| **대기열** | `Q-465` |
| **설계** | [DD-SK-13]<!--r437301324414-->(설계 030 §5.5.12 · 6차 — 단위 · 숨은번호 · 경계 끌기) |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/engine/layout.ts`(새) · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` |
| **상태** | 닫았다(2026-11-17 · 완료 745차) — 설계 `672d3607` · 코드 `08bf2745` · 판 안 올림 · 보관함에 다시 놓기는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-9` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_units/work_task.md)<!--r361907390225--> 이 갖는다.

### 1. 무엇을 했나

- **수에 단위** — `view.ts`.
  - 나무 `renderWorktree` 는 `+N줄 −M줄`, diff 머리 `renderDiff` 는 `+N자 −M자`.
  - 머리 말풍선 «더한 · 지운 글자 수(빈칸 제외)» 는 그대로다.
- **덩어리 머리의 숨은번호** — `view.ts`.
  - `renderSegments` 안의 숨은번호 처리를 `appendAnchored` 로 떼어, 본문 조각과 덩어리 머리 제목이 함께 쓴다.
  - 머리는 «옛 a–b · 새 c–d · » 를 글로 넣고 제목은 `appendAnchored` 로 — 숨은번호는 작은 «#»(말풍선에 원문).
  - 엔진 `splitAnchors` 는 고치지 않았다 — 이미 `r` · `t` 를 가른다.
- **나무 폭 끌기**
  - `engine/layout.ts`(새 · `obsidian` 을 가져오지 않는다) — `clampTreeWidth` 와 이름 붙은 상수 `MIN_TREE_WIDTH`(160) · `MIN_DIFF_WIDTH`(240) · `TREE_WIDTH_STEP`(16).
  - `main.ts` — 설정 `treeWidth`(비면 null → 스타일시트의 34%). 읽을 때 수가 아니면 null.
  - `view.ts` — 나무와 diff 사이 경계 막대(`role="separator"` · `tabindex=0`).
    - 끌기: 막대에 포인터를 잡아(`setPointerCapture`) 움직임을 막대가 받는다 — 전역 `document` 에 듣지 않아 새 창에서도 같다. 놓을 때 한 번 저장.
    - 키보드: 왼 · 오른 화살표 16px · `Home` 은 처음 폭(설정을 비운다).
    - 몸통 크기가 바뀌면(`ResizeObserver`) 저장된 폭을 다시 묶어 보인다 — 저장값은 그대로 둔다(창을 다시 넓히면 돌아온다). 보기를 닫을 때 끊는다.
  - `styles.css` — `.cr-tree` 의 `min-width` 를 상수와 같은 160px 로 · 경계선을 막대로 옮김 · 막대는 테마 변수 색 · `col-resize` 커서.

### 2. 계획대로 되지 않은 것

- 덩어리 머리의 숨은번호는 엔진을 고칠 일이 아니었다 — `splitAnchors` 가 이미 `t` 를 갈랐고, 머리가 그 길을 안 탔을 뿐이다.
- 형 검사가 없다 — esbuild 는 형을 보지 않고 `typescript` 꾸러미가 없다(앞 묶음과 같다). 나머지는 [결과 보고](../../../../Works/chain_review_units/walkthrough.md)<!--r607002880145--> 가 갖는다.

### 3. 시험

- **엔진 시험 19건 통과**(`node --test obsidian/chain-review/test/engine.test.ts` · 2026-11-17) — 새 둘:
  - `splitAnchors` 가 덩어리 머리 꼴 제목 «### OC-0012 · … [OC-0012]» 끝의 `t` 주석을 가른다.
  - `clampTreeWidth` — 비었을 때 · 수가 아닐 때 · 나무 최소보다 좁을 때 · diff 최소를 침범할 때 · 몸통이 둘의 합보다 좁을 때 · 몸통이 아직 0 일 때.
- **빌드** — `npm ci`(떼어 낸 작업 폴더 · `node_modules` 는 git 밖) 뒤 `node esbuild.config.mjs` → `main.js` 42.9kb. esbuild 는 형을 검사하지 않는다.
- 화면(단위 글 · 머리의 «#» · 막대 끌기 · 키보드 · 새 창)은 기계가 재지 않는다 — 들인 뒤 사람이 본다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 745차).

- **2026-11-17** — 열었다 — 멈춤 «검토 화면 다듬기 코드»(대기열 `Q-465` · 번호는 장부 발급).
