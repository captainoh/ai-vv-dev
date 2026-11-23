---
type: work_plan
updated: 2026-11-23
status: closed
tag: t677443126089
---

# Q-523 — Windows PowerShell 5.1 에서 설치 스크립트가 구문 분해부터 실패한다 · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **승인** | 사람 «Q-523 를 새로운 작업자에서 실행하는 것이 적절한지 분석하고, 적절하면 실행해줘.»(2026-11-23 · 조정자 AI 세션이 전함) · «위임(사슬 승인 포함)»(2026-11-23 · 조정자 물음 «Q-523 에 위임을 줄까요?» 의 답) — 계획 물음과 사슬 층 승인은 조정자 AI 세션 · 최종 평가 목록 · 끝에 «최종 평가 — Q-523» 로 사람에게 |
| **대기열** | [Q-523](../../Project_Task/completed_781_810/entry_2026-11-23_q523_powershell7_only.md)<!--r856549192986--> 전체 |
| **변경 대상** | (물음 1 다)) `install/install.ps1` · `install/sync_all.ps1` · `install/deploy_obsidian_plugin.ps1` · `adapters/agent_md_to_codex_toml/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `adapters/claude_hooks_to_codex/handler.ps1`(첫 줄 `#requires -Version 5.1` → `#requires -Version 7.0`) · `install/enable_repo_plugin.ps1` · `install/prepare_spec_worktree.ps1`(첫 줄에 `#requires -Version 7.0` 과 빈 줄 하나 — 지금 `#requires` 가 없다) |
| **변경 대상** | (물음 4 가)) `tests/test_powershell_help.py`(5.1 몫을 «5.1 이 `#requires` 로 먼저 거절한다» 로 바꾼다 · 실행 스크립트마다 `#requires -Version 7` 이 있다는 PowerShell 없는 확인) |
| **변경 대상** | `documents/Guide/install.md`(«필수 패키지» 표의 «PowerShell» 행 · [install §1.3]<!--r255062187652--> «PowerShell 버전 주의») · `documents/Guide/support_and_limits.md`(«Windows PowerShell 5.1 의 한국어» 행) · `documents/Guide/verify.md`(«`bootstrap_profile.ps1` 이 버전 오류를 낸다» — 모든 실행 스크립트로 · 조정자 조건의 `grep`) · `documents/Implementation/deploy/asset_sync/feature_plan.md`(변경이력) · `documents/Implementation/deploy/asset_sync/feature_task/`(새 Phase — 번호는 장부) · `documents/Implementation/deploy/adapters/feature_plan.md`(변경이력) · `documents/Implementation/deploy/adapters/feature_task/`(새 Phase — 번호는 장부) |
| **변경 대상** | `documents/Works/powershell51_parse_failure/work_plan.md` · `documents/Works/powershell51_parse_failure/work_task.md` · `documents/Works/powershell51_parse_failure/walkthrough.md` |
| **고칠 안만** | 물음 1 가) 면 `install/` · `adapters/` 의 PowerShell 12 파일(`install/lib/merge_block.ps1` · `install/lib/messages.ps1` · `adapters/lib/hook_python.ps1` 포함)에 UTF-8 BOM · `install/install.ps1` 69 행 `$IsWindows` 줄(5.1 의 StrictMode 에서 멈춘다 — 3 절) · BOM 을 지키는 새 시험 · 그 파일을 읽는 도구 · 시험의 확인(5 절) · `install/bootstrap_profile.ps1` 은 `#requires 7` 이라 BOM 이 «이익 없음» · 물음 1 나) 면 12 파일의 한국어 줄 392 와 그 밖의 비 ASCII 줄(주석 · 문자열 · 도움말 블록의 한국어 문단)을 영어 · ASCII 로 · `install/deploy_obsidian_plugin.ps1` 의 한국어 문자열 14 를 영어로(사전으로 옮기면 `scripts/messages/` — 대기열 `Q-521` 과 겹친다) · `adapters/claude_hooks_to_codex/handler.ps1` 107 행 산출물 머리말 · 물음 2 나) 면 `documents/SDD/010_SDD_deploy/030_deployer.md`(배포기의 PowerShell 판 한 행 — 사슬 문서 멈춤) · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · 물음 3 나) 면 `documents/Implementation/skills/doc_procedure/feature_task/`(새 Phase) · `documents/Implementation/deploy/profile_bootstrap/feature_task/`(새 Phase) |
| **변경 대상** | (들이기 전 위임 결정) `install/install.ps1` 68 행 주석 — 이 일이 거짓으로 만든 «5.1 에서는 `$null`» 설명 |
| **고치지 않는 것** | `install/bootstrap_profile.ps1`(이미 `#requires -Version 7.0`) · `install/lib/*.ps1` · `adapters/lib/hook_python.ps1`(점으로 불리는 파일 — 부르는 쪽이 판을 정한다) · 스크립트의 인자와 실행 흐름 · 알림 사전 · 사슬 문서(물음 2 가)) · 규격 문서 · 다른 저장소 |
| **들이기 단계에서 생성기가 맞출 파일** | `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/Implementation/deploy/asset_sync/feature_task.md` · `documents/Implementation/deploy/adapters/feature_task.md`(Phase 색인) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-523` 칸 닫기) · `documents/Project_Task/` 완료 기록 · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 실행 스크립트의 판 선언 `#requires -Version 7.0` · 시험 `test_powershell_help` 의 5.1 거절 확인 · 필요 — `pwsh`(7) · Windows 면 `powershell.exe`(5.1 — 시험이 없으면 그 몫만 건너뛴다) |
| **사슬 항목** | 없음(물음 2 가)) — 나) 면 배포 설계 `030_deployer` 에 판 한 행(새 번호 없이 기존 항목 곁일 수 있다) · 요구 [SR-12]<!--r581489737230--> 는 고치지 않는다(그 검증 «`#requires` 로 판을 밝힌다» 를 이 일이 따른다) |
| **판 올림 예측** | 안 올림(추정) — 고치는 것은 규격 저장소 자신의 설치 · 어댑터 스크립트 첫 줄과 안내서라 따르는 저장소의 검사 · 도구 결과가 달라지지 않는다 · 물음 1 이 나) 거나 물음 2 가 나) 여도 같다(추정) |
| **검사 무게** | 보통 — 회귀 전체(시험을 고치고 배포되는 `adapters/` 를 고친다) · `check_all` · `sync_all`(들이기 단계) · PowerShell 구문 검사(`[Parser]::ParseFile()` — pwsh 7 · 5.1) |
| **조율** | 자리가 둘이다 — `deploy/asset_sync`(배포기 · 동기화) · `deploy/adapters`(변환 어댑터) — 이 계획서가 조율표(7 절)를 갖고 두 Phase 가 이 계획서를 가리킨다 |
| **재료** | [Q-523](../../Project_Task/completed_781_810/entry_2026-11-23_q523_powershell7_only.md)<!--r856549192986--> 칸 · [완료 807차](../../Project_Task/completed_781_810/entry_2026-11-23_q520_powershell_help_language.md)<!--r719904716000--> «남은 것» · [Q-520 결과 보고](../powershell_help_language/walkthrough.md)<!--r897140872828--> 행 2 · [Q-520 계획서](../powershell_help_language/work_plan.md)<!--r811808145454--> 3 절 실험 · [Guide «Windows PowerShell 5.1 의 한국어» 행](../../Guide/support_and_limits.md)<!--r925536952542--> · [설치 안내](../../Guide/install.md)<!--r701349874799--> «필수 패키지» 표 · [install §1.3]<!--r255062187652--> |
| **진척** | [work_task.md](work_task.md)<!--r910037926962--> · 결과는 [walkthrough](walkthrough.md)<!--r180594896487--> |

