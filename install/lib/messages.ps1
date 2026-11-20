# 설치 안내의 문장을 언어별 사전에서 이름으로 꺼낸다 — 배포기 · 동기화 · 적용기 · 변환 어댑터가 함께 쓴다.
#
# 설계: [DD-TM-14]<!--r171647537070--> · 사전은 감시 설계 [DD-RM-89]<!--r100471352443--> 와 같은 `scripts/messages/<언어>.json` 한 벌.
# 🔴 언어는 설치 인자 «하나» 로만 정한다 — project 설정을 읽지 않는다(설치는 어느 project 에도 속하지 않는다).
#    인자가 없으면 영어 · 사전이 없는 값이면 영어로 두고 한 번 알린다.
# 🔴 문장은 이름으로 꺼낸다 — 출력하는 자리에서 이어 붙여 만들지 않는다.
#    사전에 없는 이름은 이름 자체를 낸다 · 넘기지 않은 자리표시({key})는 그대로 남는다(Python 쪽과 같은 꼴).

$script:MsgDefaultLanguage = 'en'
$script:MsgCatalogDir = Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'scripts/messages'
$script:MsgLanguage = $script:MsgDefaultLanguage
$script:MsgBook = $null

function Get-MessageLanguages {
  if (-not (Test-Path $script:MsgCatalogDir)) { return @($script:MsgDefaultLanguage) }
  return @(Get-ChildItem -Path $script:MsgCatalogDir -Filter '*.json' | ForEach-Object BaseName | Sort-Object)
}

function Read-MessageBook([string]$lang) {
  $path = Join-Path $script:MsgCatalogDir "$lang.json"
  if (-not (Test-Path $path)) { return @{} }
  try {
    $raw = [System.IO.File]::ReadAllText($path, [System.Text.UTF8Encoding]::new($false))
    $obj = $raw | ConvertFrom-Json
  } catch { return @{} }
  $book = @{}
  foreach ($p in $obj.PSObject.Properties) { $book[$p.Name] = [string]$p.Value }
  return $book
}

function Get-Message([string]$Name, [hashtable]$Values = @{}) {
  if ($null -eq $script:MsgBook) { $script:MsgBook = Read-MessageBook $script:MsgLanguage }
  if (-not $script:MsgBook.ContainsKey($Name)) { return $Name }
  $text = $script:MsgBook[$Name]
  foreach ($k in $Values.Keys) { $text = $text.Replace('{' + $k + '}', [string]$Values[$k]) }
  return $text
}

# 언어를 정한다 — 부르는 스크립트가 맨 처음 한 번 부른다.
# -Quiet 는 안내를 내지 않는다(변환 어댑터처럼 배포기가 이미 알린 뒤 불리는 자리).
function Initialize-MessageLanguage([string]$Requested, [switch]$Quiet) {
  $langs = Get-MessageLanguages
  $script:MsgLanguage = $script:MsgDefaultLanguage
  $unknown = $false
  if ($Requested) {
    if ($langs -contains $Requested) { $script:MsgLanguage = $Requested } else { $unknown = $true }
  }
  $script:MsgBook = Read-MessageBook $script:MsgLanguage
  if (-not $Quiet) {
    $values = @{ value = $Requested; available = ($langs -join ', ') }
    if ($unknown) { Write-Host (Get-Message 'setup.unknown_language' $values) -ForegroundColor Yellow }
    elseif (-not $Requested) { Write-Host (Get-Message 'setup.language_hint' $values) -ForegroundColor DarkGray }
  }
  return $script:MsgLanguage
}
