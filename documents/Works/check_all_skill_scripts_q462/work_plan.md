---
type: work_plan
updated: 2026-11-17
status: closed
tag: t190747123499
---

# skill 안 `.py` 만 고친 변경에도 회귀가 돈다 `Q-462` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-462` — 이 묶음이 항목 전체를 다룬다 · 들이기 단계에서 닫는다 |
| **이 가지** | `aas-worker-20261117-7` · 바탕 `7b8c911c`(원래 폴더 `main` = `origin/main` · 판 `v8.304`) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/020_overview.md`(감시 설계 DD-RM-21 의 확장자 문장 하나) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(새 항목 한 줄) · `scripts/check_all.py`(TEST_DIRS 의 skills 행 확장자 · 그 위 주석 한 줄) · `tests/test_check_all.py`(code_changed 짝 시험 둘) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 한 줄 — Phase 를 닫을 때) · `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_294.md`(새 Phase — 장부 발급 Phase-rule_monitoring.doc_checker-294) · `documents/Works/check_all_skill_scripts_q462/work_plan.md` · `documents/Works/check_all_skill_scripts_q462/work_task.md` · `documents/Works/check_all_skill_scripts_q462/walkthrough.md` |
| **고칠 안만 — 이 묶음이 고치지 않는다** | 없음 — 물음 2 가 (가)로 정해져 optimize_slides · hello 의 동작 시험은 더하지 않고 새 칸도 열지 않는다 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(대기열 `Q-462` 닫기) · 완료 이력 새 항목과 그 색인 · Phase 색인(생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 · 경고 기준선(늘면) · 장부 커밋본(`land`) |
| **제공 · 필요** | 제공 — 없음(`TEST_DIRS` 의 값 하나가 늘 뿐 · 명령 · 함수 이름은 그대로) · 필요 — 없음 |
| **필요한 번호** | Phase 1(Feature rule_monitoring/doc_checker — 장부 발급 2026-11-17 Phase-rule_monitoring.doc_checker-294 · 이 Feature 가 DD-RM-21 을 implements 에 두고 check_all 을 source 에 둔다) · 대기열 0(물음 2 가 (가)로 정해져 새 칸 없음) · 요구 0 · 시나리오 0 · 설계 항목 0(DD-RM-21 의 문장 하나를 고친다 — 새 항목이 아니다) · 시험 항목 0 · 완료 차수 1 은 들이기 단계 |
| **사슬 항목** | [DD-RM-21]<!--r933993586605-->(감시 설계 — 회귀는 시험이 읽는 자리가 바뀔 때만) — 요구 [SR-73]<!--r198006157012--> · 시나리오는 고치지 않는다(아래 3 절) |
| **사슬 층 · 멈출 자리** | `SDD` 한 층(감시 설계 `020`) → 멈춤 «Q-462 설계» → 코드 · 시험 · Phase → 멈춤 «Q-462 코드» → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 규격(`documents/documentation_system/`)과 문서 검사기를 고치지 않는다 · 바뀌는 것은 `check_all` 이 회귀를 «언제» 부르나의 조건 하나라 따르는 저장소의 문서 · 표기가 규격 밖이 되지 않는다(아래 6 절) |
| **검사 무게** | 가벼움 — 코드 한 줄 · 시험 둘 · `check_all` 13단계 회귀(`scripts/` · `tests/` 를 고쳐 돈다) · 사슬 문서 한 파일이라 표면 검토 한 회차 |
| **승인** | 사슬 층(설계)과 코드 멈춤은 조정자 AI 세션이 내용 검토 뒤 승인한다 — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌». 이 묶음을 연 말 — 사람 «Q-462 열기»(2026-11-17 · 조정자의 추천 «Q-462» 에 대한 답 · 물음 «ai_agent_skills 에 예정항목중 다음으로 진행할 묶음을 추천해줘.» 뒤) |
| **결정** | 조정 쪽 결정(2026-11-17 · 사람 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌» 아래 조정자가 정했다 — 사람의 말이 아니다): 물음 1 (가) skills 행에 `.py` · `.yaml` 둘 — 같은 결 빈틈(change_contract 틀)을 함께 막는다 · **대기열 행의 방안(`.py` 하나)보다 넓혔다** — 완료 항목에도 밝힌다 · 물음 2 (가) 동작 시험은 더하지 않는다 — 칸의 목적은 «13단계가 돌게» 이고 배포 빠뜨림은 해시 시험이 잡는다 · 작업 단계를 연 말 — 사람 «Q-462 열기»(2026-11-17) |
| **커밋** | 계획 단계는 계획서 3종을 제 가지에 커밋만 · push 안 함(조정자 지시 2026-11-17) |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더 · 작업 단계에서 Feature `rule_monitoring/doc_checker` 에 Phase 하나 · 선례 [`hook_timeout_port_q454`](../hook_timeout_port_q454/work_plan.md)<!--r346025970491--> 와 같은 꼴 |
| **자리 판정** | `doc-place` 를 밟았다(2026-11-17 · «한 작업의 산물» · 검증 문서 아님 · 성격 섞임 없음) — 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 두고 코드 기록은 Feature Phase 로 간다 · 자리가 둘이라 조율형 |
| **진척** | [work_task.md](work_task.md)<!--r124444564185--> · 결과는 [walkthrough](walkthrough.md)<!--r795971326013--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-7` · 떼어 낸 작업 폴더) |

