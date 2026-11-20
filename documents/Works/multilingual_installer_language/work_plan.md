---
type: work_plan
updated: 2026-11-20
status: closed
tag: t142606992304
---

# 묶음 Q-509-2-2 — 설치 안내의 언어(설치 · 적용 · 동기화 · 변환 어댑터) · 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-509 의 일부` — 구현 묶음 2-2 만 · 2-3 ~ 2-5 와 묶음 3 은 이 계획 밖 |
| **변경 대상** | `install/install.ps1` · `install/sync_all.ps1` · `install/bootstrap_profile.ps1`(인자 `-Language` · 안내 문장을 사전에서 이름으로) |
| **변경 대상** | `install/lib/messages.ps1`(새 파일 — PowerShell 이 같은 JSON 사전을 읽고 이름으로 문장을 꺼내는 함수 · 언어는 인자 하나로만 정한다) |
| **변경 대상** | `install/install.sh`(영어 진입 몇 줄로 줄인다 — 물음 2) |
| **변경 대상** | `adapters/agent_md_to_codex_toml/handler.ps1` · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `adapters/lib/hook_python.ps1`(안내 문장 — 물음 1) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(이름 `install.*` · `sync.*` · `bootstrap.*` · `adapter.*` — en 문장도 이 묶음이 쓴다 · 물음 4) |
| **변경 대상** | `tests/test_install_language.py`(새 시험 — 인자 없음 · `-Language ko` · 모르는 값 · `install.sh` 진입) · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py`(한글 낱말 단언 → 이름 단언) · `tests/test_merge_block.py`(`install.sh` 구현 칸 — 물음 2) |
| **변경 대상** | `documents/Guide/install.md`(`-Language` 한 행 · `install.sh` 설명) · `documents/Guide/support_and_limits.md`(«bash 배포기» 행 · 언어 행 — 작업 단계에서 더함) · `documents/Guide/verify.md`(적용기 검증 출력 예 — 영어 기본 · 작업 단계에서 더함) |
| **변경 대상** | `documents/Implementation/deploy/asset_sync/feature_plan.md` · `documents/Implementation/deploy/profile_bootstrap/feature_plan.md`(`implements` 에 `DD-TM-14`) · 각 `feature_task/`(새 Phase 한 편씩 — 번호는 장부) · `documents/Implementation/deploy/adapters/`(물음 1 이 가면 Phase 한 편) |
| **변경 대상** | `documents/Works/multilingual_installer_language/work_plan.md` · `documents/Works/multilingual_installer_language/work_task.md` · `documents/Works/multilingual_installer_language/walkthrough.md` |
| **변경 대상(사슬 · 물음에 달림)** | 물음 1 가 → `documents/SDD/010_SDD_deploy/030_deployer.md` 의 [DD-TM-14]<!--r171647537070--> 절 어댑터 문장 · 물음 2 가 → `documents/SDD/010_SDD_deploy/130_applicator.md` 의 «bash 배포기는 따로 구현» 문장과 `documents/Integration_Test/Integration_Test.md` 의 `IT-06` «병합 구현 셋» — 셋 다 사슬 문서라 그 자리에서 멈춘다 |
| **고치지 않는 것** | 프로필 템플릿 · directives 조각의 본문(규격 문서 언어는 한국어 — 결정) · hook 넷의 알림(2-3) · `check_docs.py`(2-4) · `install/deploy_obsidian_plugin.ps1`(물음 3) · `Guide/system_internals.md`(설치 스크립트 이름이 나오지 않는다 — 2026-11-20 `grep` 0건 · `Q-517` 에 닿지 않는다) |
| **들이기 단계에서 생성기가 맞출 파일** | 그 Feature 들의 `feature_task.md`(Phase 색인) · `documents/Tag.md` · `documents/Traceability.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(`Q-509` 칸 남은 몫 · `Q-512` 칸에 `install/deploy_obsidian_plugin.ps1` 을 더한다 — 물음 3) · `documents/.doc_provenance.json` · `.ledger/root/` |
| **제공 · 필요** | 제공 — 설치 인자 `-Language` · PowerShell 사전 읽기 함수 · 필요 — 묶음 2-1 의 사전 틀(`scripts/messages/`) · 이름 단언 도우미(`tests/message_assert.py`) |
| **사슬 항목** | 새 번호 없음 — 설계 `DD-TM-14` 를 «받는다»(기존 Feature 둘의 `implements`) · 시험 계획 `IT-48` 의 검증 대상 칸은 이미 두 Feature 를 가리킨다 |
| **새 Feature** | 없음 — 받는 자리는 기존 `deploy/asset_sync` · `deploy/profile_bootstrap`(물음 1 가면 `deploy/adapters` 도) · `Q-518` 빈자리에 걸리지 않는다 |
| **판 올림 예측** | 안 올림 — 들이기 때 `v8.318` 기준으로 판정(2026-11-20): 규격 · 검사기 · 설정 열쇠를 고치지 않는다 · 설치 인자는 규격이 아니다 |
| **검사 무게** | 중간 — 새 시험 · 회귀(`install/` · `adapters/` · `tests/`) · `check_all` · 이 장치에서 `install.ps1 -DryRun` 두 번 · `install.sh` 는 이 장치에서 `bash -n` 과 진입 실행까지만(macOS · Linux 실기는 못 한다) |

