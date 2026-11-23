#requires -Version 7.0

<#
.SYNOPSIS
  Applies the working-style profile (profiles/) — reproduces rules, settings and MCP on a new machine.
  작업방식 프로필(profiles/) 적용기. 새 장치에 규약·설정·MCP 를 재현한다.
.DESCRIPTION
  Unlike install.ps1 (a file-system deployer), this script is an applicator:
  profile assets do not take effect by placing files — settings.patch.json must be merged,
  mcp/servers.yaml must run `claude mcp add`, and CLAUDE.template.md goes to the workspace root.
  It never edits ~/.claude.json directly (machine and account values live in that file).
  Needs PowerShell 7 (ConvertFrom-Json -AsHashtable).

  설계: documents/Works/workspace_profile_portability/work_plan.md

  install.ps1 이 '파일시스템 배포기'인 것과 달리, 이 스크립트는 '적용기'다.
  profiles/ 의 자산은 파일을 놓는다고 적용되지 않기 때문이다 —
    - settings.patch.json → 기존 설정과 '병합'해야 한다(덮어쓰면 사용자 설정이 사라진다)
    - mcp/servers.yaml    → `claude mcp add` '명령을 실행'해야 한다
    - CLAUDE.template.md  → 작업공간 루트라는 '가변 경로'에 놓여야 한다

  ※ ~/.claude.json 을 직접 편집하지 않는다. machineID·userID·oauthAccount 등
    장치·계정 고유 값이 같은 파일에 있어 직접 쓰면 오염 위험이 있다.

  ※ PowerShell 7 이 필요한 이유: JSON 병합에 ConvertFrom-Json -AsHashtable(6.0+)을 쓴다.
    5.1 에서 PSCustomObject 를 재귀 병합하는 코드는 길고 깨지기 쉬워, 버전을 명시적으로
    요구해 실패를 이른 시점에 분명하게 만든다.
.PARAMETER WorkspaceRoot
  Workspace root (required) — the ${WORKSPACE_ROOT} value and where CLAUDE.md and .claude/ are placed.
  작업공간 루트(필수). ${WORKSPACE_ROOT} 치환값이자 CLAUDE.md·.claude/ 의 배치 기준.
.PARAMETER DryRun
  Print what would be done without changing anything.
  실제 변경 없이 수행할 작업만 출력.
.PARAMETER SkipMcp
  Skip the MCP registration step.
  MCP 등록 단계를 건너뛴다.
.PARAMETER Validate
  Check the result (settings keys, CLAUDE.md placement, MCP connection).
  적용 결과 점검(설정 키 존재·CLAUDE.md 배치·MCP 연결).
.PARAMETER Language
  Language code of the on-screen guidance (e.g. en, ko) — only languages with a catalog in scripts/messages/. English if not given.
  What is applied (templates, fragments) does not depend on the language.
  안내 문장의 언어 코드(예: en · ko) — scripts/messages/ 에 사전이 있는 언어만. 주지 않으면 영어([DD-TM-14]<!--r171647537070-->).
  적용하는 내용(템플릿 · 조각)은 언어와 무관하다 — 바뀌는 것은 화면 안내뿐이다.
.EXAMPLE
  pwsh install/bootstrap_profile.ps1 -WorkspaceRoot D:\AI_WorkSpace -DryRun
  pwsh install/bootstrap_profile.ps1 -WorkspaceRoot D:\AI_WorkSpace
  pwsh install/bootstrap_profile.ps1 -WorkspaceRoot D:\AI_WorkSpace -Validate
#>
[CmdletBinding()]
param(
  [Parameter(Mandatory = $true)]
  [string]$WorkspaceRoot,
  [switch]$DryRun,
  [switch]$SkipMcp,
  [switch]$Validate,
  [string]$Language
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot    = Split-Path -Parent $PSScriptRoot     # install/ 의 상위 = repo root
$ProfilesDir = Join-Path $RepoRoot 'profiles'

function Write-Step($m) { Write-Host "[profile] $m" -ForegroundColor Green }
function Write-Plan($m) { Write-Host "    - $m"     -ForegroundColor Cyan }
function Write-Skip($m) { Write-Host "    (skip) $m" -ForegroundColor DarkGray }
function Write-Warn($m) { Write-Host "    (!) $m"    -ForegroundColor Yellow }

function Resolve-Abs([string]$p) { return [System.IO.Path]::GetFullPath($p) }

# 안내의 언어 — 설치 인자 하나로만 고른다 · 없으면 영어 · 첫머리에 고르는 법([DD-TM-14]<!--r171647537070-->)
. (Join-Path $PSScriptRoot 'lib/messages.ps1')
$null = Initialize-MessageLanguage $Language

# 텍스트를 '있는 그대로' 쓴다(UTF-8, BOM 없음).
#   ※ Set-Content 를 쓰면 안 된다 — 값 끝에 개행을 자동으로 덧붙이기 때문에,
#     쓴 직후 다시 읽어 원본과 비교하면 한 글자가 달라 매번 '변경됨'이 되어 멱등이 깨진다(실제 발생).
#     JSON 쪽은 파싱→재직렬화 결과끼리 비교하므로 이 문제가 드러나지 않는다.
function Write-TextExact([string]$path, [string]$content) {
  [System.IO.File]::WriteAllText($path, $content, (New-Object System.Text.UTF8Encoding($false)))
}

# merge-block 의 인식 · 교체는 배포기와 한 벌이다 — [DD-TM-05]<!--r739298124456-->
. (Join-Path $PSScriptRoot 'lib/merge_block.ps1')

# --- 0. 플랫폼 상수 — 배포기(install.ps1 의 «0. 플랫폼 상수»)와 «같은 판정» 이다 (2026-09-18) ---
# 🔴 macOS·Linux 의 pwsh 에는 USERPROFILE 이 «없다» — 비면 Join-Path 가 상대경로를 내어
#    홈이 아니라 «현재 폴더 밑» 에 설정을 쓴다(2026-09-18 실측).
$script:UserHome = if ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }

