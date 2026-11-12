<#
.SYNOPSIS
  규격 저장소의 떼어 낸 작업 폴더(worktree)를 준비하거나 그 폴더 하나만 지운다.

.DESCRIPTION
  설계: DD-TM-12 (documents/SDD/010_SDD_deploy/130_applicator.md §13.9) · DD-SK-12 · 요구: SR-197 · SR-44 · SR-45 · SR-03 · SR-04 · SR-07
  로직은 scripts/spec_worktree.py 가 갖는다 — 이 파일은 진입점이다(시험이 로직을 직접 부른다).
  사람이 미리보기(-DryRun)를 보고 허락한 뒤에 돌린다. 원래 작업 폴더 · 사용자 설정은 바꾸지 않고, 가지는 지우지 않는다.

.EXAMPLE
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ai_agent_skills -Path C:\work\_wt\aas-worker -DryRun
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ai_agent_skills -Path C:\work\_wt\aas-worker
  pwsh install/prepare_spec_worktree.ps1 -Repo C:\work\ai_agent_skills -Path C:\work\_wt\aas-worker -Remove
#>
param(
    [Parameter(Mandatory = $true)][string]$Repo,
    [Parameter(Mandatory = $true)][string]$Path,
    [string]$Branch = '',
    [switch]$DryRun,
    [switch]$Remove
)

$ErrorActionPreference = 'Stop'
$engine = Join-Path (Split-Path -Parent $PSScriptRoot) 'scripts/spec_worktree.py'
$action = if ($Remove) { 'remove' } else { 'prepare' }
$pyArgs = @($engine, $action, '--repo', $Repo, '--path', $Path)
if ($Branch -and -not $Remove) { $pyArgs += @('--branch', $Branch) }
if ($DryRun) { $pyArgs += '--dry-run' }
& python @pyArgs
exit $LASTEXITCODE
