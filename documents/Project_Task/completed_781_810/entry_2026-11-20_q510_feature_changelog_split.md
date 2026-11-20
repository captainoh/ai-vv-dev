---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t181964704596
---

# 787차 · 2026-11-20 — 문턱을 넘은 Feature 계획서의 변경이력을 같은 폴더 `CHANGELOG.md` 로 뗐다 — `doc_checker` 계획서가 첫 대상(`Q-510`) · `v8.315`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-510` — 이 파일이 그 닻을 이었다 |
| **새 칸** | 없다 — 결과 보고 «남은 것» 의 후보는 조정자 AI 세션이 묶어 올린다 |
| **경위** | [계획서](../../Works/feature_plan_changelog_q510/work_plan.md)<!--r940224524584--> · [진척](../../Works/feature_plan_changelog_q510/work_task.md)<!--r969690755984-->(조정 기록 · 최종 평가 목록) · [결과 보고](../../Works/feature_plan_changelog_q510/walkthrough.md)<!--r198389385008--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: `doc_checker` 의 Feature 계획서가 `검사 D69` 문턱을 넘었는데(134,399 B) 몸집이 누적 변경이력이다 — Feature 계획서의 변경이력을 어디에 두나.

**답**: 문턱을 넘은 계획서만 변경이력 구역을 같은 폴더 `CHANGELOG.md` 로 통째로 옮긴다(«분리만»).
[체계 §5.1]<!--r682374265893--> «변경이력 분리» 예외에 셋째 대상으로 적었고, 결정은 [ADR-DS-0032](../../documentation_system/Decisions/ADR-DS-0032_feature_changelog_split.md)<!--r478453053325--> 가 갖는다.
변경 계약이 짝 파일도 보도록 엔진의 `from_trigger` 가 `has` 와 함께면 목록을 받게 했다.
`doc_checker` 계획서는 40,014 B 가 되었다.

| 무엇 | 값 |
|---|---|
| 결정 | 사람(조정자 전달) «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.» · «두 묶음 병렬 (권장)» · «위임 · Q-510 방식만 사람 (권장)» · «가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)» · «겹침 허용 · 함께 (권장)» — 그 밖은 조정자 결정(진척 «최종 평가 목록») |
| 사슬 | 설계 [DD-RM-05]<!--r442485736559--> 에 불릿 하나(계약 `from_trigger` 목록) · 요구 · 시나리오 · 시험 계획 그대로 |
| Phase | `rule_monitoring/doc_checker` 303 · `rule_monitoring/relation_checkers` 236 · `documentation_system/doc_rules` 205 · `skills/doc_procedure` 275 |
| 판 | `v8.315` — 따르는 쪽 이행 없음(문턱을 넘은 Feature 계획서가 없다) |
| 병렬 | 2026-11-20 묶음 병렬의 한 가지(`aas-worker-20261120-f` · 들이기 첫째) · 번호는 장부 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 분리만 | 변경이력을 옆 파일 하나로만 떼는 꼴 — 로그 여럿으로 쪼개지 않는다 |
| 짝 파일 | 계획서와 같은 폴더에 두는 변경이력 파일 — `CHANGELOG.md` |
