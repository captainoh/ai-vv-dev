---
type: phase
updated: 2026-11-17
status: closed
tag: t385540793385
---

## Phase 169 — hook 변환기가 원본의 시간 상한을 옮긴다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [168](phase_168.md)<!--r622058660467--> · 경위: 조율형 [`hook_timeout_port_q454` 계획서](../../../../Works/hook_timeout_port_q454/work_plan.md)<!--r346025970491--> · 앞 이력: 두 변환기를 세운 [Phase 88](phase_88.md)<!--r639090863733--> · [Phase 89](phase_89.md)<!--r387912528136--> |
| **자리** | 이 Feature — `deploy/adapters` 계획서 «무엇을 맡지 «않나»» 가 hook 방언 변환기를 이쪽 몫으로 정한다(조정 쪽 결정 2026-11-17 · 장부 `Phase-rule_monitoring.hooks-169`) |
| **대기열** | `Q-454` |
| **이행** | 감시 설계 [DD-RM-44]<!--r836101048345--> ([SDD_RM §18.5.2]<!--r109758860175-->) — 변환기는 원본 hook 줄의 `timeout` 을 그 harness 의 같은 칸으로 그 값 그대로 옮긴다 · 원본에 없는 줄은 Codex 에서 칸을 만들지 않고 Antigravity 에서 60초 |
| **변경 대상** | `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_codex/README.md` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `tests/test_codex_hooks_transform.py`(새 파일) · `tests/test_antigravity_hooks_transform.py` · `documents/Reference/codex_structure.md` · `documents/Reference/antigravity_structure.md` |
| **상태** | 닫힘 — 들였다(완료 736차 · 2026-11-17) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_timeout_port_q454/work_task.md)<!--r989838333018--> 이 갖는다.

### 1. 무엇을 했나

멈춤 «Q-454 설계» 승인(조정자 AI 세션 · 위임) 뒤다.

- `adapters/claude_hooks_to_codex/handler.ps1` — 원본 핸들러에 `timeout` 이 있으면 산출물 핸들러에 같은 값(정수)을 넣는다 · 없으면 칸을 만들지 않는다.
- `adapters/claude_hooks_to_antigravity/handler.ps1` — 고정 `timeout = 60` 을 걷고, 원본 값이 있으면 그 값 · 없으면 `$DEFAULT_TIMEOUT`(60). 미뤄 둔 환기 꺼내기 줄도 같은 상수를 쓴다.
- 시험 — Codex 변환은 새 파일 하나(최상위 열쇠 · 시간 상한 둘 · harness 변수 · `commandWindows` 감싸기) · Antigravity 변환은 시간 상한 시험 둘을 더했다. 기대값은 원본 `hooks/hooks.json` 에서 읽는다 — 1200 을 시험에 박지 않는다.
- 참고 문서 — 두 CLI 구조 문서의 «(8) Hooks» 표에 «시간 상한» 행 · Codex 변환기 README 의 «무엇을 바꾸나» 표에 한 행.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 고치기 전 변환기 산출물(임시 폴더) | Codex — `timeout` 0줄 · Antigravity — 여섯 줄 모두 60 |
| 고친 뒤 산출물(임시 폴더) | Codex — 표면 검토 줄만 1200 · Antigravity — 표면 검토 줄 1200 · 나머지 다섯 줄 60 |
| 구문 검사 `[Parser]::ParseFile()` | 두 핸들러 모두 오류 0 |

배포(`sync_all`)는 하지 않았다 — 들이기 끝에 원래 작업 폴더에서만 한다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시간 상한 | 도구가 명령 hook 을 끊는 초 — `hooks.json` 의 `timeout` |
| hook 변환기 | Claude 의 `hooks.json` 을 다른 CLI 의 hook 선언으로 바꾸는 배포 도구 |