**최종 업데이트:** 2026-11-23 · **작성자:** Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261123-3`

---

## 1. 배경 · 목적

**대기열 칸 전문**(2026-11-23 · `Project_Task.md` 예정 표 그대로):

> **Windows PowerShell 5.1 이 BOM 없는 스크립트의 한국어(코드 주석 · 문자열)를 cp949 로 읽어 `install/install.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` 이 구문 분해부터 실패한다 — 길을 정한다**(BOM · 코드의 한국어를 영어로 · 5.1 지원을 접고 `#requires 7` · `install.md` 문구)
>
> **트리거: 사람이 열 때 · 또는 5.1 사용자의 설치 실패 신호**.
> **지금 깨지는 것**: `install.md` 는 «PowerShell 5.1+» · `install.ps1` 은 `#requires -Version 5.1` 인데 5.1 에서는 배포기가 돌지 않는다(2026-11-23 실측 — 구문 분해 오류 3 · 어댑터 9 · 고치기 전 `HEAD` 도 같다 · 도움말 블록의 한국어를 빼도 그대로이고 BOM 을 넣으면 풀린다).
> **정한 것**(2026-11-23): 주석 도움말 일(완료 807차)의 작업 멈춤에서 찾음 · 조정자 위임 결정으로 등록(사람 원문 «위임(사슬 승인 포함)») · 고치기는 사람이 정한다.
> **관련**: Guide «Windows PowerShell 5.1 의 한국어» 행

**트리거**: 사람이 «Q-523 를 새로운 작업자에서 실행하는 것이 적절한지 분석하고, 적절하면 실행해줘.» 로 열었다(2026-11-23) — 5.1 사용자의 신호를 기다리지 않는다.

**근거**: [Q-520 결과 보고](../powershell_help_language/walkthrough.md)<!--r897140872828--> 행 2 — *"`#requires -Version 5.1` 이 5.1 에서 돈다는 보증이 아니다 — 5.1 로 실제 구문 분해를 하는 시험이 처음 생겼다"*.

