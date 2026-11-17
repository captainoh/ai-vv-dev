---
type: work_plan
updated: 2026-11-17
status: draft
---

# hook 이 `python3` 만 있는 장치에서도 돌게 한다(`Q-325`) — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-325` |
| **변경 대상** | `hooks/hooks.json`(명령 일곱 줄 · `$comment`) · `hooks/run_python.sh`(새 실행기 — 이름은 5 절 물음 2) · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1`(`Convert-Command` · 꺼내기 줄) · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py` · `tests/test_run_python.py`(새 시험) · `tests/test_check_d41_d42.py`(`CMD` 꼴) · `documents/OCD/000_OCD_ai_agent_skills.md`(`OC-0012` «어긋날 때») · `documents/SyRS/000_SyRS_ai_agent_skills/010_deploy.md`(새 요구) · `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`(선언 · 명령 꼴 절 · 새 설계 항목) · `documents/Guide/install.md`(필수 패키지 · PowerShell 버전 주의 절의 해석기 줄) · `documents/Implementation/rule_monitoring/hooks/feature_task/phase_NN.md`(새 Phase — 번호는 장부) |
| **고칠 안만** | 없다 |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md` · `documents/Tag.md` · `documents/documentation_system/Tag.md` · 생성물(사슬 집계 · Phase 색인 · 완료 색인) · `documents/Integration_Test/Integration_Test.md`(시험 계획 칸 — 5 절 물음 5 가 «연다» 일 때) |
| **제공 · 필요** | 제공 — `hooks/run_python.sh`(hook 이 부르는 해석기 고르기) · 설계 항목 하나(해석기 고르기 규범). 필요 — `${CLAUDE_PLUGIN_ROOT}` · hook 핸들러의 `shell` 칸(Claude Code 공식 문서) · `check_docs.PLUGIN_PATH`(`검사 D41`) |
| **사슬 항목** | 운용 `OC-0012` «어긋날 때» 한 줄 · 새 요구 하나(`SR` — 번호는 장부) · 새 설계 항목 하나(`DD-RM` — 번호는 장부) |
| **판 올림 예측** | 안 올린다 — 규격 본문 · 검사 판정 · 서식이 그대로다. 검사기는 고치지 않는다(`검사 D41` 은 실행기 경로도 실물로 센다 — 시험 상수만 바뀐다). 5 절 물음 6 |
| **검사 무게** | 회귀 전체(hook · 변환기 · `검사 D41` 시험이 바뀐다) · 실기 둘(이 PC · Mac mini) |
| **진척** | [work_task.md](work_task.md) · 결과는 [walkthrough](walkthrough.md) |
| **성격** | 조율형([체계 §4.8.8]<!--r135776853986-->) — 계획 · 사슬 멈춤 · 실기는 이 `Works` 로 닫히고, 코드 몫은 계속 사는 `rule_monitoring/hooks` 에 Phase 로 선다(조율표는 Phase 를 열 때 7 절에 더한다). 사슬은 위층부터 탄다 — 사슬 문서마다 멈춘다 |
| **작성** | 2026-11-17 · Claude Opus 5.5(`ai_agent_skills` 작업자 AI 세션 · 떼어 낸 작업 폴더 `aas-worker-20261117-8` · 바탕 `7b8c911c`) |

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
| 1 | **재기** | (가) 이 PC 의 hook 이 어느 셸로 도나 — 선언을 고치지 않고 재는 길이 없어 Phase 첫 커밋에서 실행기에 «한 번만 찍기» 를 넣어 잰다 (나) 2.2 에서 못 잰 hook 넷을 3.14 · PyYAML 없음으로 (다) 판 확인 한 번의 비용 (라) exit 0 stderr 가 어디 보이나 (마) Mac 쪽은 6 절 | — |
| 2 | **운용 · 요구** | `OC-0012` «어긋날 때» 한 줄(새 장치에서 hook 이 부르는 이름이 없으면 hook 이 소리 없이 안 돈다) · 새 요구 하나(5 절 물음 1) | 멈춤 1 |
| 3 | **설계** | [SDD_RM §18.5.2]<!--r109758860175--> 에 새 설계 항목 — 고르는 차례 · «돈다» 로 고르기 · Claude 는 실행할 때 · Codex · Antigravity 는 배포할 때 · 못 찾으면 드러남 · 「미정」(배포 뒤 낡음) | 멈춤 2 |
| 4 | **실행기 · Claude 선언** | 시험 먼저(`tests/test_run_python.py` — 가짜 `python` · `python3` · 껍데기 · 판 미달을 `PATH` 로 꾸민다) → `hooks/run_python.sh` → `hooks.json` 일곱 줄 · `$comment` · `tests/test_check_d41_d42.py` 상수 | — |
| 5 | **변환기 둘** | 고르기 함수 하나를 두 handler 가 함께 쓴다(작업 원칙 WP-3.7) · Codex `command` 칸 · Antigravity 명령과 꺼내기 줄 · 각 변환 시험 | — |
| 6 | **설치 안내** | `Guide/install.md` «필수 패키지» 의 macOS 설치 예(71 · 72 · 75 행)와 [install §1.3]<!--r255062187652--> 의 표(178 행)를 «가상환경은 선택» 으로 — 해석기 고르기가 무엇을 하는지 한 줄 · 우회는 «PyYAML · pytest 를 깔 자리» 로만 남긴다 | — |
| 7 | **실기** | 이 PC — 세션을 새로 열어 hook 일곱이 다 도는지(hook 기록 · `H1` 출력) · Mac mini — 6 절 | — |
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

## 6. Mac 에서 볼 것 — 조정자 AI 세션이 그쪽 세션에 청한다

작업자는 Mac 에 직접 보내지 않는다(지시서 금지선). 조정자가 그쪽 Claude 세션(Remote Control «Release history»)에 청할 것.

| # | 언제 | 무엇 | 왜 |
|:-:|---|---|---|
| M1 | 지금(작업 단계 전) | 터미널에서 conda 를 끈 채(`conda deactivate` 를 base 까지) `command -v python python3` · 각 `--version` · `/usr/bin/python3 --version` 이 설치 창 없이 도나 · `xcode-select -p` | 우회 없는 장치의 출발점 |
| M2 | 지금 | Claude 를 띄우는 길 셋(터미널 · VS Code · 데스크톱 앱)마다 hook 이 보는 `PATH` — 쓰지 않고 잴 수 없으면 «어느 길로 쓰나» 만 | GUI 앱의 짧은 `PATH` 에서 `python3` 가 `/usr/bin/python3` 로 떨어지는지 |
| M3 | 지금 | `pwsh -c '(Get-Command python3).Source'` 와 Codex 를 쓰나 · Antigravity 를 쓰나 | 3.4 — 배포할 때 고른 이름이 hook 을 띄울 때도 맞나 |
| M4 | 들인 뒤 | conda 없는 터미널에서 claude 를 띄워 hook 이 도나(편집 한 번 · 턴 한 번 · 세션 시작 출력) · exit 127 이 0 건인가 | 이 묶음의 목적 그 자체 |
| M5 | 들인 뒤 | VS Code 확장으로 띄운 지금 길이 그대로인가(고른 해석기가 conda 3.13 인가) | 3.1 — 도는 장치를 바꾸지 않았나 |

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

(작업 단계에서 채운다)

## 변경이력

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
