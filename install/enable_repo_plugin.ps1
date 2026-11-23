#requires -Version 7.0

<#
.SYNOPSIS
  Turns the plugin on or off per repository — changes only one key in that repository's local settings.
  저장소마다 꾸러미(plugin)를 켜거나 끈다 — 그 저장소의 로컬 설정 열쇠 하나만 바꾼다.

.DESCRIPTION
  The logic lives in scripts/repo_plugin.py — this file is the entry point.
  Run it after a person has looked at the preview (-DryRun) and agreed. User settings and install records are not changed.

  설계: DD-TM-11 (documents/SDD/010_SDD_deploy/130_applicator.md §13.8) · 요구: SR-192 · SR-03 · SR-04 · SR-07
  로직은 scripts/repo_plugin.py 가 갖는다 — 이 파일은 진입점이다(시험이 로직을 직접 부른다).
  사람이 미리보기(-DryRun)를 보고 허락한 뒤에 돌린다. 사용자 설정 · 설치 기록은 바꾸지 않는다.

.EXAMPLE
  pwsh install/enable_repo_plugin.ps1 -Repo C:\work\repoA -DryRun
  pwsh install/enable_repo_plugin.ps1 -Repo C:\work\repoA
  pwsh install/enable_repo_plugin.ps1 -Repo C:\work\repoA -Disable
#>
param(
    [Parameter(Mandatory = $true)][string]$Repo,
    [ValidateSet('local')][string]$Scope = 'local',
    [switch]$DryRun,
    [switch]$Disable
)

$ErrorActionPreference = 'Stop'
$engine = Join-Path (Split-Path -Parent $PSScriptRoot) 'scripts/repo_plugin.py'
$action = if ($Disable) { 'disable' } else { 'enable' }
$pyArgs = @($engine, $action, '--repo', $Repo)
if ($DryRun) { $pyArgs += '--dry-run' }
& python @pyArgs
exit $LASTEXITCODE