---

## 1. 배경 · 목적

**사람의 원문**(조정자 AI 세션 전달 · 2026-11-17):
«ai_agent_skills 에 예정항목중 다음으로 진행할 묶음을 추천해줘.» → 조정자 추천 `Q-462` → «Q-462 열기».

대기열 행의 요지 — `scripts/check_all.py` 의 `TEST_DIRS` 는 `skills/` 에서 `.md` 만 받는다.
그래서 skill 안의 `.py` 만 고친 변경은 13단계(회귀 시험)가 «코드 변경이 없다» 로 건너뛴다.
묶음 마(`Q-461`)가 같은 결의 빈틈 `obsidian/` 을 한 줄로 막고 이 칸을 남겼다.

**목적** — skill 안 파일 가운데 «시험이 읽는 것» 을 고친 커밋에서 13단계가 돈다.

**목적이 다른 길로 이미 이뤄졌나** — 아니다.
2026-11-17 `7b8c911c` 에서 `TEST_DIRS["skills/"]` 는 `(".md",)` 이다(204행).

## 2. 먼저 본 것 — 그 `.py` 를 읽는 시험이 있나

**있다 — 둘이다.** 그래서 회귀가 돌면 잡을 것이 있다.

| 시험 | 무엇을 읽나 | 무엇을 잡나 |
|---|---|---|
| `tests/test_split_verify.py` | `skills/doc-split/scripts/split_verify.py` 를 `import` 한다 | 그 도구의 동작이 깨진 것(설계 `DD-SK-01`) |
| `tests/test_integration.py` 의 `test_copy_deployments_match_the_repo` | copy 로 배포되는 `skills/` 의 skill 폴더 안 **모든 파일**(`__pycache__` 제외)의 해시 | 고친 뒤 `install/sync_all.ps1` 을 안 돌려 Antigravity 사본이 뒤처진 것 |

- 확신도: 확인했다 — 두 시험의 코드를 읽었다(2026-11-17).
- 결과: `optimize_slides.py` · `hello.py` 는 동작 시험이 없으나 **배포 해시 시험이 읽는다** — 회귀가 돌면 «배포를 빠뜨림» 은 잡힌다.
- 조건: 해시 시험은 Antigravity 배포가 있는 장치에서만 돈다(없으면 건너뛴다).

**같은 결의 빈틈이 하나 더 있다** — 해시 시험은 skill 폴더의 모든 파일을 읽으므로 `.py` 만이 아니다.
`skills/` 아래 `.md` 가 아닌 파일(2026-11-17 · 세는 규칙: `skills/` 아래 `__pycache__` 를 뺀 `.md` 가 아닌 파일):

| 파일 | 해시 시험이 읽나 | 지금 13단계가 도나 |
|---|---|---|
| `skills/*/scripts/*.py` 셋 | 읽는다 | 안 돈다 — 대기열 행의 빈틈 |
| `skills/change-contract/templates/change_contract.yaml` | 읽는다 | 안 돈다 — 같은 빈틈 |
| `skills/.doc_warnings.json` | 안 읽는다(skill 폴더 밖 · 생성물) | 안 돈다 — 맞다 |

→ 물음 1.

## 3. 사슬 판정