---

## 1. 배경 · 목적

묶음 2-1 이 알림 사전 틀과 고르는 함수를 세웠다(완료 793차).
이 묶음은 **project 밖에서 도는 설치 안내**를 그 사전으로 옮긴다 — 요구 [SR-226]<!--r269511672715--> · 설계 [DD-TM-14]<!--r171647537070-->.
인자 `-Language` 로 고르고, 없으면 영어이며, 인자 없이 돌면 첫머리에 고르는 법을 영어로 알린다.
들이면 묶음 2 사슬 층이 남긴 `검사 D13`(`SR-226`) · `D25`(`DD-TM-14`)가 풀린다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| `install.ps1` · `sync_all.ps1` · `bootstrap_profile.ps1` 의 안내(한글 든 문자열 줄 130 · 2026-11-20 셈) | hook 넷 · 생성기 · 장부의 알림 — 2-3 |
| `install.sh` 를 영어 진입 몇 줄로(물음 2) | `check_docs.py` · 답변 측정 — 2-4 |
| 변환 어댑터 넷의 안내(한글 든 문자열 줄 15 · 물음 1) | skill 의 알림 인용 · 다른 Guide — 2-5 |
| 이 묶음이 넣는 이름의 ko · en 문장(물음 4) | 프로필 템플릿 · directives 본문(한국어 유지 — 결정) |
| 자기 출력을 단언하던 시험을 이름 단언으로 | `deploy_obsidian_plugin.ps1`(물음 3) |

**셈의 근거**: 주석을 뺀 줄에서 따옴표 문자열 안에 한글이 든 줄을 셌다 — 여러 줄 문자열은 한 줄로 세어 하한이다(추정).

## 3. 설계 판단(설계를 따른다 — 새로 정하지 않는다)

| 판단 | 근거 |
|------|------|
| 인자 `-Language <코드>` · 사전이 있는 코드만 · 모르면 영어 + 한 번 알림 · 인자 없으면 첫머리에 고르는 법(영어) | [DD-TM-14]<!--r171647537070--> 표 |
| 문장은 `scripts/messages/<언어>.json` 한 벌에서 이름으로 — PowerShell 은 `ConvertFrom-Json` 으로 같은 파일을 읽는다 | 같은 표 «문장» 행 · [DD-RM-89]<!--r100471352443--> |
| `sync_all.ps1` 은 받은 `-Language` 를 `install.ps1` 에 그대로 넘긴다 | 고르는 자리를 늘리지 않는다 — 고르는 것은 사람의 인자 하나 |
| 이름은 `<출처>.<갈래>` — 출처는 `install` · `sync` · `bootstrap` · `adapter` | [DD-RM-89]<!--r100471352443--> 의 이름 꼴 · 2-1 의 대조 시험이 꼴을 잰다 |
| 받는 Feature 는 기존 `deploy/asset_sync`(배포기 · 동기화) · `deploy/profile_bootstrap`(적용기) | 시험 계획 `IT-48` 이 두 Feature 를 검증 대상으로 적었다 · 계속 사는 기능의 새 Phase |

## 4. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| 변환 어댑터 | `install.ps1` 이 배포 때 부른다 — project 안에서 돌지 않는다(2026-11-20 확인: 부르는 곳은 `install.ps1` 의 `Invoke-Transform` 하나) | 물음 1 |
| `install.sh` 의 bash 배포기 | 진입 몇 줄로 줄이면 symlink · merge-block · `yq` 배포가 사라진다 · `tests/test_merge_block.py` 의 셋째 구현 칸 · 설계와 시험 계획의 «구현 셋» 문장 | 물음 2 |
| `scripts/check_docs.py` 의 `install/install.sh` 목록(검사 대상 언어) | 파일이 남으니 그대로 | 확인만 |
| 공개본 | `install/` 를 고치므로 공개본 등급 A(묶음 2 계획 · 추정) | 들이기 보고에 적는다 |
| 적용 · 동기화의 결과물 | 바뀌는 것은 화면 안내뿐 — 전역 지침 · 작업공간 `CLAUDE.md` 에 쓰는 내용은 그대로다 | 들인 뒤 `bootstrap` · `sync_all` 을 다시 돌릴 필요 없음(추정 · 작업 단계에서 DryRun 비교로 확인 — V8) |

