#requires -Version 7.0

<#
.SYNOPSIS
  Prepares a detached working folder (worktree) of the spec repository, or removes just that one folder.
  규격 저장소의 떼어 낸 작업 폴더(worktree)를 준비하거나 그 폴더 하나만 지운다.

.DESCRIPTION
  The logic lives in scripts/spec_worktree.py — this file is the entry point.
  Run it after a person has looked at the preview (-DryRun) and agreed. The original working folder and user settings are not changed, and branches are not deleted.

  설계: DD-TM-12 (documents/SDD/010_SDD_deploy/130_applicator.md §13.9) · DD-SK-12 · 요구: SR-197 · SR-44 · SR-45 · SR-03 · SR-04 · SR-07 · SR-199
  로직은 scripts/spec_worktree.py 가 갖는다 — 이 파일은 진입점이다(시험이 로직을 직접 부른다).
  사람이 미리보기(-DryRun)를 보고 허락한 뒤에 돌린다. 원래 작업 폴더 · 사용자 설정은 바꾸지 않고, 가지는 지우지 않는다.

.EXAMPLE
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ws\ai_agent_skills -DryRun
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ws\ai_agent_skills
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ws\ai_agent_skills -Path C:\work\0.spec_worktrees\aas-worker-20261112 -Remove
  -Path 를 안 주면 <작업공간의 부모>/0.spec_worktrees/<가지 이름> 이다(작업공간 = -Repo 의 부모 · 그 안의 자리는 거부한다).
  지우기에는 -Path 를 준다.
#>
param(
    [Parameter(Mandatory = $true)][string]$Repo,
    [string]$Path = '',
    [string]$Branch = '',
    [switch]$DryRun,
    [switch]$Remove
)

$ErrorActionPreference = 'Stop'
$engine = Join-Path (Split-Path -Parent $PSScriptRoot) 'scripts/spec_worktree.py'
$action = if ($Remove) { 'remove' } else { 'prepare' }
$pyArgs = @($engine, $action, '--repo', $Repo)
if ($Path) { $pyArgs += @('--path', $Path) }
if ($Branch -and -not $Remove) { $pyArgs += @('--branch', $Branch) }
if ($DryRun) { $pyArgs += '--dry-run' }
& python @pyArgs
exit $LASTEXITCODE
