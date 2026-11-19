---
type: work_plan
updated: 2026-11-19
status: draft
---

# 묶음 2 배포 · 공개 — 배포기 미등록 자산 검사(`Q-481`) · 공개 안내 1겹 사람 절차(`Q-488`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-481` · `Q-488` — 둘 다 전체를 다룬다 |
| **이 가지** | `aas-worker-20261119-b` · 바탕 `main` `0ddc4c28` · 판 `v8.308` |
| **변경 대상** | `install/install.ps1`(«4. 검증» 절) · `tests/test_validate_exit_code.py`(시험 셋 더함) · `documents/SDD/010_SDD_deploy/030_deployer.md`(4 절 `none` 문단 · 5 절 `-Validate` 계약 한 줄) · `documents/SDD/010_SDD_deploy/140_exporter.md`(14.7 절 1겹 행 칸) · `documents/SDD/010_SDD_deploy/CHANGELOG.md` · `documents/Guide/public_export.md`(5 절 · 변경이력) · `documents/Guide/install.md`(배포기 옵션 표 `-Validate` 행 · 변경이력) · `documents/Guide/verify.md`(1 절 명령 주석 · 변경이력) · `documents/Integration_Test/Integration_Test.md`(새 행 하나 — 6 절 물음 4 가 가)일 때만) · `documents/Implementation/deploy/asset_sync/feature_task/phase_10.md`(새 Phase 10) · `documents/Implementation/deploy/asset_sync/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Implementation/deploy/public_export/feature_task/phase_15.md`(새 Phase 15) · `documents/Implementation/deploy/public_export/feature_plan.md`(변경이력 한 줄 · `updated`) · `documents/Works/deploy_export_q481_q488/work_plan.md` · `documents/Works/deploy_export_q481_q488/work_task.md` · `documents/Works/deploy_export_q481_q488/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-481` · `Q-488` 닫기) · 완료 이력과 새 완료 항목 · 구간 색인 · `documents/Works/README.md` · 두 Feature 의 `feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · 사슬 집계(생성물) · `documents/.doc_provenance.json`(신선도 기준선) · 경고 기준선 · `documents/metrics.md` — 모두 생성기로만 |
| **제공 · 필요** | 제공 — 배포기 `-Validate` 의 새 결손 줄 `미등록 자산`(낱말) · 필요 — 없다(`manifest.yaml` 스키마는 그대로 읽는다) |
| **사슬 항목** | 고침 — `DD-TM-03`(`030 §4` `none` 문단) · `DD-TM-01`(`030 §5` 계약 한 줄) · `140 §14.7` 의 1겹 행(설계 항목 번호 없는 절) · 시험 계획 새 행 하나(물음 4 가 가)일 때) · 요구 · 시나리오 0 |
| **사슬 층 차례와 멈출 자리** | 걸음 1 `Guide` 5 절 + 설계 둘(`030` · `140`) → **멈춤 1 `묶음 2 SDD 층`** → (물음 4 가 가)면) 걸음 2 시험 계획 한 행 → **멈춤 2 `묶음 2 시험 계획 층`** → 걸음 3 시험 먼저 · 코드 · Guide 둘 · Phase 둘 · 리허설 2 → **멈춤 3 들이기 전 보고** → 들이기 |
| **판 올림 예측** | 안 올림 — 근거는 아래 8 절 |
| **검사 무게** | `install/` · `tests/` 를 고친다 — `check_all` 13단계(회귀 시험 전체)가 돈다 · 표면 검토는 사슬 문서 둘(`030` · `140`) + 시험 계획(물음 4 가 가)일 때) |
| **필요한 번호** | 계열과 수만 — 번호는 조정자 AI 세션이 장부로 준다. Phase 2(`deploy/asset_sync` 1 · `deploy/public_export` 1) · 시험 1(`IT` — 물음 4 가 가)일 때) · 대기열 · 요구 · 시나리오 · 설계 항목 0 · 완료 차수 1(들이기) |
| **결정** | 위임 — 사람 «Q-480 부터 Q-492 까지의 예정항목들을 적절한 묶음으로 해서 병렬로 실행하고자 함.» · 고른 답 위임 «위임 · Q-490 나눌지만 사람»(2026-11-19 · 조정자 AI 세션이 전함) — 조정자 AI 세션이 승인한 자리는 진척의 «최종 평가 목록» 에 오른다.<br>**계획 승인**(2026-11-19): 조정자 «묶음 2 계획 — 권고대로» — 6 절 물음 1 ~ 7 모두 가). 물음 4 가 가)라 시험 계획 층 멈춤이 선다 · 물음 5 는 «읽으신 그대로» — 빈 설정 세션으로 실제로 도는 것은 위임 밖 |
| **자리 판정**(`doc-place` · `doc-impl` · 2026-11-19) | 조율형 `Works`([체계 §4.8.8]<!--r135776853986-->) — 고칠 것이 계속 사는 Feature 둘(배포기 `deploy/asset_sync` · 공개본 `deploy/public_export`)에 갈려 Phase 를 하나씩 연다 · 이 폴더는 물음 · 리허설 · 조율표를 갖고 닫힌다 |
| **진척** | [work_task.md](work_task.md) · 결과는 [walkthrough](walkthrough.md) |
| **작성** | 2026-11-19 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 · 묶음 2) |

**최종 업데이트:** 2026-11-19 · **작성자:** Claude (Opus 5.5)

> **이 계획서는 «계획 단계» 의 산출물이다** — 조정자 AI 세션이 6 절 물음에 답하고 «작업 단계 시작» 을 줄 때까지 아무것도 고치지 않는다.

---

## 1. 배경 · 목적

두 항목 다 2026-11-19 SDD 코드 되풀이 작업의 [unit `000` · `010` 결과 보고](../sdd_redundancy_unit_000_010/walkthrough.md)<!--r591161136647--> 3 절 «남은 것» 에서 사람이 고른 후보다.

**`Q-481` — 배포기 `-Validate` 에 미등록 자산 검사가 없다(분석 행 A13).**
- 근거: 설계 `030 §4` 의 `none` 문단은 *«`mode: none` 은 배포하지 않기로 결정했다를 기계가 읽게 남긴 것 — 미등록 자산을 찾는 검사가 생기면 이 항목을 누락으로 오탐하지 않는 근거가 된다 — 배포기 `-Validate` 에는 그 검사가 아직 없다»* 고 적는다. 그 «왜» 가 가리킬 검사가 없다.
- 지금 `-Validate` 가 보는 것은 셋이다 — `name` · `description` 누락 · 중복 `name` · 끊긴 링크(`install/install.ps1` «4. 검증» 절).
- 결과: 새 자산 파일(예: `directives/` 의 새 조각 · `packaging/` 의 새 선언)을 만들고 `manifest.yaml` 에 규칙을 안 적으면 배포되지 않은 채 조용히 남는다.
- 목적: 그 경우를 `-Validate` 가 결손으로 센다. `none` 으로 밝힌 자산은 결손이 아니다 — `none` 문단의 «왜» 가 이 검사를 가리키게 된다.

**`Q-488` — 공개 안내 5 절에 1겹의 사람 절차가 없다(분석 행 AF7).**
- 근거: 설계 `140 §14.7` 표의 1겹 행 칸이 *«… · Claude Code 새 세션에서 plugin 설치 → 빈 project 채택 → 본문 언어 맞추기 → 작업 하나 시작 · 마감 → 커밋»* 이라는 사람 절차를 갖는다. 같은 절 셋째 불릿은 *«Claude Code 회차와 2겹은 사람이 보는 절차라 `Guide/` 가 갖는다»* 고 하는데, [공개본 내보내기 안내](../../Guide/public_export.md)<!--r172115493465--> 5 절에는 `--verify` 만 있고 그 회차가 없다.
- 결과: 앞 회차가 그 칸의 절차를 걷어 내려다 옮길 자리가 없어 보류했다(같은 결과 보고 1 절).
- 목적: 안내 5 절에 Claude Code 회차를 사람 절차로 넣고, 그 뒤 설계 칸에서 절차의 차례를 걷어 «무엇을 재나» 만 남긴다.
- 확신도: 지시의 *«설계 `140` 의 SDD §14.7 1겹 행의 절차를 걷는다»* 를 «설계 칸에서 걷어 낸다» 로 읽었다 — 이 저장소의 «걷다» 는 «덜어 내다» 뜻이다(앞 회차 결과 보고 «걷지 못했다» 와 같은 뜻). 6 절 물음 5 로 되묻는다(작업 원칙 `WP-34`).

## 2. 범위 · 조율표

| 몫 | 무엇 | 자리 |
|---|---|---|
| `Q-481` | `-Validate` 에 미등록 자산 검사 · 시험 셋 · `030` 두 자리 · `Guide` 둘의 한 줄 | `deploy/asset_sync` 의 새 Phase |
| `Q-488` | `Guide/public_export.md` 5 절의 Claude Code 회차 · `140 §14.7` 1겹 행 칸 | `deploy/public_export` 의 새 Phase |

| 포함 | 제외 |
|------|------|
| 위 표의 파일 · 머리글 «변경 대상» 의 Phase 둘 | `manifest.yaml` 의 스키마(물음 1 이 나)면 들어온다 — 그때는 범위를 다시 적고 멈춘다) · `scripts/export_public.py`(이미 종료 코드를 읽는다) · `install/sync_all.ps1`(종료 코드를 넘겨받는 꼴이 [Q-479](../validate_exit_code_q479/work_plan.md)<!--r229047495254--> 로 섰다) · 실제 공개 내보내기(`--push`) · 공개 전환([Q-375]<!--r943543687467-->) · `010` 배포 설계 진입 · 다른 묶음의 파일 |

**두 몫은 파일이 겹치지 않는다** — 겹치는 것은 설계 변경이력 `CHANGELOG.md` 하나라 한 걸음에서 함께 쓴다.

## 3. `Q-481` — 고칠 꼴 · 시험 · 리허설

### 3.1 «미등록 자산» 을 무엇으로 정하나

**권고 꼴(물음 1 가) — 규칙이 맡는 자산 폴더 아래, 어느 규칙에도 들지 않는 파일.**
- 자산 폴더: 각 규칙 `src` 의 첫 폴더 — 지금은 `skills` · `commands` · `agents` · `hooks` · `directives` · `packaging` · `profiles`.
- «든다»: 파일이 어떤 규칙의 `src`(폴더면 그 아래 · 파일이면 그 파일)이거나 `overlay` 의 값이다.
- `mode: none` 규칙(`profiles`)도 규칙이다 — 그 아래는 결손이 아니다. 이것이 `030 §4` `none` 문단이 말한 «오탐하지 않는 근거» 다.
- 결손 줄: `미등록 자산: <저장소 기준 경로> — manifest 의 어느 규칙에도 없다(배포하지 않을 것이면 mode: none 으로 밝힌다)`. 세는 수(`$bad`)에 더한다 — 종료 코드는 `Q-479` 의 꼴 그대로다.
- 파일 목록은 파일 시스템에서 읽는다 — `git` 에 기대지 않는다(시험의 임시 저장소는 git 저장소가 아니다 · 공개본 1겹은 clone 이라 둘 다 된다).

**왜 이 꼴인가.**
- 근거: 스키마를 고치지 않는다 — `manifest.yaml` 이 이미 갖는 선언(`src` · `overlay`)만 읽는다.
- 근거: 저장소 꼭대기 전체를 보면 자산이 아닌 것(`scripts` · `tests` · `documents` · `adapters` 등)을 빼는 목록이 따로 든다 — 그 목록이 곧 «등록» 이라 같은 잊음이 한 자리 옮겨 갈 뿐이다.
- 한계: 새 꼭대기 폴더(예: `prompts/`)를 통째로 만들고 규칙을 하나도 안 적으면 못 잡는다 — 그 폴더가 «자산 폴더» 에 들지 않는다. 결과 보고에 적는다.
- 확신도: 한계의 실제 위험은 낮다고 본다(추정) — 지금까지 새 자산은 대개 있는 폴더 안의 새 파일이었다(`directives/*.partial.md` · `packaging/gemini/plugin.json`).

### 3.2 리허설 — 고치기 «전»

**리허설 1(이 계획을 쓰며 돌림 · 2026-11-19 · 기준 `0ddc4c28` · 읽기만).**
- 이 가지의 추적 파일을 위 정의로 셌다 — **미등록 0건.**
- 원래 작업 폴더 `<workspace>\ai_agent_skills` 의 자산 폴더에 추적 밖 파일이 있나 `git -C … status --porcelain --ignored` 로 봤다 — `__pycache__` 말고 0건이다. `__pycache__` 는 `hooks` · `skills` 처럼 폴더째 맡는 규칙 아래라 결손이 아니다.
- 견줌: 꼭대기 전체를 보는 꼴(물음 1 다)이면 같은 기준에서 20 항목이 걸린다(`.claude-plugin` · `adapters` · `documents` · `scripts` · `tests` 등).
- 결과: 권고 꼴로 고쳐도 `sync_all.ps1` 3단계와 공개본 1겹 «설치 확인» 이 바로 실패로 바뀌지 않는다.

**리허설 2(작업 단계 · 코드를 고친 뒤).**
- 고친 `install.ps1 -Validate` 를 이 가지에서 실제 홈 그대로 돌린다 — `-Validate` 는 읽기만 한다. 결손 0 · 종료 코드 0 을 본다.
- `sync_all.ps1` 은 돌리지 않는다 — 실제 배포라 들이기 뒤 원래 작업 폴더에서만 돈다(지시서).
- 결손이 나오면 멈추고 보고한다(물음 6).

### 3.3 시험 — 고치기 «전» 에 깨지는 것부터

`tests/test_validate_exit_code.py` 에 셋을 더한다. 임시 저장소 꼴(`_repo` · `USERPROFILE` 을 돌린 `pwsh`)은 그 파일의 것을 그대로 쓴다.

| # | 시험 | 고치기 전 | 고친 뒤 |
|:-:|---|---|---|
| T1 | `directives/` 에 규칙에 없는 파일 하나 → `-Validate` | 종료 코드 0 — **실패한다** | 종료 코드 1 · `미등록 자산` 줄에 그 경로 |
| T2 | `profiles/` 아래 새 파일(`none` 규칙) → `-Validate` | 0 | 0 — `none` 은 결손이 아니다 |
| T3 | `directives/` 의 `overlay` 파일들만 있다 → `-Validate` | 0 | 0 — `overlay` 도 «든다» |

- 확신도: T2 · T3 은 고치기 전에도 통과한다 — 오탐을 막는 시험이라 «전» 에 깨지지 않는 것이 맞다.
- 기존 시험 여섯은 그대로 통과해야 한다 — 임시 저장소에 `skills` · `profiles` · `install` 만 있어도 «자산 폴더가 없음» 은 결손이 아니다.
- 바꿔 끼우는(mock) 시험: 없다 — `install.ps1` 을 부르는 시험은 이 파일과 `tests/test_export_public.py`(명령 인용만 잰다)뿐이다(2026-11-19 `grep -rln "install.ps1" tests`).

### 3.4 문서

| 문서 | 무엇 |
|---|---|
| `030 §4` `none` 문단 끝 줄 | «검사가 아직 없다» → 배포기 `-Validate` 의 미등록 자산 검사가 이 선언을 «든다» 로 읽는다 |
| `030 §5` `-Validate` 계약 | 한 줄 — 배포기 확인은 규칙이 맡는 자산 폴더 아래의 어느 규칙에도 들지 않는 파일을 결손으로 세야 한다 — 등록을 잊은 자산은 배포되지 않은 채 남으므로 — 어기면 그 잊음이 «통과» 로 읽힌다. 머리 문장에 코드 안쪽 이름 · 수를 넣지 않는다(규격 `v8.308`) |
| `Guide/install.md` 배포기 옵션 표 | `-Validate` 행의 점검 목록에 «미등록 자산» |
| `Guide/verify.md` 1 절 | 명령 주석 «중복 name·댕글링 링크 0» 에 «미등록 자산 0» |
| 바꾸는 명령을 설명하는 안내서 | 위 둘이 전부다 — `Guide/workflow.md` 는 `-Validate` 를 «검증» 으로만 부른다(2026-11-19 `grep -n Validate documents/Guide/*.md`) |

## 4. `Q-488` — 고칠 꼴

### 4.1 `Guide/public_export.md` 5 절

5 절 표 · 불릿 뒤에 소절 «5.1 Claude Code 회차 — 사람이 돈다» 를 둔다. 재료는 2026-10-27 에 실제로 돈 회차다([public_release 진척](../public_release/work_task.md)<!--r917204758454--> «차례 19» 의 4 · 7).

| 차례 | 무엇 | 통과 |
|:-:|---|---|
| 1 | 빈 설정 폴더를 만들고 그 폴더를 `CLAUDE_CONFIG_DIR` 로 준 셸에서 Claude Code 를 연다 · 먼저 `claude plugin list` 로 격리를 잰다 | «plugin 없음» · 실제 설정은 그대로 |
| 2 | 받은 사본(첫 공개는 스테이징 원격의 clone · 공개 뒤에는 `--push` 없이 내보낸 사본)을 marketplace 로 더하고 plugin 을 깐다 · skill 하나를 부른다 | skill 이 불리고 hook 이 오류 없이 돈다 |
| 3 | 빈 git 저장소에 채택(`doc-adopt` → `doc-seed`) · 본문 언어 맞추기 | `check_all` 오류 0 |
| 4 | `doc-work` 로 작업 하나를 시작 · 마감 → 커밋 | 마감 환기가 뜨고 `check_all` 오류 0 |
| 5 | 받은 사본은 읽기 전용 — 그 세션은 커밋하지 않고 지적만 넘긴다 · 지적은 작업 저장소에서 고친다 | — |

- 알려진 한계 한 줄: 설치기가 `CLAUDE_CONFIG_DIR` 를 따르지 않는다 — [지원 범위와 한계](../../Guide/support_and_limits.md)<!--r925536952542--> 링크만 건다(옮겨 적지 않는다).
- 확신도: 차례 2 의 명령 꼴(`/plugin marketplace add <폴더>` · `/plugin install ai-vv-dev`)은 [설치 안내](../../Guide/install.md)<!--r701349874799--> 의 plugin 등록 절과 맞대 쓴다 — 두 벌이 되지 않게 그 절을 링크하고 «빈 설정» 에서 다른 것만 적는다(작업 단계에서 확인).

### 4.2 `140 §14.7` 1겹 행 칸

칸에서 사람 절차의 차례(«plugin 설치 → 빈 project 채택 → … → 커밋»)를 걷고 «무엇을 재나» 만 남긴다.
- 꼴(물음 7 가): `… · 전체 시험 통과 · Claude Code 새 세션이 받은 plugin 으로 작업 하나를 끝까지 돈다(절차는 Guide/)`.
- 셋째 불릿(«Claude Code 회차와 2겹은 사람이 보는 절차라 `Guide/` 가 갖는다»)은 그대로 — 이제 그 말이 사실이 된다.

## 5. 차례 · 커밋 단위 · 멈춤

| 걸음 | 무엇 | 커밋 |
|:-:|---|---|
| 1 | `Guide/public_export.md` 5.1 → `030` 두 자리 · `140 §14.7` 칸 · 설계 변경이력 | **멈춤 1 `묶음 2 SDD 층`** — 직접 표면 검토 회차를 끝낸 뒤 보고 · 승인 «뒤» 가지 안 커밋 하나(설계 둘 + 안내 하나 — 칸을 걷는 근거가 그 안내다) |
| 2 | (물음 4 가 가)면) 시험 계획 한 행 | **멈춤 2 `묶음 2 시험 계획 층`** — 승인 «뒤» 가지 안 커밋 |
| 3 | 시험 T1 ~ T3 먼저(T1 실패 확인) → `install.ps1` → T1 ~ T3 · 기존 여섯 통과 → `Guide/install.md` · `verify.md` → Phase 둘 · Feature 계획서 두 줄 → `[Parser]::ParseFile()` → 리허설 2 → `check_all` | 가지 안 커밋 하나 · **멈춤 3 들이기 전 보고** |
| 4 | «들이기 단계 시작» 뒤: `main` 을 이 가지에 합침(rebase 아님) → 회귀 → 장부 `land` → «Ledger» 커밋 → 생성기 · 공유 파일 · 마감(완료 항목 · walkthrough · 닫기) → `check_all` → 커밋 → 원래 작업 폴더 앞으로 감기 → push | 마감 커밋 · push |

- `030` · `140` 을 한 멈춤으로 묶는 것은 물음 3 이다.
- 이 묶음은 `sync_all.ps1` 을 돌릴 일이 없다고 본다 — 스킬 · 지침 원본을 안 고친다(추정). 생기면 원래 작업 폴더에서 돈다.

## 6. 조정자 AI 세션이 정할 물음

답의 보기 — *«묶음 2 계획 — 권고대로»* · *«묶음 2 계획 — 물음 4 는 나) · 나머지 권고대로»*.

| # | 물음 | 권고 | 다른 길 |
|:-:|---|---|---|
| 1 | **«미등록 자산» 의 범위** | 가) 규칙 `src` 의 첫 폴더 아래 · 어느 `src` · `overlay` 에도 안 드는 파일 — 스키마 그대로 · 리허설 0건(3.1 절) | 나) `manifest.yaml` 에 자산 폴더 목록 열쇠를 새로 — 스키마(`030 §4`)가 바뀐다 · 다) 저장소 꼭대기 전부 — 뺄 목록이 따로 들고 지금 20 항목이 걸린다 |
| 2 | **요구 [SR-13]<!--r848351712714--> 의 검증 칸**(지금 «중복 name · 댕글링 junction · frontmatter») | 가) 그대로 — 요구는 «기계가 점검할 수 있다» 이고 이미 지켜진다 · 새 검사는 설계 `none` 의 쓸모를 받는 것이다 | 나) 검증 칸에 «미등록 자산» 을 더한다 — `SyRS` 층 멈춤이 하나 는다 |
| 3 | **설계 층 멈춤을 하나로 묶나** | 가) `030` · `140` 을 한 멈춤 — 같은 `010` 배포 설계 · 둘 다 몇 줄 | 나) 항목마다 따로 둘 |
| 4 | **시험 계획(`Integration_Test.md`)에 행을 더하나** | 가) 더한다 — `IT-03` ~ `05` 가 `-Validate` 의 검사마다 한 행이다 · «미등록 자산 0건» 한 행(`IT` 번호 하나 · 시험 계획 층 멈춤) | 나) 더하지 않는다 — 단위 시험 T1 ~ T3 이 잰다 |
| 5 | **`Q-488` 의 «걷는다» 를 어떻게 읽나** | 가) `140 §14.7` 칸에서 사람 절차를 «걷어 낸다» — 실제 Claude Code 회차는 다음 릴리스 · [Q-375]<!--r943543687467--> 때 사람이 새 안내대로 돈다 | 나) 이 묶음 안에서 사람이 빈 설정 세션으로 새 안내를 한 번 실제로 돈다 — 로그인이 드는 사람 걸음이라 위임 밖일 수 있다 |
| 6 | **리허설 2 에서 결손이 나오면** | 가) 멈추고 보고 — 그 자산을 등록할지 `none` 으로 밝힐지는 그때 정한다 | 나) 이 묶음 안에서 `manifest.yaml` 에 등록한다(계획 밖 파일 — 범위가 는다) |
| 7 | **`140 §14.7` 칸에 남길 꼴** | 가) «Claude Code 새 세션이 받은 plugin 으로 작업 하나를 끝까지 돈다(절차는 Guide/)» — 무엇을 재나는 설계에 남는다 | 나) 칸에서 그 마디를 통째로 빼고 셋째 불릿만 둔다 |

## 7. 되돌리기

`install.ps1` 의 «4. 검증» 절 몇 줄 · 시험 셋 · 문서 줄이라 커밋을 되돌리면 원복된다.
새 결손이 장치에서 실패를 낳으면(예: 장치에만 있는 추적 밖 파일) 그 커밋만 되돌려도 Q-479 꼴의 `-Validate` 로 돌아간다.

## 8. 판 올림 예측

**안 올림 — 따르는 저장소가 밟을 것이 생기지 않는다**(추정).
- 근거: 고치는 것은 배포기 스크립트 · 그 시험 · 배포 설계 · 안내서다. 규격(`documentation_system/`) · 검사기 · hook · skill 을 고치지 않는다.
- 조건: 들이기 때 `doc-edition` 으로 다시 판정하고 «안 올린다» 를 walkthrough 에 남긴다.

## 9. 결과

> 닫을 때 쓴다.

## 변경이력

- **2026-11-19 (2차)** — 머리글 «결정» 에 계획 승인 한 줄(Claude Opus 5.5).

- **2026-11-19** — 최초 작성 — 멈춤 «묶음 2 계획»(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 배포기 | `install/install.ps1` — skill · 명령 · 지침을 각 CLI 자리에 놓는 스크립트 |
| 미등록 자산 | 배포 선언(`manifest.yaml`)의 어느 규칙에도 들지 않은, 자산 폴더 안의 파일 |
| `mode: none` | «배포하지 않기로 정했다» 를 선언에 남긴 규칙 — 적용기가 따로 받는 자산(`profiles/`) |
| `overlay` | merge-block 배포에서 CLI 마다 덧붙이는 조각 파일 |
| 1겹 | 공개본을 보내기 전에 이 장치에서 받은 그대로 설치 · 검사 · 시험하는 확인 |
| 빈 설정 세션 | `CLAUDE_CONFIG_DIR` 를 빈 폴더로 준 Claude Code 세션 — 이 장치의 plugin · hook 이 섞이지 않는다 |
| 리허설 | 고치기 전에 같은 꼴로 미리 돌려 보는 것 |
| 조율형 | 한 작업의 몫이 여러 Feature 에 걸쳐, 계획을 한 곳에 두고 각 Phase 가 되가리키는 꼴 |
| 걷다 | 이 저장소에서 «덜어 내다 · 빼다» 의 뜻으로 쓴다 |
