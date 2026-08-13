---
type: log
updated: 2026-08-13
status: draft
---

## Phase 63 — 검사 `D4` · `check_all` 단계를 skill 절과 대조한다 (2026-08-13 착수)

계획은 [계획서 §6](../implementation_plan.md) 이 갖는다. 여기는 «무엇을 했나» 만 적는다.

- [ ] `doc-work` §2.7 을 **다섯으로** — 제목·명령 블록·표 3곳.
  코드보다 **먼저** 한다. 검사를 먼저 붙이면 자기 저장소가 첫 위반자가 된다
- [ ] **`검사 D4` 신설** — `check_docs.py` · `CHECKS` 를 형제 import 로 읽는다
- [ ] 전수 목록 **3곳** 등재 — 체계 §4.6 · `doc-verify` §3 · `doc-work` §4.
  같은 덩어리로 하지 않으면 그 실행에서 `검사 D3` 가 자기를 보고한다
- [ ] 회귀 시험 **3건** — 걸리는가 · 침묵하는가 · **절 제목이 바뀌어도 꺼지지 않는가**
- [ ] `SDD` 반영 — [02_overview](../../../../System_Design/rule_monitoring/02_overview.md) 「저장소 단위」
- [ ] 체계 **`v8.39`** — 변경이력 신설 · 색인 재생성 · 진입점 판 번호
- [ ] 마감 — 검사 5종 · `pytest` · 배포 · `Project_Task` 등재

**착수 시점의 실측**: `check_all.py` 의 `CHECKS` 는 5행인데 `doc-work` §2.7 은 제목이
「넷을 이 순서로」이고 명령 4줄 · 표 4행이다. `doc-verify` §1 은 다섯째까지 등재돼 있다.
