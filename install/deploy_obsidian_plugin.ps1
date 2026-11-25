#requires -Version 7.0

<#
.SYNOPSIS
  Places the two sibling Obsidian plugins (Chain Review and Tag Peek) in your vaults — separate from the CLI deploy (sync_all).
  형제 Obsidian 플러그인 둘(Chain Review 검토 화면 · Tag Peek)을 보관함에 놓는다 — CLI 배포(sync_all)와 따로다.
.DESCRIPTION
  (1) Reads the vaults from obsidian.vaults in local.config.yaml (or -Vault).
  (2) Builds only the plugin that has a build (Chain Review: npm ci the first time, then npm run build). Tag Peek has no build.
      Without Node, Chain Review is skipped with a note and Tag Peek is still placed.
  (3) Places main.js, manifest.json and styles.css of each plugin in .obsidian/plugins/<id>/ of each vault
      (aas-chain-review · tag-peek) — other files there (data.json, index-cache.json and the like) are left alone.
  (4) You turn the plugins on in Obsidian settings (including turning off community-plugin restricted mode).

  설계: documents/SDD/030_SDD_skills.md §5.5.12 (DD-SK-13) · documents/SDD/050_SDD_tag_tool.md §16 (DD-TT-14)
  (1) 놓을 보관함을 local.config.yaml 의 obsidian.vaults 에서 읽는다(-Vault 가 있으면 그것)
  (2) 빌드가 있는 플러그인만 짓는다 — Chain Review 는 npm ci(처음 한 번) · npm run build · Tag Peek 은 짓지 않는다
      Node 가 없으면 Chain Review 는 건너뛰고 그 까닭을 알리며 Tag Peek 은 그대로 놓는다
  (3) 보관함마다 .obsidian/plugins/<id>/(aas-chain-review · tag-peek)에 main.js · manifest.json · styles.css 를 놓는다
      — 그 폴더의 다른 파일(data.json · index-cache.json 등 설정 · 캐시)은 건드리지 않는다
  (4) 플러그인을 켜는 것은 사람이 Obsidian 설정에서 한다(커뮤니티 플러그인 «제한 모드» 끄기 포함)
.PARAMETER Vault
  Vault folder(s). When given, local.config.yaml is not read — use it for a test vault.
  보관함 폴더(여럿 가능). 주면 local.config.yaml 을 읽지 않는다 — 시험용 보관함에 놓을 때 쓴다.
.PARAMETER SkipBuild
  Place the existing Chain Review main.js without building.
  Chain Review 를 짓지 않고 이미 있는 main.js 를 놓는다.
.PARAMETER Language
  Language code of the on-screen guidance (e.g. en, ko) — only languages with a catalog in scripts/messages/. English if not given.
  안내 문장의 언어 코드(예: en · ko) — scripts/messages/ 에 사전이 있는 언어만. 주지 않으면 영어([DD-TM-14]<!--r171647537070--> — 설치 안내와 같은 길).
.EXAMPLE
  pwsh install/deploy_obsidian_plugin.ps1 -WhatIf     # 어디에 무엇을 놓을지 먼저 본다
  pwsh install/deploy_obsidian_plugin.ps1
  pwsh install/deploy_obsidian_plugin.ps1 -Vault D:\test_vault
  pwsh install/deploy_obsidian_plugin.ps1 -Vault D:\test_vault -Language ko
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
  [string[]]$Vault,
  [switch]$SkipBuild,
  [string]$Language
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# Notices come from the catalog by name, in the install family's language (design DD-SK-13 · DD-TM-14).
. (Join-Path $PSScriptRoot 'lib/messages.ps1')
# -WhatIf must not reach the helper: it would treat reading the catalog folder as a «what if» step and find no language.
$null = & { $WhatIfPreference = $false; Initialize-MessageLanguage $Language }

$RepoRoot = Split-Path -Parent $PSScriptRoot
$Payload  = @('main.js', 'manifest.json', 'styles.css')

# 형제 플러그인 둘 — Build 가 있는 것만 짓는다(DD-SK-13).
$Plugins = @(
  [pscustomobject]@{ Name = 'Chain Review'; Id = 'aas-chain-review'; Src = (Join-Path $RepoRoot 'obsidian/chain-review'); Build = $true;  Skip = $false }
  [pscustomobject]@{ Name = 'Tag Peek';     Id = 'tag-peek';         Src = (Join-Path $RepoRoot 'obsidian/tag-peek');     Build = $false; Skip = $false }
)

