#requires -Version 5.1

<#
.SYNOPSIS
  Transform handler: Claude hook declarations (hooks/hooks.json) -> Codex hook declarations (~/.codex/hooks.json).
  transform 핸들러: Claude hook 선언(hooks/hooks.json) → Codex hook 선언(~/.codex/hooks.json).
.DESCRIPTION
  Contract: deterministic transform, generate only, DO-NOT-EDIT mark, never the reverse direction.
  Moves four axes: top-level keys, matchers, commands (${CLAUDE_PLUGIN_ROOT} as an absolute path),
  and drops arguments that use ${CLAUDE_PROJECT_DIR}. Timeouts are copied as they are.
  The interpreter name is chosen on the deploying machine.

  설계: SDD §18.5.2 (documents/SDD/020_SDD_rule_monitoring/180_harness_port.md)
  계약: 결정적 변환 · 생성만 · DO-NOT-EDIT 표시 · 역방향 금지 (agents_to_codex_toml 과 같은 계약)

  네 축을 옮긴다 —
   1) 최상위: $comment 를 버리고 description 을 넣는다. Codex 는 그 둘만 받는다(실측).
   2) matcher: Claude 도구 이름은 Codex 에 없다. 「편집 직후」를 apply_patch 로 옮긴다.
   3) 명령: ${CLAUDE_PLUGIN_ROOT} 를 절대경로로 박는다. cmd.exe /c 는 commandWindows 에만 감싼다(직접 spawn 회피 · 2026-09-18).
   4) ${CLAUDE_PROJECT_DIR} 를 쓰는 인자는 «뺀다» — payload 의 cwd 가 대신한다(§18.5.1).
  그리고 시간 상한(timeout)은 원본에 있으면 그 값 그대로 옮긴다 — 없으면 칸을 만들지 않는다(§18.5.2).
  해석기 이름은 배포하는 장치에서 고른다 — POSIX 칸(command)만 그 이름 · Windows 칸은 python 그대로([DD-RM-85]<!--r679743071955-->).
.PARAMETER Src
  hooks/ directory (source of truth)
  hooks/ 디렉터리 (SoT)
.PARAMETER Dest
  output root (e.g. ~/.codex)
  출력 루트 (예: ~/.codex)
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory)][string]$Src,
  [Parameter(Mandatory)][string]$Dest,
  [string]$Format = 'json',
  [string]$RepoRoot,
  [string]$Language
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# 안내의 언어 — 배포기가 고른 언어를 받는다 · project 차례를 구하지 않는다([DD-TM-14]<!--r171647537070-->)
. (Join-Path $PSScriptRoot '../../install/lib/messages.ps1')
$null = Initialize-MessageLanguage $Language -Quiet

# Codex 가 받는 이벤트만 옮긴다. 그 밖의 이름은 조용히 버리지 «않고» 알린다.
$KNOWN = @('SessionStart','PostToolUse','Stop','SessionEnd','UserPromptSubmit','PreToolUse')

# 🔴 「편집 직후」의 뜻을 옮긴다 — Claude 도구 이름을 그대로 두면 아무것도 안 걸린다.
$MATCHER_MAP = @{ 'Write|Edit|MultiEdit|NotebookEdit' = 'apply_patch' }

function Convert-Command([string]$cmd, [string]$root) {
  # ${CLAUDE_PLUGIN_ROOT} → 저장소 절대경로
  # 🔴 `-replace` 를 쓰지 «않는다» — 치환값의 역슬래시가 정규식으로 해석돼 경로가 깨진다.
  $out = $cmd.Replace('${CLAUDE_PLUGIN_ROOT}', $root)
  # ${CLAUDE_PROJECT_DIR} 를 쓰는 «인자» 를 통째로 뺀다 — payload 의 cwd 가 대신한다
  $out = $out -replace '\s--root\s+"[^"]*CLAUDE_PROJECT_DIR[^"]*"', ''
  $out = $out -replace '\s--log\s+"[^"]*CLAUDE_PROJECT_DIR[^"]*"', ''
  # 인용을 없앤다 — Codex 는 직접 spawn 이라 인용이 실패의 원인이 됐다(실측 2026-09-11)
  $out = $out.Replace('"', '')
  # 🔴 cmd.exe 를 여기서 «붙이지 않는다» — 그 자리는 commandWindows 다(호출부).
  #    붙여 두면 macOS·Linux 에서 cmd.exe 를 찾지 못해 hook 이 «조용히» 전부 죽는다(2026-09-18 실측).
  return $out
}