**목적은 «설치 안내가 약속한 PowerShell 판» 과 «스크립트가 실제로 도는 판» 을 맞추는 것이다** — 맞추는 쪽(스크립트를 5.1 에 맞추나 · 약속을 7 로 좁히나)이 물음 1 이다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| `install/` · `adapters/` 의 PowerShell 12 파일이 5.1 에서 구문 분해 · 실행되는가 | 실제 설치 · 배포(이 계획 단계는 읽기 · 구문 분해 · 미리보기만) |
| 설치 안내 · Guide 의 판 문구 | `bootstrap_profile.ps1` 의 판(이미 7 — 설계 `130_applicator` 단계 0) |
| 5.1 몫을 잡는 시험 | `deploy_obsidian_plugin.ps1` 의 한국어 문구를 표시 언어로 내는 일(3.4 절 — 따로 본다) |
| 판 문구가 사슬 문서에 있나 | 다른 저장소의 스크립트 |

## 3. 다시 잰 것(2026-11-23 · HEAD `952b9592`)

**잰 도구**: pwsh 7.7.0 · Windows PowerShell 5.1.26100.10068 · 이 장치의 ANSI 코드 페이지 949 · 실험 스크립트와 BOM 사본은 저장소 밖 스크래치 폴더에 두었다.

### 3.1 파일마다 — 구문 분해 · 한국어 줄

**셈의 규칙**: 오류 수는 `[Parser]::ParseFile()` 의 오류 수 · «한국어 줄» 은 한글 음절이 든 줄 · «주석» · «도움말» · «문자열» 은 pwsh 7 토큰으로 가른 비 ASCII 토큰 수(도움말은 `<# … #>` 블록 안 한글 줄 수).
**BOM** 은 12 파일 모두 없다.

| 파일 | 첫 줄 | 오류 7 · 5.1 | 한국어 줄 | 주석 · 도움말 · 문자열 |
|---|---|---|---:|---|
| `install/install.ps1` | `#requires -Version 5.1` | 0 · **3** | 88 | 72 · 16 · 0 |
| `install/sync_all.ps1` | `#requires -Version 5.1` | 0 · 0 | 23 | 9 · 14 · 0 |
| `install/deploy_obsidian_plugin.ps1` | `#requires -Version 5.1` | 0 · 0 | 28 | 4 · 10 · **15**(한국어 14) |
| `install/enable_repo_plugin.ps1` | `<#` | 0 · 0 | 4 | 0 · 4 · 0 |
| `install/prepare_spec_worktree.ps1` | `<#` | 0 · 0 | 6 | 0 · 6 · 0 |
| `install/bootstrap_profile.ps1` | `#requires -Version 7.0` | 0 · **1** | 123 | 111 · 18 · 3(한국어 1 — 만드는 파일의 본문) |
| `install/lib/merge_block.ps1` | 주석 | 0 · 0 | 19 | 19 · 0 · 0 |
| `install/lib/messages.ps1` | 주석 | 0 · 0 | 8 | 8 · 0 · 0 |
| `adapters/agent_md_to_codex_toml/handler.ps1` | `#requires -Version 5.1` | 0 · 0 | 13 | 7 · 6 · 0 |
| `adapters/claude_hooks_to_antigravity/handler.ps1` | `#requires -Version 5.1` | 0 · **9** | 39 | 28 · 11 · 0 |
| `adapters/claude_hooks_to_codex/handler.ps1` | `#requires -Version 5.1` | 0 · 0 | 28 | 15 · 12 · 1(만드는 파일의 머리말) |
| `adapters/lib/hook_python.ps1` | 주석 | 0 · 0 | 13 | 13 · 0 · 0 |
| **합** | | **0 · 13** | **392** | |

- 결과: 칸의 «오류 3 · 어댑터 9» 를 다시 확인했다 — `bootstrap_profile.ps1` 의 1 은 `#requires 7` 이라 5.1 이 먼저 거절한다(3.3 절).
- 확신도: 셈은 사실(이 장치 · 이 시각) · 오류 수는 ANSI 코드 페이지에 따라 다르다(3.2 절).

### 3.2 왜 깨지나 — 줄 끝의 한국어가 줄바꿈을 먹는다

BOM 없는 파일을 5.1 은 장치의 ANSI 코드 페이지로 읽는다.
cp949 는 두 바이트 글자라, UTF-8 한글의 **마지막 바이트**(0x81~0xBF)가 «두 바이트 글자의 첫 바이트» 로 읽히면 **다음 바이트를 짝으로 삼킨다** — 그것이 줄바꿈(`0x0A`)이면 **다음 줄이 앞 줄 주석에 붙는다.**
붙은 줄이 코드면 그 코드가 주석이 된다.

**코드 페이지별 셈**(같은 바이트를 그 코드 페이지로 풀어 `ParseInput` · 5.1):

| 파일 | 949(한국어) | 1252(영어 · 서유럽) | 932(일본어) |
|---|---|---|---|
| `install/install.ps1` | 오류 3 · 코드 줄 3 이 주석에 붙음 | 0 | 0 |
| `adapters/claude_hooks_to_antigravity/handler.ps1` | 오류 9 · 붙음 3 | 0 | 0 |
| `adapters/claude_hooks_to_codex/handler.ps1` | **오류 0 · 붙음 3 — 코드 토큰 511 → 478** | 0 | 붙음 1 |
| `install/deploy_obsidian_plugin.ps1` | 0 | **오류 8** | 0 |
| `install/bootstrap_profile.ps1` | 오류 1 · 붙음 8 | 0 | 오류 1 |
| 나머지 일곱 | 0 | 0 | 0 |