# --- 0. 사전 점검 ---
if (-not (Test-Path $ProfilesDir)) { Write-Error (Get-Message 'bootstrap.no_profiles' @{ path = $ProfilesDir }) }
$WorkspaceRoot = Resolve-Abs $WorkspaceRoot
if (-not (Test-Path $WorkspaceRoot)) {
  if ($DryRun) { Write-Warn (Get-Message 'bootstrap.no_workspace_dryrun' @{ path = $WorkspaceRoot }) }
  else { Write-Error (Get-Message 'bootstrap.no_workspace' @{ path = $WorkspaceRoot }) }
}

Write-Step "repo   = $RepoRoot"
Write-Step "workspace = $WorkspaceRoot"
if ($DryRun) { Write-Step (Get-Message 'bootstrap.dryrun') }

# ─────────────────────────────────────────────────────────────
# helper: 플레이스홀더 치환
#   profiles/ 안에는 절대경로를 절대 적지 않는다. 적는 순간 그 장치 전용 프로필이 된다.
# ─────────────────────────────────────────────────────────────
function Expand-Placeholder([string]$text) {
  $out = $text -replace [regex]::Escape('${REPO_ROOT}'),      ($RepoRoot      -replace '\\', '\\')
  $out = $out  -replace [regex]::Escape('${WORKSPACE_ROOT}'), ($WorkspaceRoot -replace '\\', '\\')
  return $out
}

# 문자열(비 JSON) 용 — 이스케이프 없이 그대로
function Expand-PlaceholderRaw([string]$text) {
  $out = $text -replace [regex]::Escape('${REPO_ROOT}'),      $RepoRoot
  $out = $out  -replace [regex]::Escape('${WORKSPACE_ROOT}'), $WorkspaceRoot
  return $out
}

# 파싱된 자료구조를 순회하며 문자열 값에만 치환한다.
#
#   ※ YAML 은 반드시 '파싱한 뒤에' 치환해야 한다.
#     텍스트 단계에서 Windows 경로를 끼워 넣으면 그 값이 YAML 문법으로 해석된다 —
#     큰따옴표 스칼라 안의 "C:\Users\..." 에서 \U 가 8자리 유니코드 이스케이프로 읽혀
#     "did not find expected hexadecimal number" 로 파싱이 깨진다(실제 발생).
#     JSON 쪽은 Expand-Placeholder 가 백슬래시를 \\ 로 이스케이프해 같은 함정을 피한다.
function Expand-PlaceholderDeep($node) {
  if ($node -is [string]) { return Expand-PlaceholderRaw $node }
  if ($node -is [hashtable]) {
    foreach ($k in @($node.Keys)) { $node[$k] = Expand-PlaceholderDeep $node[$k] }
    return $node
  }
  if ($node -is [System.Collections.IList]) {
    for ($i = 0; $i -lt $node.Count; $i++) { $node[$i] = Expand-PlaceholderDeep $node[$i] }
    return $node
  }
  return $node
}

# ─────────────────────────────────────────────────────────────
# helper: 해시테이블 재귀 병합 (patch 가 base 를 덮어쓰되, base 의 다른 키는 보존)
#   '$' 로 시작하는 키($comment 등)는 주석이므로 병합 대상에서 제외한다.
# ─────────────────────────────────────────────────────────────
function Merge-Hashtable($base, $patch) {
  if ($null -eq $base) { $base = @{} }
  foreach ($k in $patch.Keys) {
    if ($k.StartsWith('$')) { continue }
    if ($base.ContainsKey($k) -and ($base[$k] -is [hashtable]) -and ($patch[$k] -is [hashtable])) {
      $base[$k] = Merge-Hashtable $base[$k] $patch[$k]
    } else {
      $base[$k] = $patch[$k]
    }
  }
  return $base
}

