---
type: phase
updated: 2026-11-23
status: closed
tag: t977347636274
---

## Phase 8 ✅ — PowerShell 주석 도움말을 두 언어로 · `Get-Help` 가 블록을 읽게 한다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r307752692152--> · 앞 Phase [7](phase_07.md)<!--r254641647471--> · 경위: [Q-520 계획서](../../../../Works/powershell_help_language/work_plan.md)<!--r811808145454--> |
| **대기열** | `Q-520` 전체 |
| **이행** | 설계 항목 없음 — 주석 도움말은 알림 사전 밖이다(조정자 위임 결정 — Q-520 계획 물음 4 가) · 사슬 문서를 고치지 않는다 |
| **변경 대상** | `install/bootstrap_profile.ps1` · `install/deploy_obsidian_plugin.ps1` · `install/enable_repo_plugin.ps1` · `install/install.ps1` · `install/prepare_spec_worktree.ps1` · `install/sync_all.ps1` · `adapters/agent_md_to_codex_toml/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `adapters/claude_hooks_to_codex/handler.ps1` · 새 `tests/test_powershell_help.py` |
| **상태** | 닫았다(2026-11-23) — 조정자 위임 승인 «Q-520 작업 멈춤» · [완료 807차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q520_powershell_help_language.md)<!--r719904716000--> · 판 그대로 · 배포는 원래 작업 폴더에서 `fast-forward` 뒤 `sync_all` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-2` |

### 조정 기록

조정 기록은 [진척](../../../../Works/powershell_help_language/work_task.md)<!--r634561295101--> 이 갖는다.

### 1. 무엇을 했나

조정자 위임 승인 «Q-520 계획 멈춤 — 물음 1 ~ 5 모두 가)» 뒤다.

- 스크립트 아홉의 도움말 블록 — 절(`.SYNOPSIS` · `.DESCRIPTION` · `.PARAMETER`)마다 영어 줄을 먼저 두고 한국어 줄은 그대로 뒤에 둔다 · 설계 참조 줄과 예시 명령은 한 번만.
  한 줄에 설명이 붙은 어댑터 인자(`.PARAMETER Src   …`)는 이름 줄과 설명 줄로 갈랐다.
- `#requires` 와 `<#` 사이에 빈 줄 하나 — 일곱 파일이 블록을 `#requires` 바로 다음 줄에 두어 `Get-Help` 가 블록을 읽지 않고 문법 줄만 찍었다.
- BOM 은 넣지 않았다(물음 3 가) · 인자와 실행 흐름은 바꾸지 않았다.
- 새 시험 `tests/test_powershell_help.py` — pwsh 7 과(있으면) Windows PowerShell 5.1 에서 `Get-Help` 가 블록을 읽고 영어 · 한국어가 다 드는지 · `#requires` 바로 뒤 블록이 없는지.

### 2. 확인 — 파일마다 `Get-Help` 개요(2026-11-23)

| 파일 | pwsh 7.7 | Windows PowerShell 5.1 |
|---|---|---|
| `install/bootstrap_profile.ps1` | 읽는다 · 영어 · 한국어 | 해당 없음 — `#requires -Version 7` |
| `install/deploy_obsidian_plugin.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |
| `install/enable_repo_plugin.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |
| `install/install.ps1` | 읽는다 · 영어 · 한국어 | **못 읽는다** — 5.1 에서 스크립트 구문 분해가 실패한다(오류 3 · 고치기 전 `HEAD` 도 같다) |
| `install/prepare_spec_worktree.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |
| `install/sync_all.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |
| `adapters/agent_md_to_codex_toml/handler.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |
| `adapters/claude_hooks_to_antigravity/handler.ps1` | 읽는다 · 영어 · 한국어 | **못 읽는다** — 구문 분해 실패(오류 9 · 고치기 전도 같다) |
| `adapters/claude_hooks_to_codex/handler.ps1` | 읽는다 · 영어 · 한국어 | 읽는다 |

- 새 시험: 16 통과 · 3 건너뜀(사유가 찍힌다 — `#requires 7` 하나 · 5.1 구문 분해 실패 둘).
- 아홉 파일 `[Parser]::ParseFile()`(pwsh) 오류 0.

### 3. 계획대로 되지 않은 것

- **5.1 에서 두 스크립트가 구문 분해부터 실패한다** — BOM 없는 파일의 한국어를 5.1 이 ANSI 로 읽어 코드 안의 한국어 주석 · 문자열 근처에서 깨진다.
  도움말 블록의 한국어를 빼도 그대로이고 BOM 을 넣으면 풀린다(2026-11-23 스크래치 실험) — 도움말이 아니라 스크립트 실행의 결함이라 이 Phase 밖이다(스크립트 동작은 바꾸지 않는다).
  Guide 에 «Windows PowerShell 5.1 의 한국어» 행을 두고 조정자 AI 세션에게 올렸다 — 대기열 [Q-523](../../../../Project_Task/completed_781_810/entry_2026-11-23_q523_powershell7_only.md)<!--r856549192986--> 로 등록됐다(조정자 위임 결정).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 주석 도움말 | PowerShell 스크립트 머리의 `<# .SYNOPSIS … #>` 블록 — `Get-Help` 가 찍는다 |
| BOM | 파일 맨 앞의 표지 바이트 — 5.1 은 이것이 없으면 UTF-8 한국어를 ANSI 로 읽는다 |
| 구문 분해 | PowerShell 이 스크립트를 실행 전에 읽어 구조를 세우는 일 — 실패하면 실행도 도움말도 안 된다 |
