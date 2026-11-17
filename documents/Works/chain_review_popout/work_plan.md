---
type: work_plan
updated: 2026-11-17
status: closed
tag: t112491247443
---

# 검토 화면(Chain Review) 새 창 결함 고침 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 새 항목 하나 — 번호는 장부(아래 «필요한 번호») · 대기열에 올리는 일은 들이기 단계(공유 파일) |
| **이 가지** | `aas-worker-20261117-9` 새 회차 — 바탕 `8c653006`(원래 작업 폴더 `main` = `origin/main` · 2026-11-17 fetch 로 확인) · 앞 회차(`Q-465`)는 `close-branch` 됨 |
| **변경 대상** | `obsidian/chain-review/src/main.ts`(`openView` 차례) · `obsidian/chain-review/src/view.ts`(창 의존을 잎의 창으로 · `onOpen` 실패를 그 잎에 보이기) · `tests/test_chain_review_plugin.py`(정적 시험 하나) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력) · `documents/Implementation/skills/doc_procedure/feature_task/phase_NNN.md`(새 Phase — 번호는 장부) · `documents/SDD/030_SDD_skills.md`(물음 1 이 (가)일 때만 — §5.5.12 한 구절 · 변경이력) · `documents/Works/chain_review_popout/work_plan.md` · `documents/Works/chain_review_popout/work_task.md` · `documents/Works/chain_review_popout/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(새 항목 등록 · 닫기) · 완료 이력 새 항목과 그 색인 · Phase 색인(생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · `documents/.doc_provenance.json` · 신선도 기준선 · 장부 커밋본(`land`) |
| **손대지 않는 것** | `hooks/` · 설계 020 · `documents/Guide/install.md` — 대기열 `Q-325` 몫 · `docs_vault` · 원래 작업 폴더 |
| **제공 · 필요** | 제공 — 없다(밖에서 쓰는 이름이 늘지 않는다) · 필요 — Obsidian `WorkspaceLeaf.loadIfDeferred`(1.7.2 부터) · `Workspace.revealLeaf`(Promise) · `setActiveLeaf` · 요소의 `win` |
| **받은 번호** | 장부(2026-11-17 · 조정자 AI 세션 발급) — `Q-466`(이 일) · Phase `skills/doc_procedure` 265 |
| **필요한 번호** | 대기열 1 · Phase 1(Feature `skills/doc_procedure`) · 요구 0 · 설계 항목 0 |
| **사슬 항목** | 고침 — 설계 [DD-SK-13]<!--r437301324414--> 에 한 구절(«열지 못하면 그 잎에 까닭을 보인다» · 물음 1 (가)) · «본 창의 탭과 새 창(pop-out) 둘로 연다» 는 그대로 · 요구 [SR-217]<!--r437315466820--> 그대로 |
| **사슬 층 · 멈출 자리** | 멈춤 «새 창 설계» → 멈춤 «새 창 코드»(코드 · 시험 · Phase) → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격과 검사기를 고치지 않는다 |
| **검사 무게** | 가볍다 — 엔진 시험 · 시험 고리 · 표면 검토는 설계 030 을 고칠 때만 |
| **승인** | 사슬 층은 조정자 AI 세션이 내용 검토 뒤 승인한다(맡긴 범위) — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌» · 고칠 안의 판단은 조정 쪽 |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 Feature `skills/doc_procedure` 에 Phase 하나 · 선례 [`chain_review_units`](../chain_review_units/work_plan.md)<!--r103032588924--> |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-17 · 1단계 «한 작업의 산물» → 1-b단계 · 병렬 묶음의 계획 단계는 `Works/<issue>/`) — 제자리다. 고치는 것은 계속 사는 Feature 라 Phase 는 `Implementation/` 쪽 |
| **진척** | [work_task.md](work_task.md)<!--r208471101230--> · 결과는 [walkthrough](walkthrough.md)<!--r299295364668--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-9`) |

---

## 1. 무엇을 바라나

**사람의 말**(조정자 AI 세션 전달 · 2026-11-17): «새창으로 할때 내용이 표시가 안됨.» · «Chain Review 탭을 눌러도 내용이 안 뜨고, 새 탭이 생성 됨».
판은 `docs_vault` 에 놓인 `8c653006` 이다.

## 2. 지금 어떻게 되어 있나(2026-11-17 확인)

