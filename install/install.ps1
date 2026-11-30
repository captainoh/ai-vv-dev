#requires -Version 7.0

<#
.SYNOPSIS
  ai_agent_skills deployer (Windows). Reads manifest.yaml and deploys idempotently to each AI CLI's global paths.
  ai_agent_skills 배포기 (Windows). manifest.yaml을 읽어 각 AI CLI 글로벌 경로로 멱등 배포한다.
.DESCRIPTION
  Modes: junction | merge-block | transform | copy (fallback).
  The repository is the single source; global paths get only junctions, merge blocks and transform outputs.

  설계: documents/SDD/010_SDD_deploy.md (rev.4)
  모드: junction | merge-block | transform | copy(fallback)
  배포 모드: junction | merge-block | transform
  - repo = 단일 실체. 글로벌엔 Junction/병합블록/변환산출물만 생성.
.PARAMETER DryRun
  Print what would be done without changing anything.
  실제 변경 없이 수행할 작업만 출력.
.PARAMETER Validate
  Check frontmatter schema, duplicate names and dangling junctions.
  frontmatter 스키마 / 중복 name / 댕글링 junction 점검.
.PARAMETER ManifestPath
  Path to manifest.yaml (default: repository root).
  manifest.yaml 경로(기본: repo 루트).
.PARAMETER LinkSpecRepoInto
  Links the spec repository into that workspace. The place must be given — the tool does not choose it.
  Idempotent: does nothing if it already points there. Checks three risks first (backup folder, repository tracking, target exists).
  규격 저장소를 그 «작업공간» 안으로 링크한다(SR-103 · SDD §15.3). 자리는 «반드시» 준다 — 도구가 고르지 않는다.
  멱등: 이미 같은 곳을 가리키면 아무것도 하지 않는다. 위험 셋을 먼저 본다(백업 폴더 · 저장소 추적 · 대상 실재).
.PARAMETER Prune
  Removes stale deployed items whose source was deleted or renamed (explicit option, off by default).
  With -DryRun it only prints the removal candidates.
  source에서 삭제·개명되어 사라진 stale 배포물을 target에서 제거(명시 옵션, 기본 비활성).
  안전장치: junction=링크만 제거(실폴더 보존) · copy=managed 전용경로 실폴더 제거 · transform=DO-NOT-EDIT 헤더의 SoT가 사라진 산출물만 제거.
  -DryRun 과 함께 쓰면 삭제 후보만 출력.
.PARAMETER Language
  Language code of the on-screen guidance (e.g. en, ko) — only languages with a catalog in scripts/messages/. English if not given.
  안내 문장의 언어 코드(예: en · ko) — scripts/messages/ 에 사전이 있는 언어만. 주지 않으면 영어([DD-TM-14]<!--r171647537070-->).
.EXAMPLE
  pwsh install/install.ps1 -DryRun
  pwsh install/install.ps1
  pwsh install/install.ps1 -Validate
  pwsh install/install.ps1 -Prune -DryRun   # 삭제 후보 미리보기
  pwsh install/install.ps1 -Prune           # 배포 + stale 정리
