---
type: phase
updated: 2026-12-03
status: draft
tag: t817293078625
---

## Phase 308 — 검토 화면 변경 탭에서 «고치기» 단추 없이 바로 고친다 — 변경 보기 자체가 편집기 (2026-12-03)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [307](phase_307.md)<!--r333617209519--> · 설계 [DD-SK-21]<!--r670836111717--> — 원문 상자(설계 커밋 `084eae4a`) → 변경 보기 자체 편집(설계 4차 커밋) · 경위: 조율형 — [`Q-547` 계획서](../../../../Works/chain_review_edit_inline_q547/work_plan.md)<!--r621634649414--> |
| **대기열** | `Q-547` |
| **요구** | [SR-250]<!--r764920458037-->(그대로) — 사람은 그 창에서 미커밋 문서를 고쳐 저장한다 |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/editor.ts` · `obsidian/chain-review/src/engine/editdiff.ts` · `obsidian/chain-review/esbuild.config.mjs` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/engine/layout.ts` · `obsidian/chain-review/src/engine/edit.ts` · `obsidian/chain-review/test/engine.test.ts` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `documents/Guide/install.md` · `documents/Implementation/skills/doc_procedure/feature_plan.md` |
| **상태** | 진행 — 설계 4차 승인 · 코드 층(4차): 원문 상자를 걷고 변경 보기 자체를 CodeMirror 6 편집기로 · 배포(사람) · 화면 확인(조정자) 기다림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261203` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_edit_inline_q547/work_task.md)<!--r187933379622--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-03)

- **까닭**: 사람의 말(2026-12-02) «고치기 버튼을 누르지 않고 변경탭 화면에서 바로 편집하는 방식» · 계획 답 «1 가 · 2 a · 3 단추+단축키 · 4 끌기 · 5 권고대로».
- **규칙**: 설계 [DD-SK-21]<!--r670836111717--> 그대로 — 고칠 수 있는 문서를 고르면 원문 상자가 변경 보기 옆에 놓인다(단추 없음 · 보기는 고른 꼴 그대로) · 경계를 끌어 너비를 바꾸고 설정에 둔다 · 저장은 단추와 상자 안의 `Ctrl+S` · `Cmd+S` · 쓰기 직전 견줄 글은 상자가 마지막으로 디스크의 글을 받은 때(문서를 고른 때 · 다시 읽기로 새 글을 받은 때 · 저장한 뒤)의 글 · 다시 읽기는 변경 보기를 다시 그리고 손대지 않은 상자는 디스크를 따른다 · «취소» 대신 «되돌리기» · 저장 뒤 상자는 남고 보기는 git diff 로 다시 그린다.
- **규칙의 자리**: 견줄 글을 바꾸는 일은 엔진 `engine/edit.ts` 가 갖는다 — 저장이 성공하면 쓴 글을 다음 기준으로 돌려준다. 너비 묶기는 `engine/layout.ts` 의 `clampEditWidth`. 화면은 `view.ts`.
- **하지 않는 것**: git 허용 목록(`engine/git.ts`) · 지켜보기(`engine/watch.ts`)는 고치지 않는다. 커밋 갈래 · 커밋 이력 · 지운 문서에는 상자를 두지 않는다.
- **판을 올리지 않는다** — [판올림판정]<!--r822839541044--> 네 갈래가 «아니오» 다. plugin 코드와 사슬 문서뿐이다.

- **화면 확인 뒤 고침(2026-12-03 · 조정자 결정 · 계획서 7.2 절)**: A — 상자에 포커스가 있는 동안만 `Mod+S` 를 가진 `Scope` 를 올린다(Obsidian 단축키 처리기가 창의 붙잡기 단계에서 먼저 돈다). B — `window.confirm` 세 자리를 Obsidian `Modal` 로 묻는 함수 하나로(떼어 낸 창에서 네이티브 대화상자 뒤 입력이 끊겼다). 설계 문장은 그대로다.
- **계획 4차(2026-12-03 · 계획서 7.3 절)**: 사람이 오른쪽 원문 상자를 받아들이지 않았다 — «목차 list의 왼쪽 git diff 화면 자체에서 편집» · 변경 보기를 CodeMirror 6 편집기로 · 치다가 멈추면 엔진 비교로 다시 칠 · 저장 뒤 git diff · 상자 칸 · 경계 · `editWidth` 를 걷는다. 아래 «무엇을 바꿨나» 의 앞 목록은 (가) 때의 것이고, 4차는 그 아래 «4차» 소절이다.

### 무엇을 바꿨나

- `engine/edit.ts` — 저장 결과 `ok` 가 쓴 파일을 상자 꼴(`EditSource`)로 함께 돌려준다 · 다음 저장은 그것과 견준다(계획 밖이던 파일 — 설계 승인의 보완 지시가 부른 자리 · 계획서 «변경 대상» 에 더함).
- `engine/layout.ts` — MIN_EDIT_WIDTH · DEFAULT_EDIT_WIDTH · EDIT_WIDTH_STEP · clampEditWidth(상자가 최소 너비를 지키고 변경 보기도 `MIN_DIFF_WIDTH` 를 지킨다).
- `main.ts` — 설정 `editWidth`(비우면 기본 너비) · 읽을 때 값 확인.
- `view.ts` — «고치기» 단추와 `startEdit` 를 걷었다 · 변경 줄 오른쪽 끝에 경계와 원문 상자 칸(이름 · «저장» · «되돌리기» · 알림 한 줄 · 글 상자) · `renderDiff` 가 변경 보기를 그린 뒤 상자를 고른 문서에 맞춘다(고칠 수 없음 → 닫음 · 다른 문서 → 디스크에서 엶 · 같은 문서 손대지 않음 → 디스크를 따름 · 같은 문서 고침 있음 → 지키고 바뀌었으면 알림) · 저장 뒤 상자는 남고 기준 글을 바꾼 뒤 보기를 다시 그린다 · `Ctrl+S` · `Cmd+S` 는 상자 안에서만 · 저장하지 않은 고침은 다른 문서 · 다른 탭 · «되돌리기» 때 묻는다 · 다시 읽기에서 그 문서가 목록에서 빠지면 고침이 있을 때만 상자를 지킨다.
- `styles.css` — 원문 상자 칸과 경계(테마 변수만 · 제목 목록 경계와 같은 꼴) · 상자는 칸 높이를 채운다.
- 화면 글 사전 — `chain_review.edit` · `edit_title` · `edit_editing` · `edit_cancel` 을 빼고 `edit_box_label` · `edit_save_title` · `edit_revert` · `edit_revert_title` · `edit_border_label` · `edit_border_title` 을 더함 · `edit_changed_on_disk` · `edit_changed_refused` 의 «고치기 시작한 뒤 · 취소» 를 «마지막으로 글을 받은 뒤 · 되돌리기» 로(한국어 · 영어).
- 화면 확인 뒤 고침(`view.ts` · 화면 글 두 벌) — 상자의 `focus` · `blur` 에 `Mod+S` 하나를 가진 `Scope` 를 올리고 내린다(상자 칸을 바꾸거나 닫을 때 · 보기를 닫을 때도 내린다) · 묻기는 `AskModal`(Obsidian `Modal` · Esc 와 닫기 단추는 «아니오») · `leaveEdit` 가 비동기 · 보기를 닫을 때는 정리를 먼저 하고 그 뒤 묻는다(묻기가 정리를 붙잡지 않는다) · 화면 글 `chain_review.ask_discard` · `ask_stay` 더함 · `edit_save_on_close` 의 «취소하면» 을 ««버리기» 는» 으로.
- 안내서 [install §5]<!--r397175342639--> Chain Review 쓰임의 한 줄.

#### 4차 — 변경 보기 자체가 편집기(2026-12-03 · 계획서 7.3 절)

- `engine/editdiff.ts`(새) — `editPlan(옛 글, 편집기 글,
  맥락)`: 엔진 `diffTexts` 를 편집기 칠로 바꾼다.
  더한 줄 · 바뀐 줄 · 바뀐 낱말 · 지운 줄 덩어리(새 줄 앞 자리) · 글자 수.
  접을 같은 구간 — 앞뒤 3 줄 · «파일 전체» 면 없음 · 바뀐 것이 없으면 없음.
  좌우 나란히의 빈 줄 자리(옛 칸 · 편집기 칸). 상수 `EDIT_CONTEXT` · `RECOLOUR_PAUSE_MS`(300).
- `editor.ts`(새) — `DiffEditor`: CodeMirror 6 맨 편집기 · 줄 번호.
  칠은 `StateField` 의 decoration — 치는 동안은 바뀜을 따라 옮기고 멈춘 뒤 다시 칠한다.
  지운 줄 덩어리 · 빈 줄 · 접힘은 위젯 — 접힘을 누르면 두 칸에서 함께 편다 ·
  편 상태는 다시 칠할 때만 지키고 git 으로 다시 그리면 접는다.
  좌우 나란히는 왼쪽에 읽기만 하는 옛 글 편집기 — 두 칸 다 줄을 접지 않아 줄 높이가 같고,
  같은 스크롤 칸 안에 있어 함께 움직인다.
  막대 표시와 읽던 자리는 편집기의 줄 좌표로 잰다.
  되돌리기(`Ctrl+Z`)는 Obsidian 이 내주는 `@codemirror/commands` 를 실행 때 받는다 —
  없으면 되돌리기 없이 편집만.
- `view.ts` — 원문 상자 칸 · 경계 · 너비 함수를 걷었다.
  고칠 수 있는 문서는 `drawEditor` 가 변경 보기를 편집기로 그린다 — 머리에 «저장» · «되돌리기» ·
  알림 한 줄.
  같은 문서를 다시 그리면 같은 편집기를 다시 붙인다(글 · 커서 · 되돌리기 기록이 남는다) ·
  배치나 «파일 전체» 를 바꾸면 같은 글로 새 편집기.
  꾸민 꼴에서는 블록을 누르면(`offerRawEdit`) 그 문서만 그 줄에서 편집기로 ·
  다른 문서를 고르면 다시 꾸민 꼴.
  저장 뒤 읽던 자리를 지켜 다시 그린다 ·
  다시 읽기에서 문서가 목록에서 빠져도 고침이 있으면 마지막 비교로 편집기를 지킨다.
- `engine/layout.ts` · `main.ts` — `clampEditWidth` 와 상수 셋 · 설정 `editWidth` 를 걷었다.
- `esbuild.config.mjs` — `@codemirror/*` 를 바깥(`external`)으로 — Obsidian 이 주는 것을 쓴다.
  `package.json` 은 고치지 않았다 — `@codemirror/state` ·
  `@codemirror/view` 는 `obsidian` 의 짝으로 이미 깔려 있고,
  개발 의존으로 밝히면 잠금 파일 고침이 따라온다.
- `styles.css` — 원문 상자 규칙을 걷고 편집기 규칙(줄 칠 · 지운 줄 덩어리 · 빈 줄 · 접힘 ·
  좌우 격자)을 더함.
- 화면 글 사전 — `edit_box_label` · `edit_border_label` ·
  `edit_border_title` 을 빼고 `edit_editor_label` · `edit_fold` 를 더함.
  `edit_save_title` · `edit_changed_on_disk` ·
  `edit_changed_refused` 의 «상자» 를 «편집기» 로(한국어 · 영어).

#### 4차 — 잰 값(2026-12-03 · 스냅샷)

다시 칠하기의 엔진 몫(`editPlan`)을 Node 로 일곱 번씩 재어 가운데 값과 가장 큰 값을 적는다(이 기계 ·
화면 그리기는 들지 않는다).

| 문서 | 고침 | 가운데 · 가장 큼 |
|---|---|---|
| 가장 큰 사슬 문서 `SDD/020_SDD_rule_monitoring/CHANGELOG.md`(2,955 줄) | 가운데 한 줄에 낱말 하나 | 3.5 ms · 6.8 ms |
| 〃 | 스무 줄마다 한 줄 | 15.1 ms · 29.4 ms |
| 가장 큰 마크다운 `documentation_system/Tag.md`(5,189 줄 · 생성물) | 가운데 한 줄에 낱말 하나 | 5.0 ms · 10.4 ms |
| 〃 | 두 줄마다 한 줄(줄 비교 상한을 넘음) | 186.6 ms · 194.2 ms |
| 〃 | 모든 줄이 다름 | 183.8 ms · 209.4 ms |

- **«미정» 의 갈림 판정**: 사슬 문서를 고칠 때 칠 계산은 멈춤 시간 300 ms 의 열에 하나 안쪽이다 —
  «늦지 않으면» 갈래로 읽는다.
  생성물을 통째로 바꾸는 꼴만 200 ms 가까이 걸린다.
  화면 그리기 몫은 화면 확인이 잰다 — 설계의 «미정» 을 닫는 것은 닫기 때다.

### 시험

- 엔진 시험(`obsidian/chain-review/test/engine.test.ts`)에 둘 — 저장 두 번 잇달아(BOM · CRLF 파일 · 첫 저장이 돌려준 기준으로 둘째도 쓴다 · 처음 연 때의 글과 견주면 거절) · 상자 너비 묶기. 기존 저장 시험 둘은 결과의 `kind` 만 본다.
- 플러그인 시험(`tests/test_chain_review_plugin.py`)은 그대로 통과 — 경계마다 `handle.focus()` · 화면 글 이름이 사전에 있는지를 잰다.
- DOM(상자 자리 · 단축키 · 묻기 · 다시 읽기와의 맞물림)은 엔진 시험이 닿지 않는 자리라 화면 확인이 잰다 — 계획서 9 절 다섯 항.
- 화면 확인 뒤 고침의 키 처리 · 묻기는 DOM 과 Obsidian 단축키 처리기의 자리라 엔진 시험이 닿지 않는다 — 새 창 화면 확인(A · B 두 항 + 본 창 `Ctrl+S`)이 잰다.
- **타입 검사 못 함** — 잠금 파일에 `typescript` 가 없다 · `esbuild` 빌드만 통과(Phase 307 과 같다).
- **4차** — 엔진 시험: 상자 너비 묶기 시험을 걷고 편집기 칠 셋을 더했다.
  더한 · 바뀐 줄과 낱말 · 지운 줄 덩어리의 자리 / 좌우 빈 줄 자리 · 끝의 지운 줄 / 접힘 앞뒤 3 줄 ·
  «파일 전체» · 바뀐 것이 없을 때.
  플러그인 시험은 그대로 통과 — 화면 코드에 클립보드 · 붙여 넣기 ·
  `contenteditable` 낱말이 없다(붙여 넣기는 CodeMirror 가 편집기 안에서만 받는다).
  편집기의 DOM(칠 · 덩어리 · 접힘 · 좌우 줄 맞춤 · 막대 · 단축키)은 화면 확인이 잰다 —
  계획서 9.1 절 다섯 항.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 원문 상자 | (가) 때 변경 보기 옆에 늘 놓이던 일반 글 상자 — 4차에서 걷었다 |
| 편집기 | 4차의 변경 보기 자체 — CodeMirror 6 맨 편집기에 새 글 전체가 들고 바뀐 자리가 칠해진다 |
| 칠(decoration) | 편집기 글 위에 얹는 색 · 위젯 — 글 자체는 바꾸지 않는다 |
| 기준 글 | 저장 직전 디스크의 파일과 견주는 글 — 상자가 마지막으로 디스크에서 받은 글 |
| 경계 | 두 칸 사이의 선 — 끌거나 화살표 키로 칸 너비를 바꾼다 |
