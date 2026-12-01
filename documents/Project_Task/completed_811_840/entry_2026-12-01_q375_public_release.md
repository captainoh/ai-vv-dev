---
type: completed_entry
updated: 2026-12-01
status: reviewed
tag: t943543687467
---

# 831차 · 2026-12-01 — 새 public 저장소 `ai-vv-dev` 를 공개했다 — 공개본 갱신 · 관문 고침 · Claude Code · Mac 회차(`Q-375` 닫음) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [811~840차](../completed_811_840.md)<!--r633520442928--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-375` — 이 파일이 그 닻을 이었다(계획서 9 절 제목에 있던 닻) |
| **경위** | [계획서](../../Works/public_release/work_plan.md)<!--r213213563302--> · [진척](../../Works/public_release/work_task.md)<!--r917204758454--> · [결과 보고](../../Works/public_release/walkthrough.md)<!--r380748053393--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 2026-10-30 비공개 사이트 게재 릴리스(`2fd13295` · `v8.274`)에 멈춘 공개본을 지금 작업 저장소까지 맞추고 공개 전환 판정까지 간다.

**답**: 공개했다 — 공개본 `main` `143d31b6` · tag `v8.329-4` · 영상 두 편과 함께(사람 «GitHub·영상 먼저» · «공개 함.»).
그 사이 보내기 다섯(`ebec08c3` · `972c521a` · `01e26ffa` · `a743262c` · `143d31b6`)과 tag 셋(`v8.329-2` ~ `-4`)을 냈다.
공개본 자체 관문은 정리가 만드는 알려진 차이 셋만 거르게 고쳤고, 1겹 검증은 받는 곳의 뺀 닻 목록을 시험에 넘긴다.
Claude Code 회차는 seed 골격의 자리표와 안내 빠짐을, Mac 회차는 설치기의 CLI 감지 · POSIX 점 이름 · 링크 경로의 `검사 W16` 을 짚었다 — 모두 공개 전에 고쳤다.
Mac 재측정의 시험 여섯(macOS 임시 폴더 링크)은 시험 쪽이라 시험을 고쳤고, 마지막 재측정에서 시험 실패는 0 이었다.

| 무엇 | 값 |
|---|---|
| 결정 | 사람 «Q-375 열기» · «작업 진행 전반 위임» · 범위 추가 승인들 · «고친 뒤 공개» · «GitHub·영상 먼저» — 사슬 승인 · push · tag 는 사람이 작업자 창에 직접 적었다 |
| Phase | [public_export Phase 16](../../Implementation/deploy/public_export/feature_task/phase_16.md)<!--r880631536050--> · [Phase 17](../../Implementation/deploy/public_export/feature_task/phase_17.md)<!--r859074257451--> · [seed_tool Phase 17](../../Implementation/documentation_system/seed_tool/feature_task/phase_17.md)<!--r134795173208--> · [asset_sync Phase 15](../../Implementation/deploy/asset_sync/feature_task/phase_15.md)<!--r819915079476--> · [doc_checker Phase 311](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_311.md)<!--r455465792467--> |
| 설계 | 배포 설계 140(14.5 · 14.7) · 030(«설치된 CLI 에만») · 도구 설계 160 · 문서체계 설계 031(DD-DS-13 한 행) |
| 판 | 그대로(`v8.329`) — 결함 고침과 시험만 바뀌었다 · 따르는 저장소 판 따라잡기는 해당 없음 |
| 남은 것 | 대기열 [Q-539](entry_2026-12-01_q539_export_gate_stability.md)<!--r418535474518-->(관문 속도 · 흔들림 · `Q-535` 를 받는다) · `Q-373` · 사이트의 운영 공개 범위(사이트 저장소로) · 출력 `--clean`(사람 승인 뒤) |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 공개본 | 정리한 이력째 내보낸 공개용 저장소 `ai-vv-dev` |
| 관문 | 공개본을 보내기 전에 도는 자동 검사 — 하나라도 실패하면 보내지 않는다 |
| 1겹 검증 | 받은 공개본을 그대로 깔고 검사 · 시험이 도는지 재는 일 |
