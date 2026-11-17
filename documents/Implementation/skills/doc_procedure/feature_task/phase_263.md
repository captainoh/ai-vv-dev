---
type: phase
updated: 2026-11-17
status: closed
tag: t164434812101
---

## Phase 263 ✅ — 검토 화면 줄 번호 · 문서 열기 고르기 `Q-464` — diff 줄마다 옛 · 새 번호 · 덩어리 머리는 마크다운 제목 · Obsidian / VSCode 단추 둘 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [262](phase_262.md)<!--r446055753977--> · 경위: [계획서](../../../../Works/chain_review_line_numbers/work_plan.md)<!--r929405298523--> |
| **대기열** | `Q-464` |
| **설계** | [DD-SK-13]<!--r437301324414-->(설계 030 §5.5.12 · 5차 — 줄 번호 · 문서 열기) |
| **변경 대상** | `obsidian/chain-review/src/engine/worddiff.ts` · `obsidian/chain-review/src/engine/collect.ts` · `obsidian/chain-review/src/engine/vault.ts`(새) · `documents/Guide/install.md`(§5) · `obsidian/chain-review/src/main.ts` · `obsidian/chain-review/src/view.ts` · `obsidian/chain-review/styles.css` · `obsidian/chain-review/test/engine.test.ts` |
| **상태** | 닫았다(2026-11-17 · 완료 743차) — 설계 `f20d3288` · 코드 `6f797108` · 판 안 올림 · 보관함에 다시 놓기는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_line_numbers/work_task.md)<!--r710845076327--> 이 갖는다.

### 1. 무엇을 했나

- **줄 번호** — `worddiff.ts`.
  - `DiffLine` 에 `oldNo` · `newNo`. 덩어리의 `@@ -a +c @@` 시작에서 센다.
  - 줄마다 문맥 · 더함 · 지움 행을 «보았는가» 를 따로 센다 — 지운 빈 줄은 조각이 없어도 옛 줄이다.
  - `toSide` 가 쪽마다 번호(`leftNo` · `rightNo`)를 넘기고, `hunkRange` 가 덩어리의 줄 범위를 낸다. `allAdded` · `allRemoved` 도 번호를 매긴다.
- **덩어리 제목** — `nearestHeading`(front matter · 펜스 코드 건너뜀) · `collect.ts` `Review.diff` 가 새 판(지운 파일은 옛 판)의 글로 채운다. git 의 머리 글은 `heading` 에 남기되 보이지 않는다.
- **보관함 자리 · VSCode 주소** — 새 `vault.ts`(`obsidian` 을 가져오지 않는다).
  - `buildVaultMap` 이 보관함과 그 맨 위 · 한 겹 아래 symlink 를 `realpath` 로 풀어 «실제 경로 → 보관함 경로» 표를 만든다(점 폴더 건너뜀).
  - `vaultPathFor` 는 파일의 실제 경로가 표의 대상 안일 때만 보관함 경로를 낸다.
  - `vscodeUrl` 은 드라이브 문자를 두고 마디마다 인코딩한다.
- **화면**
  - `main.ts` — `openInObsidian`(같은 파일에 닿을 때만) · `openInVSCode`(`shell.openExternal` — 실패하면 마지막 길) · `openWithDefault`(글 파일만).
  - `view.ts` — 머리에 «Obsidian 에서» · «VSCode 에서» 단추. Obsidian 은 보관함 자리를 찾을 때까지, 그리고 못 찾으면 흐림 + 까닭. 보기를 새로고칠 때 표를 다시 만든다.
  - 줄 앞 번호 칸(한 줄로 둘 · 좌우 쪽마다 하나) · 덩어리 머리 «옛 a–b · 새 c–d · 제목».
  - `styles.css` — 번호 칸은 고정폭 · 흐린 색 · `user-select: none`.

### 2. 계획대로 되지 않은 것

- `Guide/install.md` §5 를 계획 밖으로 고쳤다 — hook `H3` 뒤 `doc-trace` 로 찾은 낡은 줄 · 조정자가 받았다. 허용 목록은 그대로다(제목 읽기는 `show` · 작업 트리 파일).

### 3. 시험

- **엔진 시험 17건 통과**(`node --test obsidian/chain-review/test/engine.test.ts` · 2026-11-17) — 새 다섯:
  - 줄 번호: 문맥 · 지운 줄 · 지운 빈 줄 · 더한 줄 · 제자리 고침 → `[10,20] [11,-] [12,-] [-,21] [13,22]` · 줄 범위 · git 머리 글은 제목이 아니다 · 새 · 지운 파일 번호.
  - `nearestHeading`: front matter 와 펜스 코드 안 `#` 을 건너뛴다.
  - 진짜 저장소: 13행 고침 → 옛 · 새 13 · 제목 `## Sec`.
  - 보관함 표: junction 으로 닿는 파일은 보관함 경로 · 같은 이름의 떼어 낸 폴더 파일은 «없음».
  - `vscodeUrl`: 빈칸 · 한글 · `#` 인코딩 · 드라이브 문자.
- **실물(읽기만)** — `docs_vault` 표 15개 · 8 ms — 보관함 + 링크 열다섯 중 `0.Project_Documents/session_handoff` 하나는 대상(`0.main_workspace/session_handoff`)이 없는 깨진 링크라(`ENOENT`) 설계대로 건너뛰었다.
  - `ai_agent_skills` 의 설계 030 → `0.Project_Documents/ai_agent_skills/SDD/030_SDD_skills.md`.
  - `triangle_game` 문서 → `0.Project_Documents/triangle_game/…`.
  - 떼어 낸 폴더의 같은 파일 → «없음».
- 화면(번호 칸 정렬 · 단추 흐림 · VSCode 열림 · Obsidian 열림)은 기계가 재지 않는다 — 들인 뒤 사람이 본다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 743차).

- **2026-11-17** — 열었다 — 멈춤 «검토 화면 줄 번호 코드»(대기열 `Q-464` · 번호는 장부 발급).
