---
type: phase
updated: 2026-11-20
status: closed
tag: t436478449455
---

## Phase 13 — 설치 · 동기화 안내를 고른 언어로: `-Language` · 사전 읽기 함수 · `install.sh` 진입 몇 줄 `Q-509` 구현 묶음 2-2 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r709545326309--> · 조율 [묶음 2-2 계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-TM-14]<!--r171647537070--> — 요구 [SR-226]<!--r269511672715--> |
| **변경 대상** | `install/install.ps1` · `install/sync_all.ps1` · `install/lib/messages.ps1`(새) · `install/install.sh` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_install_language.py`(새) · `tests/test_merge_block.py` · `documents/Guide/install.md` |
| **상태** | 닫았다(2026-11-20) — 완료 795차 · 판 그대로(`v8.318`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> «결정» 표와 [진척](../../../../Works/multilingual_installer_language/work_task.md)<!--r700608199094--> 이 갖는다.

### 1. 무엇을 하나

- **사전 읽기 함수** — PowerShell 이 `scripts/messages/<언어>.json` 을 읽고 이름으로 문장을 꺼낸다 · 언어는 인자 하나로만 정한다.
- **배포기 · 동기화** — 인자 `-Language` · 없으면 영어 · 인자 없이 돌면 첫머리에 고르는 법 · 모르는 값이면 영어로 한 번 알림 · `sync_all` 은 받은 값을 넘긴다.
- **`install.sh`** — bash 배포기를 걷고 영어 진입 몇 줄(사람 «가) 없앤다»).

### 2. 결과

- 새 `install/lib/messages.ps1` — 같은 JSON 사전을 읽고 이름으로 문장을 꺼낸다 · 언어는 인자 하나로만 · 없으면 영어 + 첫 줄에 고르는 법 · 모르는 값이면 영어 + 한 번 알림.
- `install.ps1` · `sync_all.ps1` 에 `-Language` — 동기화는 고른 값을 배포기에 넘겨 첫 줄 안내가 한 번만 나온다 · 배포기는 그 값을 변환 어댑터에 넘긴다.
- `install.sh` 는 영어 진입 몇 줄 — bash 배포기를 걷었다(사람 «가) 없앤다») · 배포하지 않았다는 뜻으로 종료 코드 1.
- DryRun 으로 확인 — 인자 없음 영어 · `-Language ko` 한국어 · 모르는 값 영어 + 알림 · 계획 대상 목록이 두 언어에서 같다(2026-11-20).
- 시험 — 새 `test_install_language`(`IT-48`) · 병합 · 검증 종료 코드 시험이 사전을 함께 옮기고 이름으로 단언한다 · 회귀 전체 통과(2026-11-20).

### 변경이력

- **2026-11-20 (2차)** — 결과를 채우고 닫았다 · 완료 795차(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
