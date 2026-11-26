---
type: phase
updated: 2026-11-26
status: draft
---

## Phase 297 — 대기열 폴더 고르기 · 꾸밈만 알림 · 진행 상태 꾸민 꼴 (2026-11-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-19]<!--r437622590010--> 둘째 규범(고른 작업 폴더) · [DD-SK-18]<!--r633947974302--> 변경 규범(꾸밈만) · [DD-SK-16]<!--r346509778346--> 꾸민 칸 규범 |
| **조율** | [계획서](../../../../Works/chain_review_render_view/work_plan.md)<!--r137208864380--> 18 절 — 손 확인 중 사람이 낸 보완 |
| **요구** | [SR-243]<!--r780385520385--> «고른 작업 폴더» 구절 고침 · [SR-241]<!--r484713883674--> «꾸밈만» 구절 고침 · 새 요구 [SR-246]<!--r109185877694--> |
| **변경 대상** | `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/src/engine/layout.ts` · `obsidian/chain-review/src/engine/mdtree.ts` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` · `tests/test_tag_peek_plugin.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · `documents/SyRS/CHANGELOG.md` · `documents/SDD/030_SDD_skills/0512_chain_review.md` · `documents/SDD/030_SDD_skills.md` · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `documents/Traceability.md` |
| **상태** | 진행 중 — 사슬 → 코드 · 시험(대기열 폴더 → 진행 상태 꾸민 꼴 → 꾸밈만) · 새로고침 때 목록은 안을 올림 |

---

### 무엇을 하나 — 코드를 쓰기 전에 적는다(계획서 18 절 · 조정자 승인 · 위임 2026-11-26)

- **대기열 폴더 고르기**: 왼쪽 나무에서 마지막으로 누른 것이 대기열 탭의 작업 폴더를 정한다.
  - 작업 폴더 줄의 이름 → 그 폴더 · 저장소 줄의 이름 → 그 저장소의 원래 작업 폴더.
  - 문서 줄 · 커밋 이력의 문서는 지금 규칙 그대로다.
  - 이름 글자를 누르면 고르기만 하고, 접고 펴기는 줄 앞 삼각형이 맡는다.
  - 고른 작업 폴더 줄에 고른 문서 줄과 같은 바탕을 깐다.
  - 까닭 글은 «왼쪽에서 작업 폴더나 문서를 고르세요» 로 바꾼다.
  - 고르기 규칙을 `layout.ts` 의 함수 하나로 옮겨 화면은 그것을 부른다 — 엔진 시험이 네 가지 누르기와 «아무것도 고르지 않음» 을 본다.
- **진행 상태 꾸민 꼴**: 꾸민 꼴을 켜면 머리글 표 · 단계 표의 칸을 꾸민 꼴 엔진(줄 안 그리기 · 링크 열기 · Tag Peek 표지)으로 그린다.
  - 링크의 기준은 그 진행 문서다 · 끄면 원문 글자 · 꾸민 꼴 체크를 바꾸면 진행 상태 탭도 다시 그린다.
  - 시험: 엔진 — 진행 문서 머리 칸이 링크 · 숨은번호 · 굵게 조각으로 풀린다 · 원본 — 진행 상태에서도 Tag Peek 표지를 단다.
- **꾸밈만 알림**: 글자 «꾸밈만 바뀌었다» 를 빼고 옛 · 새 상자 색은 그대로 둔다.
  - 엔진의 «꾸밈만» 판정 · 사전 키 · 꼴 규칙도 뺀다(쓰는 곳이 그 글자뿐) · 엔진 시험은 «`**` 만 두른 문단이 바뀐 무리에 든다» 로 고친다.
- **사슬**: [SR-243]<!--r780385520385--> · [SR-241]<!--r484713883674--> 한 구절씩 · 새 요구 [SR-246]<!--r109185877694--> · 원천 표 · [DD-SK-19]<!--r437622590010--> · [DD-SK-18]<!--r633947974302--> · [DD-SK-16]<!--r346509778346--> · 진입 파일 `implements` · Traceability · 두 변경이력.
- **새로고침 때 목록이 비지 않게**: 설계 [DD-SK-13]<!--r437301324414--> 문장이 바뀌어 안을 올리고 멈춘다 — 정해지면 이 Phase 에 더한다.

