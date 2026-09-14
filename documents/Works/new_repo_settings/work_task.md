---
type: work_task
updated: 2026-09-14
status: draft
tag: t669693405082
---

# 진척 — 새 장치·새 project 의 설정과 Tag

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 2 끝남 — **설계 층 검토에서 멈췄다** |
| **다음 작업** | 사람 검토 — `SDD` 세 곳 · §3.10 갈래 판단 |
| **차단 요소** | 설계 층 검토([doc-work §1.3]<!--r194771593753--> 의 층 검토 규율) |
| **계획** | [work_plan.md](work_plan.md)<!--r286114324414--> |

> **이 문서가 쓰는 기호**: 🟢 **끝남** · ⬜ **아직**

---

## Phase 0 — 착수 🟢 (2026-09-14)
- [x] `Works/new_repo_settings/` 3종 · `Project_Task` 진행 중 등록
- [x] `Q-253` 등록 — `--rename` 이 사람 칸을 지운다(Q-251 이 닫힌 뒤에도 그대로임을 확인)
- [x] `triangle_game` 에 `Q-27` 등록 — `.surface_check.json` 추적 해제

## Phase 1 — 설계 층 🟡 (2026-09-14 · 검토 대기)
- [x] `SDD` §3.11.2 — 시간 초과 «그 순간» 에 설정 열쇠 안내
- [x] `SDD` §3.11 — `--quiet` 요약에 `검사 D35` 한 줄
- [x] `SDD` §5.1·§5.2 — 설정·Tag 명령을 실행 순서 안으로
- [ ] §3.10 갈래 판단을 **사람에게** 받는다 — 본문은 아직 안 고쳤다

## Phase 2 — B1 🟢 (2026-09-14)
- [x] `seed_docs.py` 가 예시 닻을 옮기지 않는다(`drop_template_anchor`) · 시험 셋
- [x] 설계 층을 기다리는 동안 했다 — 그 판단에 매이지 않는 **구현 결함**이라서다
- [x] 시험 전수 1,659 통과

## Phase 3 — 도구 ⬜
- [ ] `check_surface.py` 시간 초과 안내 · `check_all.py` 요약 · 시험

## Phase 4 — skill·Guide ⬜
- [ ] `doc-seed` · `doc-migrate` · `doc-work` §1.7 · 사슬 skill 셋 · Guide 둘

## Phase 5 — 배포·재실험 ⬜
- [ ] 배포 · `pytest` · `check_all` · 빈 project 재실험

## Phase 6 — 마감 ⬜
- [ ] walkthrough · 차수 · 닻 승계 · 판 올림 판정 · 커밋

## 변경이력

- **2026-09-14** — Phase 0~2 · 설계 층 검토에서 멈췄다.

- **2026-09-14** — 신설.
