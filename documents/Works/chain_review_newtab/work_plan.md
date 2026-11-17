---
type: work_plan
updated: 2026-11-17
status: closed
tag: t221500495826
---

# 검토 화면(Chain Review) 새 창에 빈 탭이 생기는 결함 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-467`(장부 발급) · 대기열에 올리는 일은 들이기 단계(공유 파일) |
| **이 가지** | `aas-worker-20261117-11` — 바탕 `24bda1f8`(= `origin/main` · 2026-11-17 확인) · 앞 묶음 `Q-466`(완료 746) 뒤 |
| **변경 대상** | `obsidian/chain-review/src/view.ts`(새 창에서 탐색 가능한 잎으로 서기) · `tests/test_chain_review_plugin.py`(정적 시험 하나) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력) · `documents/Implementation/skills/doc_procedure/feature_task/phase_266.md`(새 Phase) · `documents/SDD/030_SDD_skills.md`(물음 1 (가) — §5.5.12 한 구절 · 변경이력) · `documents/Works/chain_review_newtab/work_plan.md` · `documents/Works/chain_review_newtab/work_task.md` · `documents/Works/chain_review_newtab/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(새 항목 등록 · 닫기) · 완료 이력 새 항목과 그 색인 · Phase 색인(생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · `documents/.doc_provenance.json` · 신선도 기준선 · 장부 커밋본(`land`) |
| **손대지 않는 것** | `main.ts`(`openView` 는 그대로) · `docs_vault`(읽기만) · 원래 작업 폴더 · `Q-457` 폴더 · 다른 플러그인(`canvas-layer-order`) |
| **제공 · 필요** | 제공 — 없다(밖에서 쓰는 이름이 늘지 않는다) · 필요 — Obsidian `View.navigation` · `WorkspaceItem.getContainer` · `Workspace.rootSplit` |
| **받은 번호** | 장부(2026-11-17 · 조정자 AI 세션 발급) — `Q-467`(이 일) · Phase `skills/doc_procedure` 266 |
| **필요한 번호** | 대기열 1 · Phase 1(Feature `skills/doc_procedure`) · 요구 0 · 설계 항목 0 |
| **사슬 항목** | 고침 — 설계 [DD-SK-13]<!--r437301324414--> 에 한 구절(물음 1 (가)) · 요구 [SR-217]<!--r437315466820--> 그대로 |
| **사슬 층 · 멈출 자리** | 멈춤 «새 창 빈 탭 설계» → 멈춤 «새 창 빈 탭 코드»(코드 · 시험 · Phase) → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격과 검사기를 고치지 않는다 |
| **검사 무게** | 가볍다 — 엔진 시험은 안 바뀐다 · 정적 시험 하나 · 표면 검토는 설계 030 을 고칠 때만 |
| **승인** | 사슬 층은 조정자 AI 세션이 내용 검토 뒤 승인한다(맡긴 범위) — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌» |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 Feature `skills/doc_procedure` 에 Phase 하나 · 선례 [`chain_review_popout`](../chain_review_popout/work_plan.md)<!--r112491247443--> |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-17 · 1단계 «한 작업의 산물» → 1-b단계 · 2 · 3단계 해당 없음) — 제자리다 · 한 작업의 산물 · 병렬 묶음의 계획 단계는 `Works/<issue>/` · 고치는 것은 계속 사는 Feature 라 Phase 는 `Implementation/` 쪽 |
| **진척** | [work_task.md](work_task.md)<!--r231278778517--> · 결과는 [walkthrough](walkthrough.md)<!--r631999212961--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-11`) |

---

## 1. 무엇을 바라나

