#requires -Version 7.0

<#
.SYNOPSIS
  Builds the Chain Review Obsidian plugin and places it in your vaults — separate from the CLI deploy (sync_all).
  Chain Review(검토 화면) Obsidian 플러그인을 짓고 보관함에 놓는다 — CLI 배포(sync_all)와 따로다.
.DESCRIPTION
  (1) Reads the vaults from obsidian.vaults in local.config.yaml (or -Vault).
  (2) Runs npm ci (first time only) and npm run build in obsidian/chain-review.
  (3) Places main.js, manifest.json and styles.css in .obsidian/plugins/aas-chain-review/ of each vault — data.json (your settings) is left alone.
  (4) You turn the plugin on in Obsidian settings (including turning off community-plugin restricted mode).

  설계: documents/SDD/030_SDD_skills.md §5.5.12 (DD-SK-13)
  (1) 놓을 보관함을 local.config.yaml 의 obsidian.vaults 에서 읽는다(-Vault 가 있으면 그것)
  (2) obsidian/chain-review 에서 npm ci(처음 한 번 꾸러미를 내려받는다) · npm run build
  (3) 보관함마다 .obsidian/plugins/aas-chain-review/ 에 main.js · manifest.json · styles.css 를 놓는다
      — 그 폴더의 data.json(사람의 설정)은 건드리지 않는다
  (4) 플러그인을 켜는 것은 사람이 Obsidian 설정에서 한다(커뮤니티 플러그인 «제한 모드» 끄기 포함)
.PARAMETER Vault
  Vault folder(s). When given, local.config.yaml is not read — use it for a test vault.
  보관함 폴더(여럿 가능). 주면 local.config.yaml 을 읽지 않는다 — 시험용 보관함에 놓을 때 쓴다.
.PARAMETER SkipBuild
  Place the existing main.js without building.
  짓지 않고 이미 있는 main.js 를 놓는다.
.EXAMPLE
  pwsh install/deploy_obsidian_plugin.ps1 -WhatIf     # 어디에 무엇을 놓을지 먼저 본다
  pwsh install/deploy_obsidian_plugin.ps1
  pwsh install/deploy_obsidian_plugin.ps1 -Vault D:\test_vault
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
  [string[]]$Vault,
  [switch]$SkipBuild
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$RepoRoot   = Split-Path -Parent $PSScriptRoot
$PluginSrc  = Join-Path $RepoRoot 'obsidian/chain-review'
$PluginId   = 'aas-chain-review'
$Payload    = @('main.js', 'manifest.json', 'styles.css')

function Write-Step($m) { Write-Host "[chain-review] $m" -ForegroundColor Green }
function Write-Plan($m) { Write-Host "    - $m" -ForegroundColor Cyan }

# --- 1. 보관함 목록 ---
if (-not $Vault -or $Vault.Count -eq 0) {
  $cfgPath = Join-Path $RepoRoot 'local.config.yaml'
  if (-not (Test-Path $cfgPath)) {
    throw "local.config.yaml 이 없다 — local.config.example.yaml 을 복사해 obsidian.vaults 에 보관함 폴더를 적거나 -Vault 를 준다."
  }
  if (-not (Get-Module -ListAvailable -Name 'powershell-yaml')) {
    throw "powershell-yaml 모듈 필요. 설치: Install-Module powershell-yaml -Scope CurrentUser"
  }
  Import-Module powershell-yaml -ErrorAction Stop
  $cfg = ConvertFrom-Yaml (Get-Content -Raw -Path $cfgPath)
  $Vault = @()
  if ($cfg -and $cfg.ContainsKey('obsidian') -and $cfg['obsidian'] -and $cfg['obsidian'].ContainsKey('vaults')) {
    $Vault = @($cfg['obsidian']['vaults'] | Where-Object { $_ })
  }
  if ($Vault.Count -eq 0) {
    throw "local.config.yaml 에 obsidian.vaults 가 없다 — 보관함 폴더를 적는다(예시는 local.config.example.yaml)."
  }
}

# 보관함인지 먼저 본다 — .obsidian 폴더가 없으면 놓지 않는다(새로 만들지 않는다).
$targets = @()
foreach ($v in $Vault) {
  $vp = [System.IO.Path]::GetFullPath($v)
  $dotObs = Join-Path $vp '.obsidian'
  if (-not (Test-Path $dotObs -PathType Container)) {
    throw "보관함이 아니다(.obsidian 폴더가 없다): $vp — Obsidian 으로 한 번 연 폴더만 받는다."
  }
  $targets += (Join-Path $dotObs "plugins/$PluginId")
}

Write-Step "놓을 자리"
foreach ($t in $targets) { Write-Plan "$t  ← $($Payload -join ' · ')  (data.json 은 건드리지 않는다)" }

# --- 2. 짓기 ---
if (-not $SkipBuild) {
  if (-not (Get-Command node -ErrorAction SilentlyContinue)) { throw "Node 가 없다 — 짓기에는 Node 22.18 이상이 든다." }
  if ($PSCmdlet.ShouldProcess($PluginSrc, 'npm ci · npm run build')) {
    Push-Location $PluginSrc
    try {
      if (-not (Test-Path 'node_modules')) {
        Write-Step "npm ci — 처음 한 번 꾸러미를 내려받는다(esbuild · obsidian 형 정의)"
        & npm ci --no-audit --no-fund
        if ($LASTEXITCODE -ne 0) { throw "npm ci 실패($LASTEXITCODE)" }
      }
      Write-Step "npm run build"
      & npm run build
      if ($LASTEXITCODE -ne 0) { throw "npm run build 실패($LASTEXITCODE)" }
    } finally {
      Pop-Location
    }
  }
}

# --- 3. 놓기 ---
foreach ($t in $targets) {
  if ($PSCmdlet.ShouldProcess($t, "놓기: $($Payload -join ', ')")) {
    New-Item -ItemType Directory -Force -Path $t | Out-Null
    foreach ($f in $Payload) {
      $src = Join-Path $PluginSrc $f
      if (-not (Test-Path $src)) { throw "없다: $src — 먼저 짓는다(-SkipBuild 를 빼고 다시)." }
      Copy-Item -LiteralPath $src -Destination (Join-Path $t $f) -Force
    }
    Write-Step "놓았다: $t"
  }
}

Write-Step "끝 — 켜는 것은 사람이 한다: Obsidian 설정 › 커뮤니티 플러그인 › (제한 모드 끄기) › «Chain Review» 켜기"
