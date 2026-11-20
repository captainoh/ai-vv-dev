---
type: phase
updated: 2026-11-20
status: closed
tag: t800789205834
---

## Phase 206 — Feature 계획서 변경이력에 Phase 줄을 쓰지 않는다를 규격에 더했다 `Q-513` (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r836007015662--> · 앞 Phase [205](phase_205.md)<!--r105530349869--> · 경위: 조율형 — [Q-513 계획서](../../../../Works/feature_plan_phase_lines_q513/work_plan.md)<!--r618721517033--> |
| **대기열** | `Q-513` |
| **변경 대상** | `documents/documentation_system/050_format.md`([체계 §5.1]<!--r682374265893--> 셋째 대상 문단) · `documents/documentation_system/Decisions/ADR-DS-0033_feature_plan_no_phase_lines.md`(새) · `documents/documentation_system/Decisions/README.md`(결정 지도 한 행) |
| **상태** | 닫았다(2026-11-20) — 완료 790차 · `v8.316` · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-i` |

### 조정 기록

조정 기록은 [진척](../../../../Works/feature_plan_phase_lines_q513/work_task.md)<!--r136178743921--> 이 갖는다.

### 1. 무엇을 했나

- **셋째 대상 문단 아래 두 줄** — Phase 를 닫을 때 Feature 계획서 변경이력(또는 짝 `CHANGELOG.md`)에 Phase 줄을 쓰지 않는다 · 그 링크는 생성물 Phase 색인이 갖는다 · 옛 줄은 지우지 않는다 · 근거는 새 ADR.
- **새 ADR** — 맥락(2026-11-20 스냅샷 수치) · 사람의 결정 원문 · 버린 대안 셋. [ADR-DS-0032](../../../../documentation_system/Decisions/ADR-DS-0032_feature_changelog_split.md)<!--r478453053325--> 는 박제라 고치지 않았다.
- 번호는 들일 때 `main` 의 다음 ADR 번호(`ADR-DS-0033`)인 것을 확인했다.
- 판 `v8.316` — 본문 판 표기 하나(셋째 대상 문단 새 줄) · 변경로그 한 편 · 이행표 «이행 없음».

## 변경이력

- **2026-11-20 (닫음)** — 들이기 · 완료 790차 · `v8.316`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| Phase 줄 | Phase 를 닫을 때 계획서 변경이력에 쓰던 그 Phase 링크 한 줄 |
| 짝 파일 | 계획서와 같은 폴더에 두는 변경이력 파일 — `CHANGELOG.md` |
| 박제 | 그때의 사실이라 고치지 않는 문서 |
