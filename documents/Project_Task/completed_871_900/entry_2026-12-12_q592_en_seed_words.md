---
type: completed_entry
updated: 2026-12-12
status: reviewed
tag: t917197921722
---

# 882차 · 2026-12-12 — 심는 도구가 진입 문서의 표 머리 · 절 이름을 문서 언어로 심고 Phase 색인이 표 머리를 문서 언어로 쓴다(`Q-592` 닫음) · 판 `v8.343`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [871~900차](../completed_871_900.md)<!--r363145219859--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-592` — 이 파일이 그 닻을 이었다(착수 때 계획서 1 절 제목으로 옮겨 두었던 닻) |
| **경위** | [계획서](../../Works/en_seed_words_q592/work_plan.md)<!--r661898296302--> · [진척](../../Works/en_seed_words_q592/work_task.md)<!--r956066003531-->(조정 기록) · [결과 보고](../../Works/en_seed_words_q592/walkthrough.md)<!--r309010869472--> · 코드 몫 [seed_tool Phase 22](../../Implementation/documentation_system/seed_tool/feature_task/phase_22.md)<!--r709391254878--> · [doc_rules Phase 218](../../Implementation/documentation_system/doc_rules/feature_task/phase_218.md)<!--r633680004502--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: en 으로 심은 project 의 진입 문서(`Project_Task.md` · `README.md` · `Traceability.md`)가 영어 머리 줄 아래에서 한국어 표 머리 여섯과 절 «판단» 으로 이어졌다.
880차가 생성기가 쓰는 축을 바꿨고, 심는 도구의 축이 남아 있었다.

**답**: 심는 도구가 그 낱말도 문서 언어로 심는다 — 설계 [DD-RM-91]<!--r358318052856--> 두 행을 고쳤다.

- 구조 낱말표에 표 머리 갈래 일곱(`queue_running` · `queue_planned` · `doc_map_find` · `doc_map_ssot` · `declaration_market` · `declaration_scenario` · `phase_index`)과 절 이름 `section.judgement` — 표 머리 행 «전체» · 절 이름은 번호 뒤 «전체» 가 맞을 때만 바꾼다.
- Phase 목록 표 머리는 심는 도구가 Feature 를 열 때 심고 Phase 색인 생성기가 글자 그대로 다시 찾아, 생성기도 문서 언어로 쓰고 두 꼴을 받게 했다(계획 물음 3).
- 심는 도구가 예정 표 머리를 한국어 글자로 다시 찾던 자리를 회귀 시험이 잡았다 — 두 꼴을 받게 고치고 설계에서 예정 표 머리를 «다시 찾는 표 머리» 행으로 옮겼다(계획 밖 · 설계 재수정).
- **사람의 원문**(조정자 전달): «Q-592 계획 승인 — 모두 권고대로» · «SDD 승인 · 낱말 권고대로» · «권고대로 승인» · «Q-592 SDD 재승인» · «Q-592 판 올림 (가)» · «Q-592 들이기 승인 — 1 · 2 · 3 권고대로» — 위임 없음.
- **사슬** — 설계 층 하나를 열었다(재수정 한 번). 요구 · 운용 · 시험 계획은 그대로다.

| 무엇 | 값 |
|---|---|
| 커밋 | `91e05f08`(계획) · `eaf040c3`(설계) · `c2a54385`(작업) · `9a7c75c9`(판) · `77a64e07`(닫기) · 들이기 커밋 |
| 판 | `v8.343` — `체계 §13.2` 의 «검사가 새로 울 수 있다» 가 «예» 다: 문서 언어가 한국어가 아닌 project 에서 Phase 색인 생성기를 다시 돌리기 전까지 `check_all` 5단계가 운다 · `STEP_SINCE` 는 고치지 않았다(`v8.341` 선례) · 사람의 원문 «Q-592 판 올림 (가)» · [변경로그](../../documentation_system/Changelog/change_log_2026-12-12_v8.343_seed_doc_language.md)<!--r437980295447--> |
| 검증 | 묶음 시험 113 passed · `test_tag_peek_plugin` 20 passed · 세 유형 en · ko 손 재현 — en 진입 문서의 한국어 표 머리 0 · Phase 목록 표 한 벌 · 한국어 씨앗은 바이트로 그대로([결과 보고](../../Works/en_seed_words_q592/walkthrough.md)<!--r309010869472--> 2 절) |
| 남은 것 | `gen_code_map_index` 의 표 머리 — 대기열 [Q-593](entry_2026-12-12_q593_en_code_map_heads.md)<!--r767495334769--> |
| 병렬 | 아니다 — 떼어 낸 작업 폴더의 가지 `aas-worker-20261212` 하나 |
