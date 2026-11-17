---
type: work_plan
updated: 2026-11-17
status: closed
tag: t574612527439
---

# 사슬 문서 검토 앱 — Obsidian 플러그인 — 운용 · 요구 · 설계 · 코드(aas 묶음 마) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | 새 항목 하나 — 번호는 장부(아래 «필요한 번호») · 이 묶음이 항목 전체를 다룬다 · 대기열에 올리는 일은 들이기 단계(공유 파일) |
| **이 가지** | `aas-worker-20261117-5` · 바탕 `f207f6e2`(완료 735차 · 판 `v8.303`) · 그 뒤 `main` 은 `d9e3e30d`(묶음 라 `Q-454` 들어감 · 완료 736차) — 작업 단계 첫 걸음에서 합친다 |
| **변경 대상** | `documents/OCD/000_OCD_ai_agent_skills.md`(`OC-0041` 흐름 7 에 한 구절 · «어긋날 때» 한 줄 · 변경이력) · `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md`(새 요구 하나 — `SR-215` 뒤) · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 표 한 행) · `documents/SyRS/CHANGELOG.md`(새 항목) · `documents/Traceability.md`(§4.1 `OC-0041` 행에 새 요구 · §4.2 새 요구 → 새 설계 항목 한 행 · 변경이력) · `documents/SDD/030_SDD_skills.md`(§5.5 요소 표 한 행 · 새 소절 `5.5.12` · frontmatter `implements` · 변경이력) · `skills/doc-coordinate/SKILL.md`(§6 한 줄 — 멈춤을 올릴 때 검토 화면을 가리킨다) · `obsidian/chain-review/manifest.json`(새) · `obsidian/chain-review/package.json`(새) · `obsidian/chain-review/package-lock.json`(새) · `obsidian/chain-review/tsconfig.json`(새) · `obsidian/chain-review/esbuild.config.mjs`(새) · `obsidian/chain-review/styles.css`(새) · `obsidian/chain-review/src/main.ts`(새 — 플러그인 진입 · 설정) · `obsidian/chain-review/src/view.ts`(새 — 나무 · diff 화면) · `obsidian/chain-review/src/engine/git.ts`(새 — 읽기 전용 git 호출) · `obsidian/chain-review/src/engine/collect.ts`(새 — 작업 폴더 · 바뀐 파일 · 거르기) · `obsidian/chain-review/src/engine/worddiff.ts`(새 — 낱말 단위 풀이 · 좌우 짝짓기) · `obsidian/chain-review/test/engine.test.ts`(새) · `obsidian/chain-review/.gitignore`(새 — `node_modules/` · `main.js`) · `install/deploy_obsidian_plugin.ps1`(새 — 빌드하고 보관함에 놓기) · `local.config.example.yaml`(보관함 자리 열쇠 예시 — 가짜 값) · `.doccheck.json`(`src_dirs` 에 `obsidian` — 작업 단계에서 더함 · 계획 밖이었다 · 검사 R6) · `tests/test_chain_review_plugin.py`(새 — `node --test` 를 부른다) · `scripts/check_all.py`(`TEST_DIRS` 에 `obsidian/` 한 줄) · `documents/Guide/install.md`(새 절 하나 — 물음 4 가 (가)일 때) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(`implements` · `source` · 변경이력) · `documents/Implementation/skills/doc_procedure/feature_task/phase_NNN.md`(새 Phase — 번호는 장부) · `documents/Works/chain_review_app/work_plan.md` · `documents/Works/chain_review_app/work_task.md` · `documents/Works/chain_review_app/walkthrough.md` |
| **고칠 안만 — 이 묶음이 고치지 않는다** | `scripts/check_all.py` 의 `TEST_DIRS` 가 `skills/` 에서 `.md` 만 받는 빈틈(skill 안 `.py` 만 고치면 13단계가 안 돈다) — 이 묶음은 `obsidian/` 한 줄만 더한다 · 빈틈은 들이기 때 새 대기열 칸(조정자 결정 2026-11-17) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(새 항목 둘 — 이 묶음 · `TEST_DIRS` 빈틈 — 등록과 이 묶음 닫기) · 완료 이력 새 항목과 그 색인 · Phase 색인(`feature_task.md` · 생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 사슬 집계(`gen_traceability.py` 생성 부분) · `documents/.doc_provenance.json` · 신선도 기준선 · 경고 기준선(늘면) · `install/sync_all.ps1` 배포(skill 을 고친다) · 장부 커밋본(`land`) |
| **제공 · 필요** | 제공 — Obsidian 플러그인 `chain-review`(이름은 물음 3) · 명령 `install/deploy_obsidian_plugin.ps1` · 설정 열쇠 `obsidian.vaults`(`local.config.yaml`) · 낱말 «검토 화면»(이 계획서 용어표에만) · 필요 — `scripts/check_docs.py` 의 `CHAIN_TYPES` 값(TypeScript 에 같은 값을 두고 시험이 둘을 맞댄다 — 아래 3.5) · Node 22.18 이상(`node --test` 의 TypeScript 바로 돌리기) · npm 꾸러미 셋(`esbuild` · `typescript` · `obsidian` — 물음 2) |
| **받은 번호** | 장부(2026-11-17 · 조정자 AI 세션 발급) — `Q-461`(이 일) · `Q-462`(`TEST_DIRS` 빈틈) · `SR-217` · `DD-SK-13` · Phase `skills/doc_procedure` 261 |
| **필요한 번호** | 대기열 2(이 항목 · `TEST_DIRS` 빈틈) · 요구 1(`SR`) · 설계 항목 1(`DD-SK` — `DD-SK-12` 다음) · Phase 1(Feature `skills/doc_procedure`) · 시나리오 0(`OC-0041` 을 고친다) · 시험 항목 0(`IT`) · 완료 차수 1 은 들이기 단계 — 번호는 작업 단계를 열 때 조정자 AI 세션이 장부로 준다 |
| **사슬 항목** | 고침 — [OC-0041]<!--r300445387112-->(흐름 7 · 어긋날 때) · 새 요구 하나 · 새 설계 항목 하나 — 기존 요구 [SR-172]<!--r127790167256--> 는 넓히지 않는다(아래 3.2 절) |
| **사슬 층 · 멈출 자리** | 멈춤 «검토 앱 운용 · 요구»(`OCD` · `SyRS` · `Traceability` §4.1) → 멈춤 «검토 앱 설계»(`SDD` · `Traceability` §4.2) → 멈춤 «검토 앱 코드»(플러그인 · 배포 스크립트 · 시험 · skill 한 줄 · 안내서 · Phase) → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격(`documents/documentation_system/`)과 검사기(`check_docs` · hook)를 고치지 않는다 · `check_all` 의 시험 고르기에 한 줄 · skill 에 한 줄 · 새 도구를 더할 뿐 따르는 저장소에서 새로 우는 검사 · 규격 밖이 되는 표기가 없다(아래 7 절) |
| **검사 무게** | 보통 — 이 저장소에 처음 드는 TypeScript 와 그 시험(`check_all` 13단계 — `tests/` · `scripts/` 를 고쳐 돈다) · 표면 검토는 사슬 문서 다섯(`OCD` · `SyRS` 조각 둘 · 설계 030 · `Traceability.md`) |
| **승인** | 사슬 층은 조정자 AI 세션이 내용 검토 뒤 승인한다(맡긴 범위) — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · 사슬 문서 승인 포함 여부에 «포함 · Q-441은 사람» — 2026-11-17 «위임 다시 줌». 이 묶음을 연 말 «올리고 묶음으로»(2026-11-17 · 물음 «검토 앱을 aas 대기열에 올리고 이번 무리에서 묶음으로 열까요?» 의 답). 형태 «Obsidian 플러그인»(2026-11-17 · 물음 «검토 앱(묶음 마)을 어떤 형태로 만들까요?» 의 답). 커밋 «조정자가 승인한 것은 git 의 commit 및 push 작업을 너가 직접 수행하도록 한다.»(2026-11-15) |
| **결정** | 조정 쪽 결정 · 사람 위임 — 물음 5 (가) `Traceability.md` 를 거르기에 넣는다 · `TEST_DIRS` 빈틈은 들이기 때 새 대기열 칸(2026-11-17) · 형태가 Obsidian 플러그인으로 바뀌어 옛 물음 1 ~ 3(포트 · 창 · 서버 수명)은 걷었다(조정자 지시 2026-11-17) · 이 판의 물음 다섯은 사람이 정했다 — «(1) 플러그인 물음 다서가지에 모두 다 권고안으로 결정.»(2026-11-17) · 조정 쪽 풀이: 다섯 다 (가) — 아래 8 절 |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 Feature `skills/doc_procedure` 에 Phase 하나 · 선례 [`delegated_approval_q444`](../delegated_approval_q444/work_plan.md)<!--r222199335838--> 와 같은 꼴 |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-17 · 1단계 «한 작업의 산물» → 1-b단계 · 검증 문서 아님 · 성격 섞임 없음) — 제자리다. 사슬을 여는 신규 기능이라 «계속 산다» 쪽(Feature Phase)이고, 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다 — 자리가 둘이라 조율형 · 코드 자리는 아래 3.4 |
| **진척** | [work_task.md](work_task.md)<!--r243931619219--> · 결과는 [walkthrough](walkthrough.md)<!--r918581391357--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-5` · 떼어 낸 작업 폴더) · 같은 날 형태를 Obsidian 플러그인으로 다시 썼다 |

---

## 1. 배경 · 목적

**사람의 원문**(조정자 AI 세션 전달 · 2026-11-17):

- 문제 — «사슬문서 변경작업에서 사람이 AI가 수정한 내용을 확인하기가 불편함. 삭제/추가 된 부분을 git에서 변경사항을 표시 되어 쉽게 변경사항을 확인할 수 있는 방안을 추천 받고자 함. 특히 worktree 가 동시에 여러개 일 경우에도 쉽게 파악 표시되게 하고자 함.»
- 시범 — «방안 2를 시범적으로 이번 session에서 진행해 보고 방안을 결정하고자 함.»
- 요구 — «(1) App의 별도 창으로 열수 있나? (2) 별도의 창을 열수 있다면, 별도 창의 화면 왼쪽편에 directory list 형태(vscode 의 git directory와 같은)로 있고, 그 list의 파일을 클릭하면 git의 diff 모양이 표시 되게 했으면 함. (3) dark mode 지원 하고자 함. (4) 별도의 고정된 app 형태로 작성되어 ai의 token 소비량을 최소하고자 함. (5) 별도의 예정항목으로 등록이 필요한지도 분석해줘.»
- 착수 — «올리고 묶음으로»(물음 «검토 앱을 aas 대기열에 올리고 이번 무리에서 묶음으로 열까요?» 의 답).
- 형태 — 물음 «검토 앱을 Obsidian의 Plugin 형태로 제작하는 것이 가능한가?» 뒤 결정 «Obsidian 플러그인»(물음 «검토 앱(묶음 마)을 어떤 형태로 만들까요?» 의 답).

**목적** — 사람이 AI 가 고친 사슬 문서의 변경을, 작업 폴더(worktree)가 여럿이어도 한 창에서 고르고 지운 글 · 더한 글로 본다.
화면은 AI 를 거치지 않는다 — 플러그인이 git 을 직접 읽으므로 보는 데 토큰이 들지 않는다.

**요구 (1) ~ (4) 가 플러그인에서 어떻게 서나**

| 요구 | 플러그인에서 |
|---|---|
| (1) 별도 창 | Obsidian 의 pop-out 창(본 창 밖에 따로 뜨는 창)으로 연다 — 명령 하나 · 본 창 안 탭으로도 연다 |
| (2) 왼쪽 나무 · 누르면 diff | 한 보기 안을 둘로 나눈다 — 왼쪽 나무 · 오른쪽 diff |
| (3) dark mode | Obsidian 테마의 색 변수를 쓴다 — 밝게 · 어둡게를 Obsidian 이 바꾸면 따라 바뀐다 · 따로 고르는 단추는 두지 않는다 |
| (4) 고정 app · 토큰 최소 | 플러그인이 git 을 직접 읽는다 — AI 를 부르지 않는다 |

**요구 (5) «예정항목으로 등록이 필요한가» 의 답** — 필요하다 · 이미 «올리고 묶음으로» 로 정해졌다.
사슬(운용 · 요구 · 설계)을 새로 여는 기능이라 대기열 항목 · 작업 문서 · 들이기 차례를 따른다.

**목적이 다른 길로 이미 이뤄졌나** — 아니다.
저장소 안에 사슬 문서의 diff 를 사람에게 보이는 도구가 없다.
Obsidian 보관함(작업공간 루트)에 커뮤니티 플러그인이 지금 없다(조정자 확인 · 2026-11-17) — 쓸 수 있는 git 플러그인을 들인 적이 없다.

## 2. 시범 엔진에서 가져올 것과 고칠 것

조정자 AI 세션의 시범 엔진(`chain_review.py`)을 읽기만 했다 — 저장소 안에 TypeScript 로 새로 짓는다.

| 가져온다(TypeScript 로 옮긴다) | 근거 |
|---|---|
| 낱말 단위 비교 — `git diff --word-diff=porcelain --word-diff-regex=[^[:space:]]+` 를 줄 · 조각으로 풀기 | 한글은 띄어쓰기 단위가 낱말 · 시범 화면에서 사람이 보았다 |
| 사슬 문서 거르기 — 머리 `type` ∈ `mrs` · `ocd` · `syrs` · `sdd` · `test`, 사슬 폴더의 `changelog` | 용어집 «사슬 문서» · `check_docs.CHAIN_TYPES` 와 같다 |
| 숨은번호(`<!--r…-->`)를 작은 표지로 줄여 보이기 · 덩어리마다 가장 가까운 제목 | 읽기를 가리지 않는다 |

| 고친다 | 시범의 빈자리 | 확신도 |
|---|---|---|
| 추적 안 된 새 파일도 보인다(`git ls-files --others --exclude-standard`) | `git diff HEAD` 는 추적 안 된 파일을 안 낸다 — 새 `SyRS` · 설계 조각이 «변경 없음» 으로 보인다 | 코드로 확인했다 |
| 외부 diff · 변환 드라이버를 끈다(`--no-ext-diff` · `--no-textconv`) | 저장소 설정이 지정한 프로그램이 diff 때 돈다 | git 의 성질로 안다 |
| 가지의 커밋을 범위로 본다 — `main` 과 갈린 점부터 `HEAD` 까지 | 시범은 커밋 하나씩만 | 확인했다 |
| 읽기 명령이 저장소에 쓰지 않게 한다(`GIT_OPTIONAL_LOCKS=0`) | 읽기만 하는 git 명령도 색인(index)을 새로 쓰며 잠금 파일을 만들 수 있다 — 작업자 AI 세션의 git 과 부딪힌다 | git 의 성질로 안다 · 시험으로 잰다(5.1) |
| `Traceability.md`(`type: traceability`)도 거른다 | 조정자 결정(물음 5 (가)) | — |

## 3. 사슬 판정 — 형태만 바꿔 다시 확인

### 3.1 여는 층 — 그대로

[doc-work §1.3]<!--r194771593753--> 의 판정 한 줄 — *시스템이 «하는 일» 이 달라지나* — 달라진다.
형태가 웹 서버에서 Obsidian 플러그인으로 바뀌어도 «사람이 무엇을 할 수 있게 되나» 는 같다 — 그래서 여는 층은 그대로다.

| 층 | 여나 | 무엇을 | 형태가 바뀌어 달라진 것 |
|---|---|---|---|
| `OCD` | 연다 — 고친다 | [OC-0041]<!--r300445387112--> 흐름 7 에 «사람은 검토 화면으로 그 변경을 직접 열어 볼 수 있다» 한 구절 · «어긋날 때» 한 줄(보고 글과 터미널 diff 로만 보면 지운 것과 더한 것을 가리기 어렵고, 작업 폴더가 여럿이면 어느 폴더의 무엇인지 찾기 어렵다 — 2026-11-17 사람의 말) | 없다 — 운용에 도구 이름을 박지 않는다 |
| `SyRS` | 연다 — 새 요구 하나 | 아래 3.2 | 없다 |
| `SDD` | 연다 — 새 설계 항목 하나 | 아래 3.3 | 구조 · 보안 규범이 바뀐다(서버가 없어진다) |
| `Implementation` | 연다 — Phase 하나 | Feature `skills/doc_procedure` | 없다 — 코드 자리만 바뀐다(3.4) |
| `Integration_Test` | 안 연다 | 아래 6 절 | 없다 |

### 3.2 요구 — 새 `SR` 하나 · Obsidian 을 박지 않는다

**자리**: `011_compliance_watch.md` 의 다중 세션 조정 묶음 — [SR-215]<!--r392797127041--> 뒤 · `§1` 기능([SyRS 절가름]<!--r210111246488-->).

**요구 문장 안**(멈춤 «검토 앱 운용 · 요구» 에서 다듬는다 — 앞 판과 같다):

> 사람은 사슬 문서의 변경을 저장소 · 작업 폴더 여럿에 걸쳐 한 창에서 고르고, 지운 글과 더한 글을 낱말 단위로 본다 — 미커밋 변경과 그 가지에 커밋된 변경을 갈라 보며, 보는 동안 AI 세션을 거치지 않고 저장소에 쓰지 않는다.

**Obsidian 을 요구 문장에 넣지 않는다 — 판정**

- 근거: 요구는 «무엇을» 약속하고 «어떻게» 는 설계가 갖는다([doc-syrs]의 약속 · 수단 가르기). Obsidian 은 수단이다.
- 근거: 형태가 이미 한 번 바뀌었다(웹 서버 → 플러그인 · 같은 날). 요구에 박았다면 그 한 번에 요구도 다시 썼어야 했다.
- 결과: 형태를 다시 바꿔도 요구 · 운용은 그대로이고 설계 항목만 고친다.
- 확신도: 판정이다 — 조정자 AI 세션이 «사람의 결정이 형태를 정했으니 요구에 둔다» 로 가르면 요구 문장에 «Obsidian 보관함 안에서» 가 든다.

**검증 안**: 작업 폴더 둘(하나는 사슬 문서 미커밋 · 하나는 가지에 커밋)을 둔 저장소로 엔진을 돌리면, 두 폴더와 그 사슬 문서가 갈래(미커밋 / 커밋)대로 나오고 고른 파일의 지운 글 · 더한 글이 나온다 · 그동안 두 폴더의 `git status` 와 `.git` 아래 파일은 바뀌지 않는다 — `obsidian/chain-review/test/engine.test.ts` 가 잰다 · 창은 손으로 한 번(5.2).

**[SR-172]<!--r127790167256--> 를 넓히지 않는 까닭** — 저쪽은 조정자 AI 세션이 변경을 «먼저 열어 본 뒤» 사람에게 올린다는 순서의 약속이고, 이쪽은 사람이 그 변경을 스스로 «보는 수단» 의 약속이다 — 앞 판과 같다.

### 3.3 설계 — 설계 030 [조정절차]<!--r451867470462--> 에 새 소절 `5.5.12`(새 `DD-SK`) — 그대로

자리 견줌(설계 030 · 설계 020 helpers · 새 설계)은 앞 판과 같다 — 이 화면은 [OC-0041]<!--r300445387112--> 흐름 6 ~ 7 의 수단이고 가리키는 skill 이 `doc-coordinate` 다.
플러그인이 skill 이 아니라는 점은 설계 [스킬묶음]<!--r794295322084--> 의 묶음 표를 고칠 까닭이 아니다 — 묶음은 skill 의 단위이고, 이 화면은 조정 절차 소절의 한 요소로 든다(선례: [DD-SK-01]<!--r359949656133--> 의 확인 도구).

**설계 항목에 둘 규범(안)** — 동작 · 데이터 소유 · 하지 않는 것:

- **구조** — Obsidian 데스크톱 플러그인 하나(`isDesktopOnly: true` — 휴대폰 앱에는 git 과 프로세스 실행이 없다).
  - **엔진**(`src/engine/`)은 `obsidian` 을 가져오지 않는다 — Node 표준 모듈(`child_process` · `fs` · `path`)만 쓴다. 그래서 Obsidian 없이 `node --test` 로 시험한다.
  - **화면**(`src/main.ts` · `src/view.ts`)만 `obsidian` 을 쓴다.
- **읽는 때** — 보기를 열 때와 «새로고침» 단추 때 엔진이 git 을 읽는다. 주기적으로 묻지 않는다.
- **무엇을 읽나** — 설정의 저장소마다 `git worktree list --porcelain` 으로 작업 폴더를 모으고(보관함 밖 작업 폴더도 든다), 폴더마다 두 갈래:
  - 미커밋 — 작업 트리 대 `HEAD`(추적 안 된 새 파일 포함)
  - 가지의 커밋 — `main` 과 갈린 점 대 `HEAD`(원래 작업 폴더는 `origin/main` 대 `HEAD` — push 전 커밋)
- **저장소 목록** — 플러그인 설정(보관함의 `.obsidian/plugins/<id>/data.json` — 그 장치에만 있다)에 저장소 경로를 적는다 · 비어 있으면 보관함 바로 아래의 git 저장소를 찾아 채운다. 저장소 파일에 경로를 적지 않는다(작업 원칙 — 절대경로 금지).
- **화면**
  - 왼쪽 나무 — 저장소 → 작업 폴더 · 가지 → 미커밋 / 커밋 → 사슬 문서 · 파일마다 더한 · 지운 글자 수 · «모든 문서» 토글(기본은 사슬 문서만).
  - 오른쪽 diff — 낱말 단위 색칠 · 한 줄로 / 좌우 나란히 중 고름 · 고른 값은 설정에 기억.
  - 색 — Obsidian 테마 변수(`--background-primary` · `--text-normal` · `--color-green` · `--color-red` 들)만 쓴다.
  - 열기 — 명령 둘: «검토 화면 열기»(본 창 탭) · «검토 화면을 새 창으로»(pop-out).
  - 문서 열기 — 고른 파일이 보관함 «안» 이면 Obsidian 편집기 탭으로 연다 · 보관함 «밖»(떼어 낸 작업 폴더)이면 운영체제의 기본 앱으로 연다(물음 5).
  - 렌더 보기(마크다운을 꾸민 꼴로 보기)는 두지 않는다 — 낱말 단위 색칠은 원문 위에서만 뜻이 맞고, 렌더는 문서 안의 HTML 을 해석한다(보안 규범과 부딪힌다). 바뀐 줄을 읽은 뒤 꾸민 꼴은 «문서 열기» 로 본다.
- **보안**
  - 프로세스는 셸 없이 부른다(`execFile`) · 부르는 git 하위 명령은 허용 목록(`worktree list` · `rev-parse` · `merge-base` · `diff` · `ls-files` · `show` · `log` · `symbolic-ref`)뿐이다 · 쓰는 명령(`add` · `commit` · `checkout` · `stash` · `reset` 들)을 부르는 길이 코드에 없다.
  - 모든 git 호출에 `GIT_OPTIONAL_LOCKS=0` · `-c core.quotepath=false` · diff 에 `--no-ext-diff` · `--no-textconv`.
  - 경로 — 설정의 저장소와 그 `git worktree list` 가 낸 작업 폴더 안에서, 그 폴더의 바뀐 파일 목록에 있는 경로만 읽는다 · `..` 이나 목록 밖 경로는 거절한다.
  - 글을 HTML 로 해석하지 않는다 — 화면은 글을 `textContent`(Obsidian 의 `createEl(…, { text })`)로만 넣고 `innerHTML` · 마크다운 렌더러를 쓰지 않는다.
  - 네트워크를 쓰지 않는다 — 서버도 바깥 요청도 없다.
- **하지 않는 것** — 승인 · 커밋 · 메모 남기기를 하지 않는다(보기만) · AI 를 부르지 않는다 · 모바일에서 돌지 않는다.

### 3.4 코드 자리 — `obsidian/chain-review/`(새 최상위 폴더) · 지난 판정을 뒤집는다

지난 판의 «`skills/doc-coordinate/scripts/`» 는 이 형태에 맞지 않는다.

| 안 | 자리 | 견줌 |
|---|---|---|
| **(가) 권고** | 저장소 최상위 `obsidian/chain-review/` | skill 폴더는 세 CLI 로 배포된다(Antigravity 는 copy) — TypeScript 원본 · `node_modules/` · 빌드 결과가 CLI 마다 실려 간다 · 플러그인은 skill 이 부르지 않는다(사람이 Obsidian 에서 연다). 최상위의 `adapters/` · `hooks/` · `packaging/` 처럼 배포 대상별 폴더를 두는 관행과 맞다 |
| (나) | `skills/doc-coordinate/obsidian/` | 가리키는 skill 곁이라 찾기 쉽다 — 그러나 위의 배포 짐을 그대로 진다 |
| (다) | `packaging/obsidian/` | `packaging/` 은 CLI 꾸러미(지금 `gemini`) 자리다 — Obsidian 은 CLI 가 아니다 |

**빌드 결과(`main.js`)는 git 에 두지 않는다**(물음 2) — 배포 스크립트가 지을 때 만든다. 생성물을 두 벌(원본 · 결과) 두면 한쪽이 낡는다.
**`package-lock.json` 은 둔다** — 꾸러미 판을 장치마다 같게 한다.

### 3.5 엔진 · 시험이 `check_all` 에 드는 길

| 걸음 | 판정 | 확신도 |
|---|---|---|
| 엔진 시험은 Node 내장 시험(`node --test`)으로 `.ts` 를 빌드 없이 바로 돈다 — npm 꾸러미가 필요 없다 | 이 장치 Node 22.23.4 에서 `.ts` 시험 하나가 통과했다(2026-11-17 탐침 · 세션 임시 폴더) · 엔진은 형만 지우면 도는 문법만 쓴다(`enum` · `namespace` 금지 · 가져오기에 `.ts` 를 붙인다) | 확인했다 |
| `check_all` 13단계는 `pytest` 만 부른다 — 그래서 `tests/test_chain_review_plugin.py` 가 `node --test obsidian/chain-review/test/` 를 불러 결과를 맞댄다 · Node 가 없거나 22.18 보다 낮으면 그 까닭을 적고 건너뛴다 | 13단계에 새 갈래를 두지 않는다 — 시험의 입구는 하나다 | 판정 |
| `scripts/check_all.py` 의 `TEST_DIRS` 에 `"obsidian/": (".ts", ".json", ".mjs")` 한 줄 | 없으면 플러그인 코드만 고친 변경에 13단계가 안 돈다 — 대기열 후보 «`TEST_DIRS` 빈틈» 과 같은 결이지만, 이 한 줄은 이 묶음이 새 폴더를 들이며 생기는 빈틈이라 이 묶음이 막는다 · `skills/` 의 `.py` 빈틈은 그대로 대기열 칸으로 | 판정 |
| `CHAIN_TYPES` 는 TypeScript 에 같은 값을 두고, `tests/test_chain_review_plugin.py` 가 `check_docs.CHAIN_TYPES` 와 TypeScript 의 값을 맞댄다 | 두 언어라 한 벌을 가져다 쓸 수 없다 — 두 벌이 갈리면 시험이 깬다 | 판정 |

### 3.6 배포 — `install/deploy_obsidian_plugin.ps1`(새) · `sync_all` 에 넣지 않는다

| 안 | 견줌 |
|---|---|
| **(가) 권고 — 따로 스크립트** | 보관함은 CLI 가 아니고 장치마다 있을 수도 없을 수도 있다 · 빌드에 Node · npm 이 든다 — `sync_all` 은 CLI 배포의 한 입구라 여기에 Node 의존을 더하면 Node 가 없는 장치에서 `sync_all` 이 깬다 |
| (나) `sync_all.ps1` 의 마지막 걸음 — 설정에 보관함이 있을 때만 | 잊지 않는다 — 그러나 위의 의존이 든다 · `sync_all` 은 공유 파일이라 다른 묶음과 겹친다 |

스크립트의 걸음 — (1) `local.config.yaml` 의 `obsidian.vaults` 를 읽는다(없으면 멈추고 무엇을 적을지 알린다) (2) `npm ci` · `npm run build`(처음만 내려받기) (3) 보관함마다 `.obsidian/plugins/<id>/` 에 `main.js` · `manifest.json` · `styles.css` 를 놓는다 — `data.json`(설정)은 건드리지 않는다 (4) 켜는 것은 사람이 Obsidian 설정에서 한다(커뮤니티 플러그인 «제한 모드» 를 끄는 일 포함).
**미리보기(`-WhatIf`)** 를 둔다 — 어디에 무엇을 놓을지 먼저 보인다(요구 [SR-11]<!--r314712644277--> 결).

## 4. 차례와 멈춤

| 멈춤 | 고치는 것 | 승인 |
|---|---|---|
| «검토 앱 운용 · 요구» | `OCD`(`OC-0041`) · `SyRS` 조각과 원천 표 · `SyRS` 변경이력 · `Traceability` §4.1 | 조정자 AI 세션(맡긴 범위) — 최종 평가 목록에 행 |
| «검토 앱 설계» | 설계 030 새 소절 · 요소 표 · `implements` · `Traceability` §4.2 | 같다 |
| «검토 앱 코드» | 플러그인 · 배포 스크립트 · 설정 예시 · 시험 · `check_all` 한 줄 · [doc-coordinate §6]<!--r261081563959--> 한 줄 · 안내서 새 절 · Feature 계획서 · Phase | 조정자 AI 세션 |
| 들이기 전 보고 | — | «들이기 단계 시작» 으로만 |

멈춤마다 턴 안에서 표면 검토를 직접 돌린 «뒤» 보고한다(`python scripts/check_surface.py --root . --file <고친 문서>` · 설계 [DD-SK-11]<!--r341076145645-->).
코드 멈춤의 `npm ci`(꾸러미 내려받기)는 물음 2 의 답이 그 걸음의 허락이다 — 답이 없으면 내려받지 않고 엔진 시험까지만 하고 멈춘다.

## 5. 시험 방법

### 5.1 엔진 시험 — `obsidian/chain-review/test/engine.test.ts`

임시 폴더에 git 저장소를 심고 실제 git 을 부른다 — git 을 흉내 내지 않는다.

| 갈래 | 무엇을 재나 |
|---|---|
| diff 풀이 | porcelain 출력 → 줄 · 조각(문맥 · 더함 · 지움) · 덩어리 제목 · 좌우 짝짓기(옛 줄 = 문맥 + 지움 · 새 줄 = 문맥 + 더함) |
| 사슬 문서 거르기 | `type` 다섯과 `traceability` 는 든다 · 사슬 폴더 `changelog` 는 든다 · 사슬 밖 `changelog` · `work_plan` 은 빠진다 · 머리가 없는 파일은 빠진다 · «모든 문서» 면 든다 · 추적 안 된 새 `syrs` 조각이 든다 · 지운 사슬 문서는 옛 판의 `type` 으로 든다 |
| 여러 작업 폴더 | `git worktree add` 로 둘 — 하나는 미커밋, 하나는 가지에 커밋 → 둘 다 나오고 갈래가 맞다 |
| 읽기 전용 | 엔진을 돌리기 전후로 두 폴더의 `git status --porcelain` 과 `.git` 아래 파일 목록 · 수정 시각이 같다 · `index.lock` 이 생기지 않는다 |
| 경로 막기 | 목록 밖 경로 · `..` 경로 · 설정에 없는 저장소를 주면 거절한다 · 허용 목록 밖 git 하위 명령을 부르는 길이 없다(엔진의 git 함수가 하위 명령을 목록으로 거른다) |
| 낯선 글 | 문서 안 `<script>` · 숨은번호 · 한글 · 탭이 조각에 글로만 담긴다 |

### 5.2 손으로 한 번 — 작업 단계 끝에

보관함이 아닌 **시험용 보관함**(세션 임시 폴더에 새로 만든 빈 보관함)에 놓고, 사람이 그 보관함을 Obsidian 으로 열어 확인하는 차례를 진척에 적는다 — 작업자 AI 세션은 사람의 보관함 `.obsidian/` 에 쓰지 않는다(지시 금지선).
확인할 것: pop-out 창 · 어두운 테마 · 좌우 나란히 · 보관함 밖 작업 폴더의 파일 열기.
확신도: 화면은 기계가 재지 않는다 — 사람의 한 번이 이 갈래의 검증이다.

### 5.3 시험 고리 — `tests/test_chain_review_plugin.py`

- `node --test obsidian/chain-review/test/` 를 부르고 실패면 실패한다.
- `check_docs.CHAIN_TYPES` 와 엔진의 값을 맞댄다.
- Node 가 없거나 낮으면 까닭을 적고 건너뛴다(`pytest.skip`) — 회귀를 깨지 않는다.

### 5.4 계획 점검 물음 둘([doc-work §1.5]<!--r402430726297-->)

- **바꾸는 진입점 · 명령을 설명하는 안내서가 있나** — 새 명령이라 옛 안내서는 없다 · 새로 쓰는 자리가 안내서 새 절(물음 4)과 [doc-coordinate §6]<!--r261081563959--> 이다 · `check_all` 13단계를 설명하는 [`doc-verify` 곁 문서](../../../skills/doc-verify/references/check_all_steps.md) 는 목록을 옮겨 적지 않고 «정본은 `check_all.TEST_DIRS`» 로만 가리킨다 — 고칠 것이 없다(2026-11-17 확인).
- **바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나** — `tests/test_check_all.py` 는 `TEST_DIRS` 를 이름으로 부르지 않는다(2026-11-17 확인) — 작업 단계에서 시험 고르기 함수를 쓰는 시험이 새 줄을 받는지 돌려 본다.

## 6. 시험 계획(`Integration_Test`)을 안 여는 까닭 — 그대로

새 요구의 검증은 엔진 시험과 시험 고리가 맡고 `check_all` 13단계로 되풀이된다.
다중 세션 조정 묶음의 요구들([SR-170]<!--r218002004600--> ~ [SR-183]<!--r151729519947--> · [SR-215]<!--r392797127041-->)도 `Integration_Test.md` 의 `verifies` 에 없다 — 같은 결이다(조정자 받음 · 2026-11-17).

## 7. 판

**안 올림.**
규격(`documents/documentation_system/`)과 검사기(`check_docs` · hook)를 고치지 않는다.
`check_all` 의 시험 고르기 한 줄은 이 저장소의 회귀를 언제 돌릴지만 바꾼다 — 따르는 저장소의 검사 결과가 달라지지 않는다.
skill `doc-coordinate` 에 한 줄 · 새 플러그인 · 새 배포 스크립트를 더하지만, 따르는 저장소에서 새로 우는 검사 · 규격 밖이 되는 표기 · 새로 읽어야 할 자리가 없다.

## 8. 물을 것 — 사람이 정할 새 가치 판단

옛 물음 1 ~ 3(포트 · 창 · 서버 수명)은 걷었다(형태가 바뀌어 서버가 없다 · 조정자 지시).
옛 물음 5(`Traceability.md`)는 조정자가 정했다.
아래 다섯을 묻는다 — 권고가 첫째다.

**닫힘(2026-11-17)** — 사람의 원문 «(1) 플러그인 물음 다서가지에 모두 다 권고안으로 결정.» · 조정 쪽 풀이: 다섯 다 (가) — 보관함은 작업공간 루트 · TypeScript + `esbuild`, `main.js` 는 git 밖 · npm 으로 `esbuild` · `typescript` · `obsidian` 을 받는 것까지 허락 · id `aas-chain-review` · «Chain Review» · 안내는 `Guide/install.md` 새 절 + [doc-coordinate §6]<!--r261081563959--> 한 줄 · 보관함 밖 파일은 운영체제의 기본 앱으로 연다.

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | **놓을 보관함** | (가) 작업공간 루트 보관함 하나 — 저장소 넷이 그 안에 있어 저장소 목록을 저절로 채운다 | (나) `Dev_Wiki/wiki/` 보관함 하나 · (다) 둘 다 — 설정 `obsidian.vaults` 에 둘을 적는다 |
| 2 | **빌드 도구 · 결과** | (가) TypeScript + `esbuild` 로 짓고 `main.js` 는 git 에 두지 않는다 · 배포 스크립트가 지을 때 꾸러미 셋(`esbuild` · `typescript` · `obsidian` 형 정의)을 npm 에서 처음 한 번 내려받는다 — 이 답이 그 내려받기의 허락이다 | (나) 같은 빌드 · `main.js` 를 git 에 둔다 — Node 가 없는 장치에서도 놓을 수 있지만 원본과 결과가 갈릴 수 있다 · (다) 빌드 없이 손으로 쓴 JavaScript 한 파일 — 내려받기가 없지만 형 검사가 없고 엔진과 화면이 한 파일에 섞여 Obsidian 없이 시험하기 어렵다 |
| 3 | **플러그인 이름 · id** | (가) id `aas-chain-review` · 이름 «Chain Review» — 다른 저장소의 플러그인과 이름이 부딪히지 않게 앞에 `aas` | (나) id `chain-review` · 이름 «사슬 문서 검토» · (다) 사람이 정한 다른 이름 |
| 4 | **설치 · 켜는 법 안내를 어디 두나** | (가) `documents/Guide/install.md` 새 절(설치 절차의 정본 자리) + [doc-coordinate §6]<!--r261081563959--> 은 그 절을 가리키는 한 줄 | (나) `obsidian/chain-review/README.md` 에만 · (다) `Guide/workflow.md` 새 절 — 지난 판의 권고였다 · 서버가 없어져 «매번 띄우는 법» 이 아니라 «한 번 놓는 법» 이 되어 `install` 쪽이 맞다 |
| 5 | **보관함 밖 작업 폴더의 파일을 «열기» 하면** | (가) 운영체제의 기본 앱으로 연다 — 떼어 낸 작업 폴더는 보관함 밖이라 Obsidian 편집기로 못 연다 | (나) 그 파일의 경로만 복사한다 · (다) 원래 작업 폴더(보관함 안)의 같은 파일을 연다 — 내용이 다른 판이라 헷갈린다(권하지 않음) |

## 9. 위험 · 되돌릴 근거

| 위험 | 대응 | 확신도 |
|---|---|---|
| 큰 문서(수천 줄)의 diff 가 느리다 | 파일을 고를 때만 그 파일의 diff 를 읽는다 · 나무는 이름 목록만 | 추정 — `OCD`(2,500줄)로 잰다 |
| Obsidian 의 플러그인 API 가 판마다 바뀐다 | `manifest.json` 의 `minAppVersion` 을 지금 판에 맞추고, 엔진은 Obsidian 과 떼어 둔다 — 화면만 고치면 된다 | 추정 |
| 커뮤니티 플러그인을 켜려면 Obsidian «제한 모드» 를 꺼야 한다 — 보관함 전체의 설정이다 | 안내서에 적는다 · 켜는 것은 사람이 한다 | 확인했다(조정자: 지금 커뮤니티 플러그인 없음) |
| 이 저장소에 처음 드는 JavaScript 생태계 | `node_modules/` · `main.js` 는 git 밖 · 꾸러미는 셋으로 묶는다 · 엔진 시험은 꾸러미 없이 돈다 | 판정 |
| 다른 묶음과 같은 파일 | 묶음 라(`Q-454`)는 들어갔고 겹치지 않는다 · `scripts/check_all.py` · `Traceability.md` · 설계 030 · `doc-coordinate` · `local.config.example.yaml` · `Guide/install.md` 는 다른 묶음이 열면 겹친다 | 확인했다(`main` `d9e3e30d` 와 견줌) · 앞으로는 장부가 본다 |
| 되돌리기 | `obsidian/` 폴더 · 배포 스크립트 · 시험 고리를 지우고 `TEST_DIRS` 한 줄을 뺀다 · 보관함에 놓인 플러그인은 사람이 Obsidian 에서 지운다 · 사슬 문서는 각 멈춤의 커밋을 되돌린다 | — |

## 변경이력

- **2026-11-17 (4차)** — 닫았다(들이기 단계) — 결과는 [walkthrough](walkthrough.md)<!--r918581391357-->. Claude Opus 5.5.

- **2026-11-17 (3차)** — 작업 단계 시작 — 물음 다섯을 닫고(사람 «(1) 플러그인 물음 다서가지에 모두 다 권고안으로 결정.») 장부 번호를 머리글에 적었다. Claude Opus 5.5.

- **2026-11-17 (2차)** — 형태를 Obsidian 플러그인으로 다시 썼다(사람 «Obsidian 플러그인») — 코드 자리를 `obsidian/chain-review/` 로 뒤집음 · 엔진과 화면을 떼고 `node --test` 로 시험 · `check_all` `TEST_DIRS` 한 줄 · 배포 스크립트를 따로 · 서버 보안 규범을 프로세스 · 경로 · 잠금 규범으로 · 물음을 다섯으로 다시 모음 · 요구에 Obsidian 을 박지 않는다는 판정. Claude Opus 5.5.

- **2026-11-17** — 처음 썼다 — 계획 단계(사슬 판정 · 변경 대상 · 멈춤 · 시험 · 물음 다섯). Claude Opus 5.5.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 검토 화면 | 이 묶음이 만드는 것 — 사슬 문서의 변경을 한 창에서 보는 Obsidian 플러그인의 보기 |
| 보관함(vault) | Obsidian 이 여는 폴더 하나 — 그 안의 `.obsidian/` 에 설정과 플러그인이 산다 |
| pop-out 창 | Obsidian 본 창 밖에 따로 띄우는 창 |
| 작업 폴더(worktree) | 한 저장소의 다른 가지를 따로 꺼내 둔 폴더 — 묶음마다 하나 |
| 낱말 단위 diff | 줄 전체가 아니라 띄어쓰기로 나뉜 낱말만 색칠해 무엇이 바뀌었는지 보이는 비교 |
| porcelain | git 이 기계가 읽기 좋게 내는 출력 꼴 |
| 추적 안 된 파일 | git 에 아직 한 번도 커밋 · 추가되지 않은 새 파일 — `git diff` 가 그냥은 안 보여 준다 |
| 형 지우기(type stripping) | TypeScript 의 형 표기만 지우고 그대로 JavaScript 로 돌리는 Node 의 기능 — 빌드가 필요 없다 |
| `esbuild` | TypeScript 여러 파일을 Obsidian 이 읽는 `main.js` 한 파일로 묶는 도구 |
| 제한 모드 | Obsidian 이 커뮤니티 플러그인을 막아 두는 기본 설정 — 꺼야 플러그인이 돈다 |
