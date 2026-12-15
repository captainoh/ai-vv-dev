---
type: work_plan
updated: 2026-12-16
status: draft
---

# 닫기 커밋의 생성기 빈틈 — 밀린 링크 열쇠 · 닻을 막는 법 `Q-614` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-614` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절로 옮겼다 · 행 전문은 커밋 `6fe4f45cf` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 착수 — 계획 내용은 다음 커밋에서 채운다 |
| **변경 대상** | 계획 단계 — `documents/Works/closing_generator_gap_q614/work_plan.md` · `documents/Works/closing_generator_gap_q614/work_task.md` · `documents/Works/closing_generator_gap_q614/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-614` 행 지움) · 작업 단계는 다음 커밋에서 |
| **진척** | [work_task.md](work_task.md) · 결과는 [walkthrough](walkthrough.md) |
| **작성** | 2026-12-16 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나 [Q-614]<!--t163678126130-->

닫기 커밋이 Tag 생성기(`gen_tags --plant-anchors` · `--convert-links`)를 빠뜨려 링크 열쇠 · 닻이 밀리는 빈틈을 막는다.
밀린 몫이 남으면 뒤에 저장소 전체로 생성기를 돌리는 작업마다 계획 밖 파일이 섞인다.
밀린 몫을 언제 · 누가 걷고, 닫기 절차나 검사가 앞으로 막을지 정한다.

## 변경이력

- **2026-12-16** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 링크 열쇠 | 링크 뒤에 붙는 숨은 번호(`<!--r…-->`) — 파일이 옮겨져도 링크를 잇게 한다 |
| 닻 | 문서 · 절에 심는 숨은 번호(`<!--t…-->` · `tag:`) — 열쇠가 가리키는 자리 |
| 밀린 몫 | 생성기를 돌리면 바뀔 파일이 커밋되지 않고 남은 것 |
