---
type: work_plan
updated: 2026-12-17
status: draft
tag: t972486778473
---

# 흡수 module 문서가 module 밖 `.md` 를 가리킬 때 push-back 뒤 검사 E3 를 밖 캐시로 가른다 `Q-624` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-624` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 행 전문은 커밋 `86576e125` 의 `documents/Project_Task.md` 60행이 갖는다 |
| **이 걸음** | 계획 — 다음 멈춤 «Q-624 계획 승인» |
| **승인** | (기다림) |
| **변경 대상** | 계획 단계 — `documents/Works/module_external_link_q624/work_plan.md` · `documents/Works/module_external_link_q624/work_task.md` · `documents/Works/module_external_link_q624/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-624` 행 지움)<br>작업 단계 · 닫기 — 계획 단계에서 채운다 |
| **진척** | [work_task.md](work_task.md)<!--r121594131468--> · 결과는 [walkthrough](walkthrough.md)<!--r360157414742--> |
| **작성** | 2026-12-17 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-624` — 무엇을 바라나 [Q-624]<!--t955407937162-->

손으로 쓴 흡수 module 문서가 module 밖 `.md` 를 가리킬 때의 규칙을 정한다.
Top 저장소 안에서는 그 링크가 열리지만, module 을 원래 저장소로 push-back 하면 그 경로에 파일이 없어 검사 E3(깨진 상대 링크)가 오류를 낸다.

사람이 고른 방안은 (ㄷ)이다(2026-12-17 «Q-624 (ㄷ) 열기»).
Top 에서는 링크를 그대로 둔다.
push-back 뒤 단독 저장소에서 그 경로에 파일이 없을 때, 링크의 숨은 열쇠가 밖 캐시(`Tag_external.md`)에서 «다른 저장소» 로 풀리면 E3 는 오류 대신 알림 한 줄을 낸다.
캐시 파일이 없으면 «판정 보류 N 건» 한 줄 · 열쇠가 어느 층에서도 안 풀리면 종전대로 E3 오류다.

방안의 세부 · 사슬 판정 · 판 판정은 계획 단계에서 이 문서에 채운다.

## 변경이력

- **2026-12-17** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| push-back | 흡수한 module 의 변경을 원래 저장소로 되돌려 보내는 것 |
| 밖 캐시(`Tag_external.md`) | 다른 저장소의 숨은 번호가 어느 저장소 · 어느 절인지 적어 둔 사본 |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄과 작업 문서 첫 꼴만 먼저 원래 작업 폴더에 넣는 걸음 |