- **조용한 결함 하나** — 한국어 5.1 에서 Codex hook 변환기는 오류 없이 분해되지만 55 행 아래 `--root … CLAUDE_PROJECT_DIR` 를 빼는 줄과 114 행 아래 **산출물을 쓰는 줄(`WriteAllText`)** 이 주석에 붙는다 — 돌면 아무것도 안 쓴다(추정 — 실행은 하지 않았다 · 배포기가 먼저 깨져 지금은 닿지 않는다).
- **영어 5.1 에서도 하나가 깨진다** — `deploy_obsidian_plugin.ps1` 51 행의 문자열 속 `—`(바이트 `E2 80 94`)가 cp1252 로 `â€”` 가 되고, 0x94 는 PowerShell 이 따옴표로 읽는 `”` 다 — 문자열이 거기서 끝난다.
- 확신도: 기제는 사실(코드 페이지로 푼 문자열을 같은 파서에 넣어 쟀다) · 실제 영어 · 일본어 Windows 에서 돌려 보지는 않았다.

### 3.3 5.1 에서 «실행» 까지 되나

| 무엇 | 결과 |
|---|---|
| 지금 `powershell.exe -File install/install.ps1 -DryRun` | 구문 오류 셋을 찍고 끝난다(종료 1) — 아무것도 돌지 않는다 |
| `Get-Help install/install.ps1` · Antigravity 어댑터(5.1) | 찾지 못한다(`HelpNotFound`) — BOM 사본은 영어 개요를 읽는다 |
| **BOM 사본**의 12 파일 구문 분해(5.1) | **모두 오류 0** |
| BOM 사본 `install.ps1 -DryRun`(5.1 · 가짜 홈) | **69 행에서 멈춘다** — `$IsWindows` 는 5.1 에 없는 변수라 `Set-StrictMode -Version Latest` 아래서 «설정되지 않은 변수» 오류다 |
| 그 줄만 우회한 사본 | `powershell-yaml` 이 없다는 안내에서 멈춘다 — 이 장치의 5.1 에는 그 모듈이 없다(7 과 모듈 자리가 따로다) · 그 뒤는 설치가 들어 재지 않았다 |
| `#requires -Version 7.0` 인 `bootstrap_profile.ps1` 을 5.1 로 | 구문 오류가 있어도 **«#requires 7.0 이라 실행할 수 없다»**(`ScriptRequiresUnmatchedPSVersion`)를 먼저 낸다 |

- **BOM 만으로는 5.1 에서 배포기가 돌지 않는다** — `$IsWindows` 줄은 2026-09-18 커밋 `ac85e60d`(«update install for iOS»)에서 들어왔다 · 그 뒤로는 **어느 언어의 5.1 에서도** 배포기가 돌지 않았다(추정 — 그 사이 5.1 실행 기록이 없다).
- [install §1.3]<!--r255062187652--> 은 이미 *"Windows 기본 `powershell.exe` 는 5.1 이므로 반드시 `pwsh` 로 실행한다"* 라 적고, 설치 예는 모두 `pwsh` 다 — 같은 문서 «필수 패키지» 표의 «5.1+» 와 서로 어긋난다.
- 확신도: 표의 결과는 사실 · «어느 언어에서도» 는 StrictMode 동작에서 미루어 본 추정이다.

### 3.4 곁에서 찾은 것(이 일 밖 후보)

`deploy_obsidian_plugin.ps1` 은 안내 문장 14 를 한국어 문자열로 바로 낸다 — 설치 안내의 언어 설계 [DD-TM-14]<!--r171647537070--> 의 사전을 쓰지 않는다.
길 나) 가 아니면 이 일이 고치지 않는다 — 보고만 한다.

## 4. 길 넷 — 물음 1