# ─────────────────────────────────────────────────────────────
# helper: JSON 설정 파일에 patch 병합 (멱등)
# ─────────────────────────────────────────────────────────────
function Invoke-JsonPatch([string]$patchFile, [string]$destFile) {
  if (-not (Test-Path $patchFile)) { Write-Skip (Get-Message 'bootstrap.no_patch' @{ path = $patchFile }); return }

  $patchRaw  = Expand-Placeholder (Get-Content -Raw -Path $patchFile)
  $patch     = $patchRaw | ConvertFrom-Json -AsHashtable

  $existing  = @{}
  $before    = ''
  if (Test-Path $destFile) {
    $before   = Get-Content -Raw -Path $destFile
    $existing = $before | ConvertFrom-Json -AsHashtable
  }

  $merged = Merge-Hashtable $existing $patch
  $after  = ($merged | ConvertTo-Json -Depth 20)

  # 멱등 판정: 의미가 같은지 보려면 기존 내용도 같은 방식으로 다시 직렬화해 비교한다
  #   (들여쓰기·키 순서 차이로 매번 '변경됨'이 나오는 것을 막는다)
  $beforeNorm = if ($before) { ($before | ConvertFrom-Json -AsHashtable | ConvertTo-Json -Depth 20) } else { '' }
  if ($beforeNorm -eq $after) { Write-Skip (Get-Message 'bootstrap.already_applied' @{ path = $destFile }); return }

  Write-Plan (Get-Message 'bootstrap.merge_settings' @{ path = $destFile })
  foreach ($k in $patch.Keys) { if (-not $k.StartsWith('$')) { Write-Plan "    · $k" } }

  if (-not $DryRun) {
    $parent = Split-Path -Parent $destFile
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    if (Test-Path $destFile) {
      # install.ps1 의 관례를 따라 타임스탬프 백업(다회 실행 시 백업 덮어쓰기 방지)
      $stamp = (Get-Date -Format 'yyyyMMdd_HHmmss')
      Copy-Item -LiteralPath $destFile -Destination "${destFile}.bak-pre-aiskills_$stamp"
    }
    Write-TextExact $destFile $after
  }
}

# ─────────────────────────────────────────────────────────────
# 1. Claude 전역 설정 (model · theme · marketplace 등록)
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.head_global')
if (-not $Validate) {
  Invoke-JsonPatch (Join-Path $ProfilesDir 'claude/settings.patch.json') `
                   (Join-Path $script:UserHome '.claude/settings.json')
}

# ─────────────────────────────────────────────────────────────
# 2. 작업공간 설정 (outputStyle)
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.head_workspace')
if (-not $Validate) {
  Invoke-JsonPatch (Join-Path $ProfilesDir 'claude/settings.local.patch.json') `
                   (Join-Path $WorkspaceRoot '.claude/settings.local.json')
}

# ─────────────────────────────────────────────────────────────
# 3. 작업 원칙 배치 (CLAUDE.md · GEMINI.md)
#   기존 파일을 덮어쓰지 않는다 — 부록 A 에 사용자가 쓴 내용이 있을 수 있다.
#   그래서 marker 구간만 갈아 끼운다(merge-block). 마커 밖은 손대지 않는다.
#
#   ※ 옛 설계는 '같으면 skip, 다르면 .new 로 저장해 사용자에게 비교를 맡긴다' 였으나 기각됐다 —
#     이식은 되지만 유지가 안 된다. 규칙이 바뀔 때마다 사용자가 매번 손으로 병합해야 하고,
#     한 번 미루면 두 파일이 갈라진다(실제로 CLAUDE.md ↔ GEMINI.md 가 한 달 가까이 어긋났다).
#     설계: [SDD_deploy §13.2]<!--r592819346003-->(documents/SDD/010_SDD_deploy.md)
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.head_principles')

# 마커는 전역 메모리의 '# >>> ai_agent_skills >>>' 와 일부러 다르게 둔다.
#   두 파일이 서로 다른 것을 관리하므로 마커가 같으면 혼동되고,
#   HTML 주석은 마크다운으로 읽을 때 화면에 보이지 않는다.
$MarkerBegin = '<!-- >>> ai_agent_skills profile >>> -->'
$MarkerEnd   = '<!-- <<< ai_agent_skills profile <<< -->'

# 최초 배치 때만 만드는 '사용자 소유' 뼈대. 이후 실행은 마커 구간만 건드리므로 여기는 그대로 남는다.
$Skeleton = @'

## 변경이력

> 새 항목이 위, 기존 항목이 아래에 오도록 쓰고 항목 사이를 빈 줄로 구분한다([12]·[18]).
> 과거 항목의 수치는 그때의 사실이므로 고치지 않는다([21]).

- (날짜) — 부트스트랩으로 작업 원칙 최초 배치.

---

## 부록 A — 이 작업공간 고유 규약

