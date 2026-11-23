#requires -Version 7.0

<#
.SYNOPSIS
  Transform handler: Claude hook declarations (hooks/hooks.json) -> Antigravity hook declarations (~/.gemini/config/hooks.json).
  transform 핸들러: Claude hook 선언(hooks/hooks.json) → Antigravity hook 선언(~/.gemini/config/hooks.json).
.DESCRIPTION
  Contract: deterministic transform, generate only, DO-NOT-EDIT mark, never the reverse direction.
  Differs from the Codex side in four places: hook names at the top level, flat events,
  the harness wraps commands itself, and no SessionStart/SessionEnd.
  The interpreter name is chosen on the deploying machine.

  설계: SDD §18.5.2 (documents/SDD/020_SDD_rule_monitoring/180_harness_port.md)
  계약: 결정적 변환 · 생성만 · DO-NOT-EDIT 표시 · 역방향 금지 (claude_hooks_to_codex 와 같은 계약)

  Codex 쪽과 «네 군데» 가 다르다 — 전부 2026-09-11 실측이다.
   1) 최상위가 이벤트가 «아니라» hook 이름이다. 그 아래에 이벤트가 온다.
   2) PreInvocation·PostInvocation·Stop 은 «평면» 이다 — matcher/hooks 묶음이 없다.
   3) 명령을 harness 가 cmd /c 로 «감싸 준다» — 우리가 감싸면 두 번 감긴다.
   4) SessionStart·SessionEnd 가 «없다». 앞엣것은 PreInvocation 으로 근사하고 뒤엣것은 버린다.
  해석기 이름은 배포하는 장치에서 고른다 — 실행기(sh)는 생성물에 남기지 않는다([DD-RM-85]<!--r679743071955-->).
.PARAMETER Src
  hooks/ directory (source of truth)
  hooks/ 디렉터리 (SoT)
.PARAMETER Dest
  output root (e.g. ~/.gemini/config)
  출력 루트 (예: ~/.gemini/config)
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

$HOOK_NAME = 'ai-agent-skills'

# 원본 hook 줄에 timeout 이 없을 때 두는 초 — 원본에 있으면 그 값이 이긴다(SDD §18.5.2)
$DEFAULT_TIMEOUT = 60

# Claude 이벤트 → Antigravity 이벤트. $null 이면 «그 harness 에 자리가 없다».
$EVENT_MAP = @{
  'SessionStart' = 'PreInvocation'    # 세션 시작이 없다 — 첫 호출로 근사한다(hook 이 스스로 거른다)
  'PostToolUse'  = 'PostToolUse'
  'Stop'         = 'Stop'
  'SessionEnd'   = $null              # 자리가 없다 — SyRS §4 미작성이 갖는다
}

# 묶음(matcher+hooks)을 쓰는 이벤트는 둘뿐이다. 나머지는 평면이다.
# 🔴 이름을 `$GROUPED_EVENTS` 로 «길게» 둔다 — PowerShell 변수는 대소문자를 가리지 «않아서»
#    지역 변수 `$grouped` 가 이 배열을 통째로 덮어썼다(2026-09-11 실사고).
$GROUPED_EVENTS = @('PreToolUse','PostToolUse')

# 🔴 「편집 직후」의 뜻을 옮긴다 — Claude 도구 이름은 그 harness 에 «하나도» 없다.
#    빠뜨리면 아무것도 안 걸리고 오류도 안 난다(조용한 침묵).
$MATCHER_MAP = @{
  'Write|Edit|MultiEdit|NotebookEdit' =
    'replace_file_content|write_to_file|create_file|edit_notebook|delete_file'
}

function Convert-Command([string]$cmd, [string]$root) {
  # ${CLAUDE_PLUGIN_ROOT} → 저장소 절대경로
  # 🔴 `-replace` 를 쓰지 «않는다» — 치환값의 역슬래시가 정규식으로 해석돼 경로가 깨진다.
  $out = $cmd.Replace('${CLAUDE_PLUGIN_ROOT}', $root)
  # ${CLAUDE_PROJECT_DIR} 를 쓰는 «인자» 를 통째로 뺀다 — payload 의 workspacePaths 가 대신한다
  $out = $out -replace '\s--root\s+"[^"]*CLAUDE_PROJECT_DIR[^"]*"', ''
  $out = $out -replace '\s--log\s+"[^"]*CLAUDE_PROJECT_DIR[^"]*"', ''
  # 🔴 cmd.exe /c 를 «붙이지 않는다» — 그 harness 가 이미 감싼다(실측).
  # 🔴 인용을 «없앤다» — 따옴표로 감싼 경로는 **조용히 실패한다**(2026-09-11 실측).
  #    같은 선언 안에서 인용만 다른 둘을 나란히 걸었더니 인용 없는 쪽만 발화했다.
  #    대가: 경로에 «빈칸» 이 있으면 깨진다 — 그 자리는 SyRS §4 미작성이 갖는다.
  return $out.Replace('"', '').Trim()
}

