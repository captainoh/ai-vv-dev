---
type: completed_entry
updated: 2026-10-04
status: reviewed
tag: t478738587977
---

# 585차 · 2026-10-04 — skill·검사기·외부 검토기를 subagent 로 바꿀지 조사하고 «바꾸지 않는다» 로 판정했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [571~600차](../completed_571_600.md)<!--r353869571629--> — 색인은 그 문서가 갖는다 |
| **경위** | [조사](../../Analysis/subagent_conversion_fit.md)<!--r504954306016--> — 판정 근거와 다시 열 조건은 그쪽이 갖는다 |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

## 무엇을 했나

**조사만 했다** — 사용자 물음 *「Claude custom subagent 로 바꾸는 것이 더 적절한 것이 있나」* 에 답했다.

| 대상 | 판정 |
|---|---|
| 검사기·생성기·hook | 유지 — 결정론 가드를 확률적 계약으로 내리는 일이다 |
| 외부 검토기 | 유지 — 교차 모델 · hook 이 «반드시» 부른다 |
| skill 18종 | 바꾸지 않는다 — `doc-trace`·`doc-verify` 에 읽기 전용 agent 를 «덧붙일» 후보가 있고 **둘 다 조건부**다 |

## 배운 것 — 호출률은 agent 화의 근거가 되지 못했다

`doc-trace` 가 거의 안 불리는 것을 처음에는 «주 문맥 비용» 탓으로 가정했다.
그러나 2026-09-11 의 [doc_trace_invocation](../../Analysis/doc_trace_invocation.md)<!--r227428042261--> 이 이미 «문턱이 넓다» 로 진단했다.
**agent 는 부르는 비용을 줄일 뿐 문턱을 좁히지 못한다.**

## 함께 고친 것

- [`Reference/claude_structure.md`](../../Reference/claude_structure.md)<!--r423836016114--> 에 frontmatter 필드 노후 배너를 붙였다 — 본문은 박제라 고치지 않았다.
- [`glossary.md`](../../glossary.md)<!--r181968203246--> §1 에 넷을 더했다 — `skills:` 미리 주입 · `omitClaudeMd` · 문맥 격리 · `doc-auditor`.