> **여기부터가 각자의 것이다.** 부트스트랩은 마커 밖을 손대지 않는다.
> 위 원칙과 충돌하면 **부록이 우선**한다(더 좁은 범위가 이긴다).

### A-1. 언어·프레임워크별 도구

- (예: Flutter → `[3.4]` 는 `dart run build_runner build --delete-conflicting-outputs`, `[16]` 은 `dart analyze <file>`)
- (예: Python → `[16]` 은 `ruff check <file>`)

### A-2. CLI 고유 절차

- (예: Antigravity 아티팩트는 기본 저장 방식을 따르되 `documents` 하위 사본을 함께 만든다 — `[3.6]`)

### A-3. 이 작업공간만의 관행

- (예: 특정 repo 의 스키마는 마이그레이션 파일로만 변경한다)
'@

# 배치 대상 — CLI 마다 읽는 파일이 다르므로 같은 원칙을 여러 파일에 주입한다.
#   수동 동기화는 반드시 실패한다: 실제로 CLAUDE.md 에 2026-07-24 추가된 [21] 스냅샷 예외가
#   GEMINI.md 에는 반영되지 않은 채 한 달 가까이 갈라져 있었다.
#   각 파일의 마커 밖(CLI 고유 메모·부록)은 그대로 보존되므로 CLI 특성은 유지된다.
$WorkspaceDocs = @('CLAUDE.md', 'GEMINI.md')

# 한 파일에 작업 원칙 블록을 넣는다. 인식 · 교체는 공용 함수가 한다 — 마커 밖은 바이트 그대로([DD-TM-05]<!--r739298124456-->).
#   함수로 둔 까닭은 시험이다 — 스크립트 본문에 있으면 적용 전체를 돌려야만 부를 수 있었다(2026-09-15).
#   `$tail` 은 «최초 배치» 때 블록 뒤에 붙이는 사용자 소유 뼈대다 — 저장소 `AGENTS.md` 는 뼈대가 없어 '' 를 준다.
#   🔴 이름을 `$skeleton` 으로 두지 않는다 — PowerShell 변수는 대소문자를 가리지 않아 `$Skeleton` 과 한 변수가 된다.
function Invoke-ProfileMerge([string]$dest, [string]$block, [string]$docName, [string]$tail = $Skeleton) {
  $existing = if (Test-Path $dest) { Get-Content -Raw -Path $dest } else { '' }
  if ($null -eq $existing) { $existing = '' }   # 빈 파일은 -Raw 가 $null 을 준다
  $m = Merge-MarkerBlock $existing $MarkerBegin $MarkerEnd $block

  $result = $null
  if ($m.State -eq 'pair') {
    $result = $m.Text
    if ($result -eq $existing) { Write-Skip (Get-Message 'bootstrap.up_to_date' @{ path = $dest }); $result = $null }
    else { Write-Plan (Get-Message 'bootstrap.principles_update' @{ path = $dest }) }
  } elseif ($m.State -eq 'broken') {
    # 🔴 끝 마커가 없으면 고치지 않는다 — 블록을 얹으면 다음 실행이 그 사이의 사용자 내용을 지울 수 있다
    Write-Warn (Get-Message 'bootstrap.no_end_marker' @{ doc = $docName; path = $dest })
  } elseif ($existing.Trim().Length -gt 0) {
    # 적용기의 배치 정책 — 마커가 없는 기존 파일은 사용자 내용을 버리지 않고, 블록을 위에 얹는다(배포기는 뒤)
    Write-Plan (Get-Message 'bootstrap.add_marker_block' @{ doc = $docName; path = $dest })
    Write-Warn (Get-Message 'bootstrap.tidy_existing')
    $result = $m.Wrapped + "`n`n" + $existing
  } else {
    if ($tail) { Write-Plan (Get-Message 'bootstrap.first_place_with_tail' @{ path = $dest }) }
    else       { Write-Plan (Get-Message 'bootstrap.first_place' @{ path = $dest }) }
    $result = $m.Wrapped + "`n" + $tail
  }

  if ($result -and -not $DryRun) {
    if (Test-Path $dest) {
      $stamp = (Get-Date -Format 'yyyyMMdd_HHmmss')
      Copy-Item -LiteralPath $dest -Destination "${dest}.bak-pre-aiskills_$stamp"
    }
    Write-TextExact $dest $result
  }
}

# Antigravity — 작업공간 `GEMINI.md` 를 앞에서부터 이 바이트까지만 싣는다(2026-09-15 대화형 실측).
#   넘친 꼬리는 소리 없이 빠지고, 가장 먼저 빠지는 것이 «위 원칙보다 우선» 하는 부록 A 다.
#   🔴 시험(`tests/test_integration.py` 의 `ANTIGRAVITY_DOC_LIMIT`)과 같은 값이어야 한다 — 다르면 한쪽만 운다.
#   설계: [SDD_deploy §13.3.1]<!--r216361529123--> 곁 «Antigravity 쪽 크기»(DD-TM-06 · 요구 SR-219)
$AntigravityDocLimit = 24000

