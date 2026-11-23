---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t165939932886
---

# 797차 · 2026-11-20 — 다국어 지원의 도구 화면 알림을 들였다 — 장부 · 생성기 · 관계 도구 · 그 밖 도구 · `split_verify`(`Q-509` 의 일부) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-3b)만 끝났다 · 칸은 남은 몫(2-3a · 2-4 · 2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | 없다 — 2-4 가 받을 결합 둘(`check_all` 의 «[판 거름]» 줄 · 계측 도구의 표면 검토 출력)을 `Q-509` 칸에 적었다 |
| **경위** | [계획서](../../Works/multilingual_tool_notices/work_plan.md)<!--r920518014889-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_tool_notices/work_task.md)<!--r266612812373--> · [결과 보고](../../Works/multilingual_tool_notices/walkthrough.md)<!--r276915383342--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: project 안에서 도는 번호 장부 · 생성기 · 신선도 · 변경 계약 · `check_all` · 그 밖 도구가 화면에 내는 알림을, 그 저장소가 고른 표시 언어로 내야 했다.

**답**: 도구마다 `main` 에서 표시 언어를 한 번 고르고(`bind`), 출력하는 자리는 사전 이름으로 문장을 꺼낸다(`t`) — 고르는 함수는 `resolve` 하나 그대로다.
설계 [DD-RM-88]<!--r640568254027--> ~ [DD-RM-90]<!--r368846094551--> 를 받는 Feature `rule_monitoring/display_language` 의 Phase 2 다.

| 무엇 | 값 |
|---|---|
| 결정 | «권고대로 모두 가»(2-3 계획 물음 여섯) · «split_verify — 나) find_engine» |
| 옮긴 것 | 사전 이름 723 — ko 문장 글자 그대로 · en 도 이 묶음 |
| 고친 결합 | `seed_docs` 가 `gen_tags --next-queue` 의 문장을 글자로 읽던 것 → 같은 사전 이름에서 지은 꼴로 |
| Phase | [display_language Phase 2](../../Implementation/rule_monitoring/display_language/feature_task/phase_02.md)<!--r604427510043--> |
| 판 | 그대로(`v8.318`) — 규격 · 검사 판정 · 설정 열쇠를 고치지 않았다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 화면 알림 | 도구가 화면이나 표준 오류로 내는 문장 — 문서에 쓰는 내용과 다르다 |
| `bind` · `t` | 도구가 표시 언어를 한 번 고르고(`bind`), 이름으로 문장을 꺼내는(`t`) 두 함수 |
| 좁은 예외 | 규범을 지키지 않는 부분을 몇 줄로 한정하고 늘리지 않는 것 |
