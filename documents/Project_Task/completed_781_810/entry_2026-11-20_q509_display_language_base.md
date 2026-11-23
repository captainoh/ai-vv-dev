---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t788740169311
---

# 793차 · 2026-11-20 — 다국어 지원의 표시 언어 바탕을 들였다 — 고르는 함수 · 알림 사전 틀 · 대조 시험 · 설정 열쇠(`Q-509` 의 일부) · `v8.317`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-1)만 끝났다 · 칸은 남은 몫(구현 묶음 2-2 ~ 2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | `Q-518` — 같은 들이기의 따로 된 커밋으로 등록했다 |
| **경위** | [계획서](../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_catalog_base/work_task.md)<!--r283719880560--> · [결과 보고](../../Works/multilingual_catalog_base/walkthrough.md)<!--r690325845710--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 설치 · hook · 검사 · 생성기 · 장부가 저마다 알림 언어를 고르면 한 장치에서 출력마다 언어가 갈린다 — 모두가 부를 바탕 하나를 먼저 세워야 했다.

**답**: 고르는 함수 하나와 언어별 알림 사전의 틀, 그 둘을 지키는 시험을 들였다 — 다른 출력 자리는 아직 옮기지 않았다.
설계 [DD-RM-88]<!--r640568254027--> ~ [DD-RM-90]<!--r368846094551--> 를 새 Feature `rule_monitoring/display_language` 가 받는다.

| 무엇 | 값 |
|---|---|
| 결정 | «가) 바탕만» · «새 display_language» · «Q-509 묶음 2-1 사슬 문서 세 곳 — 승인» |
| Phase | [display_language Phase 1](../../Implementation/rule_monitoring/display_language/feature_task/phase_01.md)<!--r858326147363--> · [doc_rules Phase 207](../../Implementation/documentation_system/doc_rules/feature_task/phase_207.md)<!--r175595447855--> |
| 판 | `v8.317` — 규격 표에 설정 열쇠 `display_language` · 이행 없음 |
| 남은 검사 | `검사 D13`(`SR-226`) · `D25`(`DD-TM-14`) 각 한 건 — 받는 구현이 구현 묶음 2-2 다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 표시 언어 | 알림 문장이 나오는 언어 — 문서 본문 언어와 따로 정한다 |
| 알림 사전 | 언어마다 한 벌인 JSON 파일 — 알림 이름으로 문장을 꺼낸다 |
| 이름 단언 | 시험이 문장 대신 알림 이름과 값으로 출력을 확인하는 것 |
