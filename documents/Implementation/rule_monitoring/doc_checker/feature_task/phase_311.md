---
type: phase
updated: 2026-11-30
status: draft
tag: t455465792467
---

## Phase 311 — `검사 W16` 이 symlink 를 지나는 저장소 경로에서도 잰다 (2026-11-30)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [310](phase_310.md)<!--r355911802815--> · 조율 [public_release 계획서](../../../../Works/public_release/work_plan.md)<!--r213213563302--> 9.14 절 — 대기열 `Q-375` 의 범위 추가(Mac 회차 판정 3) · 설계 [DD-RM-14]<!--r566646774720--> |
| **변경 대상** | `scripts/check_docs.py`(`check_unregistered_units` 의 경로 맞대기) · `tests/test_check_docs_w16.py` — 설계는 고치지 않는다(코드가 설계를 어긴 것) |
| **상태** | 코드 승인(2026-12-01) — 조정자 «Phase 코드 확인» 승인(`80b3fcc7`) · 닫기는 다시 보낸 뒤 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas_worker_20261130` |

### 조정 기록

조정 기록은 조율의 [진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> 이 갖는다.

### 무엇이 문제인가 — 고치기 전에 적는다

2026-11-30 Mac 회차에서 `검사 W16` 시험 여섯이 실패했다 — 임시 폴더 `/var/…` 가 `/private/var/…` 를 가리키는 symlink 다.
`check_unregistered_units` 는 «이번 변경» 파일을 `git rev-parse --show-toplevel`(실경로) 위에 세우고, 풀지 않은 문서 폴더에 맞댄다.
두 경로의 앞머리가 달라 모든 파일이 «문서 폴더 밖» 으로 건너뛰어진다 — 저장소 경로가 symlink 를 지나면 W16 이 조용하다.

### 할 것

1. 시험 먼저 — symlink 를 지나는 경로로 저장소를 열어도 W16 이 운다 · 고치기 전에 실패해야 한다(Windows 에서 symlink 를 못 만들면 건너뛴다).
2. 코드 — 맞대기 전에 저장소 맨 위와 문서 폴더를 실경로로 푼 뒤, 지적의 경로는 종전대로 받은 루트 기준으로 낸다.
3. 회귀 · `check_all` → 멈춤 «Phase 코드 확인»(조정자).

### 한 것 — 2026-12-01 (할 것 1 ~ 2)

| 할 것 | 무엇을 했나 | 무엇이 지키나 |
|---|---|---|
| 1 | 시험 하나(`TestLinkedPath`) — 작업 폴더를 링크(POSIX 는 symlink · Windows 는 권한 없이 되는 junction)로 열어도 W16 이 운다 | 고치기 전에 Windows 에서 실패했다 — junction 도 git 이 실경로를 내 macOS 와 같은 꼴이 났다 |
| 2 | `check_unregistered_units` 가 저장소 맨 위와 문서 폴더를 실경로로 맞대고, 이어지는 판정과 지적 경로는 받은 루트 기준으로 낸다 | W16 시험 열셋 통과 |

- Mac 회차의 나머지 경로 실패(`number_ledger` · `sweep_candidates` · `edition_filter`)는 실패 줄이 없어 이 Phase 밖이다 — 대기열 후보.

### 변경이력

- **2026-12-01** — 한 것(할 것 1 ~ 2) · 상태를 «코드 확인 대기» 로(Claude Opus 5.5).

- **2026-11-30** — 열었다 — 무엇이 문제인가 · 할 것(Claude Opus 5.5).
