---
type: phase
updated: 2026-11-20
status: closed
tag: t105530349869
---

## Phase 205 — Feature 계획서 변경이력의 «분리만» 을 규격에 더했다 `Q-510` (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> · 앞 Phase [204](phase_204.md)<!--r987259023023--> · 경위: 조율형 — [Q-510 계획서](../../../../Works/feature_plan_changelog_q510/work_plan.md)<!--r940224524584--> |
| **대기열** | `Q-510` |
| **변경 대상** | `documents/documentation_system/050_format.md`([체계 §5.1]<!--r682374265893--> «변경이력 분리» 예외) · `documents/documentation_system/Decisions/ADR-DS-0032_feature_changelog_split.md`(새) · `documents/documentation_system/Decisions/README.md`(결정 지도 한 행) |
| **상태** | 닫았다(2026-11-20) — 완료 787차 · `v8.315` · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-f` |

### 조정 기록

조정 기록은 [진척](../../../../Works/feature_plan_changelog_q510/work_task.md)<!--r969690755984--> 이 갖는다.

### 1. 무엇을 했나

- **예외의 셋째 대상** — «대상» 칸에 «변경이력이 몸집인 Feature 계획서» 를, «분리만» 표의 예 칸에 «문턱을 넘은 Feature 계획서의 변경이력» 을 더했다.
- **셋째 대상 문단** — «단일 파일에서는 여전히 금지다» 아래에 넣었다: `검사 D69` 문턱을 넘고 몸집이 변경이력이면 같은 폴더 `CHANGELOG.md` 로 «분리만» · 계획서에는 가리키는 한 줄 · 새 줄은 그 파일 맨 위 · 문턱 전에는 옮기지 않는다.
- **새 ADR** — 맥락(2026-11-20 스냅샷 수치) · 사람의 결정 원문 · 버린 대안 넷. [ADR-DS-0007](../../../../documentation_system/Decisions/ADR-DS-0007_changelog_placement.md)<!--r219697160942--> 은 박제라 고치지 않았다.
- 번호는 들일 때 `main` 의 다음 ADR 번호(`ADR-DS-0032`)인 것을 확인했다.
- 판 `v8.315` — 본문 판 표기 둘(«대상» 칸 · 셋째 대상 문단) · 변경로그 한 편 · 이행표 «이행 없음».

## 변경이력

- **2026-11-20 (닫음)** — 들이기 · 완료 787차 · `v8.315`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 분리만 | 변경이력을 옆 파일 하나로만 떼는 꼴 — 로그 여럿으로 쪼개지 않는다 |
| 문턱 | `검사 D69` 가 경고하는 크기(103,000 바이트) |
