---
type: work_task
updated: 2026-09-14
status: closed
tag: t669693405082
---

# 진척 — 새 장치·새 project 의 설정과 Tag

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 🟢 **마감** — Phase 6 까지 |
| **다음 작업** | 없다 — `Q-250` 을 닫았다 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r286114324414--> |

> **이 문서가 쓰는 기호**: 🟢 **끝남** · ⬜ **아직**

---

## Phase 0 — 착수 🟢 (2026-09-14)
- [x] `Works/new_repo_settings/` 3종 · `Project_Task` 진행 중 등록
- [x] `Q-253` 등록 — `--rename` 이 사람 칸을 지운다(Q-251 이 닫힌 뒤에도 그대로임을 확인)
- [x] `triangle_game` 에 `Q-27` 등록 — `.surface_check.json` 추적 해제

## Phase 1 — 설계 층 🟢 (2026-09-14 · 검토 받음)
- [x] `SDD` §3.11.2 — 시간 초과 «그 순간» 에 설정 열쇠 안내
- [x] `SDD` §3.11 — `--quiet` 요약에 `검사 D35` 한 줄
- [x] `SDD` §5.1·§5.2 — 설정·Tag 명령을 실행 순서 안으로
- [x] §3.10 갈래 판단을 **사람에게** 받았다 — 규칙 파일은 도구가 심고 기준선 둘·`CHANGELOG.md` 는 뺐다
- [x] 검토 중 나온 «저장소별 분기» 안을 재서 **모양으로 가른다** 로 §3.11 에 더했다

## Phase 2 — B1 🟢 (2026-09-14)
- [x] `seed_docs.py` 가 예시 닻을 옮기지 않는다(`drop_template_anchor`) · 시험 셋
- [x] 설계 층을 기다리는 동안 했다 — 그 판단에 매이지 않는 **구현 결함**이라서다
- [x] 시험 전수 1,659 통과

## Phase 3 — 도구 🟢 (2026-09-14)
- [x] `seed_docs.py` 규칙 파일 빈 껍데기 · `check_all.py` 4단계 모양 · 요약 `검사 D35` · `check_surface.py` 안내 · `gen_changelog_index.discover()`
- [x] 시험 열셋을 먼저 써 실패를 보고 고쳤다

## Phase 4 — skill·Guide 🟢 (2026-09-14)
- [x] `doc-seed` §4·§5 · `doc-migrate` §2·§5 · `doc-work` §1.7 · `doc-ocd`·`doc-syrs`·`doc-sdd` · Guide 둘

## Phase 5 — 배포·재실험 🟢 (2026-09-14)
- [x] `install.ps1` 재배포 · 복사 배포 시험 통과
- [x] 빈 project 재실험 — 설정 넷 · `Tag.md` · 닻 5 모두 다름 · 요약 `검사 D35` 줄 확인
- [x] 남은 경고 셋은 seed 본보기 문장 몫 → `Q-254`

## Phase 6 — 마감 🟢 (2026-09-14)
- [x] walkthrough · 520차 완료 항목(`Q-250` 닻 승계) · 판 올림 판정(안 올린다)
- [x] **조율형으로 바로잡았다** — Feature Phase 넷 · 조율표 · 양쪽 링크(원인은 [walkthrough](walkthrough.md)<!--r923299276981--> §3.6)

## 변경이력

- **2026-09-14** — Phase 3~6 · 마감.

- **2026-09-14** — Phase 0~2 · 설계 층 검토에서 멈췄다.

- **2026-09-14** — 신설.
