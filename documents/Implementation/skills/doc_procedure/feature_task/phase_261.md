---
type: phase
updated: 2026-11-17
status: closed
tag: t369743942223
---

## Phase 261 ✅ — 검토 화면 `Q-461` — 사람이 사슬 문서의 변경을 작업 폴더 여럿에 걸쳐 한 창에서 낱말 단위로 본다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase 260(대기열 `Q-455`) · 경위: [계획서](../../../../Works/chain_review_app/work_plan.md)<!--r574612527439--> |
| **대기열** | `Q-461` |
| **요구** | [SR-217]<!--r437315466820--> (사람은 사슬 문서의 변경을 작업 폴더 여럿에 걸쳐 한 창에서 낱말 단위로 본다 — AI 세션을 거치지 않고 저장소에 쓰지 않는다) — 이행하는 설계 항목은 [DD-SK-13]<!--r437301324414--> |
| **변경 대상** | `obsidian/chain-review/`(새) · `install/deploy_obsidian_plugin.ps1`(새) · `tests/test_chain_review_plugin.py`(새) · `scripts/check_all.py`(`TEST_DIRS` 한 줄) · `local.config.example.yaml` · `.doccheck.json`(`src_dirs` — 계획 밖) · `documents/Guide/install.md` · `skills/doc-coordinate/SKILL.md` |
| **상태** | 닫았다(2026-11-17) — 사슬 층 운용 · 요구 `f01be1b9` · 설계 `84320a2e` · 코드 `b26ac68e` · 판 안 올림 · `sync_all` 은 들이기에서 · 화면 확인과 운영 보관함 배포는 사람에게 따로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/chain_review_app/work_task.md)<!--r243931619219--> 이 갖는다.

### 1. 무엇을 했나

- **플러그인 `obsidian/chain-review/`** — id `aas-chain-review` · 이름 «Chain Review» · 데스크톱 전용.
  - 엔진(`src/engine/`)은 `obsidian` 을 가져오지 않는다.
    형 표기만 지우면 도는 문법이다.
  - 화면(`src/main.ts` · `src/view.ts`)은 나무와 낱말 단위 diff 다.
    한 줄로 / 좌우 나란히 · 본 창 탭과 새 창 · 글을 글자로만 넣는다.
  - `main.js` · `node_modules/` 는 git 밖이다(`.gitignore`).
    `package-lock.json` 은 둔다.
- **배포 `install/deploy_obsidian_plugin.ps1`**
  - 보관함은 `local.config.yaml` 의 `obsidian.vaults` 또는 `-Vault` 로 받는다.
  - `-WhatIf` 미리보기 · `npm ci`(처음만) · `npm run build`.
  - 플러그인 폴더에 셋을 놓고 `data.json` 은 건드리지 않는다.
  - `.obsidian` 이 없는 폴더는 거절한다.
- **시험 고리 `tests/test_chain_review_plugin.py`** — `node --test` 로 엔진 시험을 부른다.
  - 엔진의 `CHAIN_TYPES` 와 `check_docs.CHAIN_TYPES` 를 맞댄다.
  - Node 22.18 미만이면 건너뛴다.
- **`check_all` `TEST_DIRS`** 에 `"obsidian/"` 한 줄(`.ts` · `.json` · `.mjs`).
  플러그인 폴더만 고친 변경에도 13단계가 돈다(`code_changed` 로 확인).
- **`.doccheck.json` `src_dirs`** 에 `obsidian` — 계획 밖 파일이다(아래 2).
- **안내서** [install §5]<!--r397175342639--> 신설 · **[doc-coordinate §6]<!--r261081563959-->** 에 한 줄.

### 2. 계획대로 되지 않은 것