## 5. 물음 — 작업 단계 전에 사람이 정한다

| # | 물음 | 권고 |
|:-:|---|---|
| 1 | **변환 어댑터의 안내 언어** — 설계 [DD-TM-14]<!--r171647537070--> 는 «hook 어댑터는 Python 공용 함수(project 차례)를 부른다» 고 적었는데, 어댑터는 실제로 설치 때 `install.ps1` 이 부른다. 그대로 따르면 영어로 고른 설치 화면에 어댑터 줄만 이 저장소의 본문 언어(한국어)로 섞인다 — [SR-226]<!--r269511672715--> 과 어긋난다 | **정함** — 사람 «가) 인자로 받기»(2026-11-20) · 어댑터는 `install.ps1` 이 고른 언어를 인자로 받아 같은 PowerShell 사전 함수로 낸다 · 설계 [DD-TM-14]<!--r171647537070--> 절의 그 문장을 고친다(사슬 — 그 자리에서 멈춘다) · 나) 설계 그대로 Python 을 부른다(섞임을 받아들인다) |
| 2 | **`install.sh` 를 줄일 때 bash 배포기를 없애나** — SDD 층의 미정 셋째 결정(«영어 진입 몇 줄») 은 지금의 bash 배포기(symlink · merge-block · `yq`)를 없앤다는 뜻이 된다. `Guide/install.md` 는 이미 macOS · Linux 에서도 `install.ps1` 을 쓰라고 적는다 | **정함** — 사람 «가) 없앤다»(2026-11-20) · 진입 몇 줄(pwsh 를 찾아 `install.ps1` 을 부르는 법 · 언어를 고르는 법)만 · 시험의 셋째 구현 칸을 걷고 설계 `130_applicator` 문장 · 시험 계획 `IT-06` «셋» 을 «둘» 로(사슬 — 멈춘다) · 나) 배포기는 두고 맨 위에 영어 진입 몇 줄만 더한다(사전 밖 영어 줄이 늘어 설계의 «늘리지 않는다» 와 어긋난다) |
| 3 | `install/deploy_obsidian_plugin.ps1`(한글 문자열 줄 14)을 이 묶음에 넣나 — 설계의 «확인할 자리» 셋에 없고, 사람의 보관함에 검토 플러그인을 놓는 개발용 스크립트다 | **정함** — 사람 «가) Q-512 와 함께»(2026-11-20) · 빼서 `Q-512`(검토 플러그인의 화면 글자)와 함께 |
| 4 | **영어 문장을 이 묶음에서 쓰나** — 인자가 없으면 영어라 들이는 순간 en 문장이 있어야 한다(묶음 2 계획은 en 채우기를 2-5 에 두었다) | **정함** — 사람 «가) 표본 확인»(2026-11-20) · 이 묶음의 이름만 AI 가 쓰고, 작업 단계 멈춤에서 사람이 표본 열 줄을 본다(결정 «en 문장은 AI 가 쓰고 사람이 표본 확인» 과 같은 꼴) · 나) 표본 없이 들이고 2-5 에서 본다 |

## 6. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 인자 없음 | `install.ps1 -DryRun` 안내가 영어 · 첫머리에 `-Language` 고르는 법(`IT-48`) |
| V2 | `-Language ko` | 같은 안내가 한국어 — 지금 문장과 같다 |
| V3 | 모르는 값 | `-Language xx` → 영어 + 한 번 알림 |
| V4 | `install.sh` | `bash -n` 통과 · 진입 실행이 영어 몇 줄과 `install.ps1` 부르는 법만 낸다 |
| V5 | 사전 대조 | 2-1 의 대조 시험이 새 이름의 ko · en 집합 · 자리표시를 통과 |
| V6 | 회귀 | 전체 회귀 통과 · 변환 시험이 이름 단언으로 |
| V7 | 사슬 | `검사 D13`(`SR-226`) · `D25`(`DD-TM-14`) 가 풀린다 |
| V8 | 결과물 그대로 | `-Language ko` 와 인자 없음의 DryRun 계획 «대상 목록» 이 같다 — 화면 문장만 다르다 |

## 7. 되돌리기

커밋을 되돌린다 — 인자를 주지 않던 사람은 영어 안내를 보게 되는 것이 유일한 동작 변화다.
`install.sh` 를 줄였다면 되돌리면 bash 배포기가 돌아온다.

