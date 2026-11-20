---
type: phase
updated: 2026-11-20
status: closed
tag: t928746868165
---

## Phase 22 — 응답 언어 줄을 «사용자의 언어로» 로 바꾼다 `Q-509` 묶음 1 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r580529733832--> · 앞 Phase [21](phase_21.md)<!--r770316488460--> · 조율 [묶음 계획서](../../../../Works/multilingual_pre_public/work_plan.md)<!--r348510132018--> |
| **대기열** | `Q-509 의 일부` |
| **설계** | 없음 — 지침 문장만 바꾼다 · 사슬 문서에 응답 언어를 정한 항목이 없다 |
| **변경 대상** | `directives/common.md`(9행) · `profiles/claude/output-styles/readable-explanatory.md`(8행) |
| **상태** | 닫았다(2026-11-20) — 완료 789차 · 판 그대로(`v8.315`) · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_pre_public/work_plan.md)<!--r348510132018--> «결정» 표와 [진척](../../../../Works/multilingual_pre_public/work_task.md)<!--r113676979125--> 이 갖는다.

### 1. 무엇을 하나

- 공통 지침 «한국어로 응답한다.» 와 출력 스타일 «한국어로 답한다.» 를 «사용자의 언어로» 로 바꾼다 — 사람 «권고 가를 수용»(「한국어로」를 부록 A 에 남기지 않는다).
- 출력 스타일의 나머지 한국어 형식 규칙은 그대로 둔다(묶음 2).
- 장치 적용: 들이기 뒤 `sync_all` 이 전역 지침 세 파일의 merge-block 을 다시 쓴다 — 사람 «허락».

### 2. 결과

- `directives/common.md` 9행 — «- 사용자의 언어로 응답한다.»
- `profiles/claude/output-styles/readable-explanatory.md` 8행 — «사용자의 언어로 답한다. …»(뒤 문장은 그대로)
- 저장소 안에서 이 두 문장을 단언하는 시험 · script 는 없다(2026-11-20 `git grep` «한국어로 응답 · 한국어로 답» 0건).
- 장치 적용(`sync_all`)은 들이기 단계에서 한다 — 이 Phase 의 커밋만으로는 전역 지침이 바뀌지 않는다.

### 변경이력

- **2026-11-20 (2차)** — 닫았다(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
