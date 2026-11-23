---
type: completed_entry
updated: 2026-11-23
status: reviewed
tag: t719904716000
---

# 807차 · 2026-11-23 — PowerShell 주석 도움말을 영어 먼저 · 한국어 다음 한 블록으로 · `Get-Help` 가 블록을 읽게 고쳤다(`Q-520` 닫음) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-520` — 이 파일이 그 닻을 이었다 · 찾은 결함은 [Q-523](entry_2026-11-23_q523_powershell7_only.md)<!--r856549192986-->(Windows PowerShell 5.1 의 구문 분해 실패)이 받는다 |
| **경위** | [계획서](../../Works/powershell_help_language/work_plan.md)<!--r811808145454-->(결정 표) · [진척](../../Works/powershell_help_language/work_task.md)<!--r634561295101-->(조정 기록 · 최종 평가 목록) · [결과 보고](../../Works/powershell_help_language/walkthrough.md)<!--r897140872828--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 설치 · 적용 · 어댑터 스크립트 아홉의 주석 도움말(`Get-Help`)이 한국어뿐이었다 — 알림 사전을 쓸 수 없는 자리라 다국어 지원 묶음 2-5 에서 밖으로 두었다.

**답**: 한 블록에 영어 줄을 먼저 두고 한국어 줄을 그대로 뒤에 두었다 — 언어를 고르지 않고 두 언어를 다 보인다.
고치다 보니 일곱 파일의 블록이 `#requires` 바로 다음 줄이라 `Get-Help` 가 블록을 아예 안 읽고 문법 줄만 찍고 있었다 — 빈 줄 하나로 고쳤다.
주석 도움말은 알림 사전 밖이라 사슬 문서와 판은 그대로다.
시험 `tests/test_powershell_help.py` 가 pwsh 7 과(있으면) 5.1 에서 블록이 읽히고 두 언어가 드는지 지킨다.

| 무엇 | 값 |
|---|---|
| 결정 | 조정자 위임 결정(사람 «위임(사슬 승인 포함)») — 계획 물음 1 ~ 5 가) · 작업 멈춤 승인 · 새 결함은 대기열 `Q-523` |
| Phase | [display_language Phase 8](../../Implementation/rule_monitoring/display_language/feature_task/phase_08.md)<!--r977347636274--> |
| 판 | 그대로(`v8.323`) — 규격 저장소 자신의 설치 · 어댑터 스크립트 도움말만 바뀌어 따르는 저장소의 검사 · 도구 결과가 달라지지 않는다 |
| 남은 것 | Windows PowerShell 5.1 이 BOM 없는 파일의 한국어를 ANSI 로 읽어 `install.ps1` · Antigravity hook 어댑터가 구문 분해부터 실패한다 — 고치기 전부터다 · [Q-523](entry_2026-11-23_q523_powershell7_only.md)<!--r856549192986--> |
| 남은 검사 | `W5` +1 · `W6` +2 — 전부터 있던 것 |
| 사람의 최종 평가 | 최종 평가 목록은 [진척](../../Works/powershell_help_language/work_task.md)<!--r634561295101--> 에 있다 — 조정자가 «최종 평가 — Q-520» 로 사람에게 올린다 |

**최종 평가**(2026-11-23 사람): «최종 평가 통과» — 최종 평가 목록 세 행 전체 · 이로써 «Q-520 — 위임(사슬 승인 포함)» 의 일이 끝났다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 주석 도움말 | PowerShell 스크립트 머리의 `<# .SYNOPSIS … #>` 블록 — `Get-Help` 가 찍는다 |
| `#requires` | 스크립트가 필요한 PowerShell 판을 밝히는 줄 |
