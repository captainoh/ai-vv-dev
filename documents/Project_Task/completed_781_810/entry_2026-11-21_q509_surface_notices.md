---
type: completed_entry
updated: 2026-11-21
status: reviewed
tag: t209932540207
---

# 800차 · 2026-11-21 — 다국어 지원의 표면 검사기 · 답변 측정 알림을 들였다 — 화면 알림을 표시 언어로 · 결합 셋을 언어와 무관한 표지로(`Q-509` 의 일부) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-4b)만 끝났다 · 칸은 남은 몫(2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | 없다 |
| **경위** | [계획서](../../Works/multilingual_surface_notices/work_plan.md)<!--r269014180164-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_surface_notices/work_task.md)<!--r430976543456--> · [결과 보고](../../Works/multilingual_surface_notices/walkthrough.md)<!--r588542967270--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 표면 검사기의 화면 줄을 다른 도구 둘(계측 · hook `H10`)이 «한국어 문장» 으로 다시 읽고 있었다 — 문장을 표시 언어로 옮기는 순간 회차 세기 · «지적 N» · 건너뛴 줄 거르기가 조용히 꺼진다.

**답**: 2-4a 가 설계에 넓힌 규범대로 회차 줄과 건너뛴 줄에 언어와 무관한 표지를 싣고, 읽는 쪽 셋을 표지로 바꾼 뒤 화면 알림을 사전으로 옮겼다.
설계 [DD-RM-88]<!--r640568254027--> ~ [DD-RM-90]<!--r368846094551--> 를 받는 Feature `rule_monitoring/display_language` 의 Phase 5 다.

| 무엇 | 값 |
|---|---|
| 결정 | «2-4 물음 1 가 (권장)» ~ «2-4 물음 4 가 (권장)» · «2-4b 열기» · «2-4b 물음 1 가» |
| 사슬 | 없음 — 2-4a 의 규범(설계 `260` «다시 찾는 표지» 행)을 따른다 |
| 표지 | `[check_surface:round doc= asked= findings=]` · `[check_surface:skip]` — `check_surface.py` 한 자리 |
| Phase | [display_language Phase 5](../../Implementation/rule_monitoring/display_language/feature_task/phase_05.md)<!--r599926595203--> |
| 판 | 그대로(`v8.319`) — 규격 · 검사 판정 · 설정 열쇠 · 기계용 출력 칸을 고치지 않았다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 회차 줄 | 표면 검사기가 문서 하나를 검토한 뒤 «물음 N · 지적 M» 을 알리는 요약 줄 |
| 다시 찾는 표지 | 다른 hook · 도구가 지난 출력을 찾을 때 쓰는, 언어와 무관한 꼬리표 |