| 무엇 | 사실 | 확신도 |
|---|---|---|
| 저장된 새 창 | `docs_vault/.obsidian/workspace.json`(읽기만 · 15:19 저장)의 `floating` — 새 창 하나 · 탭 셋 [0] `aas-chain-review` «Chain Review» · [1] `empty` «새 탭» · [2] `empty` «새 탭» · 앞에 선 것 2 | 확인했다(파일) |
| 빈 탭 둘 | 사람의 말 «누르면 새 탭이 생성 됨» 과 맞춰 보면 Chain Review 탭을 누를 때마다 생긴 것으로 읽힌다 | 추정(조정자 · 같음) |
| `openView` | `getLeaf(where)` → `setViewState({ type, active: true })` → `revealLeaf(leaf)`(기다리지 않음). `loadIfDeferred` · `setActiveLeaf` 를 부르지 않는다. 새 창을 누를 때마다 창이 새로 생긴다. `Q-461` 뒤로 바뀌지 않았다 | 확인했다(코드 · `git log`) |
| 본 창 전역을 쓰는 곳(전수) | `view.ts` — `new ResizeObserver(…)`(`Q-465` 에서 들임) · `window.setInterval` · `window.clearInterval`(`Q-463` 에서 들임). `main.ts` 의 electron 메서드(비공개)가 쓰는 `window.require` 는 프로세스 하나에 하나라 창과 무관하다. `document` 를 맨 이름으로 쓰는 곳은 없다 — 요소는 모두 부모 요소의 `createEl` · `createDiv` 로 만든다 | 확인했다(grep) |
| `onOpen` 의 실패 | 몸통에 `try` 가 없다 — 던지면 Obsidian 이 잎을 어떻게 다루는지는 이 장치에서 재지 못했다 | 확인했다(코드) · 뒤는 모름 |

### 2.1 이번 판(`Q-465`)이 들인 것 — 앞 판 `7b8c911c` 과 맞대

`git diff 7b8c911c 8c653006 -- obsidian/chain-review/src` 는 `view.ts` · `main.ts` · `engine/layout.ts`(새) 셋이다.

| 들인 것 | 새 창에서 던질 수 있나 |
|---|---|
| `onOpen` 에서 `new ResizeObserver(…)` · `observe(body)` — 본 창의 생성자로 새 창 문서의 요소를 본다 | 던진다는 근거는 못 찾았다 — 관찰이 새 창의 그리기 차례에 안 돌 수는 있다(추정) |
| 경계 막대 `setAttr` · `tabIndex` · 포인터 · 키 듣기 | `onOpen` 에서는 듣기만 단다 — 던질 자리를 못 찾았다 |
| `applyTreeWidth` — `bodyEl.clientWidth` · `style` | 던질 자리를 못 찾았다 |
| `main.ts` — 설정 `treeWidth` 읽기 | 본 창에서도 같게 돈다 |

**앞 판에서 새 창이 됐는지는 모른다** — 사람이 앞 판에서 새 창을 썼다는 기록이 없다.
그래서 «이번 판이 깼다» 와 «처음부터 안 됐다» 를 아직 가르지 못한다.

## 3. 원인 판정(작업 단계 첫 걸음에서 좁힌다)

**새 재료(2026-11-17 · 조정자 전달)** — 사람이 새 창에 초점을 두고 연 DevTools Console 이 비었다(«No Issues» · 줄 없음).
플러그인 코드는 본 창의 렌더러에서 돌아 새 창 DevTools 에 안 찍힐 수 있다(조정자 추정 · 같음) — 본 창 Console 을 따로 청했다.
그래도 «오류 없이 빈 잎» 쪽으로 무게가 옮겨 아래처럼 순서를 바꿨다.

| # | 후보 | 확신도 |
|:-:|---|---|
| 1 | Chain Review 잎이 보기를 만들지 않은 채(늦게 불러오는 잎 · deferred 의 껍데기) 남고, 그 탭을 활성화하는 길이 그 잎을 불러오지 못한 채 새 빈 잎을 연다 — `openView` 는 `loadIfDeferred` · `setActiveLeaf` 를 부르지 않는다 | 중간 — 빈 Console · «누르면 새 탭» 둘과 맞는다 · Obsidian 안쪽 차례는 재지 못했다 |
| 2 | `onOpen` 이나 보기 만들기가 새 창에서만 던지고 Obsidian 이 빈 잎을 연다 | 닫음 — 던짐 없음(본 창 · 새 창 Console 모두 플러그인 줄 없음) |
| 3 | 본 창 전역(`ResizeObserver` · 타이머)이 새 창에서 안 돈다 | 낮음 — 내용이 비는 까닭은 아니다(폭 기본값은 CSS 가 준다) · 고칠 안 (2)로 함께 고친다 |

