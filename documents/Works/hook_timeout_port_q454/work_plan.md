---
type: work_plan
updated: 2026-11-17
status: closed
tag: t346025970491
---

# hook 변환기의 시간 상한 `Q-454` — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-454` — 이 묶음이 항목 전체를 다룬다 · 들이기 단계에서 닫는다 |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`([SDD_RM §18.5.2]<!--r109758860175--> — 시간 상한을 옮기는 규범) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(새 항목 한 줄) · `adapters/claude_hooks_to_codex/handler.ps1`(`timeout` 을 옮긴다) · `adapters/claude_hooks_to_codex/README.md`(«무엇을 바꾸나» 표에 한 행) · `adapters/claude_hooks_to_antigravity/handler.ps1`(고정 60 → 원본 값) · `tests/test_antigravity_hooks_transform.py`(시간 상한 시험) · `tests/test_codex_hooks_transform.py`(새 파일 — Codex 변환 산출물 시험) · `documents/Reference/codex_structure.md`(«(8) Hooks» 표에 시간 상한 행) · `documents/Reference/antigravity_structure.md`(«(8) Hooks» 표에 시간 상한 행) · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄 — Phase 를 닫을 때 · 2026-11-17 자리 바꿈으로 더함) · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_169.md`(새 Phase — 장부 발급 `Phase-rule_monitoring.hooks-169` · 2026-11-17 자리 바꿈으로 더함) · `documents/Works/hook_timeout_port_q454/work_plan.md` · `documents/Works/hook_timeout_port_q454/work_task.md` · `documents/Works/hook_timeout_port_q454/walkthrough.md` |
| **고칠 안만 — 이 묶음이 고치지 않는다** | 없음 — 단 물음 3 이 (나)로 정해지면 표면 검토 hook 이 harness 마다 예산을 고르는 안을 새 대기열 칸으로 넘긴다(아래 «물음» 절) |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(대기열 `Q-454` 닫기) · 완료 이력 새 항목과 그 색인 · Phase 색인(생성물) · `documents/Works/README.md`(생성물) · Tag 사전 두 벌 · 신선도 기준선 · 경고 기준선(늘면) · `install/sync_all.ps1` 배포(변환기를 고친다 — 들이기 끝에 원래 작업 폴더에서만) |
| **제공 · 필요** | 제공 — 없음(변환기 산출물의 칸 하나가 늘 뿐 · 명령 · 함수 이름은 그대로) · 필요 — 없음 |
| **필요한 번호** | Phase 1 (Feature `rule_monitoring/hooks` — 장부 발급 2026-11-17 `Phase-rule_monitoring.hooks-169` · 처음 받은 `Phase-deploy.adapters-2` 는 쓰지 않고 돌려줬다) · 대기열 0 (물음 3 이 (나)면 1) · 요구 0 · 시나리오 0 · 설계 항목 0 (`DD-RM-44` 의 [SDD_RM §18.5.2]<!--r109758860175--> 에 문장을 더한다 — 새 항목이 아니다) · 완료 차수 1 은 들이기 단계(장부 계열이 아니다) |
| **사슬 항목** | `DD-RM-44`(감시 설계 [DD-RM-44]<!--r836101048345--> — 선언 배포) — 요구 · 시나리오는 고치지 않는다(아래 «사슬 판정» 절) |
| **사슬 층 · 멈출 자리** | `SDD` 한 층(감시 설계 `180`) → 멈춤 «Q-454 설계» → 코드 · 시험 · 참고 문서 → 멈춤 «Q-454 코드» → 들이기 전 보고 |
| **판 올림 예측** | 안 올림 — 검사기 · 규격 본문을 고치지 않는다 · 바뀌는 것은 배포 변환기의 산출물(전역 hook 선언)의 칸 하나라 따르는 저장소의 문서 · 표기가 규격 밖이 되지 않는다(아래 «판» 절) |
| **검사 무게** | 가벼움 ~ 중간 — 변환기 둘 · 시험 둘 · `check_all` 13단계 회귀 · 사슬 문서 한 파일이라 표면 검토 한 회차 |
| **승인** | 사슬 층(설계)과 코드 멈춤은 조정자 AI 세션이 내용 검토 뒤 승인한다 — 사람의 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.»(2026-11-15) · 사슬 문서 승인 포함 여부에 «포함 · Q-441은 사람» — 2026-11-17 «위임 다시 줌». 승인 메시지가 «최종 평가 목록에 올릴 자리» 를 적으면 진척 «최종 평가 목록» 절에 한 행씩 둔다(설계 `DD-SK-07`) |
| **커밋** | «조정자가 승인한 것은 git 의 commit 및 push 작업을 너가 직접 수행하도록 한다.»(2026-11-15) — 계획 단계는 제 가지 커밋만 · push 안 함 |
| **성격** | 조율형 `Works` — 계획 단계는 이 폴더(체계 묶음병렬 «계획서 · 진척의 자리») · 작업 단계에서 Feature `rule_monitoring/hooks` 에 Phase 하나 — 계획 때 `deploy/adapters` 로 잘못 적었다(그 Feature 계획서가 hook 방언 변환기를 이쪽 몫으로 정한다 · 조정 쪽 결정 2026-11-17 (가)) |
| **결정** | 조정 쪽 결정(2026-11-17 · 사람 위임 «ai_agent_skills 과 md_to_video 의 결정권한을 위임 함.» · «위임 다시 줌»): 물음 1 (가) 원본에 `timeout` 이 없는 hook 은 지금처럼 60 — 이 묶음이 바꾸는 것은 «있는 값을 옮기기» 하나로 한정한다 · 물음 3 생기면 (가) 그 상한까지만 옮기고 멈춰 보고한다 · 물음 2 (가) 살아 있는 회차는 하지 않는다 — 사람 계정을 쓰는 걸음이라 조정자가 사람에게 (나)를 원하면 말해 달라고 알렸다(말이 오면 다시 전한다) · 작업 단계를 연 말 — 사람 «스케줄대로 열기»(2026-11-17 · 물음 «이 스케줄대로 묶음 다 · 라의 작업 단계를 열까요?» 에 대한 답 · 장부 `schedule` 물결 1) · 물음 2 는 사람이 따로 말하지 않아 (가) 그대로 |
| **진척** | [work_task.md](work_task.md)<!--r989838333018--> · 결과는 [walkthrough](walkthrough.md)<!--r856797361062--> |
| **작성** | 2026-11-17 · Claude Opus 5.5(작업자 AI 세션 `aas-worker-20261117-4` · 떼어 낸 작업 폴더 · 바탕 `a5111e62`) |

