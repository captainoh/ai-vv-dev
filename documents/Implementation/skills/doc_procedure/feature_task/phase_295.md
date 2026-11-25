---
type: phase
updated: 2026-11-25
status: draft
---

## Phase 295 — 꾸민 꼴의 링크 열기 · 참조 번호에 Tag Peek (2026-11-25)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-18]<!--r633947974302--> · [DD-TT-14]<!--r678006650716--> |
| **조율** | [계획서](../../../../Works/chain_review_render_view/work_plan.md)<!--r137208864380--> 16 절 — 차례 … → 294 → **295** → 291 |
| **요구** | [SR-244]<!--r446085433917--> · [SR-245]<!--r165113563100--> |
| **변경 대상** | `obsidian/chain-review/src/engine/open.ts` · `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/test/engine.test.ts` · `obsidian/tag-peek/main.js` · `tests/test_tag_peek_plugin.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **상태** | 진행 중 — 코드 · 시험 → 마지막 묶음 손 확인 |

---

### 무엇을 하나 — 코드를 쓰기 전에 적는다

- **엔진 `open.ts`** — 링크 가르기 함수 하나(순수): 링크 주소 · 문서의 작업 폴더 안 경로 · 커밋 문서인가를 받아 «작업 폴더 안 파일(경로)» · «같은 문서 제목» · «바깥 주소» · «열지 않음(까닭)» 중 하나를 낸다.
  - 상대 경로는 문서가 있는 폴더 기준으로 풀고, 작업 폴더 밖으로 나가면 «열지 않음» · `%` 꼴은 풀어 본다 · `#…` 꼬리는 떼어 문서 안 제목으로 · 글 파일 꼴(`isOpenable` 과 같은 목록)만 연다.
  - `http` · `https` 만 바깥 주소 · `javascript:` · `file:` · `obsidian:` · 그 밖의 꼴은 «열지 않음».
  - 파일이 있는지는 묻지 않는다(설계 «여는 쪽에 맡긴다»).
- **화면 `view.ts`** — 꾸민 꼴의 링크 조각에 누름을 걸어 위 가르기대로 연다: 작업 폴더 안 파일은 «문서 열기» 와 같은 길(`openInObsidian` → 안 되면 `openInVSCode`) · 제목은 그 제목으로 스크롤 · 바깥 주소는 `window.open` · 열지 않으면 알림. 참조 번호(`r`)의 «#» 요소는 Tag Peek 을 이름으로 찾아 `attach(요소, {num})` 를 부른다 — 없으면 지금 그대로.
- **Tag Peek `main.js`** — 새 창이 열릴 때(`window-open`) 그 창의 문서에도 누름 · 가리킴 · 놓음 리스너를 건다(본 창의 것은 그대로) · 팝업은 가리킨 요소가 든 창의 문서에 붙인다 · `attach` 는 지금 함수 그대로(다른 plugin 이 부르는 길로 이름만 밝힌다).
- **시험**: 엔진 — 링크 가르기 표(작업 폴더 안 · 밖 · 제목 · `https` · `javascript:` · 커밋 문서). Tag Peek — 원본 소스 단언(새 창 리스너 · `attach` 의 서명) · 기존 시험(본 창 · 보관함 문서)이 그대로 도는가. 늘 흔들리던 시간 시험(«한 회가 60ms 미만»)의 원인을 본다 — 부하면 그대로 두고 기록.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 링크 가르기 | 링크 주소를 보고 «어떤 길로 여나 · 열지 않나» 를 정하는 것 |
| 위임 리스너 | 문서 전체에 하나만 걸어 그 안의 요소들의 누름 · 가리킴을 받는 장치 |