function Write-Step($m) { Write-Host "[obsidian] $m" -ForegroundColor Green }
function Write-Plan($m) { Write-Host "    - $m" -ForegroundColor Cyan }
function Write-Skip($m) { Write-Host "[obsidian] $m" -ForegroundColor Yellow }

# --- 1. 보관함 목록 ---
if (-not $Vault -or $Vault.Count -eq 0) {
  $cfgPath = Join-Path $RepoRoot 'local.config.yaml'
  if (-not (Test-Path $cfgPath)) {
    throw (Get-Message 'deploy_obsidian.no_local_config')
  }
  if (-not (Get-Module -ListAvailable -Name 'powershell-yaml')) {
    throw (Get-Message 'deploy_obsidian.need_yaml_module')
  }
  Import-Module powershell-yaml -ErrorAction Stop
  $cfg = ConvertFrom-Yaml (Get-Content -Raw -Path $cfgPath)
  $Vault = @()
  if ($cfg -and $cfg.ContainsKey('obsidian') -and $cfg['obsidian'] -and $cfg['obsidian'].ContainsKey('vaults')) {
    $Vault = @($cfg['obsidian']['vaults'] | Where-Object { $_ })
  }
  if ($Vault.Count -eq 0) {
    throw (Get-Message 'deploy_obsidian.no_vaults')
  }
}

# 보관함인지 먼저 본다 — .obsidian 폴더가 없으면 놓지 않는다(새로 만들지 않는다).
$dotObsList = @()
foreach ($v in $Vault) {
  $vp = [System.IO.Path]::GetFullPath($v)
  $dotObs = Join-Path $vp '.obsidian'
  if (-not (Test-Path $dotObs -PathType Container)) {
    throw (Get-Message 'deploy_obsidian.not_vault' @{ path = $vp })
  }
  $dotObsList += $dotObs
}

Write-Step (Get-Message 'deploy_obsidian.where')
foreach ($p in $Plugins) {
  foreach ($d in $dotObsList) {
    Write-Plan (Get-Message 'deploy_obsidian.plan_line' @{ target = (Join-Path $d "plugins/$($p.Id)"); files = ($Payload -join ' · '); name = $p.Name })
  }
}

# --- 2. 짓기 — 빌드가 있는 플러그인만 ---
foreach ($p in $Plugins | Where-Object { $_.Build }) {
  if ($SkipBuild) { continue }
  if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Skip (Get-Message 'deploy_obsidian.no_node' @{ name = $p.Name })
    $p.Skip = $true
    continue
  }
  if ($PSCmdlet.ShouldProcess($p.Src, 'npm ci · npm run build')) {
    Push-Location $p.Src
    try {
      if (-not (Test-Path 'node_modules')) {
        Write-Step (Get-Message 'deploy_obsidian.npm_ci' @{ name = $p.Name })
        & npm ci --no-audit --no-fund
        if ($LASTEXITCODE -ne 0) { throw (Get-Message 'deploy_obsidian.npm_ci_failed' @{ code = $LASTEXITCODE }) }
      }
      Write-Step (Get-Message 'deploy_obsidian.npm_build' @{ name = $p.Name })
      & npm run build
      if ($LASTEXITCODE -ne 0) { throw (Get-Message 'deploy_obsidian.npm_build_failed' @{ code = $LASTEXITCODE }) }
    } finally {
      Pop-Location
    }
  }
}

# --- 3. 놓기 ---
foreach ($p in $Plugins) {
  if ($p.Skip) { continue }
  foreach ($d in $dotObsList) {
    $t = Join-Path $d "plugins/$($p.Id)"
    if ($PSCmdlet.ShouldProcess($t, (Get-Message 'deploy_obsidian.place_action' @{ files = ($Payload -join ', ') }))) {
      New-Item -ItemType Directory -Force -Path $t | Out-Null
      foreach ($f in $Payload) {
        $src = Join-Path $p.Src $f
        if (-not (Test-Path $src)) { throw (Get-Message 'deploy_obsidian.missing_file' @{ path = $src }) }
        Copy-Item -LiteralPath $src -Destination (Join-Path $t $f) -Force
      }
      Write-Step (Get-Message 'deploy_obsidian.placed' @{ target = $t; name = $p.Name })
    }
  }
}

Write-Step (Get-Message 'deploy_obsidian.done')