| 무엇 | 가) BOM 넣기 | 나) 코드의 한국어를 영어로 | 다) 5.1 을 접고 `#requires 7` | 라) 섞기 |
|---|---|---|---|---|
| 5.1 구문 분해 | 모든 코드 페이지에서 풀린다(BOM 사본 실측) | ASCII 만 남기면 풀린다 — 줄 끝의 `→` · `—` · `»` 도 같은 기제라 **비 ASCII 전부**를 빼야 한다 | 분해는 그대로 깨지지만 5.1 이 `#requires` 로 **먼저** 분명히 거절한다(실측) | 4.1 절 |
| 5.1 실행 | **그것만으로는 안 된다** — `$IsWindows` 줄을 고쳐야 하고, 그 뒤(`powershell-yaml` 아래)는 재지 못했다 | 가) 와 같다 | 해당 없음 | |
| 손이 드는 것 | 12 파일에 3 바이트 · `$IsWindows` 한 줄 · BOM 을 지키는 시험(새 파일 · 되쓰는 도구가 BOM 을 떨어뜨리면 결함이 되살아난다) | 한국어 줄 392 와 비 ASCII 줄 · Q-520 이 막 넣은 도움말의 한국어 문단을 다시 뺀다(Q-520 물음 1 가) 를 뒤집는다) · 산출물 머리말이 바뀐다 | 실행 스크립트 8 의 첫 줄 · 안내서 두 곳 · 시험 | |
| 앞으로 지킬 것 | 새 `.ps1` 마다 BOM — 잊으면 다시 깨진다 | 새 줄마다 ASCII — 이 저장소의 작업 언어(한국어 주석)와 맞선다 | 없음 — `pwsh` 는 Mac · Linux 에서도 이미 필요하다 | |
| 요구 [SR-12]<!--r581489737230--> «실패는 이른 시점에 분명하게 · `#requires`» | 맞는다(5.1 을 지원하면) | 맞는다 | **가장 바로 맞는다** — 지금은 `#requires 5.1` 이 «통과» 시킨 뒤 알아볼 수 없는 오류로 깨진다 | |
| 다른 일과 겹치나 | 아니다 | 문자열을 사전으로 옮기면 `scripts/messages/` — **대기열 `Q-521` 과 겹친다** | 아니다 | |
| 5.1 사용자가 얻는 것 | 5.1 에서 돈다(남은 막힘이 없다면 — 미검증) | 같음 | `pwsh` 로 돌리라는 분명한 한 줄 | |

**권고: 다)** — 약속을 실물에 맞춘다.
- 근거: 5.1 배포기는 적어도 2026-09-18 부터 어느 언어에서도 돌지 않았고 그 사이 신호가 없었다 · 안내서는 이미 «반드시 `pwsh`» 와 «5.1+» 를 함께 적는다 · Mac · Linux 는 원래 `pwsh` 다.
- 근거: 가) 는 «5.1 에서 돈다» 를 이 장치에서 끝까지 확인할 수 없다(`powershell-yaml` 을 5.1 에 깔아야 한다) — 확인 못 한 지원을 다시 약속하게 된다.
- 근거: 다) 만이 앞으로 지킬 규칙(BOM · ASCII)을 새로 들이지 않는다.
- 대가: 5.1 만 있는 장치는 `pwsh` 를 깔아야 한다 — 설치 예에 이미 `winget install Microsoft.PowerShell` 이 있다.
- 확신도: 권고의 사실 근거는 실측이다 · «5.1 수요가 없다» 는 신호가 없었다는 데서 미룬 추정이다.

### 4.1 라) 섞기 — 후보 둘

- **라-1) 다) + BOM** — 판은 7 로 좁히고, Windows 사용자가 5.1 `Get-Help` 로 두 언어 도움말을 보게 BOM 도 넣는다 · 대가는 가) 의 «앞으로 지킬 것» 이 그대로 든다 · 얻는 것은 5.1 에서 도움말을 보는 것뿐이다(실행은 어차피 7).
- **라-2) 가) + `$IsWindows` 고침 + 5.1 은 «되면 좋음»** — 안내서에 «5.1 은 확인하지 않는다» · 대가는 확인 못 한 길을 열어 두는 것이다.
- 권고하지 않는다 — 라-1 은 다) 에 비해 얻는 것이 작고, 라-2 는 [SR-12]<!--r581489737230--> 의 «분명하게» 와 어긋난다.

## 5. 길 가) 가 번지는 곳 — BOM 을 넣으면

**셈의 규칙**: `install/` · `adapters/` 의 `.ps1` 을 읽는 도구 · 시험을 `grep` 으로 모아 읽는 법을 코드에서 확인했다(시험은 돌리지 않았다).
**한 기제가 대부분을 설명한다** — Python 쪽은 모두 `encoding="utf-8"` 로 읽어(`utf-8-sig` 는 저장소에 없다) BOM 이 첫 줄 맨 앞에 `U+FEFF` 로 남고, `\s` · `strip()` 은 그것을 공백으로 보지 않는다 — 첫 줄에 `^` 로 붙는 정규식 · `startswith` 만 어긋난다.

| 자리 | 어떻게 읽나 | BOM 이 들면 |
|---|---|---|
| `tests/test_powershell_help.py` `_requires_7` | 앞 세 줄에 `re.match(r"#requires…7")` | **어긋난다** — `bootstrap_profile.ps1` 을 «7 전용» 으로 못 알아봐 5.1 몫을 돌린다 |
| 같은 파일 · `#requires` 와 `<#` 이 붙었나 보는 시험 | `strip().startswith("#requires")` | **조용히 약해진다** — `#requires` 는 늘 첫 줄이라 하나도 못 찾고 늘 통과한다 |
| `scripts/check_doc_staleness.py` | 원 바이트의 sha256 | **신선도 쌍이 낡음으로 뜬다**(약 40 — `install.ps1` 12 · `bootstrap_profile` 10 · `sync_all` 5 · 어댑터 7 …) · 읽고 다시 찍어야 한다 |
| `scripts/check_docs.py` 소스 훑기(`검사 D52` · `검사 R3` · `검사 R4`) | 줄마다 `lstrip().startswith("#")` · `^\s*function` | 지금은 영향 없음 — 첫 줄에 선언 · `§` 참조가 없다 · **첫 줄은 앞으로 못 본다**(잠복) |
| `scripts/relink_docs.py` | `utf-8` 로 읽고 다시 써도 `U+FEFF` 가 그대로 인코딩된다 | BOM 이 남는다 |
| 배포 · `TestDeployMatrix` · `install.ps1 -Validate` | `copy` 규칙은 `skills/` 뿐 · `.ps1` 은 복사하지 않고 실행한다 | 영향 없음 |
| 어댑터 변환 시험 · 설치 언어 시험 | pwsh 로 실행하고 산출물을 맞댄다 | 영향 없음 |
| `.gitattributes` | `* text=auto eol=lf` · 인코딩 규칙 없음 | BOM 을 막는 규칙도 지키는 규칙도 없다 |

