#requires -Version 5.1
<#
.SYNOPSIS
  ai_agent_skills 배포기 (Windows). manifest.yaml을 읽어 각 AI CLI 글로벌 경로로 멱등 배포한다.
.DESCRIPTION
  설계: documents/unified_skill_git_project/typed_manifest_design.md (rev.4)
  모드: junction | merge-block | transform | copy(fallback)
  배포 모드: junction | merge-block | transform
  - repo = 단일 실체. 글로벌엔 Junction/병합블록/변환산출물만 생성.
.PARAMETER DryRun
  실제 변경 없이 수행할 작업만 출력.
.PARAMETER Validate
  frontmatter 스키마 / 중복 name / 댕글링 junction 점검.
.PARAMETER ManifestPath
  manifest.yaml 경로(기본: repo 루트).
.EXAMPLE
  pwsh install/install.ps1 -DryRun
  pwsh install/install.ps1
  pwsh install/install.ps1 -Validate
#>
[CmdletBinding()]
param(
  [switch]$DryRun,
  [switch]$Validate,
  [string]$ManifestPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $PSScriptRoot          # install/ 의 상위 = repo root
if (-not $ManifestPath) { $ManifestPath = Join-Path $RepoRoot 'manifest.yaml' }

function Write-Step($m) { Write-Host "[ai-skills] $m" -ForegroundColor Green }
function Write-Plan($m) { Write-Host "    - $m"      -ForegroundColor Cyan }
function Write-Skip($m) { Write-Host "    (skip) $m" -ForegroundColor DarkGray }

# --- 0. YAML 모듈 ---
if (-not (Get-Module -ListAvailable -Name 'powershell-yaml')) {
  Write-Error "powershell-yaml 모듈 필요. 설치: Install-Module powershell-yaml -Scope CurrentUser"
}
Import-Module powershell-yaml -ErrorAction Stop

# --- 1. manifest 로드 ---
Write-Step "manifest 로드: $ManifestPath"
$manifest = ConvertFrom-Yaml (Get-Content -Raw -Path $ManifestPath)

# --- 1b. 로컬 오버라이드 (장치별, git 미추적) — 개선 2.6 ---
# local.config.yaml 이 있으면 clis.<name>.<key> 를 manifest 위에 덮어쓴다(enabled/root 등 장치별 차이).
$localCfgPath = Join-Path $RepoRoot 'local.config.yaml'
if (Test-Path $localCfgPath) {
  Write-Step "로컬 오버라이드 적용: $localCfgPath"
  $local = ConvertFrom-Yaml (Get-Content -Raw -Path $localCfgPath)
  if ($local -and $local.ContainsKey('clis')) {
    foreach ($cn in $local.clis.Keys) {
      if (-not $manifest.clis.ContainsKey($cn)) { continue }
      foreach ($k in $local.clis[$cn].Keys) { $manifest.clis[$cn][$k] = $local.clis[$cn][$k] }
    }
  }
}

function Resolve-Home([string]$p) { return ($p -replace '^~', $env:USERPROFILE) }
function Resolve-Abs([string]$p)  { return [System.IO.Path]::GetFullPath($p) }

# --- 2. CLI 감지 + root 해석 ---
$activeClis = @{}
foreach ($name in $manifest.clis.Keys) {
  $cli     = $manifest.clis[$name]
  $root    = Resolve-Home ([string]$cli.root)
  $enabled = [bool]$cli.enabled
  # 감지: root의 상위(CLI 홈, 예: ~/.codex)가 존재하면 설치된 것으로 간주
  $cliHome = Split-Path -Parent $root
  $detected = Test-Path $cliHome
  if ($enabled -and $detected) {
    $activeClis[$name] = @{ root = $root; cli = $cli }
    Write-Step "CLI '$name' 활성 (root=$root)"
  } else {
    Write-Skip "CLI '$name' (enabled=$enabled, detected=$detected)"
  }
}

# --- helper: 멱등 Junction ---
function New-JunctionIdempotent([string]$linkPath, [string]$targetPath) {
  $targetPath = Resolve-Abs $targetPath
  if (-not (Test-Path $targetPath)) { Write-Plan "target 없음(스킵): $targetPath"; return }
  if (Test-Path $linkPath) {
    $item = Get-Item $linkPath -Force
    if ($item.LinkType -eq 'Junction') { Write-Skip "junction 이미 존재: $linkPath"; return }
    $stamp  = (Get-Date -Format 'yyyyMMdd_HHmmss')
    $backup = "${linkPath}_backup_$stamp"   # 개선 2.3: 타임스탬프 백업 → 다회 실행 시 백업 덮어쓰기 방지
    Write-Plan "기존 실폴더 백업($backup) 후 junction 생성: $linkPath -> $targetPath"
    if (-not $DryRun) { Move-Item -LiteralPath $linkPath -Destination $backup }
  } else {
    Write-Plan "junction 생성: $linkPath -> $targetPath"
  }
  if (-not $DryRun) {
    $parent = Split-Path -Parent $linkPath
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Force -Path $parent | Out-Null }
    New-Item -ItemType Junction -Path $linkPath -Target $targetPath | Out-Null
  }
}