# 파일 «전체» 를 잰다 — 마커 구간 뒤에 마커 밖 꼬리가 붙는다. 넘으면 알리고 $false — `-Validate` 가 그 값으로 실패한다.
#   함수로 둔 까닭은 적용 뒤와 `-Validate` 가 같은 판정을 쓰게 하려는 것이다 — 따로 재면 한쪽만 고쳐진다.
function Test-AntigravityDocSize([string]$path) {
  if (-not (Test-Path -LiteralPath $path)) { return $true }
  $n = (Get-Item -LiteralPath $path).Length
  if ($n -gt $AntigravityDocLimit) {
    Write-Warn (Get-Message 'bootstrap.gemini_too_big' @{ bytes = $n; limit = $AntigravityDocLimit; path = $path })
    return $false
  }
  return $true
}

# Codex — 같은 구간을 작업공간의 저장소마다 `AGENTS.md` 에도 넣는다([DD-TM-06]<!--r216361529123-->).
#   Codex 는 루트 표지가 `.git` 이라, 저장소 폴더에서 연 세션이 작업공간 루트의 파일을 읽지 않는다(2026-09-26 실측).
#   🔴 git 추적에서 뺀다 — 작업공간 층은 «적용» 산출물이라 장치에만 둔다(ADR-0040).
#   🔴 이미 추적 중인 `AGENTS.md` 에는 쓰지 않는다 — 쓰면 커밋 대상이 된다.
$CodexDocLimit     = 32768   # Codex `project_doc_max_bytes` 기본값 — 프로젝트 층을 «합쳐서» 이 값에서 자른다
$RepoAgentsExclude = @('/AGENTS.md', '/AGENTS.md.bak-pre-aiskills_*')

function Get-WorkspaceRepos {
  # 작업공간 루트 «바로 아래» 에서 `.git` 을 가진 폴더 — Codex 가 프로젝트 루트로 삼는 자리와 같다
  return @(Get-ChildItem -LiteralPath $WorkspaceRoot -Directory -Force -ErrorAction SilentlyContinue |
    Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName '.git') })
}

function Test-GitTracked([string]$repo, [string]$rel) {
  & git -C $repo ls-files --error-unmatch -- $rel *> $null
  return ($LASTEXITCODE -eq 0)
}

function Add-GitExclude([string]$repo, [string[]]$patterns) {
  $gitDir = Join-Path $repo '.git'
  if (-not (Test-Path -LiteralPath $gitDir -PathType Container)) {
    # worktree · submodule 은 `.git` 이 파일이라 제외 목록이 다른 자리에 있다 — 여기서 다루지 않는다
    Write-Warn (Get-Message 'bootstrap.cannot_exclude' @{ path = $repo })
    return
  }
  $ex   = Join-Path $gitDir 'info/exclude'
  $raw  = if (Test-Path -LiteralPath $ex) { [System.IO.File]::ReadAllText($ex) } else { '' }
  $have = $raw -split "`r?`n"
  $add  = @($patterns | Where-Object { $have -notcontains $_ })
  if ($add.Count -eq 0) { return }
  Write-Plan (Get-Message 'bootstrap.exclude_added' @{ file = $ex; items = ($add -join ' · ') })
  if ($DryRun) { return }
  New-Item -ItemType Directory -Force -Path (Split-Path -Parent $ex) | Out-Null
  # 🔴 끝 줄바꿈이 없는 파일에 그대로 붙이면 마지막 줄과 한 줄이 된다
  $sep = if ($raw.Length -gt 0 -and -not $raw.EndsWith("`n")) { "`n" } else { '' }
  [System.IO.File]::AppendAllText($ex, $sep + ($add -join "`n") + "`n")
}

function Invoke-RepoAgentsMerge([string]$block) {
  if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Warn (Get-Message 'bootstrap.no_git')
    return
  }
  foreach ($r in Get-WorkspaceRepos) {
    $dest = Join-Path $r.FullName 'AGENTS.md'
    if (Test-GitTracked $r.FullName 'AGENTS.md') {
      Write-Warn (Get-Message 'bootstrap.agents_tracked' @{ repo = $r.Name })
      continue
    }
    Add-GitExclude $r.FullName $RepoAgentsExclude
    Invoke-ProfileMerge $dest $block "$($r.Name)/AGENTS.md" ''
    if ((-not $DryRun) -and (Test-Path -LiteralPath $dest)) {
      $n = (Get-Item -LiteralPath $dest).Length
      if ($n -gt $CodexDocLimit) {
        Write-Warn (Get-Message 'bootstrap.agents_too_big' @{ repo = $r.Name; bytes = $n; limit = $CodexDocLimit })
      }
    }
  }
}