- 결과: 가) 를 고르면 «고칠 안만» 에 시험 두 곳의 첫 줄 읽기(`U+FEFF` 를 벗긴다)와 신선도 쌍 다시 찍기가 더 든다.
- 확신도: 코드를 읽은 판정이다(하위 조사 · 시험은 돌리지 않았다) · «약 40» 은 그 조사의 셈이다.

## 6. 규범과 맞서나 — 사슬 문서

| 자리 | 무엇을 적나 | 다) 와 맞서나 |
|---|---|---|
| 요구 [SR-12]<!--r581489737230--> | 검증 «필요 런타임 버전을 명시적으로 요구(`#requires`)» | 아니다 — 이 일이 그 검증을 바로 따른다 · 판 숫자는 적지 않는다 |
| 적용기 설계 `130_applicator` 단계 0 | 적용기는 PowerShell 7 을 명시한다(`-AsHashtable`) | 아니다 — 적용기는 이미 7 |
| 배포기 설계 `030_deployer` | **판을 적지 않는다**(2026-11-23 `grep` — «5.1» · «PowerShell 7» 없음) | 아니다 — 다만 배포기도 7 이 되면 설계에 그 제약을 둘지가 물음 2 다 |
| `OCD` · `MRS` | 판을 적지 않는다(같은 `grep`) | 아니다 |
| `Guide/install.md` «필수 패키지» 표 · [install §1.3]<!--r255062187652--> · `Guide/support_and_limits.md` | «5.1+» · «`install.ps1` 은 5.1 에서도 돈다» · 5.1 의 한국어 행 | **맞선다** — 고친다(사슬 문서가 아니다) |

- 결과: 길 가) · 다) 모두 **사슬 문서를 고치지 않고 끝낼 수 있다**(물음 2 가)).
- 판 올림 예측(첫 마디): **안 올림** — 규격 저장소 자신의 스크립트 첫 줄과 안내서만 바뀐다 · 따르는 저장소의 검사 · 도구 결과가 같다 · 확신도: 추정 — 들이기 단계에서 `doc-edition` 의 «안 올린다» 자리에 판정을 적는다.

## 7. 조율표 — 자리 둘

| 자리 | 무엇을 고치나 | 번호 |
|---|---|---|
| `deploy/asset_sync` | `install.ps1` · `sync_all.ps1` · `deploy_obsidian_plugin.ps1` · `enable_repo_plugin.ps1` · `prepare_spec_worktree.ps1` 첫 줄 · 안내서 · 시험 | [Phase 14](../../Implementation/deploy/asset_sync/feature_task/phase_14.md)<!--r232019503661-->(장부 `Phase-deploy.asset_sync-14`) |
| `deploy/adapters` | 변환 어댑터 셋의 첫 줄 | [Phase 03](../../Implementation/deploy/adapters/feature_task/phase_03.md)<!--r345444154460-->(장부 `Phase-deploy.adapters-3`) |

- `deploy_obsidian_plugin.ps1` 은 `skills/doc_procedure` 가 «대상» 에, `enable_repo_plugin.ps1` 은 `deploy/profile_bootstrap` 이 «대상» 에 적는다 — 첫 줄 하나라 `asset_sync` Phase 하나에 모으고 두 Feature 에는 Phase 를 열지 않는다(물음 3 가)).

## 8. 시험 — 물음 4

- **Q-520 의 5.1 건너뜀 셋**(`tests/test_powershell_help.py` · `test_get_help_reads_block_with_both_languages_ps51`): `bootstrap_profile.ps1`(`#requires 7`) · `install.ps1` · Antigravity 어댑터(구문 분해 실패).
  - 가) 면 **둘이 풀린다**(`install.ps1` · Antigravity 어댑터 — BOM 사본 실측) · `bootstrap_profile.ps1` 은 그대로 건너뛴다.
  - 다) 면 **풀리지 않고 늘어난다** — 실행 스크립트 여덟이 `#requires 7` 이 되어 5.1 `Get-Help` 몫은 모두 «해당 없음» 이 된다 · 그래서 그 시험의 5.1 몫을 **«5.1 이 `#requires` 로 먼저 거절한다»** 로 바꾼다.
