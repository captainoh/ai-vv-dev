---
type: phase
updated: 2026-11-19
status: closed
tag: t330659944934
---

## Phase 172 ✅ — hook H12 막기로 정한 뒤의 예외는 막는다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [171](phase_171.md)<!--r555431140898--> · 경위: [묶음 계획서](../../../../Works/hook_h12_answer_log_q493/work_plan.md)<!--r796166340703--> |
| **대기열** | `Q-493` 전체 |
| **이행** | 감시 설계 [DD-RM-70]<!--r883654895328--> «어디서 도나» 의 새 항목 — 판정 중 예외는 지나가고, 막기로 정한 뒤 알리는 길의 예외는 harness 공용 모듈 없이 막는다 |
| **변경 대상** | `hooks/stdin_python_guard.py` · `tests/test_hook_top_level_exception.py` |
| **상태** | 닫았다(2026-11-19) — 층 `묶음 (1) SDD 층` 을 조정자 AI 세션이 승인 · 완료 780차 · 배포는 없다(hook 은 원래 작업 폴더에 들어가는 순간 반영된다) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-g` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_h12_answer_log_q493/work_task.md)<!--r976813150632--> 이 갖는다.

### 1. 무엇을 했나

사람 «다) 갈래별 (권장)» 뒤다(조정자 물음 «Q-493 — 실행 안전 장치 H12 가 스스로 예외로 죽을 때 어떻게 할까요?» 의 답).

- `hooks/stdin_python_guard.py` — `_main` 이 판정으로 막을 까닭을 얻은 뒤 harness 부르기(import · `feedback`)를 `try` 로 감싼다.
  거기서 예외가 나면 막는 글에 «훅이 실패했으나 막는다: <까닭>» 을 붙여 stderr 에 내고 `2` 를 돌려준다 — Claude 의 막는 꼴이다(이 hook 은 Claude 에만 걸려 있다).
- 판정 전 · 중 예외(입력 읽기 · `judge`)는 종전대로 `0` 으로 지나간다 · 바깥 `main` 의 받기도 그대로다.
- 머리 주석 · `main` 주석에 갈래 한 줄씩.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 바꾼 시험 `test_h12_stdin_guard_after_judgement` · 새 시험 `test_h12_blocks_when_harness_cannot_load` 를 고치기 «전» 코드로 | 실패 — 둘 다 `0 != 2` |
| 새 대조군 `test_h12_judgement_exception_passes`(판정 중 예외)를 고치기 «전» 코드로 | 통과 — 종전 동작 그대로 |
| 고친 뒤 시험 파일 · `H12` · 답변 · 기록 자리 묶음 | 통과(76) |
| 실사용 | 작업 중 낸 `python -` heredoc 이 이 hook 에 막혔다 — 막는 길은 그대로 돈다 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 갈래별 | 예외가 «판정 전 · 중» 인지 «막기로 정한 뒤» 인지에 따라 다르게 하는 것 |
| 막는 꼴 | 그 harness 가 «이 도구 호출을 하지 마라» 로 읽는 출력 — Claude 는 stderr + 종료 코드 `2` |
