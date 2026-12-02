---
type: completed_entry
updated: 2026-12-02
status: reviewed
tag: t992372044742
---

# 834차 · 2026-12-02 — 검토 화면(Chain Review) 커밋 이력이 왼쪽 위에서 고른 저장소를 따르게(`Q-542` 닫음) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [811~840차](../completed_811_840.md)<!--r633520442928--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-542` — 이 파일이 그 닻을 이었다(계획서 1 절 제목에 있던 닻) |
| **경위** | [계획서](../../Works/chain_review_history_repo/work_plan.md)<!--r649923582519--> · [진척](../../Works/chain_review_history_repo/work_task.md)<!--r474188435218-->(조정 기록) · [결과 보고](../../Works/chain_review_history_repo/walkthrough.md)<!--r535819734127--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 검토 화면 왼쪽 아래의 커밋 이력이 따로 둔 고르기 상자로만 저장소를 바꿨다 — 왼쪽 위에서 저장소나 문서를 골라도 따라오지 않았다(사람의 말 2026-12-01).

**답**: 왼쪽 위 나무에서 마지막으로 누른 것(저장소 이름 · 작업 폴더 이름 · 문서)의 저장소를 이력이 따른다 · 커밋 아래 문서는 바꾸지 않는다 · 같은 저장소면 다시 읽지 않는다 · 아래 고르기 상자를 걷고 이름만 둔다.

- **설계** — [DD-SK-14]<!--r884316655371--> 에 한 항목(조정자 사슬 승인 · 사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)»).
- **코드** — `obsidian/chain-review/src/engine/layout.ts` 의 `nextHistoryRepo` · `view.ts`(고르기 상자 걷음 · 이력 읽기가 저장소를 인자로 받는다) · 엔진 시험 하나.
- **화면 확인** — 6 항 통과(사람이 보고 · 작업자 AI 세션이 Obsidian 을 직접 눌러 다시 쟀다).

| 무엇 | 값 |
|---|---|
| Phase | [doc_procedure 306](../../Implementation/skills/doc_procedure/feature_task/phase_306.md)<!--r704047158299--> |
| 판 | 그대로 — 판올림 네 갈래가 다 아니다(plugin 코드와 설계뿐) |
| 남은 것 | 변경 탭에서 미커밋 문서를 고치고 저장하기 — 대기열 [Q-546](entry_2026-12-02_q546_chain_review_edit_uncommitted.md)<!--r348828691115--> |