- **권고 시험(다))**:
  - 실행 스크립트마다 첫 줄이 `#requires -Version 7` 이다 — PowerShell 없이 읽는다(`install/lib/` · `adapters/lib/` 는 뺀다).
  - `powershell.exe` 가 있으면 실행 스크립트마다 5.1 로 `-File` 을 불러 `ScriptRequiresUnmatchedPSVersion` 이 나고 종료가 0 이 아니다 — 인자를 넘기지 않아도 거절이 먼저라 아무것도 돌지 않는다(실측 — 3.3 절).
  - pwsh 7 의 구문 분해 · `Get-Help` 몫은 그대로 둔다.
- **가) 면 더할 시험**: 비 ASCII 가 든 `.ps1` 은 BOM 으로 시작한다 · 5.1 구문 분해 오류 0(Windows 에서).

## 9. 장부에서 받을 번호 — 종류와 수(예측 · 아직 받지 않는다)

| 종류 | 수 | 어디에 |
|---|---|---|
| Phase | 2 | 구현 — `deploy/asset_sync` · `deploy/adapters` |
| 요구 `SR-` · 설계 `DD-` · 시험 `IT-` | 0 | 물음 2 나) 면 설계 한 행(새 번호 없이 기존 항목 곁일 수 있다) |
| 대기열 `Q-` | 0 | 3.4 절의 `deploy_obsidian_plugin` 안내 언어를 대기열에 올리면 하나 |

- **완료 차수**는 들이기 단계에서 받는다.

## 10. 물음 — 작업 단계 전에 정한다

**정함 — 물음 1 ~ 5 모두 가)**(2026-11-23 조정자 위임 승인 · 아래 «결정» 절).
«가)» 로 정할 몫의 파일은 머리글 «변경 대상» 에, 다른 안의 파일은 «고칠 안만» 에 두었다.
물음 1 은 길 이름이 «다)» 지만 권고는 이 표의 «가)» 칸에 둔다 — 물음 1 의 «가)» 는 4 절의 «다)» 다.

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **길** | **가)** 4 절 다) — 5.1 을 접는다: 실행 스크립트 8 의 첫 줄 `#requires -Version 7.0` · `install.md` · Guide 행 | 나) 4 절 가) BOM + `$IsWindows` 고침 · 다) 4 절 나) 코드를 ASCII 로 · 라) 4 절 라-1 · 라-2 |
| 2 | **사슬 — 배포기 설계에 판을 적나** | **가)** 적지 않는다 — 요구 [SR-12]<!--r581489737230--> 가 판 숫자 없이 «`#requires` 로 밝힌다» 만 요구하고, 판은 스크립트 첫 줄과 설치 안내가 갖는다 · 사슬 문서 멈춤 없음 | 나) `030_deployer` 에 «배포기 · 동기화 · 어댑터는 PowerShell 7» 한 행(적용기 `130` 단계 0 과 짝) — 사슬 문서 멈춤 하나 |
| 3 | **Phase 자리** | **가)** 두 자리(`asset_sync` · `adapters`) — 다른 Feature 의 스크립트는 `asset_sync` Phase 에 모은다 | 나) 스크립트마다 그 Feature 에 Phase(넷) |
| 4 | **시험** | **가)** 8 절 — 5.1 몫을 «`#requires` 거절» 로 바꾸고 첫 줄 확인을 더한다 | 나) 시험은 그대로(5.1 몫이 모두 건너뜀이 된다) |
| 5 | **3.4 절 `deploy_obsidian_plugin` 의 한국어 안내** | **가)** 이 일 밖 — 결과 보고에 «남은 것» 으로 · 대기열은 조정자 AI 세션이 정한다 | 나) 이 일에서 사전으로 옮긴다(`Q-521` 의 `scripts/messages/` 와 겹쳐 들이기 차례를 바꾼다) |

## 11. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 판 선언 | 실행 스크립트 8 의 첫 줄이 `#requires -Version 7.0` · pwsh 7 구문 분해 오류 0 |
| V2 | 5.1 의 거절 | `powershell.exe -File <스크립트>` 가 `ScriptRequiresUnmatchedPSVersion` 을 내고 종료 0 이 아니다(Windows) |
| V3 | 동작 무영향 | 회귀 전체 통과 · `sync_all` 뒤 배포 대조(`TestDeployMatrix`) 통과 · pwsh 7 의 `Get-Help` 시험 그대로 통과 |
| V4 | 문서 | `install.md` «필수 패키지» 표 · [install §1.3]<!--r255062187652--> 과 Guide 행이 같은 말을 한다 · `check_all` 새 지적 0 |

## 12. 되돌리기

스크립트 첫 줄 · 시험 · 안내서 커밋을 되돌린다(`git revert`) — 실행 동작은 pwsh 7 에서 바뀌지 않으므로 배포본은 `sync_all` 한 번으로 맞는다.

## 결정

