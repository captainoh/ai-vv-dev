---
type: completed_entry
updated: 2026-09-26
status: reviewed
tag: t603105964762
---

# 573차 · 2026-09-26 — Codex 가 작업공간의 저장소 폴더에서도 작업 원칙 전문을 받게 했다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [571~600차](../completed_571_600.md)<!--r353869571629--> — 색인은 그 문서가 갖는다 |
| **경위** | [profile_bootstrap Phase 13](../../Implementation/deploy/profile_bootstrap/feature_task/phase_13.md)<!--r532128199089--> 실측 → [Phase 14](../../Implementation/deploy/profile_bootstrap/feature_task/phase_14.md)<!--r897235524806--> 요구·설계 → [Phase 15](../../Implementation/deploy/profile_bootstrap/feature_task/phase_15.md)<!--r336902614866--> 구현 — 판단과 교훈은 그쪽이 갖는다 |
| **대기열** | `Q-263` — 그 닻을 이 파일이 승계했다 |
| **넘긴 것** | `triangle_game` 저장소 루트 `AGENTS.md` 의 정리 — **`triangle_game` 의 Q-229** 가 갖는다 |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

## 무엇을 했나

**Codex 는 저장소 폴더에서 연 세션이 작업공간 루트를 읽지 않았다** — 루트 표지가 `.git` 이다(실측).
그래서 작업 원칙을 **저장소마다 `AGENTS.md`** 에 넣고, 그 파일은 **git 에서 뺐다**(장치에만 둔다).

| 층 | 무엇 |
|---|---|
| 실측 | 루트 표지 · 합산 상한(32,768) · 밖 저장소 부작용 — [Codex 루트 표지와 상한](../../Analysis/codex_agents_md_discovery.md)<!--r270762799194--> |
| 요구 | [SR-128]<!--r202652121437--> 전문이 닿는다 · [SR-129]<!--r736723529876--> 저장소 지시를 밀어내지 않는다 |
| 설계 | `SDD_deploy` §13.3.1 · 결정은 [ADR-0040](../../Decisions/0040_codex_principles_per_repo_local.md)<!--r495858475957-->(안 A · 장치에만 — 사용자) |
| 구현 | 적용기 3단계 · `-Validate` · 단위 시험 · `IT-33` |
| 적용 | 여섯 저장소 — Codex 세션 기록에 원칙이 끝까지 실렸다. `triangle_game` 은 추적 파일이라 빠졌다 |
| 판 | 올리지 않았다 — 네 갈래 모두 아니오 |