---

## 1. 배경 · 목적

사람의 원문(조정자 AI 세션 전달 · 2026-11-17):

- 이 무리의 일 — «새로운 session group 에서 ai_agent_skills 의 새로운 예정항목 묶음을 실행하고자 함.»
- 이 묶음을 연 말 — «둘 다 열어줘»(조정자의 물음 «Q-454 · Q-456 을 트리거 전이지만 지금 묶음으로 열까요?» 에 대한 답으로 조정자가 읽었다). 트리거(«다음에 hook 변환기를 손댈 때 · 또는 끊긴 일이 보일 때») 전에 연다 — 이 말이 트리거다.

대기열 행의 요지 — 표면 검토 hook 은 `hooks/hooks.json` 의 그 줄에 `timeout` 1200 을 밝히고 예산 800초를 가정한다(감시 설계 `DD-RM-17`).
그러나 배포 변환기 둘이 그 칸을 옮기지 않는다 — Codex 쪽은 버리고, Antigravity 쪽은 모든 hook 에 60 을 박는다.
경위는 완료 732차 결과 보고 «계획 밖» 5번이다.

목적 — 두 harness 에 배포된 hook 선언이 원본의 시간 상한을 지니게 한다.
그래서 그쪽 harness 가 표면 검토를 먼저 끊어 «검토 없이 지나갔다» 를 남길 틈조차 없는 일을 막는다.

## 2. 지금의 동작 — 코드와 배포본을 읽어 확인했다

