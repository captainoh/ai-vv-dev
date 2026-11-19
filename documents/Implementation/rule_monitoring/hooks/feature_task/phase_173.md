---
type: phase
updated: 2026-11-19
status: closed
tag: t500319396374
---

## Phase 173 ✅ — 공백 든 저장소 경로에서 hook 변환 handler 가 쓰지 않고 멈춘다 (2026-11-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 조율 [묶음 2 계획서](../../../../Works/deploy_codex_q497_q502/work_plan.md)<!--r248732924534--> |
| **대기열** | `Q-502` |
| **이행** | 감시 설계 [DD-RM-44]<!--r836101048345--> `§18.5` 의 공백 경로 규범(2026-11-19 «미정» 을 풀었다) |
| **변경 대상** | `adapters/lib/hook_python.ps1` · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py` · `documents/Guide/install.md` |
| **결정** | 사람 «가) 배포 전제 + 멈춤 (권장)»(2026-11-19 · 조정자가 전함) · Antigravity 를 함께 고친 것은 조정자 결정(조율 계획서 물음 2) |
| **상태** | 닫았다(2026-11-19) — 층 `묶음 2 SDD 층` 을 조정자 AI 세션이 승인 · 완료 781차 · 판 그대로 · 배포는 원래 작업 폴더의 `sync_all` |
| **작성자** | Claude (Opus 5.5) · `aas-worker-20261119-h` |

### 조정 기록

조정 기록과 최종 평가 목록은 조율의 [진척](../../../../Works/deploy_codex_q497_q502/work_task.md)<!--r863782292433--> 이 갖는다.

### 1. 무엇을 했나

- **재현**(2026-11-19 · 생성물만 · `~/.codex` 에 쓰지 않음) — 두 handler 를 `-RepoRoot 'C:\My Data\…'` 로 돌리니 생성물이 `python sh C:\My Data\…/run_python.sh …` 가 됐다. 인용을 걷은 뒤라 인자가 갈리고, 실행기를 벗기는 치환은 아예 맞지 않았다.
- **시험 먼저** — 두 시험 파일에 하나씩: 공백 든 `-RepoRoot` 면 종료 코드가 0 이 아니고, 출력에 «공백» 이 있고, 이미 있던 `hooks.json` 이 그대로다. 고치기 전 코드에서 둘 다 실패했다(종료 코드 0 · 깨진 생성물로 덮음).
- **변환 handler** — 공통 `hook_python.ps1` 에 `Assert-HookRepoRootNoSpace` 를 두고, 두 handler 가 저장소 경로를 정한 직후 · 생성물을 쓰기 «전» 에 부른다. 공백이 있으면 경로와 «공백 없는 경로로 옮긴 뒤 다시 배포한다» 를 한 줄로 내고 `throw` 한다 — 배포기는 `$ErrorActionPreference = 'Stop'` 이라 그 자리에서 멈춘다(조율 계획서 물음 6).
  - 실행기 치환(`\S*`)은 고치지 않았다 — 공백이 생성 전에 걸러져 그 정규식이 공백을 만날 일이 없다.
- **안내** — `Guide/install.md` 2 절 «그 장치에 필요한 것» 표에 «저장소 경로에 공백이 없다» 한 행.

### 2. 생성물이 바뀌지 않았나

- 이 저장소 경로(공백 없음)로 고치기 전 · 뒤 handler 를 돌려 두 생성물을 해시로 맞댔다 — Codex · Antigravity 모두 같았다(2026-11-19 · 작업 폴더 안 임시 폴더 · 지움).
- 결과: 공백 없는 장치에서 다시 배포해도 Codex 선언 내용이 같아 재승인이 들지 않는다([DD-RM-44]<!--r836101048345-->).

### 3. 범위를 넓힌 까닭

- 대기열 칸은 Codex handler 만 적었다. Antigravity handler 도 같은 인용 걷기 · 같은 실행기 치환을 써서 같은 꼴로 깨졌다(재현) — 확인 함수를 공통 lib 에 두면 부름 한 줄이라 함께 고쳤다(조정자 결정 «묶음 2 계획 — 권고대로» 의 물음 2).

### 변경이력

- **2026-11-19 (2차)** — 닫음 — 완료 781차(Claude Opus 5.5).

- **2026-11-19** — 작성(Claude Opus 5.5).
