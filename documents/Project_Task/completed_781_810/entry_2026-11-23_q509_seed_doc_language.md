---
type: completed_entry
updated: 2026-11-23
status: reviewed
tag: t529163668866
---

# 804차 · 2026-11-23 — 다국어 지원의 심기 — seed 와 skill 이 문서 언어의 구조 낱말을 쓴다(`Q-509` 의 일부) · `v8.321`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 3-2)만 끝났다 · 칸은 남은 몫(구현 묶음 3-3)으로 갱신했다 · 새 칸 [Q-521](entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> 을 세웠다 |
| **경위** | [계획서](../../Works/multilingual_seed_language/work_plan.md)<!--r738344412240-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_seed_language/work_task.md)<!--r888940535202-->(최종 평가 목록) · [결과 보고](../../Works/multilingual_seed_language/walkthrough.md)<!--r257388897872--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 3-1 로 검사기와 생성기는 문서 언어의 구조 낱말을 «받게» 됐지만, seed 는 여전히 한국어 구조 낱말로 심었고 생성기 · 장부도 한국어 낱말을 «썼다».

**답**: seed 가 심을 블록을 고친 «뒤» 마지막 걸음으로 구역 제목 · 머리글 열쇠를 문서 언어 표의 낱말로 바꾼다 — 설계 [DD-DS-30](../../SDD/040_SDD_documentation_system/031_seed.md)<!--r700056190012--> 을 `seed_tool` 이 받는다.
표에 그 언어가 없으면 한국어로 심고 한 줄 알린다. 생성기 다섯이 쓰는 구조 낱말과 장부가 읽는 계획서 머리글 행 넷도 같은 표를 따른다 — `doc_language` 가 없거나 `ko` 인 루트는 결과가 바이트 그대로다.

| 무엇 | 값 |
|---|---|
| 결정 | 조정자 위임 결정(사람 «Q-509 묶음 3 — 위임(사슬 승인 포함)») — 계획 물음 넷 «가)» · 작업 멈춤 승인 · 늦게 더한 «변경 대상» 행 받음 · 장부 설계 238행 안 고침 |
| Phase | [seed_tool Phase 15](../../Implementation/documentation_system/seed_tool/feature_task/phase_15.md)<!--r548476110429--> · [doc_procedure Phase 278](../../Implementation/skills/doc_procedure/feature_task/phase_278.md)<!--r843690894960--> · [doc_rules Phase 209](../../Implementation/documentation_system/doc_rules/feature_task/phase_209.md)<!--r288102977509--> |
| 판 | `v8.321` — 본문 언어 표 · 용어집 문장 · 이행 없음 |
| 남은 검사 | `검사 D13`(`SR-229`) · `D25`(`DD-RM-92` · `93`) — 받는 구현이 구현 묶음 3-3 이다 · `W5` +1 · `W6` +2 — 3-1 들이기 때부터 있던 것 |
| 남은 몫 | 정의 밖 낱말(`제외` 칸 값 넷 · 운용 시나리오 줄머리 라벨 다섯) — [Q-521](entry_2026-11-23_q521_out_of_definition_words.md)<!--r891109666103--> · 구현 묶음 3-3 — `Q-509` 칸 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 마지막 걸음 | seed 가 심을 블록을 다 고친 뒤 구조 낱말만 한 번에 문서 언어로 바꾸는 단계 |
| 바이트 그대로 | 한국어 루트에서 생성물이 글자 하나 다르지 않다는 뜻 |
| 정의 밖 낱말 | 구조 낱말 정의에 들지 않는데 검사가 낱말 그대로 찾는 말 — `제외` 칸 값 · 시나리오 줄머리 라벨 |
