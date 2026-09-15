# merge-block 의 «인식 · 교체» — 배포기(install.ps1)와 적용기(bootstrap_profile.ps1)가 함께 부른다.
# 설계: [DD-TM-05]<!--r739298124456--> (documents/SDD/010_SDD_deploy.md)
#
# 🔴 한 벌로 둔다 — 두 스크립트가 각자 구현하던 동안 적용기만 고쳐지고 배포기는 그대로였다(2026-09-15).
#    배포기는 줄바꿈까지 먹어 마커 앞뒤 빈 줄과 파일 끝 줄바꿈을 지웠고, 붙인 뒤 2회차에 한 번 더 바꿨다.
# 🔴 마커가 «없을 때» 어디에 둘지는 여기서 정하지 않는다 — 배포기는 뒤, 적용기는 앞(뼈대와 함께)이다.
#    그 정책은 경로의 성격이라 호출자가 갖는다.

function Find-MarkerSpan([string]$Text, [string]$Begin, [string]$End) {
  # 마커는 «줄 전체가 마커인 줄» 로만 인식한다.
  #   단순 IndexOf 는 본문에 인용된 마커 문자열을 진짜 마커로 오인해 그 지점에서 잘라 쓰는 바람에
  #   블록 뒷부분이 중복 잔존한다(배포기에서 실제 발생).
  #   ※ \s 가 아니라 [ \t] 를 쓴다. \s 는 개행을 포함해 마커 앞의 빈 줄과 뒤의 개행까지 삼키고,
  #     그 뒤를 잘라 붙이면 마커 밖이 원본과 달라진다(적용기 2026-08-05 · 배포기 2026-09-15 실제 발생).
  #   ※ 끝 문자군에 CR 을 넣는다. (?m) 의 $ 는 개행 앞에 붙는데, CRLF 파일에서는
  #     그 앞에 CR 이 남아 공백·탭만 허용하면 마커가 있는데도 «없다» 고 판정한다.
  #     2026-08-05 실사고: CLAUDE.md 371 → 597줄, 작업 원칙이 두 벌로 주입됐다.
  $reBegin = [regex]"(?m)^[ \t]*$([regex]::Escape($Begin))[ \t\r]*$"
  $reEnd   = [regex]"(?m)^[ \t]*$([regex]::Escape($End))[ \t\r]*$"
  $mB = $reBegin.Match($Text)
  if (-not $mB.Success) { return @{ State = 'none' } }
  $mE = $reEnd.Match($Text, $mB.Index + $mB.Length)
  # 🔴 시작만 있고 끝이 없으면 «고치지 않는다» — 끝을 모른 채 자르면 사용자 내용을 지우고,
  #    블록을 덧붙이면 다음 실행이 옛 시작 마커부터 새 끝 마커까지 지운다.
  if (-not $mE.Success) { return @{ State = 'broken' } }
  return @{ State = 'pair'; Start = $mB.Index; End = $mE.Index + $mE.Length }
}

function Merge-MarkerBlock([string]$Existing, [string]$Begin, [string]$End, [string]$Block) {
  # 결과: State 가 'pair' 면 Text 가 교체된 전문이다. 'none' · 'broken' 이면 Text 가 없고
  #       호출자가 배치(none)나 알림(broken)을 정한다. Wrapped 는 늘 준다.
  # 🔴 교체 범위는 «시작 마커 줄의 첫 글자 ~ 끝 마커 줄의 마지막 CR» 이다 — 그 밖의 바이트는 그대로 잇는다.
  $wrapped = "$Begin`n$Block`n$End"
  $span = Find-MarkerSpan $Existing $Begin $End
  $out = @{ State = $span.State; Wrapped = $wrapped; Text = $null }
  if ($span.State -eq 'pair') {
    $out.Text = $Existing.Substring(0, $span.Start) + $wrapped + $Existing.Substring($span.End)
  }
  return $out
}