. (Join-Path $PSScriptRoot '../lib/hook_python.ps1')

$srcFile = Join-Path $Src 'hooks.json'
if (-not (Test-Path $srcFile)) { throw (Get-Message 'adapter.hooks_no_source' @{ path = $srcFile }) }
if (-not $RepoRoot) { $RepoRoot = (Resolve-Path (Join-Path $Src '..')).Path }
Assert-HookRepoRootNoSpace $RepoRoot   # 🔴 쓰기 «전» — 공백 경로면 생성물을 쓰지 않고 멈춘다(SDD §18.5)

# 🔴 POSIX 칸의 해석기는 «이 장치» 에서 고른다 — 실행기(sh)는 생성물에 남기지 않는다.
#    Windows 칸은 cmd.exe 라 실행기를 못 돌리고, 이름은 python 그대로 둔다([DD-RM-85]<!--r679743071955-->).
$pyName = Get-HookPythonName

$sot = Get-Content $srcFile -Raw | ConvertFrom-Json
$outHooks = [ordered]@{}
$skipped = @()

foreach ($ev in $sot.hooks.PSObject.Properties.Name) {
  if ($KNOWN -notcontains $ev) { $skipped += $ev; continue }
  $groups = @()
  foreach ($g in $sot.hooks.$ev) {
    $entry = [ordered]@{}
    if ($g.PSObject.Properties.Name -contains 'matcher' -and $g.matcher) {
      $m = if ($MATCHER_MAP.ContainsKey($g.matcher)) { $MATCHER_MAP[$g.matcher] } else { $g.matcher }
      $entry['matcher'] = $m
    }
    $hs = @()
    foreach ($h in $g.hooks) {
      $c = Convert-Command $h.command $RepoRoot
      # command = POSIX 꼴 · commandWindows = cmd.exe 로 감싼 꼴. Codex 가 플랫폼에 맞게 고른다.
      $posix = Set-HookPythonName $c $pyName
      $win = Set-HookPythonName $c 'python'
      $handler = [ordered]@{ type = 'command'; command = $posix; commandWindows = "cmd.exe /c $win" }
      # 시간 상한은 원본에 있을 때만 그 값 그대로 옮긴다 — 없으면 칸을 만들지 않는다(Codex 기본 600초 · SDD §18.5.2)
      if ($h.PSObject.Properties.Name -contains 'timeout' -and $null -ne $h.timeout) { $handler['timeout'] = [int]$h.timeout }
      $hs += $handler
    }
    $entry['hooks'] = $hs
    $groups += $entry
  }
  $outHooks[$ev] = $groups
}

$doc = [ordered]@{
  description = 'DO-NOT-EDIT — ai_agent_skills 가 hooks/hooks.json 에서 생성한다. 고칠 곳은 그쪽이다.'
  hooks       = $outHooks
}

$destFile = Join-Path $Dest 'hooks.json'
New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$json = ($doc | ConvertTo-Json -Depth 12)
# 🔴 줄끝은 LF 로 고정한다 — 검사 E5 와 같은 선이다
[System.IO.File]::WriteAllText($destFile, ($json -replace "`r`n", "`n") + "`n", (New-Object System.Text.UTF8Encoding($false)))

Write-Host (Get-Message 'adapter.codex_written' @{ path = $destFile; count = $outHooks.Keys.Count })
if ($skipped.Count) { Write-Warning (Get-Message 'adapter.codex_skipped' @{ items = ($skipped -join ', ') }) }