**사람의 말**(조정자 AI 세션 전달 · 2026-11-17) — 1차: «새창으로 할때 내용이 표시가 안됨.» · «Chain Review 탭을 눌러도 내용이 안 뜨고, 새 탭이 생성 됨».
2차(`Q-466` 판 `08951847` 을 `docs_vault` 에 놓은 뒤): «새 창에서 내용이 정상으로 표시 안됨. 새 창에서 'Chain Review' 탭을 클릭하고 button을 눌른상태에서 눌른 것을 놓을 때 잠깐 directory list가 보이다가 사라지고 새 탭이 생성 됨.»

2차 증상은 **보기가 실제로 그려진 뒤** 다른 탭이 앞에 서는 것이다.
`Q-466` 이 고친 «잎이 껍데기로 남음» 과는 다른 자리다.

## 2. 원인 판정(2026-11-17)

### 2.1 Chain Review 코드 전수 — 잎을 옮기거나 닫는 길이 없다

| 찾은 것 | 사실 | 확신도 |
|---|---|---|
| `detach` · `setViewState` · `getLeaf` | `main.ts` `openView` 한 곳뿐 — «새 창으로» 단추와 명령에서만 돈다. 탭 머리를 누를 때는 돌지 않는다 | 확인했다(grep) |
| `registerEvent(workspace.on …)` · 창 이벤트 | 없다 | 확인했다(grep) |
| pointer 듣기 | 경계 막대(`.cr-split-handle`) 자신에만 단다 · `setPointerCapture` 도 막대 안 · 탭 머리에 닿지 않는다 | 확인했다(코드) |
| `openLinkText(…, true)` | «Obsidian 에서» 단추를 누를 때만 | 확인했다(코드) |

**결론** — Chain Review 코드만으로는 «잠깐 보이다 사라지고 새 탭» 차례를 만들 길이 없다.

### 2.2 원인 — 다른 플러그인의 `getLeaf(false)` 와 Obsidian 의 «탐색 가능한 잎» 규칙

**`docs_vault` 에 켜진 플러그인 `canvas-layer-order`(0.1.3)** 가 방아쇠다(파일 읽기만).

| 자리 | 사실 | 확신도 |
|---|---|---|
| `canvas-layer-order` `main.js` | `active-leaf-change` · `layout-change` 마다 installLayerObserver() → getActiveCanvasView() → `this.app.workspace.getLeaf(!1)` 를 부른다. 본 창 `document` 의 `pointerdown` · `click` · `focusin` 에도 20 · 80 · 180 · 360ms 묶음으로 같은 함수를 부른다 | 확인했다(파일) |
| Obsidian 1.15.1 `getLeaf(false)` | getUnpinnedLeaf() 로 간다 — 활성 잎이 canNavigate() 이면 그 잎을 준다 | 확인했다(`obsidian-1.15.1.asar` 의 `app.js`) |
| 같은 함수의 나머지 | 아니면 **활성 잎의 창(container) 안에서** 탐색 가능하고 앞에 선 잎을 찾는다 · 없으면 그 창의 탭 묶음 끝에 **새 빈 잎을 끼우고** `setActiveLeaf` 로 앞에 세운다 | 확인했다(같은 파일) |
| canNavigate() | `this.view.navigation && !this.pinned` — `ItemView` 의 `navigation` 기본값은 거짓이다. Chain Review 는 이 값을 정하지 않는다 | 확인했다(같은 파일 · `view.ts`) |

**그래서 생기는 차례**

1. 새 창에서 Chain Review 탭을 누른다 → 그 잎이 활성 잎이 되고 보기가 그려진다(나무가 보인다).
2. `active-leaf-change` → `canvas-layer-order` 가 `getLeaf(false)` 를 부른다.
3. 활성 잎(Chain Review)은 탐색 가능하지 않고, 새 창 안에는 탐색 가능하고 앞에 선 잎이 없다.
4. Obsidian 이 새 창 탭 묶음 끝에 빈 잎을 끼우고 앞에 세운다 → «사라지고 새 탭».