**닫음(2026-11-17 · 조정자 전달)** — 본 창 Console 에도 `aas-chain-review` 줄이 없다.
보인 것은 아침부터 남은 줄뿐이고, 그 가운데 «Failed to load deferred view Error: Timeout» 넷이 있다 — 오전 갈무리와 같은 묶음이라 새 창 탭을 누를 때 늘었는지는 못 가른다(조정자 추정: 늘지 않았다).
**던짐 없음 — 후보 1 확정 쪽 · 고친 판을 놓아 확인한다.**
덧붙여 아침의 «Timeout» 은 `Q-461` 판의 `onOpen` 이 읽기를 기다리던 때의 것이다 — 그때 불러오기에 실패한 잎이 새 창 안에 껍데기로 남았을 수 있다(추정). 고칠 안 (1)이 그 잎을 다시 불러오거나 새로 세운다.
고칠 안 (1) · (2)가 핵심이고, (3)은 다음에 던짐이 생길 때를 위한 지킴이다.

## 4. 고칠 안(코드 자리)

| # | 자리 | 고침 |
|:-:|---|---|
| 1 | `main.ts` `openView` | «tab» · «window» 모두: 이미 있는 Chain Review 잎(`getLeavesOfType`)이 있으면 그 잎을 쓴다 — «window» 인데 그 잎이 본 창에 있으면 새 창을 열고(`getLeaf("window")`), 새 창에 있으면 그 잎을 쓴다. 차례: `await leaf.setViewState({ type, active: true })` → `await workspace.revealLeaf(leaf)` → `await leaf.loadIfDeferred()`(있을 때) → `workspace.setActiveLeaf(leaf, { focus: true })`. 새 창이 누를 때마다 쌓이지 않는다 |
| 2 | `view.ts` 창 의존 | `ResizeObserver` · `setInterval` · `clearInterval` 을 `this.containerEl.win`(그 잎이 속한 창)에서 만든다 — 위 표의 전수 셋. 포인터 · 키는 이미 막대에 단다(전역 아님) |
| 3 | `view.ts` 실패를 보이기 | `onOpen` 몸통을 `try/catch` 로 — 던지면 그 잎의 `contentEl` 에 «검토 화면을 열지 못했다: <까닭>» 을 글로 넣고 `console.error("[chain-review]", e)`. `refresh` · `renderDiff` 의 기존 `catch` 는 그대로. 생성자는 필드만 두어 던질 것이 없다 — 그대로 둔다 |
| 4 | `view.ts` 열림 흔적(물음 3) | `onOpen` 첫머리와 `onClose` 에 `console.info("[chain-review] onOpen", <잎의 창이 본 창인가>)` 한 줄씩 — 본 창 Console 에 찍힌다. 다음 회차에 «`onOpen` 이 새 창에서 아예 안 불렸다(후보 1)» 와 «불렸다(후보 2 · 그 밖)» 를 사람이 갈무리 하나로 가른다 |

**왜 «기존 잎 앞세우기» 까지 넣나** — 지금은 «새 창으로» 를 누를 때마다 Chain Review 잎이 하나씩 는다. 잎마다 git 을 따로 읽어 작업자 AI 세션의 저장소를 그만큼 더 읽는다(설계 «읽는 때» 규범의 결).

## 5. 시험

| 갈래 | 무엇을 재나 |
|---|---|
| 정적(`tests/test_chain_review_plugin.py` 에 하나 · 물음 3 이 (가)면 열림 흔적도) | `view.ts` 에 맨 `window.setInterval` · `window.clearInterval` · `new ResizeObserver(` 가 없다 · `main.ts` `openView` 가 `loadIfDeferred` 와 `setActiveLeaf` 를 부른다 · `onOpen` 에 `catch` 가 있다 — 다시 본 창 전역이 들어오면 회귀가 잡는다 |
| 엔진 시험 | 바뀌지 않는다 — 고치는 곳이 Obsidian 을 가져오는 화면 코드다 |
| 빌드 | `npm ci` 뒤 `node esbuild.config.mjs` — 형은 안 본다 |
| 화면 | 새 창 열기 · 탭 누르기 · 다시 열기 · 실패 글 — 기계가 재지 않는다 · 다시 놓은 뒤 사람이 본다 |