| 무엇 | 지금 | 자리 |
|---|---|---|
| 원본 | `timeout` 을 가진 줄은 하나 — `Stop` 의 표면 검토 hook 1200 · 나머지는 칸이 없다(도구 기본값) | `hooks/hooks.json` |
| Codex 변환 | 핸들러마다 `type` · `command` · `commandWindows` 셋만 만든다 — `timeout` 을 버린다 | `adapters/claude_hooks_to_codex/handler.ps1` |
| Antigravity 변환 | 핸들러마다 `timeout = 60` 을 박는다 · 미뤄 둔 환기 꺼내기(`agy_notice_drain.py`)도 60 | `adapters/claude_hooks_to_antigravity/handler.ps1` |
| 배포본(이 장치 · 읽기만) | `~/.codex/hooks.json` 에 `timeout` 이 없다 · `~/.gemini/config/hooks.json` 의 여섯 줄이 모두 60 | 전역 배포 자리 |
| 시험 | Antigravity 변환은 산출물 꼴 시험이 있다(시간 상한은 재지 않는다) · Codex 변환은 시험이 없다 | `tests/test_antigravity_hooks_transform.py` |

**목적이 다른 길로 이미 이뤄지지 않았다** — 두 변환기 · 두 배포본 모두 위와 같다.
그래서 «닫을지 판정» 이 아니라 고치는 계획으로 보고한다.

### 2.1 두 harness 가 그 칸을 받나

| harness | 받나 | 근거 · 확신도 |
|---|---|---|
| Codex `0.154.0` | 받는다 — 핸들러 칸 목록에 `timeout`(그리고 `timeoutSec`)이 있다 | 실행 파일 안의 직렬화 칸 이름 목록에서 `HookHandlerConfig` 의 `command` · `commandWindows` · `timeout` · `async` · `statusMessage` 를 읽었다. 확신도: 중 — 칸 이름은 실물이나 단위(초)와 기본값 · 상한은 읽지 못했다 |
| Antigravity `agy` | 받는다 — 지금 배포본이 이미 `timeout: 60` 을 갖고 파싱된다(2026-09-11 실측 이후 hook 이 돈다) | 확신도: 중 — 단위가 초라는 것은 60 이라는 값과 변환기 주석으로 짐작한다 · 상한은 모른다 |

**작업 단계 확인(2026-11-17)** — 아래 길 1(공식 문서)로 답이 섰다 · 길 2 · 3 은 하지 않았다.

| harness | 칸 · 단위 | 기본값 | 상한 |
|---|---|---|---|
| Codex | `timeout` · 초 | 600초(`SessionEnd` · `Interrupt` 는 1초 · 3초까지) | 그 밖의 hook 은 적지 않는다 |
| Antigravity | `timeout` · 초(정수) | 30초 | 적지 않는다 |

근거 — Codex hook 문서(`developers.openai.com/codex/hooks` 가 옮겨 준 자리) · Antigravity hook 문서(`antigravity.google/docs/hooks/`).
확신도: 중 — 문서의 문장이고 회차로 재지 않았다.
Antigravity 문서는 `timeout` 을 `matcher` 묶음 안의 핸들러에만 적고, 평면 이벤트(`Stop` 등)의 핸들러에도 듣는지는 적지 않는다 — 지금 변환기는 평면 핸들러에도 그 칸을 넣고 파싱된다.
상한이 1200 보다 작다는 답은 없었다 — 물음 3 은 생기지 않았다.

**확인할 방법(계획 때 적은 차례)** — 차례대로, 앞에서 답이 서면 뒤는 하지 않는다.

1. **공식 문서** — Codex hook 문서와 Antigravity hook 문서에서 칸 이름 · 단위 · 기본값 · 상한을 읽는다(읽기만).
2. **실행 파일 문자열** — Codex 는 1차로 했다. Antigravity 실행 파일(`agy.exe`)은 1차에서 «hook … timeout» 꼴의 문자열이 나오지 않았다 — 칸 이름으로 좁혀 다시 찾는다(읽기만).
3. **살아 있는 회차** — 물음 2 가 (나)일 때만. 저장소 밖 임시 폴더에 작업공간 hook 선언(`<폴더>/.codex/hooks.json` · `<폴더>/.agents/hooks.json`)을 두고, 70초 잠든 뒤 표지 파일을 쓰는 hook 하나에 `timeout` 120 을 걸어 돌린다. 전역 선언(`~/.codex` · `~/.gemini`)은 건드리지 않는다.