| 맞춰 본 재료 | 맞나 |
|---|---|
| 1차 `workspace.json` 의 새 창 탭 [Chain Review · 새 탭 · 새 탭] | 맞다 — 누를 때마다 하나씩. 둘째부터도 빈 탭이 앞에 서 있지 않아(Chain Review 가 앞에 선다) 또 생긴다 |
| 본 창에서는 증상이 없다 | 맞다 — 본 창에는 탐색 가능한 markdown 잎이 많아 새 탭 대신 **그 잎이 활성 잎이 된다**. Chain Review 는 화면에 남는다 |
| Console 에 플러그인 오류가 없다 | 맞다 — 던짐이 아니라 정상 동작의 겹침이다 |
| 1차 증상(«새 창으로» 직후 빈 화면) | 맞다 — `openView` 의 `setActiveLeaf` 가 같은 이벤트를 낸다 |

**확신도: 확인(사람 실측)** — 두 코드를 직접 읽었고 증상의 차례 · 저장된 탭 수 · 본 창과의 차이가 모두 맞는다.
사람의 말(2026-11-17 · 조정자 전달): «Canvas Layer Order를 끄면 '새 창으로'가 정상 동작 함.»

### 2.3 사람에게 받을 재료 — 가르는 길

| 재료 | 예측 | 무엇을 가르나 |
|---|---|---|
| 본 창 Console 을 비우고 `[chain-review]` 로 거른 뒤 새 창 탭을 누른다 | `onOpen · 새 창 · …` 은 찍히고 **`onClose` 는 찍히지 않는다** — 보기가 닫히는 게 아니라 뒤로 밀린다 | 보기가 닫히는 길(아님)과 다른 탭이 앞에 서는 길(이것) |
| `Canvas Layer Order` 를 잠시 끄고(설정 → 커뮤니티 플러그인) 같은 동작 | 빈 탭이 생기지 않는다 | 원인 확정 |

**받은 것(2026-11-17 · 조정자 전달)**

| 재료 | 받은 그대로 | 읽기 |
|---|---|---|
| 본 창 Console(비운 뒤 · 거르지 않음) | «[chain-review] onOpen · 본 창 · a695e4» 한 줄뿐 · «새 창» 줄과 `onClose` 줄은 없다 | `onClose` 없음은 예측과 맞다. «새 창» 줄이 없는 것은 두 갈래로 읽힌다 — 비운 때가 새 창을 연 뒤였거나, 흔적 줄의 창 가름(`containerEl.win === window`)이 새 창 잎을 «본 창» 으로 찍었거나. `a695e4` 는 지금 저장된 배치(`workspace.json` 17:14 · 본 창 `461962…` · 새 창 `bd6b37…`)의 Chain Review 잎 어느 쪽도 아니라 어느 잎인지 가르지 못한다 |
| 플러그인 끄기 | «Canvas Layer Order를 끄면 '새 창으로'가 정상 동작 함.» | 원인 확정 |

## 3. 고칠 안(코드 자리)

**Chain Review 쪽에서 막는 길은 `navigation` 하나뿐이다** — 다른 플러그인은 이 저장소 밖이고,
`getLeaf(false)` 를 부르는 플러그인은 그것 말고도 생길 수 있다(Obsidian 핵심도 파일을 열 때 같은 함수를 쓴다).

| # | 자리 | 고침 |
|:-:|---|---|
| 1 | `view.ts` 생성자 | 잎이 **새 창에 있을 때만** `navigation` 이 참이 되게 한다 — `Object.defineProperty(this, "navigation", { get: () => this.inPopout() })`. inPopout() 은 부를 때마다 `this.leaf.getContainer() !== this.app.workspace.rootSplit` 를 잰다(아래 «창을 무엇으로 가르나» 표). 잎이 창 사이를 옮겨도 맞다. `ItemView` 형이 `navigation` 을 필드로 선언해 접근자 재정의(`get navigation()`)는 형 오류다 — 그래서 생성자에서 정의한다 |
| 2 | `view.ts` 흔적 줄 | trace() 의 창 가름을 같은 inPopout() 으로 바꾼다 — 줄 꼴(«[chain-review] onOpen · 본 창/새 창 · <잎 id 앞 여섯>»)은 그대로 |