| 층 | 여나 | 까닭 |
|---|---|---|
| `OCD` | 안 연다 | 누가 어떤 흐름으로 쓰나가 그대로다 |
| `SyRS` | 안 연다 | [SR-73]<!--r198006157012--> 은 회귀가 «커밋 직전 묶음 안에서» 돈다는 약속이고, 어느 자리가 바뀔 때인지는 설계의 몫이다 — 이 일은 그 약속을 더 잘 지키는 쪽이라 넓힘 · 신설이 없다 |
| `SDD` | **연다** — 문장 하나 | 감시 설계 [DD-RM-21]<!--r933993586605-->(`020_overview.md` 의 그 절)가 «`skills/` 는 `.md` 가 입력이고 `.py` 가 아니다» 라고 규범으로 적는다 — 고치면 거짓이 된다 |
| `Implementation` | Phase 하나 | Feature `rule_monitoring/doc_checker` |
| `Integration_Test` | 안 연다 | 되풀이되는 접점 시험이 생기지 않는다 — 단위 시험 하나가 는다 |

- 근거: [doc-syrs §0]<!--r457232371623--> 의 «상위 요구가 없다» 판정 전 확인 — 상위 요구는 있다(`SR-73`) · 그 문장이 «언제» 만 정한다.
- 확신도: `SDD` 문장은 grep 으로 찾았다 — 같은 뜻을 적은 다른 자리는 `scripts/check_all.py` 198행 주석 하나다(코드 층에서 함께 고친다).
- `Guide/system_internals.md` 211행 · `skills/doc-work/SKILL.md` 476행 · `skills/doc-verify/references/check_all_steps.md` 122행은 «정본은 `check_all.TEST_DIRS`» 로 링크만 걸어 고칠 것이 없다.

**설계 문장 고침안**(물음 1 이 (가)일 때):
«**확장자도 자리마다 다르다** — `skills/` 는 skill 폴더 안 파일이 입력이다(`.md` · `.py` · `.yaml` — 배포 해시 시험이 읽는다) · `skills/` 바로 아래 생성물은 입력이 아니다.»

## 4. 코드 · 시험

**`scripts/check_all.py`** — `TEST_DIRS["skills/"]` 를 `(".md", ".py", ".yaml")` 로(물음 1 (가)) · 198행 주석을 설계 문장에 맞춘다.
`.doc_warnings.json` 은 확장자로 걸러진다 — 문서만 고친 작업의 `--update-baseline` 이 회귀를 부르지 않는다.

**`tests/test_check_all.py`** — 기존 `test_skill_신설을_잡는다` 옆에 짝 둘.

| 시험 | 단언 |
|---|---|
| skill 안 `.py` 를 잡는다 | `skills/doc-x/scripts/x.py` 만 고치면 `code_changed` 가 그 경로를 낸다 |
| skill 밖 생성물은 안 잡는다 | `skills/.doc_warnings.json` 만 고치면 비어 있다 |

**계획 점검 물음 둘**([doc-work §1.5]<!--r402430726297-->)

- 바꾸는 진입점 · 명령을 설명하는 안내서 — `Guide/system_internals.md` 211행 · `doc-verify` 곁 문서가 있으나 **링크만** 건다 · 고칠 것 없음.
- 바꾸는 함수를 바꿔 끼우는(mock) 시험 — `code_changed` 를 바꿔 끼우는 시험이 `test_check_all.py` 에 있는지는 작업 단계에서 한 번 더 본다 · 값만 늘어 서명은 그대로다.

## 5. 차례와 멈춤

1. 작업 단계를 열 때 번호(Phase 1)를 장부로 받는다.
2. 감시 설계 [DD-RM-21]<!--r933993586605--> 문장 · 설계 변경이력 → 표면 검토 → **멈춤 «Q-462 설계»**(조정자 승인 · 위임 범위).
3. `check_all.py` · `test_check_all.py` · Phase 파일 → `check_all` → **멈춤 «Q-462 코드»**.
4. 들이기 전 보고 → 들이기(대기열 닫기 · 완료 항목 · 생성기 · 장부 `land`).

`install/sync_all.ps1` 배포는 필요 없다 — skill 을 고치지 않는다.

## 6. 판

**안 올린다**(`doc-edition` §A 판정).

- 근거: 규격 문서 · 문서 검사기(`check_docs`) · hook 을 고치지 않는다.
- `check_all` 은 따르는 저장소에서도 불리지만 바뀌는 것은 «회귀를 부르는 조건» 의 확장자 둘이다 — 따르는 저장소에서 새로 우는 검사 · 규격 밖이 되는 표기가 없다.
- 결과: 따르는 저장소 가운데 `skills/` 안 `.py` · `.yaml` 을 고치는 곳은 13단계가 전보다 자주 돈다(추정 — 그런 저장소가 있는지는 재지 않았다).

