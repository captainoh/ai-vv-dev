---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t504319277634
---

# 799차 · 2026-11-20 — 다국어 지원의 검사 지적을 들였다 — 지적이 알림 이름을 갖고 판 거름 줄이 표지를 싣는다(`Q-509` 의 일부) · 판 `v8.319`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-4a)만 끝났다 · 칸은 남은 몫(2-4b · 2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | [Q-519](entry_2026-11-23_q519_answer_marker_language.md)<!--r765510127250--> — 답변 측정의 형식 규칙을 표시 언어마다(사슬부터) |
| **경위** | [계획서](../../Works/multilingual_checker_notices/work_plan.md)<!--r797597550677-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_checker_notices/work_task.md)<!--r762181817955--> · [결과 보고](../../Works/multilingual_checker_notices/walkthrough.md)<!--r776116874121--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 영어 저장소에서 hook 은 영어로 말하는데 그 아래 검사 지적 본문은 한국어였다 — 그리고 `check_all` 은 `check_docs` 의 판 거름 줄을 «한국어 문장» 으로 찾고 있어, 그 줄을 옮기는 순간 거른 지적이 요약에서 빠질 자리였다.

**답**: 다시 찾는 표지의 규범을 hook 사이에서 도구 사이로 넓힌 뒤, `check_docs` 의 지적을 알림 이름으로 옮기고 판 거름 줄에 언어와 무관한 표지를 실었다.
설계 [DD-RM-88]<!--r640568254027--> ~ [DD-RM-90]<!--r368846094551--> 를 받는 Feature `rule_monitoring/display_language` 의 Phase 4 다.

| 무엇 | 값 |
|---|---|
| 결정 | «2-4 물음 1 가 (권장)» ~ «2-4 물음 4 가 (권장)» · «2-4a 지금 열기» · «2-4a SDD 260 승인 (권장)» · «2-4a 들이기 1 가 (권장)» · «2-4a 들이기 2 가 (권장)» |
| 사슬 | 설계 `260_display_language` 표 «다시 찾는 표지» 한 행 |
| 표지 | `[check_docs:held count= have= early=]` — `check_docs.HELD_TAG` 한 자리 · `check_all.HELD_LINE` 이 읽는다 |
| Phase | [display_language Phase 4](../../Implementation/rule_monitoring/display_language/feature_task/phase_04.md)<!--r754608584254--> |
| 판 | `v8.319` — 기계용 출력의 지적에 `name` 칸 · `검사 D3` 이 `finding("코드.갈래"` 도 훑는다 · 이행 없음 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 알림 이름 | 문장 대신 쓰는, 언어와 무관한 열쇠 — 사전이 언어마다 문장을 갖는다 |
| 판 거름 | 저장소가 아직 따라오지 않은 판의 검사가 낸 지적을 따로 거르는 일 |
