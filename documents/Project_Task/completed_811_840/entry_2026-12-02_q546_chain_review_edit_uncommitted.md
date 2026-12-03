---
type: completed_entry
updated: 2026-12-02
status: reviewed
tag: t348828691115
---

# 837차 · 2026-12-02 — 검토 화면(Chain Review) 변경 탭에서 미커밋 문서를 고치고 저장(`Q-546` 닫음) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [811~840차](../completed_811_840.md)<!--r633520442928--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-546` — 이 파일이 그 닻을 이었다(계획서 1 절 제목에 있던 닻) |
| **경위** | [계획서](../../Works/chain_review_edit_uncommitted/work_plan.md)<!--r471655742197--> · [진척](../../Works/chain_review_edit_uncommitted/work_task.md)<!--r290737940729-->(조정 기록 · 최종 평가 목록) · [결과 보고](../../Works/chain_review_edit_uncommitted/walkthrough.md)<!--r290986315096--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 검토 화면 변경 탭은 읽기만 해, 바꿀 곳을 보고도 다른 편집기로 그 파일을 다시 찾아 열어야 했다(사람의 말 2026-12-02 «aas 의  chain review 의 변경탭 화면에서 현재는 write가 안됨. 새로 변경된 것들에 대해서 사용자가 수정하고 저장할 수 있게 하고자 함.»).

**답**: 미커밋 갈래의 마크다운 문서는 «고치기» 로 원문을 글 상자에 열어 고치고 저장한다 — 그 파일 하나만 쓰고 git 을 부르지 않으며, 고치기 시작한 뒤 파일이 바뀌었으면 저장하지 않는다 · 저장 뒤 «조정자 AI 세션에게 말한다» 한 줄.

- **사슬** — 운용 [OC-0041]<!--r300445387112--> 흐름 7 갈래 · 요구 [SR-250]<!--r764920458037--> 신설 · 설계 [DD-SK-21]<!--r670836111717--> 신설과 [DD-SK-13]<!--r437301324414--> 세 자리(층마다 조정자 사슬 승인 · 사람 위임 «aas 위임 다시 줌» · «사슬 승인 포함 (Recommended)»).
- **코드** — `obsidian/chain-review/src/engine/edit.ts`(새) · `view.ts` · `styles.css` · 화면 글 사전 · 엔진 시험 셋.
- **화면 확인** — 5 항 통과(사람의 말 «Q-546 의 다섯가지 항목이 통과 되는 것으로 보임.»).

| 무엇 | 값 |
|---|---|
| Phase | [doc_procedure 307](../../Implementation/skills/doc_procedure/feature_task/phase_307.md)<!--r333617209519--> |
| 판 | 그대로 — 판올림 네 갈래가 다 아니다(plugin 코드와 사슬 문서뿐) |
| 남은 것 | 단추 없이 변경 탭에서 바로 고치기 — 대기열 [Q-547](../completed_841_870/entry_2026-12-03_q547_chain_review_edit_inline.md)<!--r227733489045--> · 타입 검사 못 함(잠금 파일에 `typescript` 없음 — [결과 보고](../../Works/chain_review_edit_uncommitted/walkthrough.md)<!--r290986315096--> 2 절) |