## 3. 고칠 안

| 자리 | 안 |
|---|---|
| Codex 변환기 | 원본 핸들러에 `timeout` 이 있으면 같은 값을 산출물의 `timeout` 칸으로 옮긴다 · 없으면 칸을 만들지 않는다(그 harness 기본값) |
| Antigravity 변환기 | 원본 값이 있으면 그 값 · 없으면 물음 1 의 답(권고: 지금처럼 60) · 미뤄 둔 환기 꺼내기는 원본에 없는 hook 이라 같은 규칙의 «없으면» 쪽 |
| 감시 설계 [SDD_RM §18.5.2]<!--r109758860175--> | 규범 한 문장 — «변환기는 원본 hook 줄의 시간 상한을 그 harness 의 같은 칸으로 옮긴다 · 원본에 없으면 …(물음 1)» · 왜 · 어기면(표면 검토가 그 harness 기본값에 끊겨 «검토 없이 지나갔다» 도 못 남긴다) |
| 시험 | 두 변환기를 임시 출력 폴더로 돌려 산출물을 읽는다 — (1) 표면 검토 줄이 1200 을 지닌다 (2) 원본에 없는 줄은 Codex 에서 칸이 없고 Antigravity 에서 물음 1 의 값이다. Codex 시험은 새 파일 · 기존 Antigravity 시험과 같은 꼴(PowerShell 이 없으면 건너뜀) |
| 참고 문서 | 두 CLI 구조 문서의 «(8) Hooks» 표에 «시간 상한» 행 — 칸 이름 · 단위 · 확인한 길(문서 · 실행 파일 · 회차)과 날짜 |
| README | Codex 변환기 «무엇을 바꾸나» 표에 한 행 |

**배포하지 않는다** — `sync_all` · install 은 장치의 전역 설정을 쓰므로 작업 단계에서도 돌리지 않는다.
변환 결과는 시험과 임시 출력 파일로 확인하고, 배포는 들이기 끝에 원래 작업 폴더에서만이다.
Codex 는 선언 «내용» 이 바뀌면 사람이 TUI 에서 한 번 승인해야 돈다(감시 설계 [DD-RM-44]<!--r836101048345-->) — 들이기 보고에 그 한 줄을 넣는다.

### 3.1 점검 물음 둘

| 물음 | 답 |
|---|---|
| 바꾸는 진입점 · 명령을 설명하는 안내서가 있나 | `documents/Guide/install.md` · `adopt_in_new_workspace.md` 가 변환 배포를 설명하나 칸 단위(`timeout`)는 적지 않는다 — 고칠 것 없음 |
| 바꾸는 함수를 바꿔 끼우는(mock) 시험이 있나 | 없다 — Antigravity 시험은 핸들러를 실제로 돌린다 |

## 4. 사슬 판정

| 층 | 판정 |
|---|---|
| `OCD` | 고치지 않는다 — 누가 어떤 흐름으로 쓰나는 그대로다 |
| `SyRS` | 고치지 않는다 — 「검토가 돌지 못한 편집은 그 사실이 남는다」(요구 `SR-45`)가 이미 이 목적을 덮는다 · 이 묶음은 그 요구를 다른 harness 에서도 만족시키는 이행이다 |
| `SDD` | 고친다 — 감시 설계 [SDD_RM §18.5.2]<!--r109758860175-->(`DD-RM-44`)가 선언 변환의 축(자리 · 최상위 · `matcher` · 명령)을 정하는데 시간 상한이 없다 · 한 문장을 더한다 |
| 시험 계획(`Integration_Test`) | 고치지 않는다 — 변환기의 되풀이 접점 시험 계획이 없다 · 단위 시험으로 잠근다 |

## 5. 판