## 7. 물을 것 — 닫혔다

> **두 물음 다 (가)로 닫혔다**(2026-11-17 · 조정 쪽 결정 — 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌»). 머리글 «결정» 행이 갖는다 · 아래는 그때 낸 물음 그대로다.

**물음 1 — `TEST_DIRS["skills/"]` 에 무엇을 더하나**

| 안 | 무엇 | 득실 |
|---|---|---|
| **(가) 권고** | `.py` · `.yaml` 둘 | 해시 시험이 읽는 skill 안 파일 종류를 지금 다 받는다 · 생성물 `.doc_warnings.json` 은 계속 빠진다 |
| (나) | 대기열 행대로 `.py` 하나 | `change_contract.yaml` 만 고친 커밋은 여전히 조용하다 — 같은 빈틈이 남는다 |
| (다) | skill 폴더 안 모든 파일(확장자 없이 · `skills/` 바로 아래만 뺀다) | 새 확장자가 생겨도 안 샌다 · 대신 `TEST_DIRS` 의 꼴(접두어 + 확장자)에 예외 규칙 하나를 더해야 한다 — 고칠 코드가 는다 |

- 권고 근거: 대기열 행의 방안 범위를 «같은 결» 한 종(`.yaml`)만큼 넓히는 것으로 그친다 · 꼴은 그대로다.
- 확신도: (다)가 가장 튼튼하나 지금 skill 안 파일 종류는 셋뿐이라 값이 작다고 본다(판단).

**물음 2 — `optimize_slides.py` · `hello.py` 에 동작 시험을 더하나**

| 안 | 무엇 |
|---|---|
| **(가) 권고** | 더하지 않는다 — 해시 시험이 배포 빠뜨림을 잡고, 동작 시험은 이 대기열 칸의 목적(«회귀가 돈다») 밖이다 |
| (나) | 새 대기열 칸으로 넘긴다 |

- 근거: `hello.py` 는 시범(pilot) skill 이다 · `optimize_slides.py` 는 2026-11-17 까지 시험 없이 쓰였다.
- 확신도: 두 파일의 실사용 빈도는 재지 않았다.

## 8. 위험 · 되돌릴 근거

| 위험 | 대응 |
|---|---|
| 회귀가 전보다 자주 돌아 `check_all` 이 무거워진다 | skill 안 `.py` · `.yaml` 을 고친 커밋에만 붙는다 — 문서 작업은 그대로다 |
| 되돌리기 | `TEST_DIRS` 한 줄 · 설계 문장 하나 · 시험 둘을 되돌리면 끝난다 |

## 9. 결과

- 계획대로 들어갔다 — 설계(`8ef81578`) · 코드(`fc58bbde`) · 완료 744차 · 판 그대로.
- 계획과 다른 것은 [결과 보고](walkthrough.md)<!--r795971326013--> §1 이 갖는다 — 표면 검토 `C2` 하나 · 장부의 «못 푼 것» · Phase 색인을 들이기에서 다시 지음.

## 변경이력

- **2026-11-17 (3차)** — 닫았다 — «결과» 절(Claude Opus 5.5).

- **2026-11-17 (2차)** — 작업 단계 시작 — 물음 둘 (가)로 닫음(조정 쪽 결정 · 위임) · Phase 294 · «변경 대상» 을 경로만 백틱으로(장부가 확장자 낱말을 못 풀었다)(Claude Opus 5.5).

- **2026-11-17** — 작성 — 시험 유무 확인 · 사슬 판정(`SDD` 문장 하나) · 물음 둘(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| `TEST_DIRS` | `check_all` 이 «여기가 바뀌면 회귀를 돌린다» 고 보는 자리와 확장자 목록 |
| 13단계 | `check_all` 의 회귀 시험 단계 — 조건이 맞을 때만 돈다 |
| 해시 시험 | 원본과 배포 사본의 내용을 지문(hash)으로 맞대는 시험 |
| copy 배포 | 원본을 복사해 두는 배포 — 다시 돌리지 않으면 사본이 뒤처진다 |
| 조율형 `Works` | 계획은 `Works/` 에, 코드 기록은 Feature Phase 에 두는 꼴 |
| 장부 | 사슬 안 번호를 겹치지 않게 내주는 기록 — 조정자 AI 세션이 발급한다 |
