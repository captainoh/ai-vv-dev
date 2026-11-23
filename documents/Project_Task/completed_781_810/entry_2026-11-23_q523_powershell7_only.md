---
type: completed_entry
updated: 2026-11-23
status: reviewed
tag: t856549192986
---

# 809차 · 2026-11-23 — 설치 · 적용 · 어댑터 스크립트는 PowerShell 7 이상 · Windows PowerShell 5.1 지원을 접었다(`Q-523` 닫음) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | `Q-523` — 이 파일이 그 닻을 이었다 |
| **경위** | [계획서](../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089-->(결정 표) · [진척](../../Works/powershell51_parse_failure/work_task.md)<!--r910037926962-->(조정 기록 · 최종 평가 목록) · [결과 보고](../../Works/powershell51_parse_failure/walkthrough.md)<!--r180594896487--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 설치 안내는 «PowerShell 5.1+» 라 했고 스크립트도 `#requires -Version 5.1` 이었는데, 5.1 에서는 배포기가 구문 분해부터 실패했다.

**답**: 약속을 실물에 맞췄다 — 실행 스크립트 여덟의 첫 줄을 `#requires -Version 7.0` 으로 바꾸고, 안내서는 «PowerShell 7 이상 · 5.1 은 지원하지 않음» 으로 맞췄다.
다시 재 보니 5.1 은 BOM 없는 파일의 한국어를 ANSI 코드 페이지로 읽어, 줄 끝 한글이 줄바꿈을 삼키면서 다음 줄을 주석에 붙였다.
한국어 Windows 에서는 배포기와 Antigravity 어댑터가 구문 분해부터 실패했고, Codex hook 어댑터는 오류 없이 코드 줄 셋을 잃었다.
영어 Windows 에서도 Obsidian 배포 스크립트가 깨졌다.
BOM 을 넣어도 배포기는 `$IsWindows`(StrictMode)에서 멈췄다 — 2026-09-18 부터 어느 언어의 5.1 에서도 돌지 않았다(추정).
이제 5.1 은 구문 오류 대신 «#requires 7.0» 으로 실행 전에 분명히 거절한다.
시험 `tests/test_powershell_help.py` 가 첫 줄 판 선언과 5.1 의 거절을 지킨다.

| 무엇 | 값 |
|---|---|
| 결정 | 조정자 위임 결정(사람 «위임(사슬 승인 포함)») — 계획 물음 1 ~ 5 가)(물음 1 = 5.1 을 접는다) · 작업 멈춤 승인 · `install.ps1` 68 행 주석 고침 |
| Phase | [asset_sync Phase 14](../../Implementation/deploy/asset_sync/feature_task/phase_14.md)<!--r232019503661--> · [adapters Phase 03](../../Implementation/deploy/adapters/feature_task/phase_03.md)<!--r345444154460--> |
| 판 | 그대로(`v8.324`) — 규격 저장소 자신의 설치 · 어댑터 스크립트 첫 줄과 안내서만 바뀌어 따르는 저장소의 검사 · 도구 결과가 달라지지 않는다 |
| 남은 것 | `install/deploy_obsidian_plugin.ps1` 의 안내 14 문장이 한국어 문자열로 바로 나온다(설치 안내의 언어 사전을 쓰지 않는다) — 대기열은 만들지 않았다 |
| 남은 검사 | `W5` +1 · `W6` +2 — 전부터 있던 것 |
| 사람의 최종 평가 | 최종 평가 목록은 [진척](../../Works/powershell51_parse_failure/work_task.md)<!--r910037926962--> 에 있다 — 조정자가 «최종 평가 — Q-523» 로 사람에게 올린다 |

**최종 평가**(2026-11-23 사람): «둘 다 최종 평가 통과» — 최종 평가 목록 세 행 전체(`Q-521` 과 함께) · 이로써 «Q-523 — 위임(사슬 승인 포함)» 의 일이 끝났다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `#requires` | 스크립트가 필요한 PowerShell 판을 밝히는 줄 — 판이 모자라면 실행 전에 거절한다 |
| BOM | 파일 맨 앞의 표지 바이트 — Windows PowerShell 5.1 은 이것이 없으면 장치의 옛 글자 표로 읽는다 |
| ANSI 코드 페이지 | Windows 가 언어마다 정한 옛 글자 표 — 한국어 949 · 영어 1252 |
| StrictMode | 없는 변수를 쓰면 오류로 멈추게 하는 PowerShell 설정 |