- **사람용 `git diff` 가 선택 잠금을 꺼도 색인을 새로 썼다.**
  엔진 시험의 «읽기 전용» 갈래가 `.git/index` 의 수정 시각이 바뀐 것을 잡았다.
  탐침(2026-11-17)에서 `diff --name-status HEAD` 가 `GIT_OPTIONAL_LOCKS=0` 아래에서도 색인을 썼다.
  하부 명령 `diff-index` 는 세 번 모두 쓰지 않았다.
  - 허용 목록을 `diff` → `diff-index` · `diff-tree` 로 바꿨다.
  - `diff-index` 는 «만졌지만 안 바뀐» 파일을 `M` 으로 낸다.
    내용을 견주는 `--numstat` 에 든 것만 남긴다.
  - 설계 [DD-SK-13]<!--r437301324414--> 의 허용 목록을 함께 고쳤다(설계 변경이력 3차).
- **설계 안의 두 규범이 부딪혔다.**
  «나무에 글자 수» 는 파일마다 diff 를 읽어야 해 «diff 는 고를 때만 읽는다» 와 맞지 않는다.
  나무는 git 의 줄 수(`--numstat` 한 번), 고른 문서의 머리는 글자 수로 갈랐다.
- **기본 앱으로 여는 것을 글 파일로 좁혔다** — 바뀐 파일 목록에는 스크립트도 들어, 기본 앱으로 열면 돈다.
- **npm 꾸러미는 둘이었다** — 계획은 셋(`esbuild` · `typescript` · `obsidian`)이었다.
  짓기는 `esbuild` 가 한다.
  형 검사(`tsc`)에는 Node 형 정의라는 넷째 꾸러미가 들어 두지 않았다.
  형은 엔진 시험과 빌드가 받는다.
- **`node --test <폴더>` 가 Node 22 에서 돌지 않았다** — 폴더를 모듈로 읽으려 했다.
  시험 파일을 직접 준다.
- **문서 검사기가 플러그인 원본을 «검사 범위 밖» 으로 셌다**(`검사 R6` — 밖 12개 · 문턱 10).
  계획 밖 `.doccheck.json` 의 `src_dirs` 에 `obsidian` 을 더했다.
  그러자 원본 주석의 설계 참조와 시험의 지어낸 숨은번호가 검사에 들어 왔다.
  주석은 설계 항목 Tag 로, 시험의 숨은번호는 조각을 이어 만드는 값으로 고쳤다.

### 3. 시험

- **엔진 시험 8건 통과**(`node --test obsidian/chain-review/test/engine.test.ts` · 2026-11-17).
  - 풀이 갈래: diff 풀이 · 닻 가르기 · 거르기 · 작업 폴더 목록 · 빈 줄.
  - 막기 갈래: git 하위 명령 · 경로.
  - 진짜 저장소: 작업 폴더 둘 · 두 갈래 · 추적 전 새 문서 · 지운 문서 · 낯선 글 · 경로 막기.
    `.git` 아래 파일 목록과 수정 시각 불변 · `index.lock` 없음 · `git status` 불변.
- **배포 스크립트는 세션 임시 폴더의 시험용 보관함에서 돌렸다.**
  `-WhatIf` 미리보기 · 놓기 · `data.json` 그대로 · 보관함이 아닌 폴더 거절.
  사람의 보관함에는 놓지 않았다.
- **화면은 기계가 재지 않는다** — 사람이 시험용 보관함에서 한 번 본다.
  새 창 · 어두운 테마 · 좌우 나란히 · 보관함 밖 문서 열기 — 그 차례는 진척이 갖는다.

### 4. 판

**판은 안 올린다(판정 2026-11-17 · `doc-edition` §A)** — 규격과 검사기를 고치지 않았다.
`check_all` 의 시험 고르기 한 줄은 이 저장소의 회귀를 언제 돌릴지만 바꾼다.
`.doccheck.json` 의 `src_dirs` 는 이 저장소의 설정이다.
따르는 저장소에서 새로 우는 검사 · 규격 밖이 되는 표기 · 새로 읽어야 할 자리가 없다.

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 737차).

- **2026-11-17** — 열었다 — 멈춤 «검토 앱 코드»(대기열 `Q-461` · 번호는 장부 발급).