## 6. 물을 것 — 조정자 AI 세션이 정할 것(위임 범위)

**닫힘(2026-11-17)** — 물음 1 · 2 는 조정 쪽 결정(사람 위임) — 1 (가) · 2 (가).
물음 3 은 설계 멈춤 승인 때 조정 쪽 결정 (가) — 줄 꼴 «[chain-review] onOpen · <창: 본 창/새 창> · <잎 id 앞 여섯>» · 열고 닫을 때 한 줄씩만(읽기 · 갱신마다 찍지 않는다).

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **«열지 못하면 그 잎에 까닭을 보인다» 를 설계에 적나** | (가) 적는다 — [DD-SK-13]<!--r437301324414--> «보기를 여는 일은 읽기를 기다리지 않는다» 규범과 같은 결(«오류 없이 비어 보이면 멈춘 것인지 가를 수 없다»)이라 한 구절이면 된다 · 설계 멈춤이 생긴다 | (나) 적지 않는다 — 결함 고침이고 규범 «새 창 둘로 연다» 를 지키는 수단이다 · 설계 멈춤 없음 |
| 2 | **«새 창으로» 를 다시 누를 때** | (가) 이미 새 창에 Chain Review 잎이 있으면 그 잎을 앞에 세운다 — 새 창이 쌓이지 않는다 | (나) 지금처럼 누를 때마다 새 창 |
| 3 | **열림 흔적 한 줄(고칠 안 4)을 남기나** | (가) 남긴다 — `info` 한 줄씩 · 여닫을 때만이라 Console 이 붐비지 않는다 · 원인이 닫히면 다음 묶음에서 걷을지 다시 본다 | (나) 남기지 않는다 — 본 창 Console 의 오류 줄만 기다린다 |

## 7. 위험 · 되돌릴 근거

| 위험 | 대응 | 확신도 |
|---|---|---|
| 원인이 셋 밖이다 | 고칠 안 (3)이 다음 회차에 까닭을 화면에 보인다 — Console 을 못 받아도 다음 판에서 재료가 생긴다 | 추정 |
| `loadIfDeferred` 가 없는 옛 Obsidian(1.7.2 전) | 있을 때만 부른다 · `minAppVersion` 1.5.0 은 그대로 | 판정 |
| 되돌리기 | 이 묶음의 커밋을 되돌린다 — 보관함에 놓인 판은 다시 놓는다 | — |

## 변경이력

- **2026-11-17 (4차)** — 닫았다(들이기 단계) — 결과는 [walkthrough](walkthrough.md)<!--r299295364668-->. Claude Opus 5.5.

- **2026-11-17 (3차)** — 작업 단계 시작 — 받은 번호 · 본 창 Console(플러그인 줄 없음)로 원인 표를 닫음(던짐 없음 · 후보 1 쪽) · 물음 1 · 2 닫음 · 물음 3 열림. Claude Opus 5.5.

- **2026-11-17 (2차)** — 새 창 Console 이 비었다는 재료로 원인 후보 순서를 바꿨다(«빈 잎으로 남음» 이 1) · 고칠 안 (4) 열림 흔적 · 물음 3. Claude Opus 5.5.

- **2026-11-17** — 처음 썼다 — 계획 단계(조정자 지시 «검토 화면 새 창 결함 고침 묶음»). Claude Opus 5.5.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 새 창(pop-out) | 검토 화면을 Obsidian 본 창 밖 별도 창으로 띄운 것 |
| 잎(leaf) | Obsidian 에서 탭 하나가 담는 자리 — 보기 하나를 품는다 |
| 늦게 불러오는 잎(deferred) | 보이지 않는 탭은 앞에 설 때까지 보기를 만들지 않는 Obsidian 의 동작 |
| 본 창 전역 | 플러그인 코드의 `window` — 늘 본 창을 가리킨다 |
