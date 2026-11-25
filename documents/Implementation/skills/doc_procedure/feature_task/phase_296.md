---
type: phase
updated: 2026-11-26
status: draft
---

## Phase 296 — Tag Peek 표지 자리 · 새 창 판정 · 목차 폭 · 제목 가림 (2026-11-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-18]<!--r633947974302--> Tag Peek 규범 · [DD-SK-13]<!--r437301324414--> 경계 규범 · [DD-TT-14]<!--r678006650716--> 새 창 규범 |
| **조율** | [계획서](../../../../Works/chain_review_render_view/work_plan.md)<!--r137208864380--> 17 절 — 손 확인(마지막 묶음)에서 나온 보완 |
| **요구** | [SR-245]<!--r165113563100--> · [SR-242]<!--r358890356887--> (요구는 바뀌지 않았다) |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/engine/layout.ts` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` · `obsidian/tag-peek/main.js` · `tests/test_tag_peek_plugin.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` |
| **상태** | 진행 중 — 코드 · 시험 → 손 확인(보완 판) |

---

### 무엇을 하나 — 코드를 쓰기 전에 적는다(계획서 17 절 · 조정자 승인 · 위임 2026-11-26)

- **Tag Peek 표지 자리(검토 화면)**: 참조(`<!--r…-->`) 바로 앞이 링크면(형태 3) 그 링크 글자에, 바로 앞 글이 `[별명]` 으로 끝나면(형태 2) 그 별명을 따로 감싸 거기에 표지를 단다 · 그 밖(형태 4)은 지금처럼 작은 «#» 에 · 표지가 달린 링크를 누르면 Tag Peek 이 붙잡아 그 절로 간다(검토 화면의 링크 열기는 돌지 않는다 — 번호 없는 링크만 연다).
- **색인 전**: Tag Peek 이 아직 색인을 세우는 중이면(`ready` 가 아님) 그 자리에 처음 포인터가 들어올 때 표지를 단다 — 포인터 들어옴이 Tag Peek 의 가리킴보다 먼저라 그 가리킴에서 팝업이 뜬다.
- **커서**: 표지가 달린 자리는 Tag Peek 의 손가락 커서 — 검토 화면의 `?`(`.cr-anchor` · `.cr-r-link`)를 쓰지 않는다.
- **새 창 판정(Tag Peek)**: 리스너의 `instanceof HTMLElement` 다섯 자리(가리킴 · 나감 · 나간 곳 `relatedTarget` · 누름 · 스크롤)를 창을 가리지 않는 판정 하나로 바꾼다.
- **목차 폭**: 목차 칸과 본문 사이 경계(변경 탭 · 대기열 탭 둘)를 두고 다른 세 경계와 같은 손놀림 — 끌기 · ← → · Home(220 px) · 설정 `tocWidth` 하나에 기억 · 목차 최소 120 px · 본문 최소 240 px(`MIN_DIFF_WIDTH`) · 목차가 숨으면 경계도 숨는다.
- **제목 가림**: 목차 · `#제목` 링크로 갈 때 칸 위에 붙은 머리 줄 높이만큼 덜 내린다.
- **시험**: 엔진 — 목차 폭 잡기(최소 · 최대 · null). Tag Peek 원본 — `instanceof HTMLElement` 가 남지 않음 · 판정 함수. 검토 화면 원본 — 형태 3 · 형태 2 의 표지 자리 · 색인 전 처리.

### 한 것 (2026-11-26)

- **표지 자리**: `view.ts` 의 줄 안 그리기가 참조 바로 앞 조각을 본다 — 링크면 그 링크 글자(`labelForTagPeek(l, nextRef)`), `[별명]` 으로 끝나면 별명을 `span.cr-r-alias` 로 떼어 거기에 · 그 밖은 «#» 에.
  표지가 달린 참조는 «#» 에 다시 달지 않는다.
- **색인 전**: `labelForTagPeek` 이 `peek.ready === false` 면 그 자리에 `pointerenter` 한 번을 걸어 들어올 때 단다 — 달면 리스너를 뗀다.
- **커서**: `.cr-r .tag-peek-ref { cursor: pointer; }` — 표지 자리는 검토 화면의 `?` 대신 손가락이다.
- **새 창 판정**: `tag-peek/main.js` 에 `isEl(x)`(노드 종류 1 · `closest` 가 있음)를 두고 다섯 자리를 바꿨다.
- **목차 폭**: `layout.ts` 에 `clampTocWidth` · `MIN_TOC_WIDTH`(120) · `DEFAULT_TOC_WIDTH`(220) · `TOC_WIDTH_STEP`(16) · 설정 `tocWidth`(기본 null) · 두 탭의 경계 손잡이 · CSS 변수 `--cr-toc-w` · 목차가 숨으면 손잡이도 숨는다.
- **제목 가림**: `scrollBelowHead` 가 칸 위 머리 줄(`.cr-diff-head`) 높이 + 4 px 만큼 덜 내린다 — 목차 누름과 `#제목` 링크가 함께 쓴다.
- **시험**: 엔진 시험 한 건(목차 폭) · `tests/test_tag_peek_plugin.py` 두 건(표지 자리 · 어느 창의 요소든) · 기존 attach 단언을 새 호출 꼴로 고쳤다.
- **남은 것**: 손 확인(보완 판) — 본 창 · 새 창 · 링크 글자 · 처음 열린 화면 · 목차 폭 · 제목 가림.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 형태 2 · 3 · 4 | 참조 표기의 꼴 — `[별명]<!--r…-->` · `[글](경로)<!--r…-->` · 별명 없는 숫자 |
| 표지 | Tag Peek 이 그 요소를 참조로 알아보게 붙이는 표시(클래스와 번호 · 자리) |
