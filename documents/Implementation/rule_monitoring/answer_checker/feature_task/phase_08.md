---
type: phase
updated: 2026-11-27
status: closed
tag: t570874255917
---

## Phase 8 — 남은 것 ✅ · 트랙 B

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r768323328709--> |

> **닫음**(2026-11-27) — 옛 열린 단위 정리(`Works/old_open_units_cleanup`)에서 닫았다 · 남은 셋 중 (1) Stop hook 은 `hooks` Phase 16 이 걸었고 (3) `session_handoff/` 사각지대는 이 본문이 2026-09-03 해소로 적는다 · (2) 임계값 조이기는 대기열 [Q-532]<!--r310563285717--> 로 옮겼다(감시 설계 `050_thresholds.md` 의 «미정 … (대기열)» 자리).

- [ ] `Stop` hook 을 실제로 걸지 판단 — **알림형은 출력이 잘 안 보이고, 차단형은 우회를 부른다**
      현재는 **수동 실행 도구로만** 두었다. 사용자가 켜는 것을 전제한다
- [ ] 임계값 조이기 — 문서가 나아지면 `--metrics` 로 다시 재고 래칫 2단계
- [ ] **hook H2 의 사각지대 — `session_handoff/`** (2026-07-31 발견)
  - `doc_check_notice.py` 는 **`documents/` 를 품은 상위 디렉터리**를 프로젝트 루트로 삼는데,
    `session_handoff/` 는 그런 루트가 없어 **`documents/` 밖**으로 판정돼 조용히 빠진다
  - 실측: 이번 세션에 handoff 를 **4회 고쳤으나 hook 이 한 번도 울리지 않았다**.
    규격 밖 `status` 를 넣었어도 그 자리에서는 못 잡는다
  - **Phase 9 에서 `check_docs.py` 에만 전용 상수를 넣고 hook 에는 넣지 않았다** —
    같은 사각지대를 한쪽만 메운 것이다
  - **2026-09-03 에 해소됐다** — 재개 문서가 `<project>/documents/session_handoff/` 로
    옮겨져 hook 이 프로젝트 루트를 그대로 찾는다. 그 상수도 함께 회수됐다
    (체계 `v8.169` · [ADR-DS-0023](../../../../documentation_system/Decisions/ADR-DS-0023_handoff_inside_repo.md)<!--r442051911826-->)
  - **지금 고치지 않는 근거**: 루트 탐색 로직 자체를 바꿔야 하고,
    Phase 9 에서 검사 L1 오탐 3건이 실제로 났던 자리다. 관찰과 함께 판단한다