### 한 것 (2026-11-26)

- **사슬**: 커밋 `e7f27c1e` — 위 «사슬» 그대로 · 표면 검토 직접(SDD 0 · 원천 표 0 · SyRS 는 이번 줄 하나를 고쳐 풀고 앞 회차 SR-242 줄 하나가 남음).
- **대기열 폴더 고르기**:
  - `layout.ts` 에 `nextQueueFolder` · `QueuePick` · `QueueFolder` — 네 가지 누르기의 규칙.
  - `view.ts` 의 `chooseQueueFolder` 가 그것을 부른다 · `pickableName` 이 저장소 줄 · 작업 폴더 줄의 이름을 `span.cr-pick` 으로 감싸, 누르면 `preventDefault` 로 접고 펴기를 막고 고른 뒤 나무를 다시 그린다.
  - 고른 작업 폴더 줄은 `is-chosen`(고른 문서 줄과 같은 바탕) · 이름에 손가락 커서와 올리면 밑줄 · 이름 위 설명 `chain_review.queue_pick_title`.
  - `chain_review.queue_pick` 글을 «왼쪽에서 작업 폴더나 문서를 고르세요 — 그 작업 폴더의 대기열 문서를 보인다» 로.
  - 시험: 엔진 한 건(아무것도 없을 때 넷 · 저장소 줄은 늘 원래 폴더 · 같은 저장소 커밋은 그대로 · 다른 저장소 커밋 · 마지막이 이김 · 원래 폴더를 모를 때).

- **진행 상태 꾸민 꼴**:
  - `view.ts` 의 `textTable` 이 꾸민 꼴이 켜졌을 때 칸마다 `parseInline` → `drawInline` 으로 그린다 · 링크 기준은 진행 문서마다 만든 그리기 자리(`link: { worktree, docRel: d.rel }`) · 꺼지면 원문 글자.
  - 꾸민 꼴 체크를 바꾸면 진행 상태 탭이 열려 있을 때 다시 그린다.
  - 꼴: 표에 `cr-prog-cells` · 링크 색 · Tag Peek 커서 규칙을 `:is(.cr-r, .cr-prog-cells)` 로 넓혔다(같은 무게).
  - 시험: 엔진 한 건(진행 문서 머리 칸 — 굵게 · 링크 · 숨은번호 둘 · 인라인 코드) · 원본 한 건(꾸민 칸 · 원문 칸 · 링크 기준 · 체크가 바뀌면 다시 그림) · 링크 색 단언을 새 선택자로.

- **꾸밈만 알림**:
  - `view.ts` 에서 글자를 붙이던 한 줄 · `mdtree.ts` 의 `markupOnly` 와 그것만 쓰던 도움 함수 셋(`drawnText` · `isChanged` · `hasDrawnMark`) · 사전 키 `chain_review.rendered_markup_only`(두 언어) · 꼴 `.cr-r-markup` 을 뺐다.
  - 옛 · 새 상자 색은 그대로다 — 꾸밈만 바뀐 문단도 바뀐 무리로 옛 위 · 새 아래에 그려진다.
  - 시험: 엔진 — «`**` 만 두른 문단이 옛 · 새 문단을 가진 바뀐 무리에 든다» · 그리기 계획에 `markupOnly` 가 없다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 고른 작업 폴더 | 대기열 탭이 `Project_Task.md` 를 읽어 보이는 작업 폴더 |
| 원래 작업 폴더 | 저장소를 처음 받아 둔 폴더(떼어 낸 작업 폴더가 아닌 것) |
| 꾸밈만 바뀜 | `**` · `#` 처럼 그려지면 보이지 않는 표시 글자만 바뀐 것 |
| 진행 문서 | 진행 상태 탭이 머리를 읽는 `work_task.md` 와 닫히지 않은 Phase 문서 |