## 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| 1 | `install.ps1` · `sync_all.ps1` · `install.sh` · 사전 읽기 함수 | `deploy/asset_sync` 의 Phase 13(장부 발급 `Phase-deploy.asset_sync-13`) |
| 2 | `bootstrap_profile.ps1` | `deploy/profile_bootstrap` 의 Phase 23(장부 발급 `Phase-deploy.profile_bootstrap-23`) |
| 3 | 변환 어댑터 넷 | `deploy/adapters` 의 Phase 2(장부 발급 `Phase-deploy.adapters-2`) |

## 조정 기록

| 날짜 | 받은 것 | 한 것 |
|---|---|---|
| 2026-11-20 | 사람의 원문(조정자 AI 세션이 전함) «묶음 2-2 계획 시작» | 이 계획서를 썼다(커밋하지 않음) · 설계와 어긋난 두 자리(물음 1 · 2)를 조정자 AI 세션에게 보고 |
| 2026-11-20 | 조정자 «작업 단계 시작»(사람 원문 넷 확인 · 장부 가지 새 회차) | 작업 단계를 열었다 · Phase 셋을 열었다 · 멈춤 셋(«Q-509 묶음 2-2 SDD 030_deployer» · «Q-509 묶음 2-2 SDD 130_applicator + IT-06» · «Q-509 묶음 2-2 en 표본») |
| 2026-11-20 | 조정자 «들이기 단계 시작» | origin/main(`v8.318`) 합침 · 판 그대로 · Phase 셋 닫기 · 완료 795차 · `Q-509` · `Q-512` 칸 · 장부 `land` · fast-forward · push |

## 결정

| 날짜 | 사람의 원문 | 무엇을 정했나 |
|---|---|---|
| 2026-11-20 | «묶음 2-2 계획 시작» | `Q-509` 칸 트리거(사람이 구현 묶음 2-2 계획을 열 때)가 찼다 |
| 2026-11-20 | «가) 인자로 받기» | 변환 어댑터는 `install.ps1` 이 고른 언어를 인자로 받아 같은 PowerShell 사전 함수로 낸다 · 설계 [DD-TM-14]<!--r171647537070--> 절의 어댑터 문장을 고친다(사슬 — 작업 단계에서 멈춘다)(계획서 물음 1) |
| 2026-11-20 | «가) 없앤다» | `install.sh` 의 bash 배포기(symlink · merge-block · `yq`)를 없애고 영어 진입 몇 줄로 줄인다 · `tests/test_merge_block.py` 셋째 구현 칸 · 설계 `130_applicator` 문장 · 시험 계획 `IT-06` «구현 셋» 을 함께 고친다(사슬 두 곳 — 작업 단계에서 멈춘다)(계획서 물음 2) |
| 2026-11-20 | «가) Q-512 와 함께» | `install/deploy_obsidian_plugin.ps1` 은 이 묶음에서 빼고 `Q-512`(검토 플러그인의 화면 글자)와 함께 한다(계획서 물음 3) |
| 2026-11-20 | «가) 표본 확인» | 이 묶음이 넣는 이름의 en 문장은 AI 가 쓰고, 작업 단계 멈춤 «Q-509 묶음 2-2 en 표본» 에서 사람이 표본 열 줄을 본다(계획서 물음 4) |
| 2026-11-20 | «사슬 두 곳 승인 · ADR 가 · en 표본 승인»(이 창) · «Q-509 묶음 2-2 사슬 두 곳 — 승인 · ADR 가»(조정자 창) | 멈춤 셋 승인 — `SDD` 030_deployer · `SDD` 130_applicator + `IT-06` · en 표본 · 새 ADR 은 쓰지 않고 `SDD` 030 어댑터 줄에 «ADR-0045 결정 6 의 넷째 안을 바꾼다» 한 마디 · 되물음에 이 창 «맞다 · ADR 가» |

## 변경이력

- **2026-11-20 (2차)** — 닫았다 · 완료 795차 · 판을 올리지 않는다 — 규격 · 검사기 · 설정 열쇠를 고치지 않아 따르는 쪽에서 달라지는 것이 없다(Claude Opus 5.5).

- **2026-11-20** — 최초 작성(계획 단계 · 커밋하지 않음 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 설치 안내 | project 밖에서 도는 설치 · 적용 · 동기화 스크립트가 화면에 내는 문장 |
| 변환 어댑터 | 배포 때 한 CLI 의 자산을 다른 CLI 의 꼴로 바꿔 놓는 스크립트 |
| 진입 몇 줄 | `install.sh` 를 배포기가 아니라 `install.ps1` 로 넘기는 영어 안내로 줄인 것 |