if (-not $Validate) {
  $tpl = Join-Path $ProfilesDir 'workspace/CLAUDE.template.md'

  if (-not (Test-Path $tpl)) {
    Write-Skip (Get-Message 'bootstrap.no_template' @{ path = $tpl })
  } else {
   foreach ($docName in $WorkspaceDocs) {
    $dest     = Join-Path $WorkspaceRoot $docName
    $block    = Expand-PlaceholderRaw (Get-Content -Raw -Path $tpl)
    # 배포본은 '읽는 사본'이라 Tag 의 닻(t)을 갖지 않는다 — 참조(r)로 낮춘다.
    #   SDD 13.7(DD-TM-04) / 규칙은 documentation_system_design 3.9(DD-DS-12).
    #   원본 템플릿은 고치지 않는다: 원문에서 닻을 빼면 그것을 가리키는 참조가 갈 곳을 잃는다.
    #   번호는 그대로 둔다 — 사본의 참조가 같은 번호라야 원문 검색으로 이어진다.
    $block    = [regex]::Replace($block, '<!--t(\d{12,})-->', '<!--r$1-->')
    Invoke-ProfileMerge $dest $block $docName
    if ($docName -eq 'GEMINI.md' -and -not $DryRun) { Test-AntigravityDocSize $dest | Out-Null }
   }
   Invoke-RepoAgentsMerge $block
  }
}

# ─────────────────────────────────────────────────────────────
# 4. Output Style 배치 (~/.claude/output-styles/)
#   왜 '배포'가 아니라 '적용'인가 — install.ps1 은 CLI별 자산을 다루지만
#   output style 은 Claude 코어 시스템 프롬프트를 교체하는 자리이고,
#   경로가 사용자 홈에 고정돼 있어 manifest 의 배포 규칙으로 표현되지 않는다(SR-08).
#
#   🔴 왜 CLAUDE.md 가 아니라 여기인가 — CLAUDE.md 는 세션 시작에 '한 번' 주입되지만
#     output style 은 harness 가 '매 턴' 리마인더로 되돌려준다.
#     실측(2026-07-31): 같은 세션에서 CLAUDE.md 의 규칙 하나는 누락됐고
#     output style 지시는 한 번도 새지 않았다. 차이는 내용이 아니라 재주입 여부다.
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.head_style')

if (-not $Validate) {
  $styleSrc = Join-Path $ProfilesDir 'claude/output-styles'
  $styleDst = Join-Path $script:UserHome '.claude/output-styles'

  if (-not (Test-Path $styleSrc)) {
    Write-Skip (Get-Message 'bootstrap.no_styles' @{ path = $styleSrc })
  } else {
    foreach ($f in Get-ChildItem -Path $styleSrc -Filter '*.md' -File) {
      $dest    = Join-Path $styleDst $f.Name
      $content = Expand-PlaceholderRaw (Get-Content -Raw -Path $f.FullName)
      # 멱등: 내용이 같으면 건드리지 않는다(CLAUDE.md 배치와 같은 판정 방식)
      $before  = if (Test-Path $dest) { Get-Content -Raw -Path $dest } else { '' }
      if ($before -eq $content) { Write-Skip (Get-Message 'bootstrap.up_to_date' @{ path = $dest }); continue }

      Write-Plan (Get-Message 'bootstrap.style_placed' @{ path = $dest })
      if (-not $DryRun) {
        if (-not (Test-Path $styleDst)) { New-Item -ItemType Directory -Force -Path $styleDst | Out-Null }
        if (Test-Path $dest) {
          $stamp = (Get-Date -Format 'yyyyMMdd_HHmmss')
          Copy-Item -LiteralPath $dest -Destination "${dest}.bak-pre-aiskills_$stamp"
        }
        Write-TextExact $dest $content
      }
    }
  }
}

# ─────────────────────────────────────────────────────────────
# 5. MCP 서버 등록
#   반드시 `claude mcp add` 를 경유한다(~/.claude.json 직접 편집 금지).
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.head_mcp')
$manualCmds = @()