. (Join-Path $PSScriptRoot '../lib/hook_python.ps1')

$srcFile = Join-Path $Src 'hooks.json'
if (-not (Test-Path $srcFile)) { throw (Get-Message 'adapter.hooks_no_source' @{ path = $srcFile }) }
if (-not $RepoRoot) { $RepoRoot = (Resolve-Path (Join-Path $Src '..')).Path }
Assert-HookRepoRootNoSpace $RepoRoot   # 🔴 쓰기 «전» — 공백 경로면 생성물을 쓰지 않고 멈춘다(SDD §18.5)

# 🔴 해석기는 «이 장치» 에서 고른다 — 생성물은 장치마다 따로 만든다([DD-RM-85]<!--r679743071955-->)
$pyName = Get-HookPythonName

$sot = Get-Content $srcFile -Raw | ConvertFrom-Json
$outEvents = [ordered]@{}
$dropped = @()

foreach ($ev in $sot.hooks.PSObject.Properties.Name) {
  if (-not $EVENT_MAP.ContainsKey($ev)) { $dropped += (Get-Message 'adapter.hooks_unknown_event' @{ event = $ev }); continue }
  $target = $EVENT_MAP[$ev]
  if (-not $target) { $dropped += (Get-Message 'adapter.hooks_no_slot' @{ event = $ev }); continue }

  $isGrouped = $GROUPED_EVENTS -contains $target
  $acc = @()
  foreach ($g in $sot.hooks.$ev) {
    $handlers = @()
    foreach ($h in $g.hooks) {
      # 시간 상한은 원본 값을 그대로 옮기고, 없으면 그동안 박아 온 60 을 둔다(SDD §18.5.2 — 그 harness 기본값은 30)
      $t = $DEFAULT_TIMEOUT
      if ($h.PSObject.Properties.Name -contains 'timeout' -and $null -ne $h.timeout) { $t = [int]$h.timeout }
      $handlers += [ordered]@{ type = 'command'; command = (Set-HookPythonName (Convert-Command $h.command $RepoRoot) $pyName); timeout = $t }
    }
    if ($isGrouped) {
      $entry = [ordered]@{}
      $m = '*'
      if ($g.PSObject.Properties.Name -contains 'matcher' -and $g.matcher) {
        $m = if ($MATCHER_MAP.ContainsKey($g.matcher)) { $MATCHER_MAP[$g.matcher] } else { $g.matcher }
      }
      $entry['matcher'] = $m
      $entry['hooks']   = $handlers
      $acc += $entry
    } else {
      $acc += $handlers            # 평면 — 묶음 없이 핸들러를 바로 나열한다
    }
  }
  if ($outEvents.Contains($target)) { $outEvents[$target] = @($outEvents[$target]) + @($acc) }
  else { $outEvents[$target] = @($acc) }
}

# 🔴 «미뤄 둔 환기» 를 꺼내는 자리 — 그 harness 에만 있다.
#    PostToolUse 에서 말하면 도구가 깨지므로 H2 는 모아 두고 여기서 낸다(SDD §18.3).
$drain = Join-Path $RepoRoot 'hooks/agy_notice_drain.py'
if (Test-Path $drain) {
  $cmd = $pyName + ' ' + $drain      # 🔴 인용하지 않는다 — 위 Convert-Command 와 같은 까닭이다
  $entry = [ordered]@{ type = 'command'; command = $cmd; timeout = $DEFAULT_TIMEOUT }
  if ($outEvents.Contains('PostInvocation')) { $outEvents['PostInvocation'] = @($outEvents['PostInvocation']) + @($entry) }
  else { $outEvents['PostInvocation'] = @($entry) }
}

# 🔴 경고를 «비활성 hook 의 이름» 으로 둔다 — 최상위 키는 hook «이름» 자리라
#    `_comment: "문자열"` 을 두면 값이 hook 명세가 아니어서 파일 전체가 파싱에 실패한다.
#    그러면 우리 hook 도 남의 hook 도 «전부» 조용히 죽는다(2026-09-11 실사고).
$WARN = 'DO-NOT-EDIT--generated-by-ai_agent_skills-from-hooks-hooks.json'
$named = [ordered]@{}
$named[$WARN] = [ordered]@{ enabled = $false }
$named[$HOOK_NAME] = $outEvents

$destFile = Join-Path $Dest 'hooks.json'
New-Item -ItemType Directory -Force -Path $Dest | Out-Null
$json = ($named | ConvertTo-Json -Depth 12)
# 🔴 줄끝은 LF 로 고정한다 — 검사 E5 와 같은 선이다
[System.IO.File]::WriteAllText($destFile, ($json -replace "`r`n", "`n") + "`n", (New-Object System.Text.UTF8Encoding($false)))

Write-Host (Get-Message 'adapter.antigravity_written' @{ path = $destFile; count = $outEvents.Keys.Count })
if ($dropped.Count) { Write-Warning (Get-Message 'adapter.antigravity_dropped' @{ items = ($dropped -join ', ') }) }
