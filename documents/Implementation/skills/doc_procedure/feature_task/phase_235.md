---
type: phase
updated: 2026-10-31
status: draft
tag: t779131523918
---

## Phase 235 — `doc-coordinate` 가 AI 세션 무리 교대를 받게 한다 (2026-10-31)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [234](phase_234.md)<!--r874863390513--> · 설계 [DD-SK-08]<!--r908112173309--> |
| **경위** | 조율형 몫 B — [session_group_handover 계획서](../../../../Works/session_group_handover/work_plan.md)<!--r480946101903--> · 조정 기록은 그쪽 진척서가 갖는다 |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` 설명 · §0 · §8 · «그 순간에 안 떠오르는 것» · 새 `skills/doc-coordinate/references/handover.md` · `skills/doc-work/SKILL.md` §1.8 · 호출 지도 |
| **상태** | 진행 중 — 사슬 층(운용 · 요구 판정 · 설계)은 조율형 몫 A 가 갖는다 · 완료 기록은 그쪽 마감 |

---

### 차례

- [x] 1 `doc-coordinate` 설명 · «언제 부르나» 표 — 사용 시점에 «AI 세션 무리를 바꿀 때»
- [x] 2 [doc-coordinate §8]<!--r336331615723--> — «AI 세션 무리 교대» 로 다시 쓴다(차례 다섯 · 신호 · 행동 직전 재조회 · 작업 폴더 기준 목록) · 정본은 설계 [DD-SK-08]<!--r908112173309--> 이고 skill 은 차례와 함정만
- [x] 3 `doc-coordinate` «그 순간에 안 떠오르는 것» — 2026-10-31 실례 둘(저장소 안 옮겨 감의 재발 · 셸이 `rev:path` 인자를 바꿈)
- [x] 4 새 `references/handover.md` — 시작 지시문 꼴 · 한 화면 요약 꼴 · 점검표 셋(물러나는 조정자 AI 세션 · 새 조정자 AI 세션 · 사람)
- [x] 5 `doc-work §1.8` — 교대 전 상태 질의에 답하는 작업자 AI 세션 쪽 몫
- [x] 6 호출 지도 — «문서를 쓴다» 표에 «AI 세션 무리를 바꾼다» 한 행

### 되돌리기

- 그 커밋을 되돌린다.

> **이 문서가 쓰는 기호**: 체크 칸 `[ ]` 는 **아직** · `[x]` 는 **끝남**