판을 올리지 않는다.
네 갈래로 보면 — 새 검사가 울 일이 없다 · 따르는 저장소가 새로 쓸 수 있는 것이 생기지 않는다 · 규격 밖이 되는 표기가 없다 · 따르는 저장소가 읽는 자리가 그대로다.
바뀌는 것은 이 저장소의 배포 변환기와 그 산출물(장치 전역 hook 선언)이다.

## 6. 물음 — 파일 작업 «전» 에 한 번에

| # | 물음 | 권고 | 다른 안 | 누가 |
|---|---|---|---|---|
| 1 | Antigravity 에서 원본에 `timeout` 이 없는 hook 은 몇 초로 두나 | (가) 지금처럼 60 — 바뀌는 것은 표면 검토 줄 하나뿐이라 다른 hook 의 동작이 그대로다 | (나) 칸을 빼서 그 harness 기본값에 맡긴다 — Codex 쪽과 같은 규칙이 되나 기본값을 모른다 | 조정자(위임) |
| 2 | 두 harness 가 칸을 받는지 «살아 있는 회차» 까지 하나 | (가) 하지 않는다 — 공식 문서 · 실행 파일 문자열 · 산출물 시험으로 확인하고, 실제 동작은 들이기 뒤 배포에서 지켜본다(대기열 트리거 «끊긴 일이 보일 때» 가 그 감시다) | (나) 임시 폴더의 작업공간 hook 선언으로 두 CLI 를 한 번씩 돌린다 — 확신이 높아지나 사람 계정으로 모델 호출을 한 번씩 쓰고, Codex 는 사람이 TUI 에서 선언을 승인해야 한다 | 사람 — 사람 계정을 쓰는 걸음이다 |
| 3 | 확인에서 어느 harness 의 상한이 1200 보다 작다고 나오면 | (가) 이 묶음은 그 상한까지만 옮기고(변환기가 상한으로 자른다 · 참고 문서에 그 사실) 멈춰 보고한다 | (나) 표면 검토 hook 이 harness 마다 예산을 고르는 안(대기열 행의 셋째 갈래)을 새 대기열 칸으로 넘긴다 · (다) 이 묶음 범위를 넓혀 hook 코드(`hooks/surface_check_notice.py`)까지 고친다 — «변경 대상» 이 늘어 다른 묶음과의 겹침을 다시 판정해야 한다 | 조정자(위임) — 그 일이 생길 때만 |

## 7. 차례와 멈춤

| 차례 | 무엇 | 멈춤 |
|---|---|---|
| 1 | 확인 — «두 harness 가 그 칸을 받나» 절의 길 1 · 2 (물음 2 가 (나)면 3) | — |
| 2 | 감시 설계 [SDD_RM §18.5.2]<!--r109758860175--> 문장 · 변경이력 | 멈춤 «Q-454 설계» — 커밋하지 않고 보고 |
| 3 | 변환기 둘 · 시험 둘 · 참고 문서 둘 · README · Phase | 멈춤 «Q-454 코드» |
| 4 | 들이기 — 공유 파일 · 생성기 · 앞으로 감기 · push · 배포 | 들이기 전 보고 |

## 변경이력

- **2026-11-17** — 닫았다 — 결과는 [walkthrough](walkthrough.md)<!--r856797361062--> · 완료 736차. Claude (Opus 5.5).

- **2026-11-17** — 처음 썼다 — 계획 단계. Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 시간 상한(`timeout`) | 도구가 명령 hook 을 끊는 초 — `hooks.json` 의 그 줄 칸 |
| hook 변환기 | Claude 의 `hooks.json` 을 다른 CLI(Codex · Antigravity)의 hook 선언으로 바꾸는 배포 도구 |
| 배포본 | 변환기가 장치 전역 자리(`~/.codex` · `~/.gemini`)에 써 둔 산출물 |
| 살아 있는 회차 | 시험이 아니라 그 CLI 를 실제로 돌려 동작을 보는 확인 |
| 작업공간 hook 선언 | 전역이 아니라 한 폴더에만 걸리는 hook 선언 파일 |