#>
[CmdletBinding()]
param(
  [switch]$DryRun,
  [switch]$Validate,
  [string]$ManifestPath,
  [switch]$Prune,
  [string]$LinkSpecRepoInto,
  [string]$Language
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot          # install/ 의 상위 = repo root
if (-not $ManifestPath) { $ManifestPath = Join-Path $RepoRoot 'manifest.yaml' }

function Write-Step($m) { Write-Host "[ai-skills] $m" -ForegroundColor Green }
function Write-Plan($m) { Write-Host "    - $m"      -ForegroundColor Cyan }
function Write-Skip($m) { Write-Host "    (skip) $m" -ForegroundColor DarkGray }
function Write-Warn($m) { Write-Host "    (!) $m"    -ForegroundColor Yellow }

# --- 0. 플랫폼 상수 — 윈도우 전제를 «한 자리» 에 모은다 (2026-09-18) ---
# 🔴 Junction 은 Windows 전용이다 — POSIX 에서는 SymbolicLink 라야 선다.
#    $IsWindows 가 참이면(또는 값이 없으면) «윈도우» 로 읽어 Junction 을 쓴다.
$script:LinkItemType = if ($null -eq $IsWindows -or $IsWindows) { 'Junction' } else { 'SymbolicLink' }
# 🔴 macOS·Linux 의 pwsh 에는 USERPROFILE 이 «없다» — 비면 '~' 가 빈 문자열이 되어
#    홈이 아니라 «현재 폴더 밑» 에 배포한다(2026-09-18 실측).
$script:UserHome = if ($env:USERPROFILE) { $env:USERPROFILE } else { $HOME }

# merge-block 의 인식 · 교체는 적용기와 한 벌이다 — [DD-TM-05]<!--r739298124456-->
. (Join-Path $PSScriptRoot 'lib/merge_block.ps1')

# 안내의 언어 — 설치 인자 하나로만 고른다 · 없으면 영어 · 첫머리에 고르는 법([DD-TM-14]<!--r171647537070-->)
. (Join-Path $PSScriptRoot 'lib/messages.ps1')
$null = Initialize-MessageLanguage $Language

# --- 0a. 규격 저장소 링크 (SR-103 · [SDD_RM §15.3]<!--r606918594742-->) ---
# 🔴 이 모드는 manifest 를 읽지 않는다 — 배포가 아니라 «작업공간 위상» 이다. 마치면 곧장 끝낸다.
if ($LinkSpecRepoInto) {
  Write-Step (Get-Message 'install.link_spec_repo' @{ repo = $RepoRoot; dest = $LinkSpecRepoInto })
  $ws = $LinkSpecRepoInto
  if (-not (Test-Path -LiteralPath $ws -PathType Container)) {
    Write-Error (Get-Message 'install.link_no_workspace' @{ path = $ws })
  }
  $ws = (Resolve-Path -LiteralPath $ws).Path
  $link = Join-Path $ws (Split-Path -Leaf $RepoRoot)

  # 위험 1 — 백업이 도는 폴더인가. 막지 않고 «묻는다» (자리는 사람의 몫이다).
  if ($ws -match '(?i)OneDrive|Dropbox|Google ?Drive|iCloud') {
    Write-Warning (Get-Message 'install.link_backup_folder' @{ path = $ws })
  }
  # 위험 2 — 저장소 추적에 드는가.
  $gi = Join-Path $ws '.gitignore'
  $leaf = Split-Path -Leaf $RepoRoot
  if ((Test-Path (Join-Path $ws '.git')) -and
      -not ((Test-Path $gi) -and ((Get-Content -Raw $gi) -match [regex]::Escape($leaf)))) {
    Write-Warning (Get-Message 'install.link_not_ignored' @{ name = $leaf })
  }
  # 위험 3 — 대상이 실재하는가. (자기 자신이므로 사실상 참이나 선언으로 남긴다)
  if (-not (Test-Path -LiteralPath $RepoRoot -PathType Container)) {
    Write-Error (Get-Message 'install.link_no_source' @{ path = $RepoRoot })
  }

  $existing = Get-Item -LiteralPath $link -Force -ErrorAction SilentlyContinue
  if ($existing) {
    if ($existing.LinkType -notin @('Junction', 'SymbolicLink')) {
      Write-Error (Get-Message 'install.link_real_folder' @{ path = $link })
    }
    # 🔴 StrictMode 가드 — Target 이 배열일 수도 문자열일 수도 있고, 못 풀면 $null 이 온다.
    $tgt = @($existing.Target) | Select-Object -First 1
    $tgtResolved = if ($tgt) { Resolve-Path -LiteralPath $tgt -ErrorAction SilentlyContinue } else { $null }
    if ($tgtResolved -and $tgtResolved.Path -eq $RepoRoot) {
      Write-Skip (Get-Message 'install.link_already' @{ path = $link })   # 아무것도 하지 않는다
      return
    }
    Write-Error (Get-Message 'install.link_elsewhere' @{ path = $link; target = $existing.Target })
  }

  if ($DryRun) { Write-Plan (Get-Message 'install.link_will_create' @{ kind = $script:LinkItemType; path = $link; target = $RepoRoot }); return }
  New-Item -ItemType $script:LinkItemType -Path $link -Target $RepoRoot | Out-Null
  Write-Plan (Get-Message 'install.link_created' @{ kind = $script:LinkItemType; path = $link; target = $RepoRoot })
  Write-Plan (Get-Message 'install.link_remove_hint')
  return
}

# --- 0. YAML 모듈 ---
if (-not (Get-Module -ListAvailable -Name 'powershell-yaml')) {
  Write-Error (Get-Message 'install.need_yaml_module')
}
Import-Module powershell-yaml -ErrorAction Stop

# --- 1. manifest 로드 ---
Write-Step (Get-Message 'install.manifest_load' @{ path = $ManifestPath })
$manifest = ConvertFrom-Yaml (Get-Content -Raw -Path $ManifestPath)

# --- 1b. 로컬 오버라이드 (장치별, git 미추적) — 개선 2.6 ---
# local.config.yaml 이 있으면 clis.<name>.<key> 를 manifest 위에 덮어쓴다(enabled/root 등 장치별 차이).
$localCfgPath = Join-Path $RepoRoot 'local.config.yaml'
if (Test-Path $localCfgPath) {
  Write-Step (Get-Message 'install.local_override' @{ path = $localCfgPath })
  $local = ConvertFrom-Yaml (Get-Content -Raw -Path $localCfgPath)
  if ($local -and $local.ContainsKey('clis')) {
    foreach ($cn in $local.clis.Keys) {
      if (-not $manifest.clis.ContainsKey($cn)) { continue }
      foreach ($k in $local.clis[$cn].Keys) { $manifest.clis[$cn][$k] = $local.clis[$cn][$k] }
    }
  }
}


# 텍스트를 «있는 그대로» 쓴다 (UTF-8, BOM 없음) — [SR-18]<!--r838906753666--> 이행.
#   🔴 `Set-Content` 를 쓰지 «않는다» — 값 끝에 개행을 자동으로 덧붙여 줄 끝이 CRLF 가 된다.
#      2026-09-09 실측: 배포된 CLI 규약 파일 셋이 그렇게 CRLF 를 하나씩 갖고 있었다.
#   🔴 이름을 `bootstrap_profile.ps1` 과 «같게» 둔다 — 형제 호출이 그물 밖에 남지 않게 한다.
function Write-TextExact([string]$path, [string]$content) {
  [System.IO.File]::WriteAllText($path, $content, (New-Object System.Text.UTF8Encoding($false)))
}

function Resolve-Home([string]$p) { return ($p -replace '^~', $script:UserHome) }
function Resolve-Abs([string]$p)  { return [System.IO.Path]::GetFullPath($p) }

# --- 2. CLI 감지 + root 해석 ---
$activeClis = @{}
foreach ($name in $manifest.clis.Keys) {
  $cli     = $manifest.clis[$name]
  $root    = Resolve-Home ([string]$cli.root)
  $enabled = [bool]$cli.enabled
  # 감지: 그 CLI 가 스스로 만드는 폴더(`detect`)가 있어야 설치된 것이다(설계 SDD_deploy 030 «배포의 규칙»).
  #    🔴 root 의 상위로 미루지 않는다 — `~/.codex` 의 상위는 홈이라 늘 참이었다(2026-11-30 Mac 회차).
  #       `detect` 가 비면 종전처럼 상위를 본다 — 선언을 잊은 CLI 를 조용히 끄지 않는다.
  #    인덱싱 접근 — `detect` 가 없는 선언의 StrictMode 크래시 방지
  $cliHome = if ($cli['detect']) { Resolve-Home ([string]$cli['detect']) } else { Split-Path -Parent $root }
  $detected = Test-Path -LiteralPath $cliHome
  if ($enabled -and $detected) {
    $activeClis[$name] = @{ root = $root; cli = $cli }
    Write-Step (Get-Message 'install.cli_active' @{ name = $name; root = $root })
  } else {
    Write-Skip "CLI '$name' (enabled=$enabled, detected=$detected)"
  }
}

# --- helper: 멱등 Junction ---
function New-JunctionIdempotent([string]$linkPath, [string]$targetPath) {
  $targetPath = Resolve-Abs $targetPath
  if (-not (Test-Path $targetPath)) { Write-Plan (Get-Message 'install.target_missing' @{ path = $targetPath }); return }
  if (Test-Path $linkPath) {
    $item = Get-Item $linkPath -Force
    if ($item.LinkType -in @('Junction', 'SymbolicLink')) { Write-Skip (Get-Message 'install.link_exists' @{ path = $linkPath }); return }
    $stamp  = (Get-Date -Format 'yyyyMMdd_HHmmss')
    $backup = "${linkPath}_backup_$stamp"   # 개선 2.3: 타임스탬프 백업 → 다회 실행 시 백업 덮어쓰기 방지
    Write-Plan (Get-Message 'install.backup_then_link' @{ backup = $backup; kind = $script:LinkItemType; path = $linkPath; target = $targetPath })
    if (-not $DryRun) { Move-Item -LiteralPath $linkPath -Destination $backup }
  } else {
    Write-Plan (Get-Message 'install.link_created' @{ kind = $script:LinkItemType; path = $linkPath; target = $targetPath })
  }
  if (-not $DryRun) {
    $parent = Split-Path -Parent $linkPath
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    New-Item -ItemType $script:LinkItemType -Path $linkPath -Target $targetPath | Out-Null
  }
}

# --- helper: merge-block ---
function Invoke-MergeBlock([string]$srcFile, [string]$destFile, [string]$begin, [string]$end, [string]$overlayFile) {
  if (-not (Test-Path $srcFile)) { Write-Plan (Get-Message 'install.merge_src_missing' @{ path = $srcFile }); return }
  $block = (Get-Content -Raw -Path $srcFile)
  if ($overlayFile -and (Test-Path $overlayFile)) { $block += "`n`n" + (Get-Content -Raw -Path $overlayFile) }
  $existing = if (Test-Path $destFile) { Get-Content -Raw -Path $destFile } else { '' }
  if ($null -eq $existing) { $existing = '' }   # 빈 파일은 -Raw 가 $null 을 준다

  # 인식 · 교체는 공용 함수가 한다 — 마커 밖은 바이트 그대로([DD-TM-05]<!--r739298124456-->).
  $m = Merge-MarkerBlock $existing $begin $end $block
  if ($m.State -eq 'broken') {
    # 🔴 끝 마커가 없으면 고치지 않는다 — 끝을 모른 채 자르거나 덧붙이면 사용자 내용이 사라진다
    Write-Warn (Get-Message 'install.merge_no_end_marker' @{ path = $destFile })
    return
  }
  if ($m.State -eq 'pair') {
    $result = $m.Text
    Write-Plan (Get-Message 'install.merge_updated' @{ path = $destFile })
  } else {
    # 배포기의 배치 정책 — 마커가 없으면 파일 «뒤» 에 붙인다(적용기는 앞)
    $sep = if ($existing.Trim().Length -gt 0) { "`n`n" } else { '' }
    $result = $existing + $sep + $m.Wrapped + "`n"
    Write-Plan (Get-Message 'install.merge_added' @{ path = $destFile })
  }
  if (-not $DryRun) {
    $d = Split-Path -Parent $destFile
    if ($d -and -not (Test-Path $d)) { New-Item -ItemType Directory -Force -Path $d | Out-Null }
    Write-TextExact $destFile $result
  }
}

# --- helper: transform (핸들러 위임) ---
function Invoke-Transform($rule, [string]$destRoot) {
  $handlerDir = Join-Path $RepoRoot ([string]$rule.handler)
  $handler    = Join-Path $handlerDir 'handler.ps1'
  if (-not (Test-Path $handler)) {
    Write-Plan (Get-Message 'install.transform_missing' @{ handler = $rule.handler })
    return
  }
  $src = Join-Path $RepoRoot ([string]$rule.src)
  # 개선 2.4: 산출물 '생성만' 한다(자동 git 커밋 없음). 사용자가 리뷰 후 커밋, CI가 SoT와 diff-check.
  # 개선 2.5: 핸들러는 산출물 최상단에 DO-NOT-EDIT 경고 헤더를 삽입해야 한다(계약).
  Write-Plan (Get-Message 'install.transform_run' @{ handler = $rule.handler; src = $src; dest = $destRoot })
  if (-not $DryRun) {
    # 어댑터는 배포기가 고른 언어를 받는다 — project 차례를 구하지 않는다([DD-TM-14]<!--r171647537070-->)
    & $handler -Src $src -Dest $destRoot -Format ([string]$rule.output_format) -RepoRoot $RepoRoot -Language $script:MsgLanguage
  }
}

# --- helper: copy (fallback 배포, 선택적 frontmatter strip) — 개선 2.7 ---
function Get-StripKeys($cliCfg) {
  if ($cliCfg -and $cliCfg.ContainsKey('skill_fm')) {
    $fm = $cliCfg['skill_fm']
    if ($fm -is [System.Collections.IDictionary] -and $fm.ContainsKey('strip')) { return @($fm['strip']) }
  }
  return @()
}
function Remove-FrontmatterKeys([string]$content, [string[]]$keys) {
  if (-not $keys -or $keys.Count -eq 0) { return $content }
  $lines = $content -split "`r?`n"
  if ($lines.Count -lt 3 -or $lines[0].Trim() -ne '---') { return $content }
  $end = -1
  for ($i=1; $i -lt $lines.Count; $i++) { if ($lines[$i].Trim() -eq '---') { $end = $i; break } }
  if ($end -lt 0) { return $content }
  $out = New-Object System.Collections.Generic.List[string]
  for ($i=0; $i -lt $lines.Count; $i++) {
    $drop = $false
    if ($i -gt 0 -and $i -lt $end) {
      foreach ($k in $keys) { if ($lines[$i] -match "^\s*$([regex]::Escape([string]$k))\s*:") { $drop = $true; break } }
    }
    if (-not $drop) { $out.Add($lines[$i]) }
  }
  return ($out -join "`n")
}
# --- helper: 사본에서 «닻» 을 참조로 낮춘다 ([SDD_RM §16.3]<!--r393626415454--> · DD-RM-36) ---
#   🔴 «copy 모드에서만» 돈다 — 부르는 곳이 Invoke-CopyItemDir 하나다.
#      junction·plugin 은 배포본이 «곧 저장소 파일» 이라, 거기서 낮추면 원본이 사라진다.
#      그래서 조건을 설정으로 두지 않는다 — 자리가 곧 조건이다.
#   🔴 frontmatter 는 건드리지 않는다 — 그쪽은 skill_fm/strip 의 몫이고 여기는 «본문» 이다.
function Convert-AnchorsToRefs([string]$content) {
  $lines = $content -split "`r?`n"
  $start = 0
  if ($lines.Count -ge 3 -and $lines[0].Trim() -eq '---') {
    for ($i=1; $i -lt $lines.Count; $i++) { if ($lines[$i].Trim() -eq '---') { $start = $i + 1; break } }
  }
  for ($i=$start; $i -lt $lines.Count; $i++) {
    $lines[$i] = [regex]::Replace($lines[$i], '<!--t(\d{12,})-->', '<!--r$1-->')
  }
  return ($lines -join "`n")
}

function Invoke-CopyItemDir([string]$srcDir, [string]$destDir, [string[]]$stripKeys) {
  if (-not (Test-Path $srcDir)) { Write-Plan (Get-Message 'install.copy_src_missing' @{ path = $srcDir }); return }
  Write-Plan "copy: $srcDir -> $destDir (strip: $($stripKeys -join ','))"
  if ($DryRun) { return }
  # 기존 dest 가 junction/symlink(reparse point)이면 링크만 제거(타깃=SoT 보존). 안 하면 복사가 SoT로 역유입됨.
  if (Test-Path $destDir) {
    $di = Get-Item $destDir -Force
    if ($di.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
      Write-Plan (Get-Message 'install.copy_unlink' @{ path = $destDir })
      [System.IO.Directory]::Delete($destDir, $false)
    }
  }
  if (-not (Test-Path $destDir)) { New-Item -ItemType Directory -Force -Path $destDir | Out-Null }
  Copy-Item -Path (Join-Path $srcDir '*') -Destination $destDir -Recurse -Force
  # 🔴 «사본» 이므로 닻을 참조로 낮춘다 (SR-61 · [SDD_RM §16.3]<!--r393626415454--> · DD-RM-36).
  Get-ChildItem -Path $destDir -Recurse -Filter '*.md' | ForEach-Object {
    $raw = Get-Content -Raw -Path $_.FullName
    $new = Convert-AnchorsToRefs $raw
    if ($new -ne $raw) { Write-TextExact $_.FullName $new }
  }
  if ($stripKeys -and $stripKeys.Count -gt 0) {   # $null 가드: 빈 배열이 함수 반환서 $null 로 언롤되는 StrictMode 크래시 방지
    Get-ChildItem -Path $destDir -Recurse -Filter 'SKILL.md' | ForEach-Object {
      Write-TextExact $_.FullName (Remove-FrontmatterKeys (Get-Content -Raw -Path $_.FullName) $stripKeys)
    }
  }
}

# --- helper: prune (stale target 제거) — -Prune 일 때만 호출. $DryRun 시 후보만 출력 ---
function Get-ExpectedDirNames([string]$srcDir) {
  if (-not (Test-Path $srcDir)) { return @() }
  return @(Get-ChildItem -Path $srcDir -Directory | ForEach-Object { $_.Name })
}
function Invoke-PrunePerItem([string]$srcDir, [string]$destDir, [string]$mode) {
  if (-not (Test-Path $destDir)) { return }
  $expected = Get-ExpectedDirNames $srcDir
  foreach ($item in @(Get-ChildItem -Path $destDir -Directory -Force)) {
    if ($expected -contains $item.Name) { continue }
    $isLink = ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -ne 0
    if ($mode -eq 'junction') {
      # junction: source에 없는 '링크'만 제거. 실폴더(.system 등)는 사용자/시스템 데이터로 보고 보존.
      if ($isLink) {
        Write-Plan (Get-Message 'install.prune_junction' @{ path = $item.FullName })
        if (-not $DryRun) { [System.IO.Directory]::Delete($item.FullName, $false) }
      }
    } elseif ($mode -eq 'copy') {
      # copy: managed 전용경로(local-skills/skills)의 stale 항목 제거. 링크면 링크만, 실폴더면 재귀 삭제.
      if ($isLink) {
        Write-Plan (Get-Message 'install.prune_copy_link' @{ path = $item.FullName })
        if (-not $DryRun) { [System.IO.Directory]::Delete($item.FullName, $false) }
      } else {
        Write-Plan (Get-Message 'install.prune_copy_folder' @{ path = $item.FullName })
        if (-not $DryRun) { [System.IO.Directory]::Delete($item.FullName, $true) }
      }
    }
  }
}
function Invoke-PruneTransform([string]$destDir, [string]$repoRoot) {
  if (-not (Test-Path $destDir)) { return }
  foreach ($f in @(Get-ChildItem -Path $destDir -Filter '*.toml' -File)) {
    $content = Get-Content -Raw -Path $f.FullName
    $m = [regex]::Match($content, '(?m)^#\s*Auto-generated from Source of Truth:\s*(.+?)\s*$')
    if (-not $m.Success) { continue }            # 헤더 없음 = 사용자 수기 파일 → 보호(스킵)
    $sotAbs = Join-Path $repoRoot ($m.Groups[1].Value.Trim())
    if (-not (Test-Path $sotAbs)) {
      Write-Plan (Get-Message 'install.prune_transform' @{ path = $f.FullName })
      if (-not $DryRun) { Remove-Item -LiteralPath $f.FullName -Force }
    }
  }
}

# --- 3. 규칙 적용 ---
if (-not $Validate) {
  foreach ($rule in $manifest.rules) {
    $mode = [string]$rule.mode
    Write-Step "rule '$($rule.id)' (mode=$mode)"
    foreach ($cliName in $rule.map.Keys) {
      if (-not $activeClis.ContainsKey($cliName)) { Write-Skip (Get-Message 'install.cli_inactive' @{ name = $cliName }); continue }

      # Claude 는 .claude-plugin 패키징으로 skills/agents/commands 를 모두 로드 → junction 전면 제외(중복로드 방지)
      if ($cliName -eq 'claude' -and $mode -eq 'junction') { Write-Skip (Get-Message 'install.claude_plugin_skip'); continue }

      $root    = $activeClis[$cliName].root
      $destRel = [string]$rule.map[$cliName]
      $dest    = Resolve-Abs (Join-Path $root $destRel)
      $src     = Join-Path $RepoRoot ([string]$rule.src)

      switch ($mode) {
        'junction'    {
          # 인덱싱 접근: 키가 없는 규칙(commands 등)에서 StrictMode 멤버접근 크래시 방지
          if ([string]$rule['granularity'] -eq 'per-item') {
            # 폴더별 junction → 대상 부모(.system 등 기존 항목) 보존
            if (Test-Path $src) {
              Get-ChildItem -Path $src -Directory | ForEach-Object {
                New-JunctionIdempotent (Join-Path $dest $_.Name) $_.FullName
              }
            } else { Write-Plan (Get-Message 'install.src_missing' @{ path = $src }) }
          } else {
            New-JunctionIdempotent $dest $src
          }
        }
        'merge-block' {
          $ov = $null
          if ($rule.overlay -and $rule.overlay.ContainsKey($cliName)) { $ov = Join-Path $RepoRoot ([string]$rule.overlay[$cliName]) }
          Invoke-MergeBlock $src $dest ([string]$rule.markers.begin) ([string]$rule.markers.end) $ov
        }
        'transform'   { Invoke-Transform $rule $dest }
        'copy-file'   {
          if (Test-Path $src) {
            Write-Plan "copy-file: $src -> $dest"
            if (-not $DryRun) {
              $d = Split-Path -Parent $dest
              if ($d -and -not (Test-Path $d)) { New-Item -ItemType Directory -Force -Path $d | Out-Null }
              Copy-Item -LiteralPath $src -Destination $dest -Force
            }
          } else { Write-Plan (Get-Message 'install.copy_file_src_missing' @{ path = $src }) }
        }
        'copy'        {
          $stripKeys = @(Get-StripKeys $activeClis[$cliName].cli)   # @() 로 래핑해 항상 배열 보장
          if ([string]$rule['granularity'] -eq 'per-item') {
            if (Test-Path $src) {
              Get-ChildItem -Path $src -Directory | ForEach-Object { Invoke-CopyItemDir $_.FullName (Join-Path $dest $_.Name) $stripKeys }
            } else { Write-Plan (Get-Message 'install.src_missing' @{ path = $src }) }
          } else { Invoke-CopyItemDir $src $dest $stripKeys }
        }
        default       { Write-Warning (Get-Message 'install.unknown_mode' @{ mode = $mode; rule = $rule.id }) }
      }

      # --- stale 정리(-Prune): source에서 사라진 배포물 제거 ---
      if ($Prune) {
        if ($mode -eq 'transform') {
          Invoke-PruneTransform $dest $RepoRoot
        } elseif (($mode -eq 'junction' -or $mode -eq 'copy') -and [string]$rule['granularity'] -eq 'per-item') {
          Invoke-PrunePerItem $src $dest $mode
        }
      }
    }
  }
  if ($Prune) { Write-Step (Get-Message 'install.done_with_prune') }
  Write-Step (Get-Message 'install.done')
  Write-Step (Get-Message 'install.claude_first_time')
  Write-Step "      1) /plugin marketplace add $RepoRoot"
  Write-Step "      2) /plugin install ai-vv-dev"
  Write-Step (Get-Message 'install.claude_marketplace_warn')
  Write-Step (Get-Message 'install.claude_reload')
  Write-Step (Get-Message 'install.claude_reload_old')
}

# --- 4. 검증 ---
if ($Validate) {
  Write-Step (Get-Message 'install.validate_start')
  # 🔴 결손을 세어 «끝에서 한 번» 종료 코드로 낸다 — 첫 결손에서 멈추면 나머지를 못 본다.
  #    부르는 쪽(공개본 내보내기 1겹 «설치 확인» · sync_all 3단계)은 종료 코드로 가른다(Q-479 · 설계 [DD-TM-01]<!--r504749541962--> 의 «-Validate» 계약).
  $bad = 0
  $names = @{}
  $skillFiles = @(Get-ChildItem -Path (Join-Path $RepoRoot 'skills') -Recurse -Filter 'SKILL.md' -ErrorAction SilentlyContinue)
  foreach ($f in $skillFiles) {
    $head = Get-Content -Raw -Path $f.FullName
    if ($head -notmatch '(?m)^name:\s*\S') { Write-Warning (Get-Message 'install.validate_no_name' @{ path = $f.FullName }); $bad++ }
    if ($head -notmatch '(?m)^description:\s*\S') { Write-Warning (Get-Message 'install.validate_no_description' @{ path = $f.FullName }); $bad++ }
    $m = [regex]::Match($head, '(?m)^name:\s*(.+)$')
    if ($m.Success) {
      $n = $m.Groups[1].Value.Trim()
      if ($names.ContainsKey($n)) { Write-Warning (Get-Message 'install.validate_duplicate_name' @{ name = $n; path = $f.FullName }); $bad++ } else { $names[$n] = $f.FullName }
    }
  }
  # 미등록 자산 — 규칙이 맡는 자산 폴더 아래, 어느 규칙의 src · overlay 에도 들지 않는 파일(Q-481 · 설계 [DD-TM-01]<!--r504749541962-->).
  #    🔴 mode: none 도 규칙이다 — 그 아래는 결손이 아니다([DD-TM-03]<!--r471504244070--> 의 none 문단).
  #    🔴 자산 폴더 목록을 따로 두지 않는다 — 선언의 src 에서 뽑는다. 따로 두면 두 번째 «등록» 이 되어 같은 잊음이 옮겨 갈 뿐이다.
  #    🔴 git 에 기대지 않는다 — 시험의 임시 저장소는 git 저장소가 아니다. 파일 시스템을 읽는다.
  #    🔴 장치가 스스로 남기는 파일(탐색기 · Finder 가 정한 이름 · 숨김 속성)은 세지 않는다(Q-497 · Q-507) — 그런 파일이
  #       장치마다 결손이 되면 같은 저장소가 한 장치에서 통과하고 다른 장치에서 실패한다. 이름은 속성과 따로 본다 —
  #       다른 장치에서 옮겨 온 .DS_Store · Thumbs.db 는 숨김 속성이 없다.
  #    🔴 그 밖의 점 이름은 센다(Q-507) — 점 이름 전부를 건너뛰면 규칙을 잊은 점 이름 자산이 «통과» 로 읽힌다.
  #       이 목록이 낡으면 빠진 이름은 «미등록 자산» 으로 소리 나게 뜬다 — 조용히 놓치는 쪽보다 낫다.
  $deviceNames = '^(\.DS_Store|\._.*|Thumbs\.db|desktop\.ini)$'   # -match 는 대소문자를 가리지 않는다
  $covered = @(foreach ($rule in $manifest.rules) {   # 인덱싱 접근 — overlay 가 없는 규칙의 StrictMode 크래시 방지
    ([string]$rule['src']).TrimEnd('/')
    if ($rule['overlay']) { foreach ($v in $rule['overlay'].Values) { ([string]$v).TrimEnd('/') } }
  })
  $assetTops = @($covered | ForEach-Object { ($_ -split '/')[0] } | Where-Object { $_ } | Sort-Object -Unique)
  foreach ($top in $assetTops) {
    $topPath = Join-Path $RepoRoot $top
    if (-not (Test-Path -LiteralPath $topPath -PathType Container)) { continue }   # 없는 자산 폴더는 결손이 아니다
    foreach ($af in @(Get-ChildItem -LiteralPath $topPath -Recurse -File -Force -ErrorAction SilentlyContinue)) {
      $rel = $af.FullName.Substring($RepoRoot.Length).TrimStart('\', '/') -replace '\\', '/'
      if (@($rel -split '/' | Where-Object { $_ -match $deviceNames }).Count) { continue }   # 장치가 남기는 이름의 마디
      $hidden = $false
      #    🔴 숨김 «속성» 은 Windows 의 것만 본다 — POSIX 의 .NET 은 점 이름이면 Hidden 을 켜므로, 그대로 보면
      #       «그 밖의 점 이름은 센다» 가 macOS · Linux 에서 통째로 꺼진다(2026-11-30 Mac 회차).
      if ($IsWindows) {
        for ($it = $af; $it -and $it.FullName.Length -gt $topPath.Length; $it = $(if ($it -is [System.IO.FileInfo]) { $it.Directory } else { $it.Parent })) {
          if ($it.Attributes -band [System.IO.FileAttributes]::Hidden) { $hidden = $true; break }   # 파일이나 자산 폴더 아래 조상의 숨김 속성
        }
      }
      if ($hidden) { continue }
      $hit = $false
      foreach ($c in $covered) { if ($rel -eq $c -or $rel.StartsWith("$c/")) { $hit = $true; break } }
      if (-not $hit) { Write-Warning (Get-Message 'install.validate_unregistered' @{ path = $rel }); $bad++ }
    }
  }
  # 댕글링 junction 점검
  foreach ($cliName in $activeClis.Keys) {
    $root = $activeClis[$cliName].root
    foreach ($p in @('skills','agents','commands','prompts')) {
      $lp = Join-Path $root $p
      if (Test-Path $lp) {
        $it = Get-Item $lp -Force
        if ($it.LinkType -in @('Junction', 'SymbolicLink') -and -not (Test-Path $it.Target)) { Write-Warning (Get-Message 'install.validate_dangling' @{ path = $lp; target = $it.Target }); $bad++ }
      }
    }
  }
  Write-Step (Get-Message 'install.validate_done' @{ skills = $skillFiles.Count; bad = $bad })
  if ($bad -gt 0) { exit 1 }
  exit 0
}
