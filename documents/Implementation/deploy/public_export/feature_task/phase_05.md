---
type: phase
updated: 2026-10-27
status: closed
tag: t301014510450
---

## Phase 5 — 받는 사람의 문서 ✅ (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r842516628623--> — [DD-TM-07]<!--r284570143940--> |
| **되는 항목** | `Project_Task` «진행 중» 의 공개본 줄 — 차례 17 |
| **경위** | [public_release 계획서](../../../../Works/public_release/work_plan.md)<!--r213213563302--> Phase E · [Phase 4](phase_04.md)<!--r710306170149--> 다음 · 결정 11(plugin 이름) 뒤 |

### 앞서 한 것 — 무엇을 어디에 두나 (2026-10-27)

**루트 `README` 규칙([체계 §4.12.2]<!--r242670707620-->)을 먼저 읽었다** — 담는 것은 Overview · 첫 걸음 · Quick Start 3줄 · 링크다.
공개본 작업 계획은 지원 범위 · 알려진 한계를 «`README` 에 적는다» 고 했으나, 그 둘은 사실이라 규칙과 부딪힌다.

- 결정: 사실은 `Guide/` 새 문서에 두고 `README` 는 링크만 건다([계획서 §2](../feature_plan.md)<!--r842516628623-->).
  - 근거: 지금 `README` 링크 59개 중 10개가 깨져 있다(설계 · 요구 문서가 옮겨 간 뒤) — 검사망 밖이라 아무도 몰랐다.
- 코드는 폴더 이름(`ai_agent_skills`)을 경로로 쓰지 않는다 — 이름은 주석 · 마커 문자열에만 있다(`grep`).
  그래서 공개본은 어느 이름으로 clone 해도 된다고 적는다. 다른 이름 폴더에서 끝까지 도는지는 공개 전 검증(public_release 차례 19)이 잰다.

### 할 것

- [x] `LICENSE` — MIT · 저작권자 `captainoh`(메일 대응의 이름과 같다) · 연도는 첫 커밋(2026-06-13)의 해.
- [x] [Guide/support_and_limits.md](../../../../Guide/support_and_limits.md)<!--r925536952542-->(새) — 지원 범위 · 알려진 한계 다섯 · 문서 속 커밋 번호를 대응표로 푸는 법.
  - 대응표는 `git fetch origin history-map` 뒤 `FETCH_HEAD` 로 읽게 했다 — 한 가지만 받은 clone 에서도 돈다.
- [x] `README.md` — 규칙대로 다시 썼다: 첫 줄(공개본 작업 계획 «이름 `ai-vv-dev` 의 판단» 절의 대응) · 영어 한 줄 · 무엇이 들어 있나 · Quick Start 3줄 · 어디부터 읽나 · 라이선스.
  링크 13개 모두 실재한다(옛 판은 59개 중 10개가 깨져 있었다).
  - 영어 한 줄은 계획에 없던 것이다 — 한국어를 못 읽는 방문자가 «문서가 한국어다» 를 첫 화면에서 알게 했다.
- [x] `local.config.example.yaml` — `public_export:` 견본(가짜 값 · 주석). 주석을 풀어 도구의 `load_rules` 로 읽히고 치환이 기대대로 되는 것을 봤다.
- [x] 옛 저장소 주소 — plugin 선언 둘(설명 · 열쇠말 · `homepage`) · Antigravity 패키징(설명 · `repository`) · `Guide/install.md`(clone 두 줄 · 경로 예시).
  - 남긴 것: 설계 `SDD_deploy` 의 «저장소 위치» 줄 — 작업 저장소의 사실이고 사슬 문서다. 한계 표의 «저장소 이름» 이 그 어긋남을 밝힌다.
  - Antigravity 패키징 `name`(`local-skills`)은 설치 경로의 이름이라 그대로 둔다.
- [x] 문서 지도 한 줄 · 생성기 · `check_all` · 커밋.
  - 판을 올리지 않는다 — 규격 · 검사기를 고치지 않았다. 받는 사람의 문서와 선언의 글만 바뀌었다.