# --- helper: merge-block ---
function Invoke-MergeBlock([string]$srcFile, [string]$destFile, [string]$begin, [string]$end, [string]$overlayFile) {
  if (-not (Test-Path $srcFile)) { Write-Plan "merge src 없음(스킵): $srcFile"; return }
  $block = (Get-Content -Raw -Path $srcFile)
  if ($overlayFile -and (Test-Path $overlayFile)) { $block += "`n`n" + (Get-Content -Raw -Path $overlayFile) }
  $wrapped  = "$begin`n$block`n$end"
  $existing = if (Test-Path $destFile) { Get-Content -Raw -Path $destFile } else { '' }
  $sIdx = $existing.IndexOf($begin); $eIdx = $existing.IndexOf($end)
  if ($sIdx -ge 0 -and $eIdx -gt $sIdx) {
    $result = $existing.Substring(0, $sIdx) + $wrapped + $existing.Substring($eIdx + $end.Length)
    Write-Plan "merge-block 갱신: $destFile"
  } else {
    $sep = if ($existing.Trim().Length -gt 0) { "`n`n" } else { '' }
    $result = $existing + $sep + $wrapped + "`n"
    Write-Plan "merge-block 추가: $destFile"
  }
  if (-not $DryRun) {
    $d = Split-Path -Parent $destFile
    if ($d -and -not (Test-Path $d)) { New-Item -ItemType Directory -Force -Path $d | Out-Null }
    Set-Content -Path $destFile -Value $result -Encoding UTF8
  }
}

