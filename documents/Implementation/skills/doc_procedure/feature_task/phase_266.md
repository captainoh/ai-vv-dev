---
type: phase
updated: 2026-11-17
status: closed
tag: t669747104243
---

## Phase 266 ✅ — 검토 화면 새 창에 빈 탭이 생기는 결함 고침 `Q-467` — 새 창에서만 «지금 탭으로 쓸 수 있는 탭» (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [265](phase_265.md)<!--r659550846597--> · 경위: [계획서](../../../../Works/chain_review_newtab/work_plan.md)<!--r221500495826--> |
| **대기열** | `Q-467` |
| **설계** | [DD-SK-13]<!--r437301324414-->(설계 030 §5.5.12 · 8차 — 새 창의 검토 화면은 지금 탭으로 쓸 수 있는 탭 · 본 창은 아님 · 창은 부를 때마다 가림) |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `tests/test_chain_review_plugin.py` |
| **상태** | 닫았다(2026-11-17 · 완료 750차) — 설계 `60d1fd15` · 코드 `fe0a18de` · 판 안 올림 · 보관함에 다시 놓기는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-11` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_newtab/work_task.md)<!--r231278778517--> 이 갖는다.

### 1. 무엇을 했나

- **`navigation` 접근자** — `view.ts` 생성자.
  - `Object.defineProperty(this, "navigation", { configurable: true, get: () => this.inPopout() })` — 새 창에 있을 때만 참.
  - 왜 생성자인가: `ItemView` 형이 `navigation` 을 필드로 선언해 클래스 접근자는 형 오류다.
- **창 가름** — `view.ts` `inPopout`.
  - `this.leaf.getContainer() !== this.app.workspace.rootSplit` — 부를 때마다 잰다.
  - `getContainer` 는 공개 API(0.15.4 부터 · 최소 판 1.5.0 보다 앞)다. 본 창 가운데 · 옆 막대는 `rootSplit`, 새 창은 그 창을 준다.
  - Obsidian 1.15.1 의 `getUnpinnedLeaf` 가 «같은 창» 을 같은 함수로 가른다 — 근거 표는 [계획서](../../../../Works/chain_review_newtab/work_plan.md)<!--r221500495826--> «창을 무엇으로 가르나».
- **흔적 줄** — `trace` 의 창 가름을 `inPopout` 으로 — 줄 꼴은 그대로.

### 2. 계획대로 되지 않은 것

- 옛 판 대비 분기(`getContainer` 가 없으면 거짓)를 처음 넣었다가 걷었다 — 공개 API 의 시작 판이 최소 판보다 앞이라 걸릴 일이 없다.

### 3. 시험

- **정적 시험 하나**(`tests/test_chain_review_plugin.py` `PopoutSafe.test_navigation_only_in_popout_judged_per_call` · 2026-11-17) — `defineProperty` 로 `navigation` 을 `inPopout` 에 묶는다 · `inPopout` 이 `getContainer` 와 `rootSplit` 을 쓴다 · 흔적 줄이 같은 가름을 쓴다 · `containerEl.win === window` 가 남지 않는다. 고치기 전에 실패하는 것을 먼저 봤다.
- **엔진 시험** — 바뀌지 않았다(고친 곳이 화면 코드).
- **빌드** — `node esbuild.config.mjs production` 통과.
- **형 검사** — 꾸러미에 없는 `typescript` · `@types/node` 를 저장 없이 깔아 `tsc --noEmit` — 오류 0.
- 화면(Canvas Layer Order 를 켠 채 새 창 탭을 여러 번 누르기 · 빈 탭이 안 생김 · 본 창 그대로 · Console 의 «onOpen · 새 창» 줄)은 다시 놓은 뒤 사람이 본다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 750차).

- **2026-11-17** — 열었다 — 멈춤 «새 창 빈 탭 코드»(대기열 `Q-467` · 번호는 장부 발급).