### 3.1 창을 무엇으로 가르나 — 근거(Obsidian 1.15.1 `app.js` · `enhance.js`)

| 후보 | Obsidian 의 정의 | 판정 |
|---|---|---|
| `containerEl.win !== window` | `win` 은 `this.ownerDocument.defaultView` — 그 요소가 «지금» 든 문서의 창. 보기의 요소는 `leaf.containerEl.createDiv(…)` 로 생기고, 잎의 요소는 본 창 문서에서 만들어져 새 창에 붙을 때 그 문서로 옮겨진다 | 부를 때마다 재면 대개 맞다. 다만 DOM 이 언제 붙느냐에 기대고, `onOpen` 때 아직 본 창 문서에 있으면 «본 창» 으로 찍힌다(받은 Console 이 그랬을 수 있다 — 추정) |
| `leaf.getRoot() !== workspace.rootSplit` | `getRoot` 는 부모를 끝까지 올라간 것 | 옆 막대 잎(`leftSplit` · `rightSplit`)도 «본 창 밖» 이 된다 — 옆 막대에서 열면 파일 열기가 검토 화면을 바꾼다 |
| **`leaf.getContainer() !== workspace.rootSplit`** | `getContainer` 는 부모를 올라가다 처음 만나는 창 묶음(본 창 묶음 · 새 창)을 주고, 없으면(옆 막대) `rootSplit` 을 준다 | **고른다** — 빈 탭을 만드는 `getUnpinnedLeaf` 가 «같은 창» 을 바로 이 함수로 가른다(`i.getContainer() ?? this.rootSplit`). 같은 물음에 같은 자로 답한다 · DOM 붙는 때에 기대지 않는다 |

`getContainer` 가 없는 옛 판에 대비해 없으면 거짓(본 창)으로 본다 — 지금 동작과 같다.


**결과(예상)** — 새 창: 활성 잎이 Chain Review 면 `getLeaf(false)` 가 그 잎을 돌려준다 → 빈 탭이 생기지 않는다.
본 창: 지금과 같다(거짓 그대로).

**부작용(새 창에서만)** — 새 창의 Chain Review 가 활성 잎일 때 «지금 탭에서 파일 열기»(파일 탐색기 클릭 · 빠른 전환)가 Chain Review 를 그 파일로 바꾼다.
«Obsidian 에서» 단추는 새 탭으로 열어(`openLinkText(…, true)`) 이 부작용을 받지 않는다.
돌아가는 길은 «새 창으로» 를 다시 누르는 것이다.

## 4. 시험

| 갈래 | 무엇을 재나 |
|---|---|
| 정적(`tests/test_chain_review_plugin.py` 에 하나) | `view.ts` 가 `navigation` 을 잎의 창에 묶는다(`defineProperty` · `"navigation"` · `getContainer` · `rootSplit`) · 흔적 줄도 같은 가름을 쓴다(`containerEl.win === window` 가 남지 않는다) — 빠지면 회귀가 잡는다 |
| 엔진 시험 | 바뀌지 않는다 |
| 빌드 | `npm ci` 뒤 `node esbuild.config.mjs` — 형은 안 본다 |
| 화면 | 새 창 탭을 여러 번 누른다 · 빈 탭이 생기지 않는다 · 본 창은 그대로 — 기계가 재지 않는다 · 다시 놓은 뒤 사람이 본다 |

## 5. 물을 것 — 조정자 AI 세션이 정할 것(위임 범위)

