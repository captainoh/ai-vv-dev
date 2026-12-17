---
type: work_plan
updated: 2026-12-17
status: draft
tag: t362650287451
---

# 시각에 기대는 시험 하나를 시각과 무관하게 고친다 `Q-626` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-626` — 착수 때 «예정» 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 행 전문은 커밋 `86576e125` 의 `documents/Project_Task.md` 62행이 갖는다 |
| **이 걸음** | 계획 — 다음 멈춤 «Q-626 계획 승인» |
| **승인** | (기다림) |
| **변경 대상** | 계획 단계 — `documents/Works/time_free_quota_test_q626/work_plan.md` · `documents/Works/time_free_quota_test_q626/work_task.md` · `documents/Works/time_free_quota_test_q626/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · «예정» 의 `Q-626` 행 지움)<br>작업 단계 · 닫기 — 계획 단계에서 채운다 |
| **진척** | [work_task.md](work_task.md)<!--r608103868805--> · 결과는 [walkthrough](walkthrough.md)<!--r623313333542--> |
| **작성** | 2026-12-17 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-626` — 무엇을 바라나 [Q-626]<!--t357195324575-->

`tests/test_check_surface.py` 의 시험 `TestClassify::test_zero_left_is_exhausted_until_the_later_reset` 이 늘 실패한다.
본보기 출력 `USAGE_OUT` 의 초기화 시각 «2026-12-16T23:03:08Z» 를 기대값에도 박아 두고, 비교 기준으로는 실제 지금 시각을 쓰기 때문이다.
그 시각이 지난 뒤로는 남은 시간이 0 이하가 되어 기본 쉼(`QUOTA_DEFAULT` 900초)으로 떨어지고, 기대값은 음수가 된다(2026-12-17 실측 «900 != -15844»).

사람이 고른 방안은 (가)다(2026-12-17 «Q-626 (가) 병렬 열기»).
시험 안에서 `now` 를 박은 시각보다 앞의 고정 시각으로 넣어 준다.
코드(`classify_quota`)는 이미 `now=` 를 받으므로 고치지 않는다 — 시험만 고친다.

방안의 세부 · 같은 꼴의 시험 · 사슬 판정 · 판 판정은 계획 단계에서 이 문서에 채운다.

## 변경이력

- **2026-12-17** — 신설(착수 · Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 본보기 출력(`USAGE_OUT`) | 실제 사용량 명령 대신 시험이 쓰는 가짜 출력 글 |
| 초기화 시각 | 검토자 몫이 다시 차는 시각 |
| 착수 들이기 | 함께 연 묶음이 «진행 중» 한 줄과 작업 문서 첫 꼴만 먼저 원래 작업 폴더에 넣는 걸음 |
