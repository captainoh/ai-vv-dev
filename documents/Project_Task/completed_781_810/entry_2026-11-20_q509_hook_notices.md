---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t581227995877
---

# 798차 · 2026-11-20 — 다국어 지원의 hook 알림을 들였다 — hook 일곱을 표시 언어로 · 다시 찾는 알림은 언어와 무관한 표지로(`Q-509` 의 일부) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-3a)만 끝났다 · 칸은 남은 몫(2-4 · 2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | 없다 — 2-4 가 받을 결합 넷을 `Q-509` 칸에 적었다 |
| **경위** | [계획서](../../Works/multilingual_hook_notices/work_plan.md)<!--r942323487127-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_hook_notices/work_task.md)<!--r548190351560--> · [결과 보고](../../Works/multilingual_hook_notices/walkthrough.md)<!--r655397110772--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: hook 이 낸 알림을 다른 hook(또는 같은 hook)이 대본에서 «문장으로» 다시 찾고 있었다 — 알림을 표시 언어로 바꾸는 순간 그 판정이 조용히 꺼진다.

**답**: 다시 찾을 알림에는 사전 밖의 언어와 무관한 표지를 붙이고 그 표지로 찾는다는 규범을 설계에 세운 뒤, hook 일곱의 알림을 사전으로 옮겼다.
설계 [DD-RM-88]<!--r640568254027--> ~ [DD-RM-90]<!--r368846094551--> 를 받는 Feature `rule_monitoring/display_language` 의 Phase 3 다.

| 무엇 | 값 |
|---|---|
| 결정 | «권고대로 모두 가»(2-3 계획 물음 1 가) · «2-3a 지금 열기» · «2-3a 사슬 승인 · 괄호 고침 (권장)» |
| 사슬 | 설계 `033_hook_code` «남의 문자열 셋에 묶여 있다» 규범 한 단락 · `260_display_language` 표 한 행 |
| 표지 | `[H2:new_doc]` · `[H2:new_dir]` · `[H2:closing]` · `[H7:unfollowed_placement]` · `[H11:no_completion_entry]` — `hooks/harness.py` 한 자리 |
| Phase | [display_language Phase 3](../../Implementation/rule_monitoring/display_language/feature_task/phase_03.md)<!--r985654487840--> |
| 판 | 그대로(`v8.318`) — 규격 · 검사 판정 · 설정 열쇠를 고치지 않았다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 다시 찾는 표지 | hook 이 지난 알림을 대화 기록에서 찾을 때 쓰는, 언어와 무관한 꼬리표 |
| 대본(transcript) | 세션의 대화 기록 — hook 이 지난 알림을 찾으려고 다시 읽는다 |
