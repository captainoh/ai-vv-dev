---
type: phase
updated: 2026-11-19
status: closed
tag: t555431140898
---

## Phase 171 ✅ — hook 진입점의 최상위 예외 받기 · 회수된 낱말 «session» (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [170](phase_170.md)<!--r344951244075--> · 경위: [묶음 계획서](../../../../Works/hook_surface_tools_q480/work_plan.md)<!--r494501696313--> |
| **대기열** | `Q-480` 의 일부(분석 `B09`) · `Q-483` 의 일부(«session») |
| **이행** | 감시 설계 [DD-RM-01] — «어느 hook 이든 스스로 죽을 때는 `exit 0`» 을 `H5` · `H10` · `H12` 에서도 지킨다 · 설계의 어긋남 줄을 지웠다 |
| **변경 대상** | `scripts/check_answer.py` · `hooks/surface_check_notice.py` · `hooks/stdin_python_guard.py` · `hooks/session_close_notice.py` · `tests/test_hook_top_level_exception.py`(새 파일) · `tests/test_hook_h3.py` |
| **상태** | 닫았다(2026-11-19) — 층 `묶음 1 SDD 층` 을 조정자 AI 세션이 승인 · 완료 776차 · 배포는 없다(hook 은 원래 작업 폴더에 들어가는 순간 반영된다) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261119-a` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_surface_tools_q480/work_task.md)<!--r812799759847--> 이 갖는다.

### 1. 무엇을 했나

조정자 결정 «묶음 1 계획 — 권고대로»(물음 1 가 — stderr 한 줄 · 필요하면 `harness.silent` · `exit 0`) 뒤다.

- `scripts/check_answer.py`(`H5`) — `main()` 이 `_run()` 의 예외를 받아 «훅이 실패했으나 넘어간다» 한 줄을 stderr 에 내고 `_quiet_exit()`(그 harness 의 «조용함» 꼴 · `0`)로 빠진다.
- `hooks/surface_check_notice.py`(`H10`) · `hooks/stdin_python_guard.py`(`H12`) — 본문을 `_main()` 으로 옮기고 `main()` 이 최상위 예외를 받는다 · 같은 꼴로 빠진다.
  - `H12` 는 종전에 판정 «뒤» 의 harness 부르기가 `try` 밖이었다.
- `hooks/session_close_notice.py` — handoff 안내의 «규격(session·status·done/)» 을 «규격(status·done/)» 으로 — `session:` 은 체계 `v8.169` 에 회수됐다.
- 본보기는 `hooks/doc_check_notice.py`(`H2`) 끝의 `except` 다.

### 2. 확인

| 무엇 | 결과 |
|---|---|
| 새 시험 셋(`H5` · `H10` · `H12`)을 고치기 «전» 코드로 | 실패 — `RuntimeError` 가 밖으로 샜다 · 대조군(막기 그대로)은 통과 |
| «session» 단언을 고치기 «전» 코드로 | 실패 |
| 고친 뒤 시험 파일 · 표면 · hook 묶음 회귀 | 통과 |

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 최상위 예외 받기 | 프로그램 맨 바깥에서 뜻밖의 오류를 받아 조용히 끝내는 장치 |
| «조용함» 꼴 | 할 말이 없을 때 그 harness 가 요구하는 출력 — Codex · Antigravity 는 빈 JSON |
