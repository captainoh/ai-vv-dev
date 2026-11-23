---
type: completed_entry
updated: 2026-11-20
status: reviewed
tag: t173819935276
---

# 795차 · 2026-11-20 — 다국어 지원의 설치 안내 언어를 들였다 — `-Language` · 변환 어댑터 · `install.sh` 진입 몇 줄(`Q-509` 의 일부) · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [781~810차](../completed_781_810.md)<!--r835097036277--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없다 — [Q-509](entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> 의 일부(구현 묶음 2-2)만 끝났다 · 칸은 남은 몫(구현 묶음 2-3 ~ 2-5 · 묶음 3)으로 갱신했다 |
| **새 칸** | 없다 — `Q-512` 칸에 `install/deploy_obsidian_plugin.ps1` 의 안내를 «함께 할 것» 으로 더했다 |
| **경위** | [계획서](../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304-->(결정 표 · 조정 기록) · [진척](../../Works/multilingual_installer_language/work_task.md)<!--r700608199094--> · [결과 보고](../../Works/multilingual_installer_language/walkthrough.md)<!--r372618558837--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 공개본을 받은 사람은 설치 안내를 AI 를 거치지 않고 직접 읽는다 — 어느 project 에도 속하지 않는 설치 · 동기화 · 적용 스크립트의 안내를 그 사람이 고른 언어로 내야 했다.

**답**: 설치 인자 `-Language` 하나로 고르고, 없으면 영어로 낸다 — 문장은 묶음 2-1 의 사전에서 이름으로 꺼낸다.
설계 [DD-TM-14]<!--r171647537070--> 를 Feature `deploy/asset_sync` · `deploy/profile_bootstrap` · `deploy/adapters` 가 받는다.

| 무엇 | 값 |
|---|---|
| 결정 | «가) 인자로 받기» · «가) 없앤다» · «가) Q-512 와 함께» · «가) 표본 확인» · «사슬 두 곳 승인 · ADR 가 · en 표본 승인» · «맞다 · ADR 가» |
| 사슬 | `SDD` 030 어댑터 규범(ADR-0045 결정 6 의 넷째 안을 바꿈 · 새 ADR 없음) · `SDD` 130 merge-block · 시험 계획 `IT-06` 방법 칸 |
| Phase | [asset_sync 13](../../Implementation/deploy/asset_sync/feature_task/phase_13.md)<!--r436478449455--> · [profile_bootstrap 23](../../Implementation/deploy/profile_bootstrap/feature_task/phase_23.md)<!--r269002741313--> · [adapters 2](../../Implementation/deploy/adapters/feature_task/phase_02.md)<!--r986129979563--> |
| 판 | 그대로(`v8.318`) — 규격 · 검사기 · 설정 열쇠를 고치지 않았다 |
| 풀린 검사 | `검사 D13`(`SR-226`) · `D25`(`DD-TM-14`) — 묶음 2 사슬 층이 남긴 둘 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 설치 안내 | project 밖에서 도는 설치 · 동기화 · 적용 스크립트가 화면에 내는 문장 |
| 변환 어댑터 | 배포 때 한 CLI 의 자산을 다른 CLI 의 꼴로 바꿔 놓는 스크립트 |
| 진입 몇 줄 | `install.sh` 를 배포기가 아니라 `install.ps1` 로 넘기는 영어 안내로 줄인 것 |
