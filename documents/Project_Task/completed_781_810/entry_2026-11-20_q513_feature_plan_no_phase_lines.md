---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t182875816246
---

# 790차 · 2026-11-20 — Phase 를 닫을 때 Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다 — Phase 색인이 그 몫이다(`Q-513`) · `v8.316`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-513` — 이 파일이 그 닻을 이었다 |
| **새 칸** | 없다 — 결과 보고 «남은 것» 의 후보는 조정자 AI 세션이 묶어 올린다 |
| **경위** | [계획서](../../Works/feature_plan_phase_lines_q513/work_plan.md)<!--r618721517033--> · [진척](../../Works/feature_plan_phase_lines_q513/work_task.md)<!--r136178743921-->(조정 기록 · 최종 평가 목록) · [결과 보고](../../Works/feature_plan_phase_lines_q513/walkthrough.md)<!--r123849311354--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: Phase 를 닫을 때마다 Feature 계획서 변경이력에 Phase 링크 한 줄을 쓴다 — 같은 링크를 Phase 파일과 생성물 Phase 색인이 이미 갖는데, 그 줄을 계속 쓰나.

**답**: 모든 Feature 계획서에서 앞으로 쓰지 않는다 · 이미 있는 줄은 그대로 둔다.
[체계 §5.1]<!--r682374265893--> 셋째 대상 문단에 적었고, 결정은 [ADR-DS-0033](../../documentation_system/Decisions/ADR-DS-0033_feature_plan_no_phase_lines.md)<!--r683780466469--> 이 갖는다.
공통 계약 `phase-to-feature-plan` 의 링크 항목이 Phase 색인을 보게 했다 — 엔진은 그대로다.

| 무엇 | 값 |
|---|---|
| 결정 | 사람(조정자 전달) «Q-512 부터 Q-516 을 묶음으로 병렬 진행하고자 함.» · «둘 묶음 · Q-512 보류 (권장)» · «위임 · Q-513 방식만 사람 (권장)» · «가) 모든 계획서에서 안 씀 (권장)» — 그 밖은 조정자 결정(진척 «최종 평가 목록») |
| 사슬 | 설계 [DD-RM-05]<!--r442485736559--> 예 · 판정 문장 · 목록 한 줄 · 요구 · 시나리오 · 시험 계획 그대로 |
| Phase | `skills/doc_procedure` 277 · `rule_monitoring/relation_checkers` 237 · `documentation_system/doc_rules` 206 |
| 판 | `v8.316` — 따르는 쪽 이행 없음(옛 줄 그대로 · 새 Phase 부터 안 쓴다) |
| 병렬 | 2026-11-20 묶음 병렬의 한 가지(`aas-worker-20261120-i` · 묶음 B · 들이기 첫째) · 번호는 장부 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| Phase 줄 | Phase 를 닫을 때 계획서 변경이력에 쓰던 그 Phase 링크 한 줄 |
| Phase 색인 | `feature_task.md` — 생성기가 Phase 파일마다 한 행을 쓰는 목록 |
