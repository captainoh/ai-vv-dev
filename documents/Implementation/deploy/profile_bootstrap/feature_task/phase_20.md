---
type: phase
updated: 2026-11-17
status: closed
tag: t132429299205
---

## Phase 20 — 작업공간 `GEMINI.md` 의 Antigravity 적재 상한을 지킨다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r580529733832--> · 앞 Phase [19](phase_19.md)<!--r668584535558--> · 묶음 [Q-376 계획서](../../../../Works/workspace_principles_load_margin/work_plan.md)<!--r590999144281--> |
| **대기열** | `Q-376` |
| **이행** | 설계 [DD-TM-06]<!--r216361529123--> 곁 «Antigravity 쪽 크기» — 요구 [SR-219]<!--r893163211999--> · 시험 [IT-44]<!--r338620369128--> |
| **변경 대상** | `install/bootstrap_profile.ps1` · `tests/test_integration.py` · `tests/test_repo_agents.py` · `profiles/workspace/CLAUDE.template.md`(머리말만) · `profiles/workspace/CHANGELOG.md` |
| **상태** | 닫았다(2026-11-17) — 완료 755차 · 판 그대로 · 배포는 들인 뒤(사람 결정 «들인 뒤 AI 가 돌림») |
| **작성자** | Claude (Opus 5.5) · `aas-worker-20261117-12`(작업 단계 — Q-376) |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/workspace_principles_load_margin/work_task.md)<!--r254366011984--> 이 갖는다.

### 1. 무엇을 했나

- **시험 먼저** — `tests/test_integration.py` 에 `TestAntigravityLoad`(`IT-44`) 넷 · `tests/test_repo_agents.py` 에 적용기 판정 셋.
  고치기 전 코드에서 다섯이 실패했다 — 적용기 판정 셋 · 상한 값 맞대기 · 템플릿 예산(주입될 마커 구간 22,367 B > 예산 22,000 B).
- **적용기** — 상수 `$AntigravityDocLimit`(24,000) · 함수 `Test-AntigravityDocSize`(파일 «전체» 를 재어 넘으면 알리고 거짓).
  주입 뒤(`GEMINI.md` · 미리보기 아닐 때)와 `-Validate`(거짓이면 실패) 두 자리가 같은 함수를 부른다.
- **템플릿 머리말** — NOTE 와 머리 표만 줄였다(22,285 → 21,833 B) · `## Working Principles` 아래는 바이트까지 그대로.
  남긴 행동 규칙과 줄인 것은 [`profiles/workspace/CHANGELOG.md`](../../../../../profiles/workspace/CHANGELOG.md) 2026-11-17 항목이 갖는다.
- 시험의 «주입될 마커 구간» 계산이 2026-11-17 작업공간 `GEMINI.md` 의 끝 마커 끝 자리(22,367)와 바이트까지 같은지 맞대 보았다 — 처음 쓴 계산이 한 바이트 모자라 고쳤다.

### 2. 판정 — 템플릿 예산의 남은 여유

- 줄인 뒤 주입될 마커 구간은 21,915 B — 예산 22,000 B 까지 **85 B** 남는다(작업 원칙의 끝이 잘리기까지는 2,085 B).
- 계획서의 추정(800 ~ 1,000 B 되찾음)보다 적다 — 머리 표의 숨은 번호 넷과 남긴 행동 규칙 넷이 줄일 수 없는 몫이었다.
- 결과: 다음에 작업 원칙에 85 B 넘게 더하면 시험이 실패한다 — 그때 꼬리 예비분이나 원칙 문장 압축을 사람이 정한다(계획서 물음 2 의 (가-2)).

### 3. 들인 뒤 — 배포

작업공간 파일은 이 Phase 가 고치지 않는다. 들인 뒤 원래 작업 폴더에서 `bootstrap_profile.ps1 -DryRun` → 실제 → `-Validate` 차례로 돌리고 전후 바이트를 보고한다(사람 결정 «들인 뒤 AI 가 돌림»).

### 변경이력

- **2026-11-17** — 작성(멈춤 «Q-376 코드» · Claude Opus 5.5).
