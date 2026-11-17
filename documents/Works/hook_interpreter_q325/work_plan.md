---
type: work_plan
updated: 2026-11-17
status: closed
tag: t370160873590
---

# hook 이 `python3` 만 있는 장치에서도 돌게 한다(`Q-325`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-325` |
| **변경 대상** | `hooks/hooks.json`(명령 일곱 줄 · `$comment`) · `hooks/run_python.sh`(새 실행기 — 이름은 5 절 물음 2) · `adapters/lib/hook_python.ps1`(두 변환기의 공용 고르기 — 코드 걸음에서 더함) · `adapters/claude_hooks_to_codex/README.md`(«무엇을 바꾸나» 표 — 코드 걸음에서 더함) · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(`implements` 에 `DD-RM-85` — 코드 걸음에서 더함) · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1`(`Convert-Command` · 꺼내기 줄) · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py` · `tests/test_run_python.py`(새 시험) · `tests/test_check_d41_d42.py`(`CMD` 꼴) · `documents/OCD/000_OCD_ai_agent_skills.md`(`OC-0012` «어긋날 때») · `documents/SyRS/000_SyRS_ai_agent_skills/010_deploy.md`(새 요구) · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 한 행 — 작업 단계에서 더함) · `documents/SyRS/CHANGELOG.md`(신설 이력 — 작업 단계에서 더함) · `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`(선언 · 명령 꼴 절 · 새 설계 항목) · `documents/SDD/020_SDD_rule_monitoring.md`(진입점 `implements` 에 `SR-218` — 작업 단계에서 더함) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(설계 이력 — 작업 단계에서 더함) · `documents/Traceability.md`(§4.1 · §4.2 이행 선언 행 — 들이기 단계에서 옮겨 옴) · `documents/Guide/install.md`(필수 패키지 · PowerShell 버전 주의 절의 해석기 줄) · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_170.md`(새 Phase — 장부 발급) |
| **고칠 안만** | 없다 |
| **들이기 단계에서 고칠 공유 파일** | 대기열 `Q-1` · `Q-3` 닫기(2026-11-17 조정자 지시 · `documents/SyRS/000_SyRS_ai_agent_skills.md` [SyRS §4 미작성]<!--r467753448781--> 머리의 `Q-3` 한 문장 · 완료 항목) · `documents/Project_Task.md` · `documents/Tag.md` · `documents/documentation_system/Tag.md` · 생성물(Tag 사전 · Works 색인 · Phase 색인 · 완료 색인 — 사슬 집계와 «미정» 목록은 사슬 층에서 이행 선언과 함께 다시 지었다) · `documents/Integration_Test/Integration_Test.md`(시험 계획 칸 — 5 절 물음 5 가 «연다» 일 때) |
| **제공 · 필요** | 제공 — `hooks/run_python.sh`(hook 이 부르는 해석기 고르기) · 설계 항목 하나(해석기 고르기 규범). 필요 — `${CLAUDE_PLUGIN_ROOT}` · hook 핸들러의 `shell` 칸(Claude Code 공식 문서) · `check_docs.PLUGIN_PATH`(`검사 D41`) |
| **사슬 항목** | 운용 `OC-0012` «어긋날 때» 한 줄 · 새 요구 `SR-218` · 새 설계 항목 `DD-RM-85` · Phase `rule_monitoring.hooks` 170 (번호는 장부 발급 · 2026-11-17) |
| **판 올림 예측** | 안 올린다 — 규격 본문 · 검사 판정 · 서식이 그대로다. 검사기는 고치지 않는다(`검사 D41` 은 실행기 경로도 실물로 센다 — 시험 상수만 바뀐다). 5 절 물음 6 |
| **검사 무게** | 회귀 전체(hook · 변환기 · `검사 D41` 시험이 바뀐다) · 실기 둘(이 PC · Mac mini) |
| **진척** | [work_task.md](work_task.md)<!--r322175611696--> · 결과는 [walkthrough](walkthrough.md)<!--r263194487073--> |
| **성격** | 조율형([체계 §4.8.8]<!--r135776853986-->) — 계획 · 사슬 멈춤 · 실기는 이 `Works` 로 닫히고, 코드 몫은 계속 사는 `rule_monitoring/hooks` 에 Phase 로 선다(조율표는 Phase 를 열 때 7 절에 더한다). 사슬은 위층부터 탄다 — 사슬 문서마다 멈춘다 |
| **작성** | 2026-11-17 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 · 떼어 낸 작업 폴더 `aas-worker-20261117-8` · 바탕 `7b8c911c` — 원래 폴더는 `Q-462` 로 `038d18bc` 에 있다 · 작업 단계 첫 걸음에 합친다) |

> **이 계획서는 실행하지 않는다** — 계획서 커밋 뒤 멈춘다. 번호는 조정자 AI 세션이 장부로 준다.
> `hooks/hooks.json` 은 계획 단계에서 고치지 않는다 — 이 세션의 hook 이 깨질 수 있다.

---

## 1. 배경·목적

hook 선언 일곱 줄이 모두 `python "${CLAUDE_PLUGIN_ROOT}/…"` 꼴이다(2026-11-17 이 세션이 셌다 — SessionStart 1 · PreToolUse 1 · PostToolUse 1 · Stop 3 · SessionEnd 1).
`python` 이라는 이름이 없는 장치에서는 hook 이 하나도 돌지 않는다.
2026-10-28 공개 전 Mac 회차가 conda · 가상환경 없는 macOS 에서 «command not found» · exit 127 을 보았다(진척 [public_release](../public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6 · M5).
그때 사람은 «선언은 지금 고치지 않는다» 로 정했고, 설치 안내가 «가상환경을 켠 셸에서 claude 를 띄운다» 로 막고 있다(`Guide/install.md` 75 행 · 178 행).

**목적이 아직 유효한가** — 유효하다.

- 근거: Mac mini 에서도 이 저장소를 쓴다(사람의 말 «Mac mini에서도 ai_agent_skills을 사용함.»).
  그 장치가 지금 도는 것은 claude 를 VS Code 확장으로 띄워 conda base 를 물려받았기 때문이다 — 우회가 «띄우는 길» 에 달려 있다.
- 근거: Claude Code 는 hook 프로세스에 «부모 환경을 물려준다» 고만 적는다(공식 hooks 문서) — 터미널 · 데스크톱 앱 · VS Code 중 어느 길로 띄웠나에 따라 `PATH` 가 갈린다.
  macOS 의 GUI 앱은 셸 설정을 읽지 않아 `PATH` 가 짧다(일반 지식 · 이 묶음에서 재지 않았다).
- 확신도: 목적은 유효하다고 판단한다. 다만 «지금 막힌 사람» 은 없다 — 대기열의 트리거(«받는 사람이 막혔다고 알릴 때 · 두 번째 A 등급 릴리스») 는 차지 않았고, 사람이 2026-11-17 에 직접 열었다(«ai_agent_skills 의 Q-325 를 진행하고자 함.»).

**목적** — 꾸러미의 hook 이 `python` 이라는 이름 없이 `python3` 만 있는 장치에서도 돈다.
지금 도는 장치에서는 **지금 고르는 해석기를 바꾸지 않는다**(3 절 판정 1).
해석기를 하나도 못 찾으면 «조용히 안 돈다» 가 아니라 그 사실이 드러난다.

## 2. 이 세션이 잰 것 — 이 PC(Windows 11 · 2026-11-17)

**재는 법**: 이 세션의 Bash 도구(Git Bash)에서 이름마다 같은 탐침 파일을 돌렸다 — 표준 입력 10 바이트를 넘기고 실행 파일 · 판 · 받은 길이 · PyYAML 유무를 찍는다.
탐침은 scratchpad 의 파일이다(표준 입력으로 코드를 넘기지 않았다 — `hook H12`).

### 2.1 이름마다 무엇이 도나

| 이름 | 실제로 도는 해석기 | stdin | PyYAML |
|---|---|:-:|:-:|
| `python` | `C:\ProgramData\anaconda3\python.exe` 3.13.5 | 10 | 6.0.2 |
| `python3` | `…\Local\Python\pythoncore-3.14-64\python.exe` 3.14.6 | 10 | 없음 |
| `WindowsApps\python3.exe` | 위와 같다 | 10 | 없음 |
| `Python\bin\python3.exe` | 위와 같다 | 10 | 없음 |
| `py` | 위와 같다 | 10 | 없음 |

**조정자가 «스토어 바로가기» 로 본 `WindowsApps\python3.exe` 는 이 PC 에서 스토어 안내 껍데기가 아니다.**
- 근거: 그 파일은 `PythonSoftwareFoundation.PythonManager_26.4.240.0` 패키지의 실행 별칭이다(`ls -la` 로 링크 대상을 봤다) — Python Install Manager 가 깐 것이고 실제 해석기로 이어진다.
- 결과: 표준 입력을 먹지 않았다(10 바이트를 다 받았다).
- 확신도: 이 PC 에 대해서는 확인했다. Python 이 아예 없는 Windows 의 «스토어로 보내는 껍데기»(`Microsoft.DesktopAppInstaller` 쪽)는 이 PC 에 없어 재지 못했다 — 그쪽은 실행하면 안내만 내고 실패한다고 알려져 있다(미검증).

### 2.2 이름을 바꾸면 무엇이 바뀌나 — `python` → `python3`

- 결과: 해석기가 anaconda 3.13 에서 Python Install Manager 3.14 로 바뀌고, **PyYAML 이 빠진다.**
- 결과: hook 셋을 두 이름으로 돌려 봤다 — `doc_check_notice.py`(편집 payload) · `stdin_python_guard.py`(`ls`) · `session_handoff_notice.py`(startup) 모두 두 이름에서 exit 0 · 같은 출력이었다.
  - 근거: hook 이 끌어오는 `check_docs` 는 `yaml` 을 함수 안에서 늦게 부른다(`check_docs.py` 5157 행 — 배포 선언 축 하나).
- 확신도: 재지 않은 hook 넷(`session_close_notice.py` 두 모드 · `check_answer.py` · `surface_check_notice.py`)은 3.14 · PyYAML 없음에서 도는지 모른다 — 작업 단계 (1) 에서 잰다.

### 2.3 Claude Code 는 hook 명령을 무엇으로 돌리나 — 공식 문서

공식 문서(`code.claude.com/docs/en/hooks` · `plugins-reference` · `setup` · 2026-11-17 읽음 · 하위 에이전트가 읽고 요지를 냈다)가 적는 것.

| 물음 | 문서의 답 |
|---|---|
| 어느 셸 | macOS · Linux 는 `sh -c`. Windows 는 Git Bash, 없으면 PowerShell(cmd.exe 는 쓰지 않는다) |
| 고를 수 있나 | 핸들러마다 `shell` 칸(`"bash"` · `"powershell"`) · Git Bash 자리는 CLAUDE_CODE_GIT_BASH_PATH |
| 환경 | «부모 환경을 물려받는다» — 띄운 길에 따라 `PATH` 가 갈리는지는 문서에 없다 |
| OS 별 명령 칸 | **없다** — Codex 의 `commandWindows` 같은 칸이 없다 |
| `${CLAUDE_PLUGIN_ROOT}` | 셸 꼴에서는 «셸이 변수를 편다» 고만 적는다 — Claude Code 가 먼저 바꿔 넣는지는 문서에 없다(환경 변수로도 내보낸다) |

- 근거: 이 PC 의 세션 셸은 `SHELL=/bin/bash.exe` · CLAUDE_CODE_GIT_BASH_PATH 비어 있음 — Git Bash 를 스스로 찾았다.
- 확신도: «이 PC 의 hook 이 Git Bash 로 돈다» 는 문서와 이 정황으로 추정한다. hook 안에서 직접 재지는 않았다 — 선언을 고치지 않고는 잴 길이 없어 작업 단계 (1) 로 넘긴다.

### 2.4 조정자가 잰 것(Mac mini · 2026-11-17 · 옮겨 적음)

macOS 26.6.2 · arm64 · claude 를 VS Code 확장으로 띄워 conda(miniforge) base 를 물려받아 `python` = `python3` = 3.13.12 · hook 성공 72 건 · exit 127 0 건.
터미널에서 conda 없이 띄운 경우는 재지 않았다.

## 3. 판정 — 무엇을 어디서 고르나

### 3.1 판정 1 — 고르는 차례는 `python` → `python3` 다(조정자 초안의 반대)

조정자가 사람에게 보인 안은 «`python3` → `python` 차례» 였다.
이 계획서는 **`python` 을 먼저** 권한다.

- 근거: 2.2 — 이 PC 에서 `python3` 를 먼저 고르면 해석기와 꾸러미가 바뀐다. 지금 도는 장치를 움직일 까닭이 없다.
- 근거: 이 목적은 «`python` 이 없는 장치» 를 살리는 것이다 — 그 장치에서는 어느 차례든 `python3` 가 골린다.
- 결과: 지금 도는 장치(이 PC · conda 를 물려받은 Mac)에서는 바뀌는 것이 없다.
- 확신도: Mac 에서 `python` 이 있는데 그것이 Python 2 인 장치는 macOS 12.3 뒤로는 없다고 알고 있다(미검증) — 실행기가 판을 한 번 확인하면 막힌다(3.2).

### 3.2 판정 2 — «있다» 가 아니라 «돈다» 로 고른다

이름이 `PATH` 에 «있다» 는 것만으로 고르면 껍데기에 걸린다.

| 장치 | 껍데기 | 어떻게 되나(미검증 — 알려진 동작) |
|---|---|---|
| Python 없는 Windows | `WindowsApps\python.exe` · `python3.exe`(스토어 안내) | 안내를 내고 실패한다 |
| 명령줄 도구 없는 macOS | `/usr/bin/python3` | 설치 창을 띄우고 실패한다 |

- 대응: 실행기가 후보마다 `<이름> -c "import sys; sys.exit(sys.version_info < (3, 9))"` 를 한 번 돌려 통과한 것을 고른다(판 하한은 설치 안내 «필수 패키지» 표의 3.9).
- 결과: 그 확인은 표준 입력을 쓰지 않는다 — hook 의 payload(표준 입력)는 고른 해석기가 그대로 받는다.
- 확신도: 확인 한 번의 비용을 재지 않았다 — hook 일곱이 매번 해석기를 한 번 더 띄운다. 작업 단계 (1) 에서 잰다(2 절의 탐침으로 30~80ms 정도로 짐작한다 · 추정).

### 3.3 판정 3 — Claude 선언은 «작은 실행기 파일» 로 한다

| 길 | 무엇 | 대가 |
|---|---|---|
| (가) 셸 한 줄 | `command` 에 `command -v python >/dev/null && exec python … \|\| exec python3 …` | 일곱 줄에 같은 것을 일곱 번 쓴다 · 변환기 둘이 따옴표를 지우고 문자열을 바꾸므로(`Convert-Command`) 한 줄이 그 변환을 견뎌야 한다 · 판 확인을 넣으면 줄이 길어진다 |
| **(나) 실행기 파일**(권함) | `command` 를 `sh "${CLAUDE_PLUGIN_ROOT}/hooks/run_python.sh" "${CLAUDE_PLUGIN_ROOT}/hooks/x.py" …` 로 · 고르기는 그 파일 하나가 한다 | 파일 하나가 는다 · `검사 D41` 이 실행기 경로도 실물로 센다(있으니 통과) |
| (다) exec 꼴(`args`) | 셸 없이 바로 띄운다 | 이름 문제를 그대로 둔다 — 고르는 자리가 없다 |

- 근거: Claude 선언은 git 으로 모든 장치가 함께 쓰므로(꾸러미는 저장소 폴더를 그대로 읽는다) 장치마다 다른 값을 박을 수 없다 — **실행할 때** 골라야 한다.
- 근거: 고르는 규범(3.1 · 3.2)을 한 자리에 둬야 시험할 수 있다 — (가) 는 그 규범이 일곱 줄 · 변환기 둘에 흩어진다.
- 조건: Windows 에서 Git Bash 가 없으면 Claude Code 는 PowerShell 로 돌린다 — 그때 `sh` 가 없다.
  핸들러에 `"shell": "bash"` 를 박을지는 5 절 물음 3.
- 확신도: (나) 를 권한다. Git Bash 없는 Windows 에서 지금 선언이 도는지부터 모른다 — 작업 단계 (1) 에서 잰다.

### 3.4 판정 4 — Codex · Antigravity 는 «배포할 때» 고른다

변환기 둘은 **그 장치에서** 배포기가 돌 때 생성물을 만든다(`~/.codex/hooks.json` 등 · 설계 [DD-RM-44]<!--r836101048345-->).
그래서 실행할 때가 아니라 **배포할 때** 그 장치의 해석기 이름을 골라 박을 수 있다.

| harness | 지금 | 바꿀 것 |
|---|---|---|
| Codex | `command`(POSIX) · `commandWindows`(`cmd.exe /c`) 두 칸 · 둘 다 `python <경로>` | `command` 칸의 이름을 배포 장치에서 3.1 · 3.2 차례로 고른다 · `commandWindows` 는 그대로 `python` |
| Antigravity | 명령 하나(harness 가 `cmd /c` 로 감싼다 — Windows 실측) · 꺼내기 줄도 `'python ' + $drain` | 같은 고르기 함수로 이름을 박는다 · Mac 에서 Antigravity 를 쓰는지는 모른다(5 절 물음 4) |

- 근거: Codex 는 POSIX 칸이 이미 따로 있다 — 거기만 바꾸면 Windows 칸은 그대로다.
- 대응: 변환기가 Claude 선언의 실행기 꼴(3.3)을 만나면 실행기를 벗기고 `<고른 이름> <스크립트>` 로 옮긴다 — 생성물에 `sh` 를 남기지 않는다(Windows 의 `cmd.exe` 에 `sh` 가 없다).
- 결과: 배포한 뒤 해석기를 지우거나 바꾸면 생성물이 낡는다 — 다시 배포하면 맞는다. 이것을 «알릴지» 는 정하지 않는다(설계의 «미정» 후보).
- 확신도: 배포 장치에서 고르는 것이 맞다고 판단한다 — 다만 `install.ps1` 을 Mac 에서 돌리는 것은 pwsh 이고, pwsh 의 `PATH` 가 Codex 가 hook 을 띄울 때의 `PATH` 와 같다는 보장은 없다(추정 · Mac 에서 볼 것).

### 3.5 판정 5 — 해석기를 못 찾으면 «드러난다»

실행기가 후보를 다 떨어뜨리면 stderr 에 한 줄(무엇을 찾았고 왜 떨어졌나)을 내고 **exit 0** 으로 끝난다.

- 근거: exit 2 는 이벤트마다 뜻이 다르다(`hooks.json` `$comment` — PreToolUse 는 도구를 막고 Stop 은 턴을 못 끝내게 한다). 해석기가 없어서 도구를 막거나 턴을 붙잡으면 세션이 못 쓰게 된다.
- 근거: 지금의 «command not found» 는 exit 127 이고 Claude Code 는 0 · 2 밖의 코드를 «막지 않는 오류» 로 다룬다(공식 문서 · 일반 지식). 결과가 같다면 «무엇이 없나» 를 말하는 쪽이 낫다.
- 확신도: «드러나는가» 는 Claude Code 가 exit 0 의 stderr 를 어디에 보이나에 달려 있다 — 화면에 안 보일 수 있다(미검증). 세션 시작 hook(`H1`) 하나만 stdout 으로 내면 세션 맥락에 닿는다 — 작업 단계 (1) 에서 재고 설계에 적는다.

## 4. 실행 방안 — 작업 단계의 차례

조정자가 사람에게 보인 일곱 걸음을 위 판정으로 다듬었다.

| # | 걸음 | 무엇 | 멈춤 |
|:-:|---|---|---|
| 1 | **재기** | (가) 이 PC 의 hook 이 어느 셸로 도나 — 선언을 고치지 않고 재는 길이 없어 Phase 첫 커밋에서 실행기에 «한 번만 찍기» 를 넣어 잰다 (나) 2.2 에서 못 잰 hook 넷을 3.14 · PyYAML 없음으로 (다) 판 확인 한 번의 비용 (라) exit 0 stderr 가 어디 보이나 (마) Mac 쪽은 6.4 의 M0 ~ M3 | — |
| 2 | **운용 · 요구** | `OC-0012` «어긋날 때» 한 줄(새 장치에서 hook 이 부르는 이름이 없으면 hook 이 소리 없이 안 돈다) · 새 요구 하나(5 절 물음 1) | 멈춤 1 |
| 3 | **설계** | [SDD_RM §18.5.2]<!--r109758860175--> 에 새 설계 항목 — 고르는 차례 · «돈다» 로 고르기 · Claude 는 실행할 때 · Codex · Antigravity 는 배포할 때 · 못 찾으면 드러남 · 「미정」(배포 뒤 낡음) | 멈춤 2 · 그 앞에 멈춤 M-가(6.3) |
| 4 | **실행기 · Claude 선언** | 시험 먼저(`tests/test_run_python.py` — 가짜 `python` · `python3` · 껍데기 · 판 미달을 `PATH` 로 꾸민다) → `hooks/run_python.sh` → `hooks.json` 일곱 줄 · `$comment` · `tests/test_check_d41_d42.py` 상수 | — |
| 5 | **변환기 둘** | 고르기 함수 하나를 두 handler 가 함께 쓴다(작업 원칙 WP-3.7) · Codex `command` 칸 · Antigravity 명령과 꺼내기 줄 · 각 변환 시험 | — |
| 6 | **설치 안내** | `Guide/install.md` «필수 패키지» 의 macOS 설치 예(71 · 72 · 75 행)와 [install §1.3]<!--r255062187652--> 의 표(178 행)를 «가상환경은 선택» 으로 — 해석기 고르기가 무엇을 하는지 한 줄 · 우회는 «PyYAML · pytest 를 깔 자리» 로만 남긴다 | — |
| 7 | **실기** | 이 PC — 세션을 새로 열어 hook 일곱이 다 도는지(hook 기록 · `H1` 출력) · Mac mini — 6.4 의 M4 ~ M6 | 멈춤 M-나(6.3) |
| 8 | **마감** | 판 판정 · `sync_all` 판정(변환기를 고치므로 «필요» 예상 — `~/.codex/hooks.json` 을 다시 만든다 · 사람의 재승인이 필요하다 [DD-RM-44]<!--r836101048345-->) · walkthrough · 완료 이력 | — |

**`hooks.json` 을 고치는 커밋은 이 세션 · 다른 세션의 hook 을 즉시 바꾼다** — 꾸러미가 저장소 폴더를 그대로 읽기 때문이다.
- 대응: 4 걸음은 시험이 다 통과한 뒤 한 커밋으로 넣고, 넣은 직후 같은 세션에서 hook 하나(편집 한 번)가 도는지 본다.
- 조건: 떼어 낸 작업 폴더의 꾸러미가 원래 폴더를 읽는지 이 폴더를 읽는지는 확인하지 않았다 — 들이기 전에 깨지면 원래 폴더의 세션 모두가 깨진다(확신도: 미검증 · 5 절 물음 7).

## 5. 물음 — 권고와 함께

| # | 물음 | 권고 | 왜 |
|:-:|---|---|---|
| 1 | **요구를 신설하나** — 지금 «지원 장치» 를 약속하는 요구가 없다(사슬 판정 7 절) | 신설한다 — «꾸러미의 hook 은 그 장치의 python 이 `python3` 이라는 이름뿐이어도 돌고, 하나도 못 찾으면 그 사실이 세션에 드러난다» | [SR-05]<!--r936106556288-->(새 장치에서 재현)는 배포 산출물의 결손만 잰다 · [SR-139]<!--r473781334833-->(공개본 설치)는 «검사와 시험이 돈다» 이지 hook 이 아니다 — 넓히지 않고 신설한다([doc-syrs §4.4]<!--r547809374974-->) |
| 2 | 실행기 이름과 언어 | `hooks/run_python.sh`(POSIX sh) | Mac · Linux 의 `sh -c` 와 Windows 의 Git Bash 가 함께 읽는다 · python 으로 쓸 수 없다(고르기 전이다) |
| 3 | Windows 에 Git Bash 가 없을 때 | 핸들러에 `"shell": "bash"` 를 박지 않는다 · 지금처럼 «Git Bash 가 있다» 를 설치 전제로 적는다 | 지금 선언도 PowerShell 에서 도는지 모른다(`${…}` 는 PowerShell 에서 다른 뜻) — 새 약속을 만들지 않는다. 1 걸음 (가) 결과로 다시 본다 |
| 4 | Antigravity 를 Mac 에서 쓰나 | 모르면 같은 고르기를 넣는다(비용이 같다) | 변환기는 장치를 가리지 않는다 |
| 5 | 시험 계획(`Integration_Test`)을 여나 | 열지 않는다 | 실행기 시험은 단위 시험으로 선다 · 되풀이 실기는 이 묶음의 실기 한 번이다. 사람이 «되풀이» 로 보면 연다 |
| 6 | 판을 올리나 | 올리지 않는다 | 규격 본문 · 검사 판정 · 서식이 그대로다 — 마감에서 다시 판정한다 |
| 7 | `hooks.json` 커밋을 언제 넣나 | 4 걸음 끝 한 커밋 · 들이기 전에 이 폴더 세션에서 한 번 본다 · 꾸러미가 원래 폴더를 읽으면 «들이기 = 모든 세션에 반영» 이라 들이기 직후 조정자 세션에서도 한 번 본다 | 깨지면 모든 세션의 hook 이 멈춘다 |

## 6. Mac mini — 그쪽 Claude 세션과 함께 일해야 하나 · 볼 것

사람의 말(2026-11-17 · 조정자 전달): «Q-325 관련 Mac mini 의 claude session과 같이 작업해야 하는지도 같이 검토해줄 것.»
작업자는 Mac 에 직접 보내지 않는다(지시서 금지선) — 나르는 것은 조정자다. 2026-11-17 지금 그 세션(Remote Control «Release history»)의 주소가 끊겨 있다(조정자 알림).

### 6.1 판정 — 단계마다 Mac 세션이 필요한가

**결론: 필요하다 — 다만 «쓰는» 일은 하나도 맡기지 않는다.** 재기와 실기 두 자리에서 Mac 세션 없이는 이 묶음의 목적(우회 없는 Mac 에서 hook 이 돈다)을 확인할 길이 없다.

| 단계 | 필요한가 | 무엇을 | 없으면 확인되지 않은 채 남는 것 |
|---|:-:|---|---|
| 재기(작업 단계 전) | **필요** | 읽기 · 재기 — 6.3 의 M0 ~ M3 | (가) 증상 자체 — 2026-10-28 뒤로 다시 잰 적이 없다 · (나) 우회 없는 셸에서 `python3` 가 무엇인가 · (다) hook 이 도는 셸 |
| 운용 · 요구 | 필요 없다 | — | 없다 — 요구 문장은 장치를 가리지 않는다 |
| 설계 | **결과만 필요** | 재기 결과를 설계 승인 전에 받는다(6.3 멈춤 M-가) | 고르는 차례(판정 1) · 껍데기(판정 2)가 Mac 에서 맞는지 — 설계가 추정 위에 선다 |
| 코드 | 필요 없다 | — | macOS `/bin/sh`(bash 3.2 의 POSIX 꼴로 알려져 있다 · 미검증)와 Git Bash 의 차이 — 실행기 시험은 Windows 에서만 돈다. 들인 뒤 M6 이 메운다 |
| 실기(들인 뒤) | **필요** | `git pull` · 꾸러미 다시 읽기(`/reload-plugins` 또는 새 세션 — slash 명령은 사람만) · M4 ~ M6 | 목적 그 자체 — 고친 판이 Mac 의 기본 `python3` 로 도는지 |

**(가) 증상은 모델을 부르지 않고 재현할 수 있다** — hook 명령 문자열을 Claude Code 가 하듯 `sh -c` 로, conda 가 없는 짧은 `PATH` 로 돌린다.
- 근거: 공식 문서가 «POSIX 는 `sh -c` · 부모 환경을 물려받는다» 고 적는다(2.3) — 같은 꼴로 돌리면 hook 이 볼 것을 본다.
- 결과: Mac 세션은 저장소에 아무것도 쓰지 않고 127 을 확인한다(`stdin_python_guard.py` 는 읽기만 하는 hook 이다 — 이 PC 에서 2.2 로 돌렸다).
- 확신도: 재현이 «실제 세션의 hook» 과 같다는 것은 추정이다 — 실제 세션은 M4 가 잰다.

**(다) 셸은 2026-10-28 의 오류 문구로 가릴 수 있다** — «command not found» 의 앞머리가 `sh:` 인지 `zsh:` 인지가 셸을 말한다.
- 대응: Mac 세션이 그때 세션 기록에서 그 줄을 찾는다(M0). 없으면 M0 의 재현 줄이 문서 기준(`sh`)으로 대신한다.
- 확신도: 그 기록이 Mac 에 남아 있는지 모른다.

### 6.2 일하는 꼴 — 권고 먼저

| 안 | 무엇 | 걸리는 것 |
|---|---|---|
| **(1) 권고** — 조정자가 지시서를 나르고 Mac 세션은 읽기 · 재기 · 실기만 | 저장소 쓰기는 Windows 쪽 작업자가 떼어 낸 폴더에서만 한다 · Mac 은 들인 뒤 `pull` 만 | Remote Control 은 읽음 확인이 없다 — 조정자가 결과의 «내용» 으로 받았음을 확인한다 · 지금 끊겨 있다 · slash 명령(`/reload-plugins`)은 사람만 · Mac 사본은 원래 폴더라 `pull` 밖의 쓰기는 하지 않는다 — 작업 원칙 [WP-32]<!--r681156734430--> 는 «한 저장공간에 두 세션» 이고 Mac 저장공간에는 그 세션 하나뿐이라 쓰지 않는 한 걸리지 않는다 |
| (2) Mac 세션이 별도 가지에서 직접 고친다 | Mac 에서 실행기를 쓰고 시험한다 | **기각** — Mac 사본은 원래 폴더라 쓰면 안 되고, 떼어 낸 폴더를 Mac 에 새로 세워야 한다 · 같은 파일(`hooks/` · 변환기)을 두 작업자가 쓴다 · 번호 장부는 이 PC 의 원래 폴더에 있다 |
| (3) Mac 세션 없이 사람이 Mac 에서 명령 몇 개 | 6.3 의 명령을 사람이 터미널에 붙여 넣고 결과를 조정자 창에 옮긴다 | 사람의 손 · 옮겨 적기 오류 · (다) 의 세션 기록 찾기는 사람에게 무겁다. **(1) 이 끊겨 있는 동안의 대안**으로 둔다 — M4 의 «conda 없는 터미널에서 claude 띄우기» 는 어느 안이든 사람이 한다 |

- 근거: 이 묶음의 쓰기는 모두 `hooks/` · 변환기 · 문서라 장치를 가리지 않는다 — Mac 에서만 할 수 있는 «쓰기» 가 없다.
- 확신도: (1) 을 권한다. 끊긴 주소가 언제 이어질지 모르므로, 재기(M0 ~ M3)가 오래 막히면 조정자가 (3) 으로 바꿀지 정한다.

### 6.3 멈출 자리 — Mac 결과를 기다리는 곳

| 이름 | 어디서 | 무엇을 기다리나 | 못 받으면 |
|---|---|---|---|
| 멈춤 M-가 | 설계 멈춤(4 절 3 걸음)의 승인 전 | M0 ~ M3 결과 | 조정자가 정한다 — 기다리거나, 설계에 Mac 쪽을 «미정» 으로 적고 간다 |
| 멈춤 M-나 | 들인 뒤 · 마감(4 절 8 걸음) 전 | M4 ~ M6 결과 | 묶음을 닫지 않는다 — 목적이 확인되지 않았다 |

운용 · 요구(멈춤 1)와 코드는 Mac 결과를 기다리지 않는다.

### 6.4 Mac 에서 볼 것 — 조정자가 그쪽 세션에 청한다

모두 읽기 · 재기다. 저장소에 쓰는 것은 M4 앞의 `git pull` 하나다.

| # | 언제 | 무엇 | 왜 |
|:-:|---|---|---|
| M0 | 지금(작업 단계 전) | (가) 재현 — `env -i HOME="$HOME" PATH=/usr/bin:/bin:/usr/sbin:/sbin sh -c 'python "<저장소>/hooks/stdin_python_guard.py"' </dev/null; echo "exit=$?"` 와 같은 줄을 `python3` 로 · (다) 2026-10-28 세션 기록에서 «command not found» 줄의 앞머리(`sh:` · `zsh:`) | 증상과 셸 — 2026-10-28 뒤로 다시 잰 적이 없다 |
| M1 | 지금 | conda 를 끈 터미널(`conda deactivate` 를 base 까지)에서 `type -a python python3` · 각 `--version` · `/usr/bin/python3 --version` 이 설치 창 없이 도나 · `xcode-select -p` · Homebrew `python3` 가 있나(`brew --prefix python3` 가 있으면) | (나) 시스템 · Homebrew · miniforge 중 무엇이 먼저인가 |
| M2 | 지금 | Claude 를 띄우는 길(터미널 · VS Code · 데스크톱 앱) 중 무엇을 쓰나 · 쓰는 길마다 그 세션의 `echo $PATH` | GUI 앱의 짧은 `PATH` 에서 `python3` 가 `/usr/bin/python3` 로 떨어지는지 |
| M3 | 지금 | `pwsh -c '(Get-Command python3).Source'` · Mac 에서 Codex · Antigravity 를 쓰나 | 3.4 — 배포할 때 고른 이름이 hook 을 띄울 때도 맞나 |
| M4 | 들인 뒤 | `git pull` → 사람이 conda 없는 터미널에서 claude 를 띄운다(꾸러미를 다시 읽는다) → hook 이 도나(편집 한 번 · 턴 한 번 · 세션 시작 출력) · exit 127 이 0 건인가 · M0 재현 줄을 실행기 꼴로 | 이 묶음의 목적 그 자체 |
| M5 | 들인 뒤 | VS Code 확장으로 띄운 지금 길이 그대로인가(고른 해석기가 conda 3.13 인가) | 판정 1 — 도는 장치를 바꾸지 않았나 |
| M6 | 들인 뒤 | 실행기 시험만 Mac 에서 — `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -p no:cacheprovider tests/test_run_python.py -q`(캐시를 쓰지 않는다) | macOS `/bin/sh` 와 Git Bash 의 차이 |
**Antigravity 실기는 대기열 `Q-457`(Antigravity hook 시간 상한이 평면 이벤트에도 듣는가)의 재기와 같은 회차로 묶을 수 있다** — 사람의 결정(2026-11-17 · 조정자 전달) «권고 1 : Q-325 들인 뒤 Q-457 를 진행 한다.» · 이 묶음 범위는 바꾸지 않는다.

## 7. 사슬 판정

[doc-work §1.3]<!--r194771593753--> 판정 — 이 묶음이 끝나면 시스템이 «하는 일» 이 달라진다(hook 이 도는 장치가 넓어진다).

| 층 | 여나 | 무엇 |
|---|:-:|---|
| `OCD` | 연다 | [OC-0012]<!--r673771277108-->(새 장치에 작업공간을 세운다)에 «어긋날 때» 한 줄 — 새 운용은 없다 |
| `SyRS` | 연다 | 새 요구 하나(5 절 물음 1). 지원 장치를 약속하는 요구가 지금 없다 — `SyRS` 전체에 macOS · 플랫폼 낱말이 없다(2026-11-17 grep) |
| `SDD` | 연다 | [SDD_RM §18.5.2]<!--r109758860175-->(선언 · 명령 꼴)에 새 설계 항목 하나 — hook 설계(020)의 «harness 이식» 절이 명령 꼴의 정본이다 |
| `Implementation` | 연다 | `rule_monitoring/hooks` 새 Phase(번호는 장부) |
| `Integration_Test` | 열지 않는다(물음 5) | — |
| 운용 안내 | 고친다 | `Guide/install.md` — 사슬 밖 |

**필요 번호**(조정자가 장부로 준다): 요구 `SR` 하나 · 설계 항목 `DD-RM` 하나 · `rule_monitoring/hooks` Phase 하나. 운용 `OC` 는 새 번호가 없다.

## 8. 결과

hook 일곱이 실행기를 거쳐 장치에서 python 을 고른다 — 사슬은 운용 [OC-0012]<!--r673771277108--> 한 줄 · 요구 [SR-218]<!--r449119878828--> · 설계 [DD-RM-85]<!--r679743071955--> · 코드는 [Phase 170](../../Implementation/rule_monitoring/hooks/feature_task/phase_170.md)<!--r344951244075--> 이다.
들인 SHA 와 걸음은 [진척](work_task.md)<!--r322175611696--> 이, 계획대로 되지 않은 것과 남은 빈틈 · 잰 것 · 판 판정은 [결과 보고](walkthrough.md)<!--r263194487073--> 가 갖는다.
판은 올리지 않았다 — 네 갈래 모두 아니오.

## 변경이력

- **2026-11-17 (7차)** — «결과» 절을 채우고 닫았다(Claude Opus 5.5).

- **2026-11-17 (6차)** — 머리글 «변경 대상» 에 `SyRS` 진입점(§4 의 `Q-3` 한 문장) · 지도 색인(생성물)을 더했다 — 장부의 계획 밖 감시가 «변경 대상» 칸만 읽는다(Claude Opus 5.5).

- **2026-11-17 (5차)** — 머리글 «변경 대상» 에 코드 걸음의 계획 밖 셋 — 두 변환기의 공용 고르기 파일 · Codex 변환기 README · Feature 계획서 `implements` (조정자에게 알림)(Claude Opus 5.5).

- **2026-11-17 (4차)** — 머리글 «변경 대상» 에 설계 진입점(`implements`) · 설계 이력 · `Traceability.md`(이행 선언 — 들이기 단계에서 옮겨 옴)를 더했다 — 이행 선언 행이 없으면 `검사 D10` · `D33` · `D68` 이 울어 설계 층에서 함께 고쳤다(계획 밖 — 조정자에게 알림)(Claude Opus 5.5).

- **2026-11-17 (3차)** — 머리글 «변경 대상» 에 `SyRS` 원천 표(`070_sources.md`) · `SyRS/CHANGELOG.md` 를 더하고 Phase 파일 이름을 `phase_170.md` 로 · «사슬 항목» 에 장부 번호 `SR-218` · `DD-RM-85` · Phase 170 — 요구를 쓰며 원천 표 · 이력 두 파일이 계획에 빠져 있던 것을 찾았다(계획 밖 — 조정자에게 알림)(Claude Opus 5.5).

- **2026-11-17 (2차)** — 6 절을 «Mac mini — 그쪽 Claude 세션과 함께 일해야 하나 · 볼 것» 으로 넓혔다 — 단계별 판정 · 일하는 꼴 셋(권고: 조정자가 나르고 Mac 은 읽기 · 재기 · 실기만) · 멈춤 M-가 · M-나 · 볼 것 M0 · M6 추가 · 4 절 멈춤 칸 · 바탕 표기(조정자 덧붙임 지시 · 사람의 말 «Q-325 관련 Mac mini 의 claude session과 같이 작업해야 하는지도 같이 검토해줄 것.»)(Claude Opus 5.5).

- **2026-11-17** — 최초 작성 — 이 PC 실측 · 공식 문서 · 판정 다섯 · 실행 방안 여덟 걸음 · 물음 일곱 · Mac 에서 볼 것 다섯 · 사슬 판정(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 해석기(interpreter) | python 코드를 실제로 돌리는 실행 파일 — 같은 `python3` 이름이 장치마다 다른 것을 가리킨다 |
| 실행 별칭(App Execution Alias) | Windows 의 `WindowsApps` 폴더에 놓이는 바로가기 실행 파일 — 스토어 안내 껍데기일 수도, 실제 Python 으로 이어질 수도 있다 |
| 껍데기 | 이름은 있지만 실행하면 설치 안내만 내고 실패하는 파일 |
| 실행기 | hook 이 python 을 바로 부르지 않고 먼저 부르는 작은 셸 파일 — 해석기를 골라 넘긴다 |
| exec 꼴 | 셸을 거치지 않고 프로그램을 바로 띄우는 hook 선언 꼴(`args`) |
| PyYAML | YAML 파일을 읽는 python 꾸러미 — 이 저장소의 검사기 일부가 쓴다 |
| 조율형 | 한 일이 `Works` 와 Feature Phase 두 자리에 걸친 작업 |
