# hook 변환기 둘(Codex · Antigravity)이 함께 쓰는 python 이름 고르기.
#
# 설계: [DD-RM-85]<!--r679743071955--> · 요구 [SR-218]<!--r449119878828--> · 대기열 Q-325.
# 다른 harness 의 생성물은 «배포할 때» 그 장치에서 이름을 골라 박는다 — 생성물에는 실행기(sh)를 남기지 않는다.
# 고르는 규범은 Claude 쪽 실행기(hooks/run_python.sh)와 같다 — python 먼저 · python3 다음 ·
# 이름이 «있다» 가 아니라 판 하한 3.9 확인이 «돈다» 로 고른다 · 확인에 표준 입력을 주지 않는다.
#
# 🔴 못 찾으면 'python' 을 돌려주고 warning 을 낸다 — 배포를 멈추지 않는다(고치기 전과 같은 꼴로 남는다).

$HOOK_PYTHON_CANDIDATES = @('python', 'python3')

function Get-HookPythonName {
  [CmdletBinding()]
  param([string[]]$Candidates = $HOOK_PYTHON_CANDIDATES)
  $tried = @()
  foreach ($name in $Candidates) {
    $cmd = Get-Command -Name $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $cmd) { $tried += (Get-Message 'adapter.python_missing' @{ name = $name }); continue }
    try {
      $null | & $cmd.Source -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' *> $null
      if ($LASTEXITCODE -eq 0) { return $name }
    } catch { }
    $tried += (Get-Message 'adapter.python_unusable' @{ name = $name })
  }
  Write-Warning (Get-Message 'adapter.python_not_found' @{ tried = ($tried -join ' ') })
  return 'python'
}

function Assert-HookRepoRootNoSpace([string]$root) {
  # 저장소 경로에 공백이 있으면 생성물을 쓰기 «전» 에 멈춘다(대기열 Q-502 · SDD §18.5 [DD-RM-44]<!--r836101048345-->).
  # 🔴 변환은 인용을 걷은 명령을 내놓는다 — 공백 경로는 인자가 갈려 hook 이 소리 없이 죽는다.
  #    지키는 꼴(감싼 실행 파일 · 짧은 경로)은 두지 않는다 — 배포 전제(«공백 없는 경로») 로 정했다(사람 결정 2026-11-19).
  # 🔴 이미 있는 생성물은 건드리지 않는다 — 깨진 것으로 덮지 않는다.
  if ($root -match '\s') {
    throw (Get-Message 'adapter.repo_path_space' @{ path = $root })
  }
}

function Set-HookPythonName([string]$cmd, [string]$name) {
  # 원본 명령(이미 경로를 박고 인용을 걷은 꼴)의 해석기 자리를 $name 으로 바꾼다.
  #   sh <…>/hooks/run_python.sh <스크립트> …  →  <name> <스크립트> …   (실행기를 벗긴다)
  #   python <스크립트> …                       →  <name> <스크립트> …   (옛 꼴)
  $out = $cmd -replace '^\s*sh\s+\S*hooks[\\/]run_python\.sh\s+', ''
  $out = $out -replace '^\s*python3?\s+', ''
  return "$name $out"
}
