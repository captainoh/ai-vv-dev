#!/usr/bin/env sh
# ai_agent_skills — macOS · Linux 진입. 배포기가 아니다.
# 설계: [DD-TM-14]<!--r171647537070--> — 배포기는 세 플랫폼 모두 install/install.ps1(PowerShell 7+)이다.
# 🔴 이 파일은 «install.ps1 을 부르는 법 · 언어를 고르는 법» 만 알리는 영어 몇 줄이다 — 늘리지 않는다.
#    셸에는 JSON 해석기가 없어 사전을 읽지 않는다 · 언어를 고르기 전이라 늘 영어다(SR-226 «고르지 않으면 영어»).
#    bash 배포기(symlink · merge-block · yq)는 2026-11-20 에 걷었다 — 사람 결정 «가) 없앤다».
here="$(cd "$(dirname "$0")" && pwd)"
echo "ai_agent_skills: on macOS and Linux the installer is install.ps1 (PowerShell 7+ and the powershell-yaml module)."
echo "  Run:    pwsh $here/install.ps1 -DryRun     (preview, changes nothing)"
echo "          pwsh $here/install.ps1             (deploy)"
echo "  Language: messages are in English by default; add -Language <code> for another (available: the files in scripts/messages/)."
echo "  Setup guide: documents/Guide/install.md"
exit 1