# --- helper: transform (핸들러 위임) ---
function Invoke-Transform($rule, [string]$destRoot) {
  $handlerDir = Join-Path $RepoRoot ([string]$rule.handler)
  $handler    = Join-Path $handlerDir 'handler.ps1'
  if (-not (Test-Path $handler)) {
    Write-Plan "TODO transform 핸들러 미구현(스킵): $($rule.handler)/handler.ps1"
    return
  }
  $src = Join-Path $RepoRoot ([string]$rule.src)
  # 개선 2.4: 산출물 '생성만' 한다(자동 git 커밋 없음). 사용자가 리뷰 후 커밋, CI가 SoT와 diff-check.
  # 개선 2.5: 핸들러는 산출물 최상단에 DO-NOT-EDIT 경고 헤더를 삽입해야 한다(계약).
  Write-Plan "transform 실행(생성만): $($rule.handler)  ($src -> $destRoot)"
  if (-not $DryRun) {
    & $handler -Src $src -Dest $destRoot -Format ([string]$rule.output_format) -RepoRoot $RepoRoot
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
function Invoke-CopyItemDir([string]$srcDir, [string]$destDir, [string[]]$stripKeys) {
  if (-not (Test-Path $srcDir)) { Write-Plan "copy src 없음(스킵): $srcDir"; return }
  Write-Plan "copy: $srcDir -> $destDir (strip: $($stripKeys -join ','))"
  if ($DryRun) { return }
  if (-not (Test-Path $destDir)) { New-Item -ItemType Directory -Force -Path $destDir | Out-Null }
  Copy-Item -Path (Join-Path $srcDir '*') -Destination $destDir -Recurse -Force
  if ($stripKeys.Count -gt 0) {
    Get-ChildItem -Path $destDir -Recurse -Filter 'SKILL.md' | ForEach-Object {
      Set-Content -Path $_.FullName -Value (Remove-FrontmatterKeys (Get-Content -Raw -Path $_.FullName) $stripKeys) -Encoding UTF8
    }
  }
}

# --- 3. 규칙 적용 ---
if (-not $Validate) {
  foreach ($rule in $manifest.rules) {
    $mode = [string]$rule.mode
    Write-Step "rule '$($rule.id)' (mode=$mode)"
    foreach ($cliName in $rule.map.Keys) {
      if (-not $activeClis.ContainsKey($cliName)) { Write-Skip "$cliName 비활성"; continue }

      # Claude 는 .claude-plugin 패키징으로 skills/agents/commands 를 모두 로드 → junction 전면 제외(중복로드 방지)
      if ($cliName -eq 'claude' -and $mode -eq 'junction') { Write-Skip "claude=plugin(.claude-plugin), junction 제외"; continue }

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
            } else { Write-Plan "src 없음(스킵): $src" }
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
          } else { Write-Plan "copy-file src 없음(스킵): $src" }
        }
        'copy'        {
          $stripKeys = Get-StripKeys $activeClis[$cliName].cli
          if ([string]$rule['granularity'] -eq 'per-item') {
            if (Test-Path $src) {
              Get-ChildItem -Path $src -Directory | ForEach-Object { Invoke-CopyItemDir $_.FullName (Join-Path $dest $_.Name) $stripKeys }
            } else { Write-Plan "src 없음(스킵): $src" }
          } else { Invoke-CopyItemDir $src $dest $stripKeys }
        }
        default       { Write-Warning "알 수 없는 mode: $mode (rule $($rule.id))" }
      }
    }
  }
  Write-Step "완료. Claude 스킬은 '/plugin install ai-agent-skills' 로 별도 설치하세요 (README 참조)."
}

# --- 4. 검증 ---
if ($Validate) {
  Write-Step "검증 시작"
  $names = @{}
  $skillFiles = @(Get-ChildItem -Path (Join-Path $RepoRoot 'skills') -Recurse -Filter 'SKILL.md' -ErrorAction SilentlyContinue)
  foreach ($f in $skillFiles) {
    $head = Get-Content -Raw -Path $f.FullName
    if ($head -notmatch '(?m)^name:\s*\S') { Write-Warning "name 누락: $($f.FullName)" }
    if ($head -notmatch '(?m)^description:\s*\S') { Write-Warning "description 누락: $($f.FullName)" }
    $m = [regex]::Match($head, '(?m)^name:\s*(.+)$')
    if ($m.Success) {
      $n = $m.Groups[1].Value.Trim()
      if ($names.ContainsKey($n)) { Write-Warning "중복 name '$n': $($f.FullName)" } else { $names[$n] = $f.FullName }
    }
  }
  # 댕글링 junction 점검
  foreach ($cliName in $activeClis.Keys) {
    $root = $activeClis[$cliName].root
    foreach ($p in @('skills','agents','commands','prompts')) {
      $lp = Join-Path $root $p
      if (Test-Path $lp) {
        $it = Get-Item $lp -Force
        if ($it.LinkType -eq 'Junction' -and -not (Test-Path $it.Target)) { Write-Warning "댕글링 junction: $lp -> $($it.Target)" }
      }
    }
  }
  Write-Step "검증 완료 (스킬 $($skillFiles.Count)개 점검)"
}