if ($SkipMcp) {
  Write-Skip (Get-Message 'bootstrap.skip_mcp')
} elseif ($Validate) {
  # Validate 절에서 따로 확인
} else {
  $mcpFile = Join-Path $ProfilesDir 'mcp/servers.yaml'
  if (-not (Test-Path $mcpFile)) {
    Write-Skip (Get-Message 'bootstrap.no_servers')
  } elseif (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
    Write-Warn (Get-Message 'bootstrap.no_claude_cli')
  } else {
    if (-not (Get-Module -ListAvailable -Name 'powershell-yaml')) {
      Write-Error (Get-Message 'install.need_yaml_module')
    }
    Import-Module powershell-yaml -ErrorAction Stop
    $mcp = Expand-PlaceholderDeep (ConvertFrom-Yaml (Get-Content -Raw -Path $mcpFile))

    Push-Location $WorkspaceRoot      # scope=local 은 현재 디렉토리 기준으로 기록된다
    try {
      foreach ($s in $mcp.servers) {
        $name = [string]$s.name

        # 기본 비활성(프로젝트 소스 종속 등)
        if ($s.ContainsKey('enabled') -and -not [bool]$s.enabled) {
          Write-Skip "$name (enabled=false)"
          continue
        }
        # 필요한 경로가 없으면 건너뛴다 — 소스를 안 옮긴 장치에서는 이것이 정상이다
        if ($s.ContainsKey('requires_path') -and -not (Test-Path ([string]$s.requires_path))) {
          Write-Skip (Get-Message 'bootstrap.mcp_no_path' @{ name = $name; path = $s.requires_path })
          continue
        }
        if ($s.ContainsKey('requires_command') -and
            -not (Get-Command ([string]$s.requires_command) -ErrorAction SilentlyContinue)) {
          Write-Warn (Get-Message 'bootstrap.mcp_no_command' @{ name = $name; command = $s.requires_command })
          continue
        }

        # 멱등: 이미 등록돼 있으면 건드리지 않는다
        $null = & claude mcp get $name 2>&1
        if ($LASTEXITCODE -eq 0) { Write-Skip (Get-Message 'bootstrap.mcp_already' @{ name = $name }); continue }

        $cmdArgs = @('mcp', 'add', $name, '-s', [string]$s.scope)
        if ($s.ContainsKey('env')) {
          foreach ($k in $s.env.Keys) { $cmdArgs += @('-e', "$k=$($s.env[$k])") }
        }
        $cmdArgs += '--'
        $cmdArgs += [string]$s.command
        foreach ($a in $s.args) { $cmdArgs += [string]$a }

        Write-Plan (Get-Message 'bootstrap.mcp_register' @{ name = $name; scope = $s.scope })
        if (-not $DryRun) {
          $out = & claude @cmdArgs 2>&1
          if ($LASTEXITCODE -ne 0) {
            Write-Warn (Get-Message 'bootstrap.mcp_failed' @{ name = $name })
            Write-Warn "$out"
            $manualCmds += ("claude " + ($cmdArgs -join ' '))
          }
        }
      }
    } finally { Pop-Location }
  }
}

