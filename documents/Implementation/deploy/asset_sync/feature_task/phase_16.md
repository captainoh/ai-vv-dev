---
type: phase
updated: 2026-12-01
status: closed
tag: t200525009351
---

## Phase 16 ✅ — Claude 의 두 줄 채택 — 배포의 규칙과 안내 (2026-12-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r709545326309--> · 조율 [묶음 가 계획서](../../../../Works/plugin_two_line_adoption/work_plan.md)<!--r678997257551--> — 대기열 `Q-538` · `Q-534` |
| **대기열** | `Q-538 의 일부` · `Q-534` |
| **이행** | 배포 설계 030 [배포규칙]<!--r662925089628--> «두 줄 채택» · [배포매트릭스]<!--r759838578601--> Claude 칸 · 요구 [SR-249]<!--r749307026202--> · 운용 [OC-0048]<!--r279413549044--> |
| **변경 대상** | `skills/README.md`(배포 줄 — `Q-534`) · `documents/Guide/install.md`(3.1 · Quick Start) · `documents/Guide/adopt_in_new_workspace.md`(0 절) · `documents/Guide/support_and_limits.md`(알려진 한계 한 행 · 1 절은 시험 회차 뒤) · `documents/Guide/application_scope.md` · `documents/Guide/invocation_map.md` · `README.md` |
| **상태** | **닫았다**(2026-12-01) — 안내 · 지원 수준 «🟡 구현 · 실측 일부» · 판 `v8.330` · 세션 회차의 남은 몫은 대기열 «IT-53 세션 회차» 가 받는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261201` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [진척](../../../../Works/plugin_two_line_adoption/work_task.md)<!--r269497028730--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

- 공개본을 처음 만난 Claude 사용자가 채택까지 가려면 clone · `pwsh` · 설치기를 다 거쳐야 했다(운용 [OC-0012]<!--r673771277108-->).
- 2026-12-01 실측 — GitHub marketplace 로 깐 사본에 `scripts/` · 규격 폴더 · 사전이 다 들고, hook 이 그 자리에서 돈다(조율 진척 «실측» 절).
- `skills/README.md` 의 배포 줄이 «Antigravity/Codex 는 `install` 이 junction» 이라 틀렸다(`Q-534`).

### 할 것

1. 배포 설계 030 — 규범 한 줄과 표 칸 → 멈춤 «SDD 승인»(사람) — 끝(`8f9a6b7b`).
2. 안내 — 두 줄 · PyYAML 한 줄 · 그 길이 놓지 않는 것 · 사본은 고치지 않는다 · 켤 범위 · 작업공간 쪽이 먼저.
3. 시험 회차(빈 설정 세션) 뒤 — 지원 수준(1 절 · README)을 실측대로 고친다.

### 한 것 — 2026-12-01

| 할 것 | 무엇을 했나 |
|---|---|
| `Q-534` | `skills/README.md` 배포 줄 — Codex junction · Antigravity copy · Claude plugin 이 원본을 읽는다(`ca818b32`) |
| 2 | 설치 안내 3.1 «clone 없이 두 줄로 — Claude 만» · Quick Start 한 단락 · 채택 안내 0 절 한 단락 · 알려진 한계 한 행 · 적용 범위 한 단락 · 진입점 지도 `OC-0048` 행 · README 한 문장 |

### 한 것 — 2026-12-01 (시험 회차 뒤)

| 할 것 | 무엇을 했나 |
|---|---|
| 3 | [IT-53]<!--r577045571424--> 첫 회차(부분 — (1) 합격 · (2) 검사기 몫 합격 · (3) · (4) 미실시) 뒤 지원 수준을 «🟡 구현 · 실측 일부» 로 — `support_and_limits` 1.1 표 한 행 · 근거 표 한 행 · README 표 한 행 · «앞으로 진행할 부분» 을 «세션 실측(다음 공개본 뒤)» 로 |

## 변경이력

- **2026-12-01 (닫음)** — 들이기에서 닫았다(Claude Opus 5.5).

- **2026-12-01 (2차)** — 시험 회차 뒤 지원 수준(Claude Opus 5.5).

- **2026-12-01** — 열었다 — 번호는 장부(조정자 AI 세션)(Claude Opus 5.5).
