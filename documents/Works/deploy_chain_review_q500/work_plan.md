---
type: work_plan
updated: 2026-11-20
status: closed
tag: t195818871895
---

# Chain Review 플러그인 보관함 배포 — Q-500 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-500](../../Project_Task/completed_781_810/entry_2026-11-20_q500_chain_review_deploy.md)<!--r768001321457--> Chain Review 플러그인을 Obsidian 보관함에 배포한다 |
| **상위** | [DD-SK-13]<!--r437301324414--> — 설계가 정한 보관함 배포(`install/deploy_obsidian_plugin.ps1`)를 이 장치의 보관함에 처음 실행한다 · 설계는 고치지 않는다 |
| **변경 대상** | `documents/Works/deploy_chain_review_q500/work_plan.md` · `documents/Works/deploy_chain_review_q500/work_task.md` · `documents/Works/deploy_chain_review_q500/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(Q-500 행을 «예정» 에서 걷음) · `documents/Project_Task/completed_781_810.md` · `documents/Project_Task/completed_781_810/`(완료 항목 — 차수는 조정자가 장부로) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/.doc_provenance.json` · `.ledger/root/`(장부 커밋본 — `land`) — 생성기가 손대는 만큼만 |
| **저장소 밖에 놓는 것** | `<data>\docs_vault\.obsidian\plugins\aas-chain-review\` 의 `main.js` · `manifest.json` · `styles.css` — 보관함 git 이 `/.obsidian/plugins/*` 를 무시하므로 그 저장소에 변경이 생기지 않는다 · `data.json` 은 건드리지 않는다 |
| **작업 폴더 안의 무시되는 산출물** | `obsidian/chain-review/node_modules/` · `obsidian/chain-review/main.js` — 그 폴더의 `.gitignore` 가 둘 다 무시한다(커밋 대상 아님) |
| **제공 · 필요** | 제공 없음(새 명령 · 설정 열쇠 · 낱말 없음) · 필요 — `install/deploy_obsidian_plugin.ps1` · `npm ci`(꾸러미 내려받기 — `esbuild` · `obsidian` 형 정의) · Node 22.18 이상(이 장치 `v22.23.4`) |
| **사슬 항목** | 없음 — 사슬 문서를 고치지 않는다 |
| **판 올림 예측** | 안 올림 — 규격 · 검사기 · hook 을 고치지 않는다(작업 문서와 대기열 닫기뿐) |
| **검사 무게** | 가벼움 — 문서만 고쳐 회귀(13단계)는 건너뛴다 · 플러그인 `npm test` 를 짓기 전에 한 번 돈다 |
| **재료** | [skills 묶음 결과 보고](../skills_bundle_q482_q487_q490/walkthrough.md)<!--r613244616409--> 2 절 · 앞 회차 [777차](../../Project_Task/completed_751_780/entry_2026-11-19_q482_q487_q490_skills_bundle.md)<!--r130712079383--> — 대기열 칸이 가리키던 것 |
| **진척** | [work_task.md](work_task.md)<!--r570580539277--> · 결과는 [walkthrough](walkthrough.md)<!--r518370772411--> |
| **결정** | 사람 «(1) Q-500 관련해서 <data>\docs_vault 에 plugin을 배포해줘.» · 답 «-Vault 로만 (권장)» · 위임 «위임 — 사슬 승인 포함 (권장)»(2026-11-20 · 조정자 전달) — `local.config.yaml` 은 만들지도 고치지도 않는다 |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5)

---

## 1. 배경·목적

Chain Review(검토 화면) 플러그인은 코드가 `eb99dd76`(2026-11-19 · Q-482 문서 열기 · 저장소 목록)까지 고쳐졌다.
그러나 보관함 `<data>\docs_vault` 에 놓인 `main.js` 는 2026-11-17 에 놓인 것이라 그 수정이 빠져 있다.

Q-500 의 트리거는 *"사람이 `local.config.yaml` 에 `obsidian.vaults` 를 적은 뒤"* 였다.
사람이 이번에 `-Vault` 로 보관함을 직접 주기로 정했으므로(«-Vault 로만»), 설정 파일 없이 트리거가 선다.

목적은 하나다 — **보관함의 플러그인 파일을 지금 코드로 다시 짓고 놓는다.** 켜는 것은 사람이 Obsidian 에서 한다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| 이 작업 폴더에서 `-WhatIf` 미리보기 → `npm ci` · `npm run build` → 보관함에 세 파일 놓기 | `local.config.yaml` 만들기 · 고치기(사람 결정) |
| 놓기 전 · 뒤 해시 견주기 · `data.json` 그대로인지 확인 | 보관함 저장소(`docs_vault` git)에 커밋 |
| 작업 문서 3종 · 들이기 때 Q-500 닫기 | 플러그인 코드 · 설계 · 배포 스크립트 수정 |
| 마감 보고에 «사람이 할 일»(플러그인 다시 켜기) | Obsidian 을 조작해 플러그인 켜기 |

## 3. 시작 상태(2026-11-20 · 읽기만 했음)

| 무엇 | 값 |
|---|---|
| 작업 폴더 | 가지 `aas-worker-20261120-a` · `fbfb8354` · 미커밋 0 — `eb99dd76` 을 포함한다 |
| 보관함 플러그인 폴더 | `main.js` 46,072 바이트(11-17 17:55) · `manifest.json` · `styles.css`(11-17 17:07) · `data.json`(11-18) |
| `main.js` SHA-256 | `e43d3603…dde049` |
| `manifest.json` SHA-256 | `fae6ecb8…6074b4` |
| `styles.css` SHA-256 | `1c379554…78c6b` |
| `data.json` SHA-256 | `f0d9ab43…96a7` — 놓은 뒤 같아야 한다 |
| 보관함 git | `/.obsidian/plugins/*` 를 무시 · 놓기 전 미커밋은 `dev_documents/implementation_plan.md` 하나(사람의 것 — 손대지 않는다) |
| 작업 폴더의 `node_modules` | 없다 — 스크립트가 처음 짓는 순간 `npm ci` 를 돈다 |

## 4. 차례와 멈춤

| # | 걸음 | 멈춤 |
|:-:|---|---|
| 1 | 이 계획서 — 조정자에게 보고(커밋 없음) | **«작업 단계 시작» 을 받을 때까지 멈춘다** |
| 2 | 놓기 전 세 파일을 작업 폴더 밖(세션 scratchpad)에 복사해 둔다 — 되돌리기 재료 | — |
| 3 | `pwsh install/deploy_obsidian_plugin.ps1 -Vault <data>\docs_vault -WhatIf` — 놓을 자리 하나 · 세 파일인지 본다 | 자리가 다르면 멈추고 보고 |
| 4 | `obsidian/chain-review` 에서 `npm ci --no-audit --no-fund` → `npm test`(플러그인 엔진 시험) | **`npm ci` 내려받기가 실패하면 멈추고 보고** · 시험이 깨지면 멈추고 보고 |
| 5 | `pwsh install/deploy_obsidian_plugin.ps1 -Vault <data>\docs_vault` — 짓고 놓는다 | 짓기 실패면 멈추고 보고 |
| 6 | 해시 견주기(5 절 검증) · 진척 · walkthrough 채우기 | — |
| 7 | 들이기 단계(«들이기 단계 시작» 뒤) — `main` 합침 · `land` · Q-500 닫기(차수는 조정자) · 생성기 · `check_all` · 커밋 · 앞으로 감기 · push | 조정자가 정한 차례(Q-506 → Q-507 → Q-508 사이) |

4 걸음을 따로 두는 까닭 — 스크립트도 `node_modules` 가 없으면 `npm ci` 를 돌지만,
먼저 따로 돌면 내려받기 실패와 짓기 실패가 갈리고 짓기 전에 `npm test` 를 끼울 수 있다.
스크립트는 `node_modules` 가 있으면 `npm ci` 를 건너뛰므로 두 번 내려받지 않는다.

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 미리보기 | `-WhatIf` 출력의 놓을 자리가 `<data>\docs_vault\.obsidian\plugins\aas-chain-review` 하나 · 세 파일 · 파일이 바뀌지 않음 |
| V2 | 내려받기 · 시험 | `npm ci` 종료 코드 0 · `npm test` 통과 |
| V3 | 새 코드가 놓였나 | 보관함 `main.js` 해시가 `e43d3603…` 와 다르고 작업 폴더의 새 `main.js` 와 같다 |
| V4 | 나머지 두 파일 | `manifest.json` · `styles.css` 가 저장소 원본과 같다(바뀌지 않았을 수 있다 — 같으면 정상) |
| V5 | 사람의 설정 | `data.json` 해시가 `f0d9ab43…` 그대로 |
| V6 | 보관함 저장소 | `git -C <data>\docs_vault status --short` 가 놓기 전과 같다 |
| V7 | 이 저장소 | `git status` 에 작업 문서 3종 밖의 변경이 없다(`node_modules` · `main.js` 는 무시됨) |

## 6. 되돌리기

놓기 전 세 파일을 scratchpad 에 복사해 두므로 그 파일을 다시 놓으면 원복한다.
scratchpad 가 지워졌으면 11-17 당시 코드(`eb99dd76` 앞)를 꺼내 다시 지어 놓는다 — 보관함 저장소에는 그 파일의 이력이 없다(무시 대상).

## 7. 물음

없음 — 범위 · 대상 · 멈춤이 지시서와 사람의 답으로 다 정해졌다.
완료 차수는 들이기 단계에서 조정자에게 장부로 받는다.

## 변경이력

- **2026-11-20** — 최초 작성(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 보관함(vault) | Obsidian 이 여는 문서 폴더 — 여기서는 `<data>\docs_vault` |
| `-WhatIf` | PowerShell 이 «무엇을 할지» 만 보여 주고 실제로는 바꾸지 않는 미리보기 |
| `npm ci` | `package-lock.json` 그대로 꾸러미를 내려받는 명령 |
| 해시(SHA-256) | 파일 내용의 지문 — 내용이 같으면 같고 한 바이트라도 다르면 달라진다 |
| 들이기 단계 | 떼어 낸 작업 폴더의 가지를 원래 작업 폴더 `main` 에 앞으로 감기로 넣는 단계 |
