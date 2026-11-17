---
type: phase
updated: 2026-11-17
status: closed
tag: t659550846597
---

## Phase 265 ✅ — 검토 화면 새 창 결함 고침 `Q-466` — 잎을 불러와 앞에 세우기 · 잎의 창 · 열지 못하면 까닭 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [264](phase_264.md)<!--r643565918802--> · 경위: [계획서](../../../../Works/chain_review_popout/work_plan.md)<!--r112491247443--> |
| **대기열** | `Q-466` |
| **설계** | [DD-SK-13]<!--r437301324414-->(설계 030 §5.5.12 · 7차 — 열지 못하면 까닭 · 늦게 불러오는 잎을 불러와 앞에 세움) |
| **변경 대상** | `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/view.ts` · `tests/test_chain_review_plugin.py` |
| **상태** | 닫았다(2026-11-17 · 완료 746차) — 설계 `8e4c4d42` · 코드 `555b253f` · 판 안 올림 · 보관함에 다시 놓기는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-9` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_popout/work_task.md)<!--r208471101230--> 이 갖는다.

### 1. 무엇을 했나

- **`openView`** — `main.ts`.
  - 그 자리에 이미 있는 Chain Review 잎을 쓴다 — «tab» 은 본 창 가운데(`rootSplit`), «window» 는 새 창의 잎. 없을 때만 `getLeaf(where)`.
  - 차례: `await setViewState` → `await workspace.revealLeaf` → `await loadIfDeferred`(있을 때 · 1.7.2 부터) → `setActiveLeaf(leaf, { focus: true })`.
  - «새 창으로» 를 다시 눌러도 새 창이 쌓이지 않는다.
- **잎의 창** — `view.ts`.
  - `win` 게터(`containerEl.win`) — `ResizeObserver` · `setInterval` · `clearInterval` 을 거기서 만든다. 본 창 전역을 쓰던 세 자리가 전부다.
- **열지 못하면 까닭** — `view.ts`.
  - `onOpen` 의 몸통을 `build()` 로 떼고 `try/catch` — 던지면 타이머 · 관찰자를 걷고 그 잎에 «검토 화면을 열지 못했다: <까닭>» · `console.error("[chain-review] onOpen failed", e)`. 읽기(`refresh`)는 만든 뒤에만 띄운다.
- **열림 흔적** — `view.ts` `trace` — 열 때 · 닫을 때 한 줄씩 `[chain-review] onOpen · 본 창|새 창 · <잎 id 앞 여섯>`(`console.info`). 잎 id 는 공개 API 가 아니라 없으면 `?`.

### 2. 계획대로 되지 않은 것

- 원인은 고친 판으로 확정한다 · 창 사이 옮김은 다루지 않았다 · 형 검사가 없다 — 까닭은 [결과 보고](../../../../Works/chain_review_popout/walkthrough.md)<!--r299295364668--> 가 갖는다.

### 3. 시험

- **정적 시험 셋**(`tests/test_chain_review_plugin.py` `PopoutSafe` · 2026-11-17) — `view.ts` 에 맨 `window.setInterval` · `window.clearInterval` · `new ResizeObserver(` 없음 · `openView` 에 `getLeavesOfType` · `await ws.revealLeaf` · `loadIfDeferred` · `setActiveLeaf` · `onOpen` 에 `catch` · 까닭 글 · 흔적 줄 꼴. 그 파일 5건 통과.
- **엔진 시험** — 바뀌지 않았다(고친 곳이 화면 코드).
- **빌드** — `node esbuild.config.mjs` → `main.js` 44.7kb. 형은 안 본다.
- 화면(새 창 열기 · 탭 누르기 · 다시 누르기 · 흔적 줄)은 다시 놓은 뒤 사람이 본다 — 원인 판정(후보 1)도 그때 확정한다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 746차).

- **2026-11-17** — 열었다 — 멈춤 «새 창 코드»(대기열 `Q-466` · 번호는 장부 발급).