# ─────────────────────────────────────────────────────────────
# Validate
# ─────────────────────────────────────────────────────────────
if ($Validate) {
  Write-Step (Get-Message 'bootstrap.validate_start')
  $ok = $true

  $gs = Join-Path $script:UserHome '.claude/settings.json'
  if (Test-Path $gs) {
    $g = Get-Content -Raw $gs | ConvertFrom-Json -AsHashtable
    if ($g.ContainsKey('extraKnownMarketplaces')) { Write-Plan (Get-Message 'bootstrap.check_marketplace_ok') }
    else { Write-Warn (Get-Message 'bootstrap.check_no_marketplaces'); $ok = $false }
  } else { Write-Warn (Get-Message 'bootstrap.check_no_global_settings'); $ok = $false }

  foreach ($docName in @('CLAUDE.md', 'GEMINI.md')) {
    $wc = Join-Path $WorkspaceRoot $docName
    # 인용문 속 마커 문자열은 마커가 아니다 — 교체와 같은 인식으로 본다([DD-TM-05]<!--r739298124456-->)
    $state = if (Test-Path $wc) { (Find-MarkerSpan ([string](Get-Content -Raw -Path $wc)) $MarkerBegin $MarkerEnd).State } else { 'none' }
    if ((Test-Path $wc) -and $state -eq 'pair') {
      Write-Plan (Get-Message 'bootstrap.check_doc_ok' @{ doc = $docName })
      if ($docName -eq 'GEMINI.md') {
        if (Test-AntigravityDocSize $wc) { Write-Plan (Get-Message 'bootstrap.check_gemini_size_ok' @{ bytes = (Get-Item -LiteralPath $wc).Length; limit = $AntigravityDocLimit }) }
        else { $ok = $false }
      }
    } elseif (Test-Path $wc) {
      Write-Warn (Get-Message 'bootstrap.check_doc_no_marker' @{ doc = $docName }); $ok = $false
    } else {
      Write-Warn (Get-Message 'bootstrap.check_doc_missing' @{ doc = $docName }); $ok = $false
    }
  }

  # Codex — 저장소마다 `AGENTS.md`([DD-TM-06]<!--r216361529123-->): 구간이 작업공간 `CLAUDE.md` 와 같은가 · 상한 안인가
  $refPath = Join-Path $WorkspaceRoot 'CLAUDE.md'
  $ref = $null
  if (Test-Path -LiteralPath $refPath) {
    $rt = [string](Get-Content -Raw -LiteralPath $refPath)
    $sp = Find-MarkerSpan $rt $MarkerBegin $MarkerEnd
    if ($sp.State -eq 'pair') { $ref = $rt.Substring($sp.Start, $sp.End - $sp.Start) }
  }
  if ($null -eq $ref) {
    Write-Warn (Get-Message 'bootstrap.check_no_section'); $ok = $false
  } elseif (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Warn (Get-Message 'bootstrap.check_no_git'); $ok = $false
  } else {
    foreach ($r in Get-WorkspaceRepos) {
      $a = Join-Path $r.FullName 'AGENTS.md'
      if (Test-GitTracked $r.FullName 'AGENTS.md') {
        Write-Warn (Get-Message 'bootstrap.check_agents_tracked' @{ repo = $r.Name }); $ok = $false; continue
      }
      if (-not (Test-Path -LiteralPath $a)) { Write-Warn (Get-Message 'bootstrap.check_agents_missing' @{ repo = $r.Name }); $ok = $false; continue }
      $t = [string](Get-Content -Raw -LiteralPath $a)
      $sp = Find-MarkerSpan $t $MarkerBegin $MarkerEnd
      $n = (Get-Item -LiteralPath $a).Length
      if ($sp.State -ne 'pair') {
        Write-Warn (Get-Message 'bootstrap.check_agents_no_section' @{ repo = $r.Name }); $ok = $false
      } elseif ($t.Substring($sp.Start, $sp.End - $sp.Start) -ne $ref) {
        Write-Warn (Get-Message 'bootstrap.check_agents_differs' @{ repo = $r.Name }); $ok = $false
      } elseif ($n -gt $CodexDocLimit) {
        Write-Warn (Get-Message 'bootstrap.check_agents_too_big' @{ repo = $r.Name; bytes = $n; limit = $CodexDocLimit }); $ok = $false
      } else {
        Write-Plan (Get-Message 'bootstrap.check_agents_ok' @{ repo = $r.Name; bytes = $n })
      }
    }
  }

  $ls = Join-Path $WorkspaceRoot '.claude/settings.local.json'
  if (Test-Path $ls) {
    $l = Get-Content -Raw $ls | ConvertFrom-Json -AsHashtable
    if ($l.ContainsKey('outputStyle')) { Write-Plan "outputStyle = $($l.outputStyle)" }
    else { Write-Warn (Get-Message 'bootstrap.check_no_output_style'); $ok = $false }
  } else { Write-Warn (Get-Message 'bootstrap.check_no_local_settings'); $ok = $false }

  # output style 실물 — settings 가 이름만 가리키고 파일이 없으면 조용히 기본값으로 돌아간다
  $styleSrc = Join-Path $ProfilesDir 'claude/output-styles'
  if (Test-Path $styleSrc) {
    foreach ($f in Get-ChildItem -Path $styleSrc -Filter '*.md' -File) {
      $d = Join-Path $script:UserHome ".claude/output-styles/$($f.Name)"
      if (Test-Path $d) { Write-Plan (Get-Message 'bootstrap.check_style_ok' @{ name = $f.Name }) }
      else { Write-Warn (Get-Message 'bootstrap.check_style_missing' @{ name = $f.Name }); $ok = $false }
    }
  }

  if (Get-Command claude -ErrorAction SilentlyContinue) {
    Write-Plan (Get-Message 'bootstrap.check_mcp_list')
    & claude mcp list 2>&1 | ForEach-Object { Write-Host "        $_" -ForegroundColor DarkGray }
  }

  # 🔴 결손은 «종료 코드» 로도 낸다 — 부르는 쪽(공개본 내보내기 1겹 «적용 확인»)은 출력이 아니라 종료 코드로 가른다.
  #    `return` 이면 결손이 있어도 0 으로 끝나 «통과» 로 읽혔다(Q-479 · 설계 [DD-TM-02]<!--r924630875732--> 의 «-Validate» 계약).
  #    결손 수는 싣지 않는다 — 부르는 쪽은 «0 인가» 만 본다.
  if ($ok) { Write-Host ("`n" + (Get-Message 'bootstrap.validate_ok')) -ForegroundColor Green; exit 0 }
  else     { Write-Host ("`n" + (Get-Message 'bootstrap.validate_failed')) -ForegroundColor Yellow; exit 1 }
}

# ─────────────────────────────────────────────────────────────
# 마무리 안내 — 슬래시 명령은 스크립트에서 실행할 수 없다
# ─────────────────────────────────────────────────────────────
Write-Step (Get-Message 'bootstrap.remaining')
Write-Host "    1) /plugin marketplace add $RepoRoot"
Write-Host "    2) /plugin install ai-vv-dev"
Write-Host (Get-Message 'bootstrap.reload_hint') -ForegroundColor DarkGray

if ($manualCmds.Count -gt 0) {
  Write-Host ("`n" + (Get-Message 'bootstrap.mcp_failed_manual')) -ForegroundColor Yellow
  $manualCmds | ForEach-Object { Write-Host "    $_" }
}

Write-Host ("`n" + (Get-Message 'bootstrap.done')) -ForegroundColor Green