**닫힘(2026-11-17)** — 조정 쪽 결정(사람 위임): 1 (가) · 2 (가) · 3 (나) · 4 조정자가 사람에게 전한다(범위 밖).
더해 조정 쪽 지적 — 창 가름을 «부를 때마다» 다시 하고 흔적 줄도 같은 가름으로 → 고칠 안 2 · «창을 무엇으로 가르나» 표.

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **설계에 적나** | (가) 적는다 — [DD-SK-13]<!--r437301324414--> 에 «새 창의 검토 화면은 그 창의 탐색 가능한 잎으로 선다 — 다른 플러그인이 «지금 잎» 을 물어도 빈 탭이 생기지 않는다» 한 구절 · 설계 멈춤이 생긴다 | (나) 적지 않는다 — 결함 고침이고 규범 «본 창의 탭과 새 창 둘로 연다» 를 지키는 수단이다 · 설계 멈춤 없음 |
| 2 | **`navigation` 을 어디서 참으로** | (가) 새 창에서만 — 본 창의 동작(파일을 열어도 Chain Review 가 남는다)을 지킨다 | (나) 늘 참 — 코드가 한 줄이지만 본 창에서도 파일 열기가 Chain Review 를 바꾼다 |
| 3 | **사람 쪽 재료를 고치기 전에 받나** | (나) 기다리지 않는다 — 원인을 코드로 읽었고, 고친 판을 놓은 뒤 화면 확인이 같은 재료를 준다 | (가) `Canvas Layer Order` 끄기 확인을 먼저 받고 작업 단계를 연다 |
| 4 | **`canvas-layer-order` 쪽 결함을 알리나** | 이 묶음 밖 — 그 플러그인이 `getLeaf(false)` 로 «지금 보기» 를 묻는 것은 그쪽 결함이다(`getActiveViewOfType` 이 맞다). 알릴지는 사람의 일이라 조정자 AI 세션이 전한다 | — |

## 6. 위험 · 되돌릴 근거

| 위험 | 대응 | 확신도 |
|---|---|---|
| 원인이 다른 플러그인 쪽이 아니다 | 닫음 — 끄기 확인(사람 실측)이 갈랐다 | 확인 |
| `defineProperty` 가 Obsidian 의 다른 판에서 `navigation` 을 덮어쓴다(overwrite) | `ItemView` 생성자가 값을 정한 «뒤» 에 정의하므로 이 판에서는 접근자가 이긴다 · 다른 판은 화면 확인으로 본다 | 추정 |
| 되돌리기 | 이 묶음의 커밋을 되돌린다 — 보관함에 놓인 판은 다시 놓는다 | — |

## 변경이력

- **2026-11-17 (3차)** — 닫았다(들이기 단계) — 결과는 [walkthrough](walkthrough.md)<!--r631999212961-->. Claude Opus 5.5.

- **2026-11-17 (2차)** — 작업 단계 시작 — 받은 번호(`Q-467` · Phase 266) · 원인 확인(사람 실측) · 받은 Console · 물음 닫음 · 창 가름을 `getContainer` 로(«창을 무엇으로 가르나» 표 · 조정 쪽 지적) · 흔적 줄 고침 더함. Claude Opus 5.5.

- **2026-11-17** — 처음 썼다 — 계획 단계(조정자 지시 «결함 원인 찾기와 고침 계획 — 검토 화면 «새 창으로» 2차»). Claude Opus 5.5.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 새 창(pop-out) | 검토 화면을 Obsidian 본 창 밖 별도 창으로 띄운 것 |
| 잎(leaf) | Obsidian 에서 탭 하나가 담는 자리 — 보기 하나를 품는다 |
| 활성 잎(active leaf) | 지금 초점이 있는 탭 |
| 탐색 가능한 잎 | 파일을 «지금 탭에서» 열 때 바꿔 끼워도 되는 탭 — 보기의 `navigation` 이 참이고 고정되지 않은 것 |
| `getLeaf(false)` | «지금 탭을 달라» 는 Obsidian 함수 — 지금 탭이 탐색 가능하지 않으면 다른 탭을 찾거나 새로 만든다 |