| 날짜 | 무엇 | 누가 · 원문 |
|---|---|---|
| 2026-11-23 | 위임 — 계획 물음 · 사슬 층 승인은 조정자 AI 세션 · 최종 평가 목록 · 끝에 «최종 평가 — Q-523» | 사람 «위임(사슬 승인 포함)»(조정자 물음 «Q-523 에 위임을 줄까요?» 의 답 · 조정자 AI 세션이 전함) |
| 2026-11-23 | 물음 1 ~ 5 모두 «가)» — **5.1 지원을 접는다**(실행 스크립트 첫 줄 `#requires -Version 7.0`) · 배포기 설계에 판을 적지 않음(사슬 · 판 안 고침) · Phase 두 자리 · 시험을 «5.1 의 `#requires` 거절 확인» 과 첫 줄 확인으로 · `deploy_obsidian_plugin` 의 한국어 안내는 이 일 밖(진척 «남은 몫» 한 줄 · 대기열은 만들지 않음 — 5.1 이 거절되면 cp1252 문제는 닿지 않는다) | 조정자 ««Q-523 계획 멈춤» — 물음 1 ~ 5 모두 «가)» 로 승인합니다(위임 · 물음 1 = 길 다) #requires 7).» |
| 2026-11-23 | 조건 — `install.md` · Guide «Windows PowerShell 5.1 의 한국어» 행 · `support_and_limits` 의 판 문구가 «pwsh 7 이상» 으로 서로 맞는다 · 공개본 사용자가 읽는 첫 안내에 «5.1+» 가 남으면 그 자리도 고친다 → `grep` 으로 `Guide/verify.md` «`bootstrap_profile.ps1` 이 버전 오류를 낸다» 를 찾아 «변경 대상» 에 더함(루트 `README.md` 는 이미 `pwsh`) | 조정자 «조건» · 이 세션 |
| 2026-11-23 | 작업 멈춤 승인 · 들이기 — 판 안 올림 · `install/install.ps1` 68 행 주석(«5.1 에서는 `$null`»)을 들이기 전에 고침(5.1 이야기를 빼고 그 줄이 지금 하는 일만) · `deploy_obsidian_plugin` 의 한국어 안내는 «남은 몫» 그대로 | 조정자 ««Q-523 작업 멈춤» 승인(위임) — 이어서 «들이기 단계 시작»» · 위임 결정 «68 행 주석 … 들이기 전에 고칩니다» |
| 2026-11-23 | 장부 — 가지를 이 계획서로 엶(물결 1 · 들이기 차례는 `Q-521` 다음) · 번호 `Phase-deploy.asset_sync-14` · `Phase-deploy.adapters-3` | 조정자 |

## 결과

**2026-11-23 닫았다** — 실행 스크립트 여덟의 첫 줄 `#requires -Version 7.0` · 안내서 셋 «PowerShell 7 이상 · 5.1 은 지원하지 않음» · 시험 `test_powershell_help`(첫 줄 판 선언 · 5.1 의 거절) · `install.ps1` 68 행 주석 · Phase 둘 · 완료 809차.
**판을 올리지 않는다**(`v8.324` 그대로) — 규격 저장소 자신의 설치 · 어댑터 스크립트 첫 줄과 안내서만 바뀌어 따르는 저장소의 검사 · 도구 결과가 달라지지 않는다(사슬 · 규격 조각 · 검사기 그대로).
계획과 달라진 것은 [결과 보고](walkthrough.md)<!--r180594896487--> 가 갖는다.

## 변경이력

- **2026-11-23 (4차)** — 들이기로 닫았다 — «결과» 절(판 안 올림) · `status: closed`(Claude Opus 5.5).

- **2026-11-23 (3차)** — 물음 1 ~ 5 «가)» · 조건 · 장부 번호를 «결정» 절에 · «변경 대상» 에 `Guide/verify.md` 를 더함(Claude Opus 5.5).

- **2026-11-23 (2차)** — 위임 원문을 «승인» 행과 «결정» 절에 적었다(Claude Opus 5.5).

- **2026-11-23** — 최초 작성 — 계획 단계 · 12 파일을 pwsh 7 · 5.1 로 다시 분해 · 코드 페이지별 셈 · 5.1 실행 확인(BOM 사본) · 길 넷 · 물음 다섯(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구문 분해(parse) | 스크립트를 실행하기 전에 문법 단위로 쪼개 읽는 일 — 여기서 실패하면 한 줄도 돌지 않는다 |
| BOM | 파일 맨 앞의 표지 바이트(UTF-8 은 `EF BB BF`) — Windows PowerShell 5.1 은 이것이 없으면 장치의 ANSI 코드 페이지로 읽는다 |
| ANSI 코드 페이지 | Windows 가 언어마다 정한 옛 글자 표 — 한국어 949 · 영어 1252 · 일본어 932 |
| cp949 | 한국어 Windows 의 두 바이트 글자 표 — UTF-8 한글의 끝 바이트가 줄바꿈을 짝으로 삼킬 수 있다 |
| `#requires` | 스크립트가 필요한 PowerShell 판을 밝히는 줄 — 판이 모자라면 실행 전에 거절한다 |
| StrictMode | 없는 변수를 쓰면 오류로 멈추게 하는 PowerShell 설정 |
| Windows PowerShell 5.1 · pwsh 7 | Windows 에 기본으로 든 옛 판(`powershell.exe`)과 따로 까는 새 판(`pwsh`) |
