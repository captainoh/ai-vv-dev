---
type: phase
updated: 2026-11-23
status: closed
tag: t345444154460
---

## Phase 03 — 변환 어댑터는 PowerShell 7 이상: 첫 줄 `#requires -Version 7.0` `Q-523` (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r174149657386--> · 조율 [Q-523 계획서](../../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089--> |
| **대기열** | `Q-523 의 일부` |
| **이행** | 요구 [SR-12]<!--r581489737230-->(검증 «필요 런타임 버전을 `#requires` 로 밝힌다») — 설계는 고치지 않는다(계획 물음 2 가) |
| **변경 대상** | `adapters/agent_md_to_codex_toml/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `adapters/claude_hooks_to_codex/handler.ps1`(첫 줄) |
| **상태** | 닫았다(2026-11-23) — 완료 809차 · 판 그대로(`v8.324`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-3` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089--> «결정» 표와 [진척](../../../../Works/powershell51_parse_failure/work_task.md)<!--r910037926962--> 이 갖는다.

### 1. 무엇을 하나

- 어댑터 셋의 첫 줄 `#requires -Version 5.1` 을 `#requires -Version 7.0` 으로 — 어댑터는 `install.ps1` 이 같은 호스트에서 부르므로 배포기와 판을 맞춘다.
- 왜: 한국어 5.1 에서 Antigravity 어댑터는 구문 분해부터 실패하고(오류 9), Codex hook 어댑터는 오류 없이 코드 줄 셋(산출물을 쓰는 줄 포함)을 주석에 붙인다(2026-11-23 실측 · [계획서](../../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089--> 3 절) — 판 선언이 그 전에 거절한다.
- 공용 `adapters/lib/hook_python.ps1` 은 점으로 불리는 파일이라 고치지 않는다 · 생성물의 내용은 그대로다.

### 2. 결과

- 어댑터 셋의 첫 줄이 `#requires -Version 7.0` 이다 — 5.1 로 부르면 모두 실행 전에 거절한다(2026-11-23 실측) · 생성물의 내용과 변환 시험은 그대로 통과한다.

### 변경이력

- **2026-11-23 (2차)** — 결과를 채우고 닫았다 · 완료 809차(Claude Opus 5.5).

- **2026-11-23** — 열었다(Claude Opus 5.5).
