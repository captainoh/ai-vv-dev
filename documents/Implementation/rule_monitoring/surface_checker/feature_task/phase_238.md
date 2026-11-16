---
type: phase
updated: 2026-11-17
status: closed
---

## Phase 238 ✅ — 상태 잠금 · 바꿔치기 · 읽기가 Windows 경합을 견딘다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [237](phase_237.md)<!--r532335865296--> · 경위: 조율형 [`surface_state_lock_q456` 계획서](../../../../Works/surface_state_lock_q456/work_plan.md) «조율표» |
| **대기열** | `Q-456` |
| **이행** | 감시 설계 [DD-RM-17]<!--r286005509756--> — «잠금은 없을 때만 만드는 파일 하나 · 잡지 못하고 오래 걸리면 쓰기를 건너뛰고 그 사실을 남긴다» 를 Windows 에서도 지킨다. 설계는 고치지 않았다 |
| **변경 대상** | `scripts/check_surface.py` · `tests/test_surface_fanout.py` |
| **상태** | 닫았다(2026-11-17) — 사슬 층 멈춤 없음 · 들이기 전 보고 · 배포(`sync_all`)는 들이기 단계 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-3` |

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_state_lock_q456/work_task.md) 이 갖는다.

### 1. 무엇을 했나

조정 쪽 결정(위임 — 물음 1 (다) · 물음 2 예 · 물음 3 더하지 않음)과 사람의 «스케줄대로 열기»(2026-11-17) 뒤다.
상태 쓰기의 뜻(잠금의 자리 · 이름 · 마감 · 상태 파일의 꼴 · «본 줄» 캐시)은 바꾸지 않았다.

- `scripts/check_surface.py`
  - `update_state` — 잠금 대기 고리가 `PermissionError` 도 «잡혀 있다» 로 받아 마감(`STATE_LOCK_WAIT`)까지 기다린다(결함 A).
  - `save_state` — 바꿔치기(`os.replace`)의 `PermissionError` 를 `STATE_RETRY_TRIES` 번까지 다시 해 보고, 끝내 안 되면 임시 파일을 지우고 예외를 올린다.
    `update_state` 가 그 `OSError` 를 받아 «상태를 바꿔치지 못했다 — <예외 이름>» 을 돌려준다(결함 B).
  - `load_state` — 파일을 여는 단계의 `PermissionError` 만 같은 횟수까지 다시 읽는다. 깨진 JSON · 다른 꼴은 곧바로 «읽기 실패» 그대로다(결함 C).
  - 상수 둘 — `STATE_RETRY_GAP`(0.02초 · 잠금 대기 간격도 이것으로) · `STATE_RETRY_TRIES`(25).
- `tests/test_surface_fanout.py`
  - `TestWindowsSharing` — 시험 여섯: 잠금 · 바꿔치기 · 읽기마다 «몇 번 막혔다 풀리면 이어 간다» · «끝내 막히면 까닭을 돌려준다(예외 아님) · 임시 파일을 남기지 않는다 · 잠금을 풀고 나간다».
    `PermissionError` 를 바꿔 끼워 내므로 운영체제와 무관하게 결정적이다.
  - 경합 시험 — racer 의 stderr 를 받아 실패 메시지에 싣는다. 판정 · 횟수는 그대로.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 새 시험 여섯을 고치기 «전» 코드로 | 실패 — 잠금 둘은 «상태 잠금을 만들지 못했다 — PermissionError», 바꿔치기 · 읽기는 예외 |
| 시험 파일 전체 | 통과 |
| 경합 시험 홀로 10번 | 10번 통과 |
| 계획 단계 탐침 다시(고친 코드) | 한 쌍 10회 · 여섯 쌍 동시 5회(30쌍) 모두 400행 · 쓰기 · 읽기 겹침 3회 모두 예외 0 · 읽기 실패 0 · 300행 · 임시 파일 0 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 지우는 중(delete-pending) | Windows 에서 지운 파일이 잠깐 이름을 붙든 채 남은 상태 — 그 이름으로 새로 만들면 `PermissionError` |
| 바꿔치기 | 임시 파일에 다 쓴 뒤 이름을 바꿔 원본 자리에 놓는 것 |
| 바꿔 끼우기(mock) | 시험에서 진짜 함수 대신 정해진 동작을 하는 가짜를 넣는 것 |
