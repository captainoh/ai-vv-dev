---
type: phase
updated: 2026-11-17
status: closed
tag: t446055753977
---

## Phase 262 ✅ — 검토 화면 기준 가지 · 느린 첫 읽기 `Q-463` — «가지의 커밋» 이 가지 이름을 박지 않고, 보기 열기가 읽기를 기다리지 않는다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [261](phase_261.md)<!--r369743942223--> · 경위: [계획서](../../../../Works/chain_review_base_fix/work_plan.md)<!--r358231169745--> |
| **대기열** | `Q-463` |
| **설계** | [DD-SK-13]<!--r437301324414-->(설계 030 §5.5.12 · 4차 — «대상» · «읽는 때») |
| **변경 대상** | `obsidian/chain-review/src/engine/collect.ts` · `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` |
| **상태** | 닫았다(2026-11-17 · 완료 740차) — 설계 `6ec47fc0` · 코드 `6a6d3e6c` · 판 안 올림 · 보관함에 다시 놓기는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_base_fix/work_task.md)<!--r117240097070--> 이 갖는다.

### 1. 무엇을 했나

- **기준 가지** — `collect.ts` `findBase`.
  - 원래 작업 폴더는 그 가지의 upstream(`rev-parse --abbrev-ref --symbolic-full-name <가지>@{upstream}`)과 갈린 점부터 본다.
  - 떼어 낸 작업 폴더는 원래 작업 폴더가 꺼낸 가지와 갈린 점부터 본다.
  - 기준이 없으면 그 까닭(«원격 없음» 등)을 `baseNote` 에 남긴다. `origin/HEAD` 는 읽지 않는다.
- **큰 갈래** — `LANE_CAP = 500`. 갈래의 파일이 그보다 많으면 문서 머리를 읽지 않고 파일 수만 `oversize` 에 남긴다.
- **화면** — `view.ts`.
  - `onOpen` 이 읽기를 기다리지 않는다(`void this.refresh()`).
  - 저장소마다 끝나는 대로 나무에 붙이고, 띠에 «읽는 중 i/n · <저장소> · 초» 를 1초마다 보인다.
  - 나무에 «가지의 커밋: 원격 없음» 과 «파일 N개 — 기준을 확인하라» 를 보인다.

### 2. 계획대로 되지 않은 것

- 없다 — 계획서의 차례대로 갔다. 허용 목록은 그대로다(`rev-parse` 안에서 풀렸다).

### 3. 시험

- **엔진 시험 12건 통과**(`node --test obsidian/chain-review/test/engine.test.ts` · 2026-11-17) — 새 넷:
  - 원래 폴더가 `main2`(upstream `origin/main2` · push 다 됨)이고 원격 기본 가지가 `main` → 커밋 갈래 0 · 기준 `origin/main2`. 옛 규칙이면 `main2` 의 파일 넷이 잡힌다.
  - 떼어 낸 폴더의 기준은 `main2` — 그 가지의 커밋 하나만.
  - 원격이 없는 저장소 → 커밋 갈래 0 · «원격 없음».
  - 상한을 2 로 준 갈래 → 파일 목록 없이 파일 수만.
- **실물 재기**(같은 엔진 · Node 22).
  - `triangle_game` 118초 → **0.75초** · 기준 `origin/main2` · 커밋 갈래 0.
  - `ai_agent_skills` 3.2초 · 작업 폴더 셋이 맞다.
- **화면은 기계가 재지 않는다** — 들인 뒤 보관함에 다시 놓고 사람이 본다.
  `Failed to load deferred view Error: Timeout` 이 사라지면 설계 «왜» 의 추정이 닫힌다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 740차).

- **2026-11-17** — 열었다 — 멈춤 «검토 화면 기준 가지 코드»(대기열 `Q-463` · 번호는 장부 발급).
