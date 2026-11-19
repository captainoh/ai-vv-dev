#requires -Version 5.1
<#
.SYNOPSIS
  3개 CLI(Claude·Antigravity·Codex) 동기화 래퍼. install.ps1 배포 + 검증 + Claude 후속안내를 한 사이클로 묶는다.
.DESCRIPTION
  완화책 적용(documents/Analysis/multi_cli_concurrent_conflict.md §7 — 아래 번호는 그 문서의 절):
   - §2 런타임 버전 스큐: 편집 후 '단일 명령'으로 3-CLI 재배포해 Codex만 앞서가는 불일치를 줄인다.
   - §4 실행 중 재배포 race: 시작 시 CLI 종료 권고를 출력한다.
   - §5 stale·이중로드: -Prune 실삭제 전 자동으로 -DryRun 미리보기를 먼저 보여주고, 배포 후 -Validate 까지 수행한다.
  ※ 이 스크립트는 '파일시스템 배포'까지만 자동화한다. Claude 는 plugin(directory 소스 라이브 로딩)이라
    install.ps1 배포 대상이 아니며, 세션에서 /reload-plugins 만 실행하면 편집/신규가 반영된다(자동 실행 불가).
    [정정 2026-06-22] 과거 'plugin 캐시 스냅샷 → marketplace update+재설치' 안내는 오류였음(typed_manifest_design §10.4.3 rev.17).
.PARAMETER DryRun
  실제 변경 없이 계획만 출력(배포 미리보기). 이 경우 검증·prune 실삭제는 수행하지 않는다.
.PARAMETER Prune
  source 에서 삭제·개명되어 사라진 stale 배포물을 정리한다. 실삭제 전 자동으로 -DryRun 미리보기를 먼저 출력한다.
.PARAMETER SkipValidate
  배포 후 -Validate(중복 name·댕글링 junction 점검)를 생략한다.
.EXAMPLE
  pwsh install/sync_all.ps1            # 배포 + 검증 + Claude 안내
  pwsh install/sync_all.ps1 -DryRun    # 변경 없이 전체 계획 미리보기
  pwsh install/sync_all.ps1 -Prune     # 삭제 후보 미리보기 → 배포 + stale 정리 + 검증
#>
[CmdletBinding()]
param(
  [switch]$DryRun,
  [switch]$Prune,
  [switch]$SkipValidate
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$InstallScript = Join-Path $PSScriptRoot 'install.ps1'
$RepoRoot      = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path $InstallScript)) { Write-Error "install.ps1 없음: $InstallScript" }

function Write-Head($m) { Write-Host "`n=== $m ===" -ForegroundColor Magenta }

# --- 0) 경쟁 상태 경고 ([multi_cli_concurrent_conflict §4]<!--r740233435815-->) ---
Write-Head "[0/4] 사전 경고"
Write-Host "  실행 중인 CLI가 있으면 copy/junction 재배포·스캔이 충돌(race)할 수 있습니다." -ForegroundColor Yellow
Write-Host "  가능하면 Claude · Antigravity · Codex 를 모두 종료한 뒤 진행하세요." -ForegroundColor Yellow

# --- 1) prune 미리보기 ([multi_cli_concurrent_conflict §5]<!--r740233435815-->) — 실삭제 전 항상 후보 먼저 ---
if ($Prune -and -not $DryRun) {
  Write-Head "[1/4] -Prune 삭제 후보 미리보기 (-DryRun, 실삭제 아님)"
  & $InstallScript -Prune -DryRun
} else {
  Write-Head "[1/4] prune 미리보기 (해당 없음)"
}

# --- 2) 배포 ([multi_cli_concurrent_conflict §2]<!--r740233435815-->: install.ps1 단일 호출로 codex junction / gemini copy / directives merge-block / transform) ---
Write-Head "[2/4] 배포 (install.ps1)"
$deployArgs = @{}
if ($DryRun) { $deployArgs['DryRun'] = $true }
if ($Prune)  { $deployArgs['Prune']  = $true }
& $InstallScript @deployArgs

# --- 3) 검증 ([multi_cli_concurrent_conflict §5]<!--r740233435815-->: 중복 name / 댕글링 junction) ---
#     🔴 그 종료 코드를 «넘겨받는다» — 안에서 부른 스크립트의 `exit 1` 은 여기서 읽지 않으면 사라진다(Q-479 · 설계 [DD-TM-01]<!--r504749541962--> 의 «-Validate» 계약).
#        안내(4단계)는 마저 찍고 끝에서 그 값으로 끝난다.
$validateExit = 0
if ($SkipValidate -or $DryRun) {
  Write-Head "[3/4] 검증 (건너뜀)"
} else {
  Write-Head "[3/4] 검증 (install.ps1 -Validate)"
  & $InstallScript -Validate
  $validateExit = $LASTEXITCODE
}

# --- 4) Claude 후속 작업 안내 (directory 소스 라이브 — install.ps1 비대상, reload 만 필요) ---
Write-Head "[4/4] Claude Code 후속 작업 (세션 내 수동 — 자동 불가)"
Write-Host "  Claude 는 plugin(directory 소스 라이브 로딩)이라 위 install.ps1 배포 대상이 아닙니다." -ForegroundColor Cyan
Write-Host "  편집/신규 스킬 반영은 Claude Code 세션에서 reload 만 하면 됩니다(재설치 불필요):" -ForegroundColor Cyan
Write-Host "    /reload-plugins"
Write-Host "  (최초 1회만: /plugin marketplace add $RepoRoot  →  /plugin install ai-vv-dev)" -ForegroundColor DarkGray

if ($validateExit -ne 0) {
  Write-Host "`n동기화는 끝났으나 검증에 결손이 있다 — 위 [3/4] 의 WARNING 을 확인할 것 (종료 코드 $validateExit)" -ForegroundColor Yellow
  exit $validateExit
}
Write-Host "`n동기화 사이클 완료. (커밋·푸시는 사용자가 직접 수행)" -ForegroundColor Green
