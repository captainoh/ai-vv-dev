---
type: work_plan
updated: 2026-12-02
status: closed
tag: t649923582519
---

# 검토 화면(Chain Review) 커밋 이력이 왼쪽 위에서 고른 저장소를 따르게 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-542](../../Project_Task/completed_811_840/entry_2026-12-02_q542_chain_review_history_repo.md)<!--r992372044742--> — 사람의 등록 원문은 1 절 |
| **이 가지** | `aas-worker-20261202-2` — 바탕 `e47c3856`(= 원래 작업 폴더 `main` = `origin/main` · 판 `v8.330` · 조정자 AI 세션 확인 2026-12-02) · 들이기 순서 2번(앞 `Q-541` · 뒤 `Q-468`) |
| **이 걸음** | 작업 단계 — 계획은 조정자 확인(2026-12-02 · 물음 다섯 모두 권고대로) · 착수 들이기 뒤 `SDD` 를 고치고 멈춘다 |
| **변경 대상** | `documents/SDD/030_SDD_skills/0512_chain_review.md`(설계 [DD-SK-14]<!--r884316655371--> 에 규범 한 항목) · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `obsidian/chain-review/src/engine/layout.ts`(새 함수 `nextHistoryRepo`) · `obsidian/chain-review/src/view.ts`(나무 고르기 세 자리 · history 칸 머리) · `obsidian/chain-review/test/engine.test.ts`(새 함수 시험) · `documents/Guide/install.md`(Chain Review 쓰임 한 줄) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력) · `documents/Implementation/skills/doc_procedure/feature_task/phase_306.md`(새 Phase) · `documents/Works/chain_review_history_repo/work_plan.md` · `documents/Works/chain_review_history_repo/work_task.md` · `documents/Works/chain_review_history_repo/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(진행 행 · 닫기) · 완료 이력 새 항목과 색인 · Phase 색인(`doc_procedure` 진입점 표 · 생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선(`documents/.doc_provenance.json`) · 사슬 집계 |
| **손대지 않는 것** | 요구 [SR-235]<!--r979282020761--> · 설계 [DD-SK-13]<!--r437301324414--> · [DD-SK-17]<!--r453156745323--> · [DD-SK-19]<!--r437622590010-->(3 절 판정) · 엔진의 이력 읽기(`engine/history.ts`) · `styles.css` · 화면 글 사전(`scripts/messages/*.json` — 새 낱말 없음) · 원래 작업 폴더 · 다른 저장소 · 배포(`install/deploy_obsidian_plugin.ps1` 은 사람이 돌린다) |
| **제공 · 필요** | 제공 — `nextHistoryRepo`(엔진 함수) · 필요 — `QueuePick`(엔진 형 · [DD-SK-19]<!--r437622590010-->) · `HistoryBook.load`([DD-SK-14]<!--r884316655371-->) |
| **필요한 번호** | Phase 1 — `skills/doc_procedure`306(장부 발급 `Phase-skills.doc_procedure-306` · 조정자 2026-12-02) · 요구 0 · 설계 항목 0(`DD-SK-14` 에 항목을 더한다) · 시험 항목 0 · 대기열 0 |
| **사슬 항목** | 고침 — 설계 [DD-SK-14]<!--r884316655371--> · 그대로 — 요구 [SR-235]<!--r979282020761--> · 설계 [DD-SK-13]<!--r437301324414--> · [DD-SK-17]<!--r453156745323--> · [DD-SK-19]<!--r437622590010--> |
| **사슬 층 · 멈출 자리** | (`OCD` · `SyRS` — 바뀌지 않는다 · 3.1 절) → 멈춤 «이력 저장소 고르기 설계»(`SDD` 0512 `DD-SK-14`) → 코드 · Phase → 화면 확인 → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격(`documentation_system/`)과 검사기를 고치지 않는다 · 따르는 저장소에서 달라지는 것이 없다 |
| **검사 무게** | 가볍다 — 엔진에 작은 함수 하나와 시험 · 표면 검토는 `SDD` 하나 |
| **승인** | 사슬 층(`SDD`)은 조정자 AI 세션이 승인한다 — 사람의 위임 «사슬 승인 포함»(2026-12-02 · 조정자 전달) |
| **성격** | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 계획 · 경위는 이 폴더 · 설계와 화면 코드는 Feature `skills/doc_procedure` 의 Phase(선례 [`chain_review_ruler_left`](../chain_review_ruler_left/work_plan.md)<!--r797604434214--> → Phase 302) |
| **자리 판정** | `doc-place` 를 밟았다(2026-12-02 · 1단계 «한 작업의 산물» → 1-b단계 · 작업 문서 자리가 둘 — 조율형 · 선례와 같은 갈래) — 제자리다 — 화면 코드와 설계는 계속 산다(`Implementation` Phase) · 이 요청의 계획과 경위는 끝난다(`Works/<issue>/`) |
| **진척** | [work_task.md](work_task.md)<!--r474188435218--> · 결과는 [walkthrough](walkthrough.md)<!--r535819734127--> |
| **작성** | 2026-12-02 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261202-2`) |

---

## 1. 무엇을 바라나 [Q-542](../../Project_Task/completed_811_840/entry_2026-12-02_q542_chain_review_history_repo.md)<!--r992372044742-->

**사람의 원문**(대기열 등록 · 조정자 전달):
«aas 의 chain reviewer 에서 왼쪽 상단의 repository를 선택하면, 왼쪽 아래 git history가 그 선택된 repository의 git history를 표시하는 것으로 수정하고자 함. 현재는 왼쪽 하단에서 보고 싶은 git history 의 repository를 선택하게 되어 있음.»

**이번 회차 지시의 사람 원문**(2026-12-02 · 조정자 전달): «aas 위임 다시 줌» · 범위 «사슬 승인 포함 (Recommended)».

## 2. 지금 어떻게 되어 있나(코드 · 2026-12-02)

| 무엇 | 지금 | 확신도 |
|---|---|---|
| history 칸의 저장소 | `view.ts` 의 `historyRepo` 가 정한다 — 처음은 첫 저장소 · `loadHistory` 는 그 값이 목록에 없으면 첫 저장소로 돌아간다 | 확인했다(코드) |
| history 칸 머리 | `drawHistory` 가 저장소가 둘 이상이면 `<select>` 를, 하나면 저장소 이름(`cr-history-repo`)을 그린다 · 고르면 상한 · 펼침을 풀고 다시 읽는다 | 확인했다(코드) |
| 왼쪽 위 나무의 고르기 | 저장소 이름 · 작업 폴더 이름(`pickableName`)과 문서 줄 누르기가 `chooseQueueFolder` 로 «고른 작업 폴더»(대기열 탭 · [DD-SK-19]<!--r437622590010-->)를 바꾼다 — `historyRepo` 는 건드리지 않는다 | 확인했다(코드) |
| 커밋 아래 문서 누르기 | `{ kind: "commit" }` 으로 고른다 — 그 커밋은 이미 history 칸의 저장소 것이다 | 확인했다(코드) |
| 고르기 규칙의 자리 | 대기열 탭의 규칙은 엔진 함수 `nextQueueFolder`(`engine/layout.ts`)가 갖고 엔진 시험이 잰다 | 확인했다(코드 · 시험) |
| 다른 저장소로 바뀔 때 스크롤 | `loadHistory` 가 같은 저장소면 스크롤을 지키고 다른 저장소면 맨 위에서 시작한다 | 확인했다(코드) |

**설계의 지금 문장** — [DD-SK-14]<!--r884316655371--> 는 «이력은 고른 저장소 하나의 것이다» 라고만 적고, **누가 · 어디서 고르나**를 정하지 않는다(0512 123행).
대기열 행이 가리킨 `DD-SK-13` · `DD-SK-17` 보다 이 자리가 규범의 집이다(3.2 절).

## 3. 사슬 판정

### 3.1 운용 · 요구 — 그대로

- 요구 [SR-235]<!--r979282020761--> 는 «그 창에서 저장소의 커밋 이력을 본다» 는 약속이고 저장소를 고르는 손놀림을 말하지 않는다 — 고치지 않는다.
- 누가 어떤 흐름으로 쓰나는 같다(검토자가 같은 창에서 이력을 본다) — `OCD` 를 열지 않는다.
- 시험 계획 — 되풀이되는 접점 시험이 생기거나 바뀌지 않는다.

### 3.2 설계 — [DD-SK-14]<!--r884316655371--> 에 규범 한 항목을 더한다

**자리**: 0512 `DD-SK-14` 의 첫 항목(«이력은 고른 저장소 하나의 것이다 …») 바로 뒤.

**새 항목**(안 · 굵은 규범):
«이력의 저장소는 사람이 왼쪽 위 나무에서 마지막으로 누른 것이 정한다 — 저장소 줄의 이름 · 작업 폴더 줄의 이름 · 문서는 그것이 든 저장소다. 아직 아무것도 누르지 않았거나 그 저장소가 목록에서 빠졌으면 첫 저장소다. 커밋 이력에서 문서를 고르면 바뀌지 않는다. 이력 칸에는 저장소를 고르는 자리를 두지 않고, 지금 보이는 저장소의 이름만 글자로 둔다.»

**왜**(안): 사람의 말(대기열 [Q-542](../../Project_Task/completed_811_840/entry_2026-12-02_q542_chain_review_history_repo.md)<!--r992372044742--> 등록 원문 — 1 절) · 위임 아래 조정자 승인. 왼쪽 위와 아래가 각자 저장소를 고르면 사람이 두 번 고르고, 위에서 고른 저장소와 아래 이력이 갈린다. 누르는 자리 셋은 대기열 탭의 고르기([DD-SK-19]<!--r437622590010-->)와 같아 한 번 누르면 두 칸이 함께 따른다.

**어기면**(안): 왼쪽 위에서 다른 저장소의 문서를 보는 동안 아래 이력은 앞 저장소의 것이라 커밋을 엉뚱한 저장소에서 찾는다 · 고르는 자리가 둘이면 어느 쪽이 이겼는지 사람이 되짚어야 한다.

**그대로 두는 것과 그 까닭**

| 자리 | 판정 | 까닭 |
|---|---|---|
| [DD-SK-13]<!--r437301324414--> 화면 배치(0512 80행 «왼쪽 아래는 커밋 이력») | 그대로 | 칸의 자리와 차례는 같다 — 무엇을 보이나는 `DD-SK-14` 가 갖는다 |
| [DD-SK-17]<!--r453156745323--> 스크롤 지키기(0512 217행) | 그대로 | «다시 읽기» 의 자리 지키기다 — 사람이 다른 저장소를 고르면 새로 그리는 것은 고르기의 일이고, 같은 저장소를 다시 누르면 다시 읽지 않는다(4 절) |
| [DD-SK-19]<!--r437622590010--> 고른 작업 폴더 | 그대로 | 대기열 탭의 규범이다 — 이 일은 같은 누르기를 history 칸도 따르게 할 뿐 그 규칙을 바꾸지 않는다 |
| 요구 [SR-235]<!--r979282020761--> | 그대로 | 3.1 절 |

### 3.3 안내서 — 한 줄 고친다

`documents/Guide/install.md` 364행 «왼쪽 아래는 커밋 이력(…)» 을 «왼쪽 아래는 왼쪽 위에서 고른 저장소의 커밋 이력(…)» 으로.
지금 문장이 틀린 것은 아니나, 아래 고르기를 걷으면 사람이 «다른 저장소의 이력을 어떻게 보나» 를 찾을 자리가 이 줄이다.
작업 단계 끝에 `doc-trace` 로 한 번 더 본다.

## 4. 고칠 안(코드 자리)

| 자리 | 고침 |
|---|---|
| `src/engine/layout.ts` | 새 함수 `nextHistoryRepo(current: string \| null, pick: QueuePick): string \| null` — `commit` 이면 `current`, 나머지 셋이면 `pick.repo` · `nextQueueFolder` 곁에 둔다(규칙을 엔진에 두어 시험이 잰다 — `DD-SK-19` 와 같은 결) |
| `src/view.ts` 나무 고르기 세 자리 | `pickableName` 누르기 · 작업 폴더 문서 줄 누르기에서 `chooseQueueFolder` 와 나란히 chooseHistoryRepo(pick) 를 부른다 — 저장소가 바뀌었을 때만 상한(`COMMIT_CAP`) · 펼침을 풀고 `loadHistory` · 같으면 아무것도 하지 않는다(스크롤 · 펼침 유지) |
| `src/view.ts` 커밋 아래 문서 누르기 | 고치지 않는다 — `commit` 은 저장소를 바꾸지 않는다 |
| `src/view.ts` `drawHistory` 머리 | `<select>` 와 그 `change` 처리를 걷고, 저장소 수와 상관없이 `cr-history-repo` 이름 한 칸을 둔다 · 말풍선은 저장소 전체 경로(새 낱말이 없어 화면 글 사전을 고치지 않는다) |
| `src/view.ts` `historyRepo` 곁 주석 | «the first one until a person picks another» 를 «the repository of the last pick in the tree (design DD-SK-14)» 로 |
| `test/engine.test.ts` | `nextHistoryRepo` 시험 — 넷 갈래(저장소 · 작업 폴더 · 문서 → 그 저장소 · 커밋 → 그대로 · 처음 `null` 에 커밋 → `null`) |

**보이는 꼴 — 경우별**

| 경우 | history 칸 |
|---|---|
| 처음 열었을 때 | 첫 저장소(지금과 같다) · 머리에 그 이름 |
| 왼쪽 위에서 다른 저장소의 저장소 이름 · 작업 폴더 이름 · 문서를 누름 | 그 저장소로 바뀌어 «읽는 중» → 맨 위부터 · 상한 200 · 펼침 없음 |
| 같은 저장소 안에서 다른 작업 폴더 · 문서를 누름 | 그대로(다시 읽지 않는다 · 스크롤 · 펼침 유지) |
| 커밋 아래 문서를 누름 | 그대로 |
| 저절로 다시 읽기 · «새로고침» | 고른 저장소 그대로 · 그 저장소가 설정에서 빠졌으면 첫 저장소 |
| 저장소가 하나 | 지금과 같다 |

**시험** — 엔진 시험(`npm test`)에 `nextHistoryRepo` 를 더한다 · DOM 은 엔진 시험이 닿지 않는 자리라 화면 확인이 잰다.
빌드(`npm run build`)와 `check_all` 13단계(회귀 — `TEST_DIRS` 에 플러그인 시험이 든다)를 돈다.

**화면 확인 목록**(배포 `install/deploy_obsidian_plugin.ps1` 은 사람 · 확인은 조정자 또는 사람 — 저장소가 둘 이상 걸린 보관함이어야 한다):

1. 열면 첫 저장소의 이력 · 머리에 고르기 상자가 없고 저장소 이름만 있다.
2. 왼쪽 위에서 둘째 저장소의 이름을 누른다 — 아래 이력이 그 저장소로 바뀐다 · 대기열 탭도 그 저장소의 원래 작업 폴더로(지금과 같다).
3. 둘째 저장소의 떼어 낸 작업 폴더 이름 · 그 안 문서를 누른다 — 이력은 그대로(다시 읽지 않음 · 스크롤 유지).
4. 첫 저장소의 문서를 누른다 — 이력이 첫 저장소로 돌아온다.
5. 이력에서 커밋을 펼쳐 문서를 누른다 — 이력이 바뀌지 않는다.
6. «새로고침» — 고른 저장소가 남는다.

## 5. 판 판정

**안 올린다** — 규격(`documents/documentation_system/`)과 검사기(`scripts/` · `hooks/`)를 고치지 않는다.
바뀌는 것은 설계 한 항목과 플러그인 화면이고, 따르는 저장소에서 달라지는 것이 없다([판올림기각]<!--r270071254259-->).

## 6. 물음(조정자 AI 세션께)

| # | 물음 | 권고 |
|:-:|---|---|
| 1 | 아래 고르기 상자를 걷나, «지금 보는 저장소» 표시로만 두나 | 걷고 이름만 둔다 — 고르는 자리가 둘이면 어느 쪽이 이겼는지 갈린다 |
| 2 | 저장소 줄 · 작업 폴더 줄 · 문서 — 셋 다 이력을 바꾸나 | 셋 다 — 대기열 탭과 같은 누르기라 한 번에 두 칸이 따른다 |
| 3 | 규범의 집을 `DD-SK-14` 로 하고 `DD-SK-13` · `DD-SK-17` 은 그대로 두나 | 그렇다 — 3.2 절 표 |
| 4 | 규칙을 엔진 함수로 빼서 시험하나 | 뺀다 — `nextQueueFolder` 와 같은 꼴 · 회귀 한 입구 |
| 5 | Phase 번호 | `--next` 답 306 — 조정자가 정한다 |

## 7. 결과

계획대로 들어갔다 — 물음 다섯은 모두 권고대로 · 화면 확인 6 항 통과 · 판 안 올림.
계획과 달랐던 것은 [결과 보고](walkthrough.md)<!--r535819734127--> 3 절이 갖는다 · 완료 [834차](../../Project_Task/completed_811_840/entry_2026-12-02_q542_chain_review_history_repo.md)<!--r992372044742-->.

## 변경이력

- **2026-12-02** — 결과 절 · 닫음(Claude Opus 5.5).

- **2026-12-02** — 착수 · 계획 단계(Claude Opus 5.5 · 작업자 AI 세션 `aas-worker-20261202-2`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| history 칸 | 검토 화면 왼쪽 아래의 커밋 이력 칸 — 가지 · 합침 그래프와 커밋 목록 |
| 나무 | 검토 화면 왼쪽 위의 저장소 → 작업 폴더 → 바뀐 문서 목록 |
| 고른 작업 폴더 | 대기열 탭이 따르는 작업 폴더 — 나무에서 마지막으로 누른 것이 정한다 |
| 조율형 Works | 계획 · 경위는 `Works` 에, 계속 사는 산출물은 Feature Phase 에 나눠 두는 작업 꼴 |
| 엔진 | Obsidian 없이 시험하는 플러그인의 계산 부분(`src/engine/`) |
