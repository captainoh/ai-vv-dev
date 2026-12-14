---
type: work_plan
updated: 2026-12-15
status: draft
---

# 흡수된 module(subtree)을 독립 루트로 보는 검사 · hook 맞추기 `Q-613` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-613` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절로 옮겼다 · 행 전문은 커밋 `92f26abe1` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 착수 — 계획 내용은 다음 커밋에서 채운다 |
| **변경 대상** | 계획 단계 — `documents/Works/subtree_root_checks_q613/work_plan.md` · `documents/Works/subtree_root_checks_q613/work_task.md` · `documents/Works/subtree_root_checks_q613/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-613` 행 지움) · 작업 단계는 다음 커밋에서 |
| **진척** | [work_task.md](work_task.md) · 결과는 [walkthrough](walkthrough.md) |
| **작성** | 2026-12-15 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나 [Q-613]<!--t665108432086-->

흡수된 module(subtree)의 `documents/` 를 저마다 독립 루트로 읽는 검사(`검사 W16`)와 hook(`hook H11`)을,
«흡수 상태에서는 top 만 쓴다» · «둘이면 top 이 정본» 규칙([체계 §2.3]<!--r639647583761-->)과 맞춘다.
흡수된 채로 연 작업을 규칙대로 상위에 등록 · 등재해도 subtree 에서 거짓 지적이 나지 않게 한다.

## 변경이력

- **2026-12-15** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| subtree | 다른 저장소를 통째로 한 폴더로 흡수한 것 — 그 폴더에도 `documents/` 가 있다 |
| 독립 루트 | 검사 · hook 이 «이 `documents/` 가 한 저장소다» 로 보고 그 안의 `Project_Task` 만 읽는 자리 |
