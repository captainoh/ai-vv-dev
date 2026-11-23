---
type: completed_entry
updated: 2026-11-23
status: reviewed
tag: t753184697201
---

# 805차 · 2026-11-23 — 다국어 지원을 닫았다 — 알림 · 변경 계약 · 표면 검토 기록이 문서 언어를 따른다(`Q-509` 닫음) · `v8.322`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-509` — 이 파일이 그 닻을 이었다 · 남은 것은 `Q-519`(답변 측정의 형식 규칙) · `Q-520`(PowerShell 주석 도움말) · `Q-521`(정의 밖 낱말)이 따로 받는다 |
| **경위** | [계획서](../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_notices_records/work_task.md)<!--r162253475435-->(최종 평가 목록) · [결과 보고](../../Works/multilingual_notices_records/walkthrough.md)<!--r306734893215--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 3-1 · 3-2 로 문서 쪽(검사 · 생성 · 심기)은 문서 언어를 따르게 됐지만, 알림은 한국어 구조 낱말을 박아 둔 채 나왔고, 변경 계약 공통 규칙은 한국어 글자로만 맞췄고, 표면 검토 기록은 실패 까닭을 한국어 글로만 남겨 그 글로 다시 읽었다.

**답**: 알림 사전 문장이 구조 낱말을 자리표시 `{@<중립 이름>}` 로 가리키고 꺼낼 때 그 루트의 문서 언어 낱말로 채운다 — 설계 [DD-RM-92](../../SDD/020_SDD_rule_monitoring/260_display_language.md)<!--r909297148740--> 을 `display_language` 가 받는다.
변경 계약 공통 규칙은 사전 이름으로 말하고 머리글 · 본문 구절을 문서 언어로도 맞춘다(설계 [DD-RM-05](../../SDD/020_SDD_rule_monitoring/040_relation.md)<!--r902514521578--> «공통 규칙의 언어» — «미정» 을 닫았다). 표면 검토 기록은 실패 · 건너뜀 행에 까닭 이름 `reason` 을 남긴다 — 설계 [DD-RM-93](../../SDD/020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> 을 `surface_checker` 가 받는다.
이로써 `Q-509` 묶음 1 ~ 3(범위 2-다)이 끝났다.

| 무엇 | 값 |
|---|---|
| 결정 | 조정자 위임 결정(사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)») — 계획 물음 1 ~ 5 · 7 · 8 가) · 6 나) · SDD 층 승인 · 작업 멈춤 승인(조건: 들이기 전 회귀 전체) · 규칙 열쇠 표 가) |
| Phase | [display_language Phase 7](../../Implementation/rule_monitoring/display_language/feature_task/phase_07.md)<!--r254641647471--> · [surface_checker Phase 241](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_241.md)<!--r693115955529--> · [relation_checkers Phase 238](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_238.md)<!--r318783254888--> · [doc_checker Phase 306](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_306.md)<!--r926427638440--> |
| 판 | `v8.322` — 이행 없음 · 규격 조각 문장은 그대로 |
| 남은 검사 | `W5` +1 · `W6` +2 — 3-1 들이기 때부터 있던 것 · `D13` · `D25` 는 0 으로 돌아왔다 |
| 사람의 최종 평가 | 묶음 3 의 최종 평가 목록은 네 진척(사슬 층 · 3-1 · 3-2 · 3-3)에 있다 — 조정자가 모아 사람에게 올린다 |

**최종 평가**(2026-11-23 사람): «최종 평가 통과» — 묶음 3(사슬 층 · 3-1 · 3-2 · 3-3)의 최종 평가 목록 전체 · 이로써 «Q-509 묶음 3 — 위임(사슬 승인 포함)» 의 일이 끝났다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구조 낱말 자리표시 | 알림 사전 문장 안의 `{@<중립 이름>}` — 꺼낼 때 문서 언어 낱말로 채운다 |
| 까닭 이름 | 표면 검토가 돌지 못한 까닭의 언어와 무관한 이름 — 기록을 다시 읽을 때 쓴다 |
| 본문 구절 맞춤 | 변경 계약 규칙이 문서 본문의 말(«현재 버그» 등)로 걸리는 것 |
