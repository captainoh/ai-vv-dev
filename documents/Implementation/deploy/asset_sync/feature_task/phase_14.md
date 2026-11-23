---
type: phase
updated: 2026-11-23
status: closed
tag: t232019503661
---

## Phase 14 — 설치 스크립트는 PowerShell 7 이상: 첫 줄 `#requires -Version 7.0` · 5.1 은 지원하지 않음 `Q-523` (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r709545326309--> · 조율 [Q-523 계획서](../../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089--> |
| **대기열** | `Q-523 의 일부` |
| **이행** | 요구 [SR-12]<!--r581489737230-->(검증 «필요 런타임 버전을 `#requires` 로 밝힌다») — 설계는 고치지 않는다(계획 물음 2 가) |
| **변경 대상** | `install/install.ps1` · `install/sync_all.ps1` · `install/deploy_obsidian_plugin.ps1` · `install/enable_repo_plugin.ps1` · `install/prepare_spec_worktree.ps1`(첫 줄) · `tests/test_powershell_help.py` · `documents/Guide/install.md` · `documents/Guide/support_and_limits.md` · `documents/Guide/verify.md` |
| **상태** | 닫았다(2026-11-23) — 완료 809차 · 판 그대로(`v8.324`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-3` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089--> «결정» 표와 [진척](../../../../Works/powershell51_parse_failure/work_task.md)<!--r910037926962--> 이 갖는다.

### 1. 무엇을 하나

- 실행 스크립트 다섯의 첫 줄을 `#requires -Version 7.0` 으로 — `#requires` 가 없던 둘(`enable_repo_plugin` · `prepare_spec_worktree`)은 첫 줄에 더하고 도움말 블록과 빈 줄로 띄운다(블록이 `#requires` 에 붙으면 `Get-Help` 가 안 읽는다 — Q-520).
- `install.md` 의 필수 패키지 표 · [install §1.3]<!--r255062187652--> · `support_and_limits` 의 5.1 행 · `verify.md` 4-3 을 «PowerShell 7 이상 · 5.1 은 지원하지 않음» 으로 맞춘다.
- 시험: 5.1 `Get-Help` 몫을 «5.1 이 `#requires` 로 먼저 거절한다» 로 바꾸고, 첫 줄 판 선언 확인을 더한다.
- 스크립트의 인자와 실행 흐름은 바꾸지 않는다 — pwsh 7 에서는 동작이 같다.

### 2. 결과

- 설치 스크립트 다섯의 첫 줄이 `#requires -Version 7.0` 이다 — 5.1 로 부르면 모두 `ScriptRequiresUnmatchedPSVersion` 으로 실행 전에 거절한다(2026-11-23 실측) · pwsh 7 구문 분해 오류 0.
- 안내서 셋(`install.md` · `support_and_limits` · `verify.md`)이 «PowerShell 7 이상 · 5.1 은 지원하지 않음» 으로 같은 말을 한다 — 루트 `README.md` 는 이미 `pwsh` 였다.
- 시험 `test_powershell_help` 가 첫 줄 판 선언과 5.1 의 거절을 본다 — 건너뜀 셋이 사라졌다.
- 들이기 전에 `install.ps1` 68 행 주석(«5.1 에서는 `$null`»)을 그 줄이 하는 일만 적게 고쳤다(조정자 위임 결정 · 동작 무관).

### 변경이력

- **2026-11-23 (2차)** — 결과를 채우고 닫았다 · 완료 809차(Claude Opus 5.5).

- **2026-11-23** — 열었다(Claude Opus 5.5).
