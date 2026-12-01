---
type: feature_task
updated: 2026-12-01
status: draft
entrypoint: directory
tag: t736389957029
---
# 진척 — `tag-peek` 편집기 plugin

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](feature_plan.md)<!--r386593867271--> — 근거·판단은 그쪽 |
| **성격** | 누적 — 기존 줄은 고치지 않는다([WP-18]<!--r490051484420-->) |

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 1 | [tag-peek 을 형제 plugin `obsidian/tag-peek` 으로 들이고 배포 스크립트가 함께 놓는다 `Q-522` (2026-11-24)](feature_task/phase_01.md)<!--r755549945338--> | 🟢 |
| 2 | [Phase 02 ✅ — 배치 시간 판정은 회귀를 조각 나란히로 돌릴 때 건너뛴다 `Q-529` (2026-11-26)](feature_task/phase_02.md)<!--r607204821541--> | 🟢 |
| 3 | [Phase 03 ✅ — 배치 성능을 고정 합성 입력의 연산 횟수로 판정한다 `Q-539` (1) · `Q-535` (2026-12-01)](feature_task/phase_03.md)<!--r481152833638--> | 🟢 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — Phase 상태 칸 전용(생성기가 단다)

## 변경이력

- **2026-11-24** — 열었다 — Phase 목록은 `gen_work_task_index.py` 가 채운다(Claude Opus 5.5).
