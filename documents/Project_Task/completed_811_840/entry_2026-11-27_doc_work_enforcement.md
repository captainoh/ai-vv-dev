---
type: completed_entry
updated: 2026-11-27
status: reviewed
tag: t324067026997
---

# 827차 · 2026-11-27 — `doc-work` 를 밟게 하는 장치 셋 — 지시서 칸 고정 · 검사 W16 · hook H13 · 판 `v8.329`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [811~840차](../completed_811_840.md)<!--r633520442928--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없음 — 대기열 칸 없이 사람의 직접 요청에서 연 일이다 |
| **경위** | [계획서](../../Works/doc_work_enforcement/work_plan.md)<!--r735948563192--> · [진척](../../Works/doc_work_enforcement/work_task.md)<!--r891466086791-->(조정 기록) · [결과 보고](../../Works/doc_work_enforcement/walkthrough.md)<!--r292268971696--> · [doc_procedure Phase 304](../../Implementation/skills/doc_procedure/feature_task/phase_304.md)<!--r705023422122--> · [doc_checker Phase 309](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_309.md)<!--r958683181916--> · [hooks Phase 174](../../Implementation/rule_monitoring/hooks/feature_task/phase_174.md)<!--r160057060077--> · [doc_rules Phase 212](../../Implementation/documentation_system/doc_rules/feature_task/phase_212.md)<!--r233554594436--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 작업자 AI 세션이 `doc-work` 의 시작 · 종료 절차를 빠뜨린다 — 같은 날 Phase 302 는 «진행 중» 줄 없이 열고 닫혔고, Phase 303 은 절차를 부르지 않고 열렸다.

**답**: 세 겹으로 막는다(사람 «A + B′ + C′ 열기» · 층마다 승인 · «들이기 진행»).

- **A** — 설계 [DD-SK-03]<!--r486446433449--> 지시서 «범위» 칸에 `doc-work` 줄을 늘 넣는다 · `doc-coordinate` · 교대 지시문.
- **B′** — `검사 W16`([SR-247]<!--r139490310639--> · [DD-RM-14]<!--r566646774720-->): 이번 변경(기준 가지와의 `merge-base` 뒤)에서 연 단위가 «진행 중» 에 없으면 경고.
- **C′** — `hook H13`([SR-248]<!--r695011476019--> · [DD-RM-95]<!--r232346746849-->): 작업 단위를 열고 `doc-work` 를 안 부르면 `Stop` 에서 되짚는다.

| 무엇 | 값 |
|---|---|
| 판 | `v8.329` — 검사가 새로 운다 · 이행 없음 |
| 함께 | 대기열 [Q-530](entry_2026-11-27_h7_loader_ratchet_bundle.md)<!--r384428585712--> 등록(`H7` 이 문서로 세는 결함) · `Tag.md` `Q-529` 행 바로잡기(822차 누락) |
| 남은 것 | 옛 열린 단위 정리 — [결과 보고](../../Works/doc_work_enforcement/walkthrough.md)<!--r292268971696--> 3 절의 후보 |
