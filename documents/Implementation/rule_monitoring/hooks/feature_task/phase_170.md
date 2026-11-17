---
type: phase
updated: 2026-11-17
status: closed
tag: t344951244075
---

## Phase 170 — hook 이 부르는 python 을 장치에서 고른다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [169](phase_169.md)<!--r385540793385--> · 경위: 조율형 [`hook_interpreter_q325` 계획서](../../../../Works/hook_interpreter_q325/work_plan.md)<!--r370160873590--> |
| **자리** | 이 Feature — hook 선언 · 실행기 · 두 변환기(앞 Phase 169 가 같은 자리에 섰다) · 장부 `Phase-rule_monitoring.hooks-170` |
| **대기열** | `Q-325` |
| **이행** | 감시 설계 [DD-RM-85]<!--r679743071955--> — 요구 [SR-218]<!--r449119878828--> |
| **변경 대상** | `hooks/run_python.sh`(새 파일) · `hooks/hooks.json` · `adapters/lib/hook_python.ps1`(새 파일) · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_codex/README.md` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `tests/test_run_python.py`(새 파일) · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py` · `tests/test_check_d41_d42.py` · `documents/Guide/install.md` |
| **상태** | 닫힘 — 들였다(`d4fb9189` · 완료 749차 · 2026-11-17) · Mac 실기 M4 ~ M6 은 조율형 [walkthrough](../../../../Works/hook_interpreter_q325/walkthrough.md)<!--r263194487073--> 가 갖는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-8` |

### 조정 기록

조정 기록은 [진척](../../../../Works/hook_interpreter_q325/work_task.md)<!--r322175611696--> 이 갖는다.

### 1. 무엇을 했나

멈춤 «Q-325 설계» 승인(조정자 AI 세션 · 위임) 뒤다.

- **실행기** `hooks/run_python.sh`(POSIX sh · 셸 내장만) — `python` 먼저 · `python3` 다음 · 판 하한 3.9 확인을 표준 입력 없이 한 번 · 통과한 이름으로 `exec`. 고른 이름을 임시 폴더에 `PATH` 와 함께 남기고, `PATH` 가 같고 그 이름이 아직 있으면 확인을 건너뛴다 — 남긴 값은 `python` · `python3` 일 때만 믿는다. 못 찾으면 한 줄 · exit 0.
- **Claude 선언** `hooks/hooks.json` — 명령 일곱 줄을 `sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" "${CLAUDE_PLUGIN_ROOT}/…"` 꼴로.
- **두 변환기** — 공용 함수 `adapters/lib/hook_python.ps1`(`Get-HookPythonName` · `Set-HookPythonName`)을 함께 쓴다. 배포하는 장치에서 이름을 고르고 실행기를 벗긴다 · Codex 는 POSIX 칸(`command`)만 그 이름 · Windows 칸(`commandWindows`)은 `python` 그대로 · Antigravity 는 명령과 꺼내기 줄 모두. 못 찾으면 warning 과 함께 `python` 을 둔다.
- **시험 먼저** — 실행기 시험을 먼저 썼다(고치기 전 일곱 실패). 변환기 시험은 코드 뒤에 썼고, 대신 고치기 전 변환기로 돌려 새 시험 일곱이 실패하는 것을 확인했다. 실행기 시험에 돌연변이 다섯(이름 검사 · `PATH` 열쇠 · 차례 · exit 코드 · 확인의 표준 입력)을 걸어 모두 잡았다.
- **설계 한 구절** — 판 확인 비용 때문에 «고른 이름을 남긴다» 규범을 [DD-RM-85]<!--r679743071955--> 에 더했다(조정자 지시 — 설계 멈춤을 다시 열지 않고 코드 멈춤에서 함께 보인다).
- **설치 안내** — macOS 가상환경을 «선택» 으로 · hook 해석기 행을 «`python` 이나 `python3`(3.9 이상)» 로.

### 2. 확인

**걸린 시간 — 이 PC(Windows · Git Bash) · stdin_python_guard 하나 · 회마다 중앙값**

| 꼴 | 중앙값 | 회 |
|---|---|---|
| `bash -c 'python hook'`(고치기 전 꼴) | 96 ~ 105ms | 20 · 30 · 30 |
| `bash -c 'sh run_python.sh hook'` — 남기기 전 판(늘 확인) | 200ms | 20 |
| `bash -c 'sh run_python.sh hook'` — 지금 판(남긴 이름 씀) | 124 ~ 128ms | 30 · 30 |

- 결과: 늘 확인하면 +95ms 로 조정자 기준선(100ms)에 닿아 «남기기» 를 넣었다 — 지금 판은 +27 ~ 31ms 이고 그 대부분은 `sh` 를 한 번 더 띄우는 값이다(Git Bash 의 프로세스 생성).
- 확신도: macOS 의 `sh` 생성은 훨씬 싸다고 알려져 있으나 재지 않았다 — Mac 실기에서 같은 꼴로 잰다.

| 무엇 | 결과 |
|---|---|
| 실행기 · 변환기 · `검사 D41` 시험 | 실행기 11 · 변환기 둘 24 · `D41`·hook 표지 15 통과 |
| 3.9 문법 — `hooks/` · `scripts/` 의 `.py` 39 를 `ast.parse(feature_version=(3, 9))` | 문법 어긋남 0 — 런타임 API(3.10+ 함수 등)는 이 법으로 못 잰다 · Mac 실기 M6 이 `/usr/bin/python3` 3.9 로 잰다 |
| 구문 검사 `[Parser]::ParseFile()` | 공용 함수 · 두 핸들러 오류 0 |
| 꾸러미가 읽는 자리 | 이 세션의 skill 이 원래 작업 폴더에서 실린다 — 떼어 낸 폴더의 `hooks.json` 을 고쳐도 실행 중인 세션의 hook 은 바뀌지 않는다(들인 뒤 바뀐다) |

배포(`sync_all`)는 하지 않았다 — 들이기 끝에 원래 작업 폴더에서만 한다. 변환기가 바뀌므로 그때 Codex 선언의 재승인이 든다([DD-RM-44]<!--r836101048345-->).

## 변경이력

- **2026-11-17 (2차)** — 닫았다 — 들임 `d4fb9189` · 완료 749차(Claude Opus 5.5).

- **2026-11-17** — 열었다 · 코드 멈춤(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 실행기 | hook 이 python 을 바로 부르지 않고 먼저 부르는 작은 셸 파일 — 해석기를 골라 넘긴다 |
| 판 하한 확인 | 그 해석기가 3.9 이상으로 «돈다» 를 한 번 실행해 보는 것 |
| 돌연변이 | 코드에 일부러 결함을 심어 시험이 잡는지 보는 것 |
