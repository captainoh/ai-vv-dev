---
type: phase
updated: 2026-11-16
status: closed
tag: t532335865296
---

## Phase 237 ✅ — 표면 검토 hook 의 시간 상한 1200초 · 예산 건너뜀 안내 (2026-11-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [236](phase_236.md)<!--r159516442991--> · 경위: 조율형 [`surface_budget_q445` 계획서](../../../../Works/surface_budget_q445/work_plan.md)<!--r805788696882--> «조율표» |
| **대기열** | `Q-445` |
| **이행** | 감시 설계 [DD-RM-17]<!--r286005509756--> — 상한은 `hooks.json` 의 그 hook 줄 `timeout` 1200초와 hook 코드의 상한 상수가 같다 · 예산 건너뜀 줄은 «커밋 전에 직접 돌린다» 를 말한다 |
| **변경 대상** | `hooks/hooks.json` · `hooks/surface_check_notice.py` · `scripts/check_surface.py` · `tests/test_surface_fanout.py` |
| **상태** | 닫았다(2026-11-16) — 멈춤 2 «Q-445 코드» 조정자 승인(위임) · `01e39be3` · 배포(`sync_all`)는 들이기 단계 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261116-3` |

### 조정 기록

조정 기록은 [진척](../../../../Works/surface_budget_q445/work_task.md)<!--r109110775961--> 이 갖는다.

### 1. 무엇을 했나

사람의 답 «(가) 1200초»(2026-11-16) · 멈춤 1 «Q-445 설계» 승인(조정자 AI 세션 · 위임) 뒤다.

- `hooks/hooks.json` — Stop 의 표면 검토 hook 줄에 `"timeout": 1200`.
- `hooks/surface_check_notice.py` — `HOOK_LIMIT` 600 → 1200 · 주석에 «`hooks.json` 과 같은 값 · 시험이 맞댄다». 예산 `budget_for()` 는 식 그대로 800초가 된다.
- `scripts/check_surface.py` — 흩는 회차의 «시간 예산» 건너뜀 줄 끝에 «— 커밋 전에 `check_surface.py --file <문서>` 로 직접 돌린다». 몫 소진 줄에는 붙이지 않는다(직접 돌려도 같은 몫에 걸린다).
- `tests/test_surface_fanout.py` — 시험 둘: `hooks.json` 의 `timeout` 과 `HOOK_LIMIT` 이 같고 1200 · 예산 800 · 예산 건너뜀 줄이 문서마다 그 안내를 말하고 몫 소진 줄은 말하지 않는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시간 상한 | 도구가 명령 hook 을 끊는 초 — `hooks.json` 의 `timeout` |
| 시간 예산 | 그 상한 안에서 새 검토를 띄울 수 있는 초 — 넘으면 남은 문서를 «검토 없이 지나갔다» 로 남긴다 |
