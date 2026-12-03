---
type: guide
updated: 2026-12-03
status: reviewed
tag: t701349874799
source: [install/install.ps1, install/bootstrap_profile.ps1, manifest.yaml, local.config.example.yaml]
---

# 설치 — 사전 준비부터 새 장치 부트스트랩까지

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"새 장치에서 어떻게 설치하나"* |
| **답하지 않는 것** | **왜 그렇게 하는가** — `SyRS`·`Decisions` 가 정본이다([체계 §4.9]<!--r467818249513-->) |
| **다음 문서** | 설치 후 확인은 [verify.md](verify.md)<!--r285635143294--> · 일상 운용은 [workflow.md](workflow.md)<!--r812776368279--> |

> **처음 이 저장소를 받았다면** 이 문서를 **위에서 아래로** 한 번 따라가면 된다.
> 각 단계는 **`-DryRun` 을 먼저** 돌려 계획을 보고 실행하기를 권한다.

---

## Quick Start (English)

This guide is written in Korean; this section is the short path. The numbered sections below are the canonical steps.

1. **Prerequisites** — Git, PowerShell 7+ with the `powershell-yaml` module, Python 3.9+ with PyYAML and pytest, and at least one AI CLI (Claude Code, Codex or Antigravity). Details: [install §1]<!--r614660224842-->.
2. **Deploy skills, agents and commands** — clone, copy `local.config.example.yaml` to `local.config.yaml` once, then run `pwsh install/install.ps1 -DryRun`, then without `-DryRun`, then `-Validate`. Messages are in English by default; add `-Language ko` for Korean. Details: [install §2]<!--r823653478601-->.
3. **Claude Code plugin** — `/plugin marketplace add <repo path>`, then `/plugin install ai-vv-dev` (this order). Details: [install §3]<!--r927160511843-->.
4. **Check** — follow the English Quick Start of [verify.md](verify.md)<!--r285635143294-->.

**Claude only, no clone** — `/plugin marketplace add captainoh/ai-vv-dev`, then `/plugin install ai-vv-dev`, then `python -m pip install pyyaml`; open a session in your project and ask to adopt. This path does not place the working principles, the answer format or the Codex and Antigravity deploys — the numbered steps above do. Details: section 3.1 below.

The AI answers in your language. To write your own project's documents in another language, see the `doc-language` skill.

## 1. 사전 준비 — 하나라도 없으면 멈춘다 [install §1]<!--t614660224842-->

### 1.1 확인 명령

```powershell
git --version                               # 필수
pwsh -v                                     # 필수 — 7.0 이상 (§1.3 주의)
claude --version                            # 필수 — Claude Code CLI
node -v                                     # 필수 — MCP 서버가 npx 로 실행된다
python --version                            # 필수 — 배포기의 변환 핸들러가 사용
Get-Module -ListAvailable powershell-yaml   # 필수 — 없으면 아래 설치
```

부족한 것 설치:

```powershell
Install-Module powershell-yaml -Scope CurrentUser
winget install --id=astral-sh.uv -e         # 선택 — mcp-video 를 쓸 때만
```

### 1.2 필수 패키지 — 무엇에 쓰이나

| 패키지 | 쓰이는 곳 |
|---|---|
| **Git** | repo clone / pull |
| **PowerShell 7+**(`pwsh`) | `install.ps1` 등 실행 스크립트 전부 — Windows PowerShell 5.1 은 지원하지 않는다([install §1.3]<!--r255062187652-->) |
| **powershell-yaml** | `manifest.yaml`·`local.config.yaml` 파싱 — **없으면 즉시 에러** |
| **Python 3.9 이상** | 스킬 `scripts/` · 검사기 · 시험 실행 — macOS 기본 `python3`(3.9.6)에서 전체 시험이 통과했다(2026-10-28 공개 전 Mac 회차) |
| **PyYAML** | 검사기(`check_all` 의 변경 계약 · 문서 검사)가 규칙 · 설정 파일을 읽는다 — **없으면 1단계에서 멈춘다** |
| **pytest** | 회귀 시험 — `check_all` 의 시험 단계와 직접 돌리는 `pytest` |
| *(mac·linux)* **pwsh 7+ · powershell-yaml** | 🔴 그쪽에서도 배포기는 **`install.ps1`** 이다 — `install.sh` 는 배포기가 아니라 `install.ps1` 을 부르는 법만 알리는 영어 몇 줄이다(2026-11-20) |

**설치 예**

```powershell
# Windows
winget install --id Git.Git -e
winget install --id Microsoft.PowerShell -e
winget install --id Python.Python.3.12 -e
Install-Module powershell-yaml -Scope CurrentUser
python -m pip install pyyaml pytest
git --version; pwsh --version; python --version
```

```bash
# macOS
brew install python                     # git 은 Xcode 명령줄 도구에 있다 — 없을 때만 brew install git
pwsh -c 'Install-Module powershell-yaml -Scope CurrentUser'
python3 --version                       # PATH 의 첫 python3 가 Homebrew 가 아닐 수 있다(conda 등) — 판 하한은 위 표
python3 -m venv ~/.venvs/ai-vv-dev && source ~/.venvs/ai-vv-dev/bin/activate   # 선택 — 검사 · 시험의 PyYAML · pytest 를 깔 자리(Homebrew Python 은 시스템 설치를 막는다 · PEP 668)
python -m pip install pyyaml pytest
git --version && python3 --version && pwsh -v
# hook 은 가상환경 없이도 돈다 — 실행기가 python 을 먼저, 없으면 python3 를 고른다(3.9 이상)
```

### 1.3 PowerShell 버전 주의 [install §1.3]<!--t255062187652-->

- `install/` · `adapters/` 의 실행 스크립트는 모두 **PowerShell 7.0 이상**이 필요하다 — 첫 줄이 `#requires -Version 7.0` 이다(2026-11-23 · 대기열 `Q-523`).
- Windows PowerShell 5.1 은 지원하지 않는다 — 5.1 로 돌리면 실행 전에 «#requires 7.0» 으로 거절된다.
  BOM 없는 스크립트의 한국어 주석을 5.1 이 깨뜨려 구문 분해부터 실패하고, 배포기는 그 전부터 5.1 에서 돌지 않았다.
- `bootstrap_profile.ps1` 은 설정 병합에 `ConvertFrom-Json -AsHashtable`(6.0+ 전용)도 쓴다.
- Windows 기본 `powershell.exe` 는 5.1 이므로 **반드시 `pwsh`** 로 실행한다.

### 1.4 대상 AI CLI — 최소 1개

배포는 `local.config.yaml` 의 `enabled: true` 인 CLI 가운데 **이 장치에 설치된 것**에만 수행된다 — 그 CLI 가 만드는 폴더(`~/.claude` · `~/.codex` · `~/.gemini/config/plugins` — `manifest.yaml` 의 `detect`)가 없으면 건너뛴다(2026-12-01).
그 폴더는 대개 그 CLI 를 처음 실행할 때 생긴다 — 설치만 하고 한 번도 열지 않은 CLI 는 먼저 한 번 열고 닫은 뒤 설치기를 돌린다(건너뛴 CLI 는 `-DryRun` 출력에 `detected=False` 로 보인다).

| CLI | 배포 방식 | 설치 / 확인 |
|---|---|---|
| **Claude Code** | 플러그인 | `npm install -g @anthropic-ai/claude-code` → `claude --version` |
| **Codex** | 링크 — Windows 는 junction · macOS·Linux 는 symbolic link | 공식 안내 → `codex --version` |
| **Antigravity** | copy | 공식 안내 |

> **CLI 자체의 설치는 범위 밖이다** → [SyRS §3 경계](../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133-->            (SR-25[SR-25]<!--r850340688487--> 계열).
> 이 저장소는 **이미 설치된** CLI 의 글로벌 경로에 자산을 배포만 한다.
> Node.js 선행 설치 — Windows `winget install --id OpenJS.NodeJS.LTS -e` / macOS `brew install node`.

### 1.5 선택 — 특정 스킬 전용

| 패키지 | 필요 스킬 | 없을 때 |
|---|---|---|
| **Pandoc** *(PATH)* | `pandoc-slide-optimizer` | PPTX 미생성(마크다운 최적화는 동작) |
| **python-pptx** | `pandoc-slide-optimizer` | 간격 후처리만 **graceful skip** |

```powershell
winget install --id JohnMacFarlane.Pandoc -e    # Windows
pip install python-pptx
```

```bash
brew install pandoc                             # macOS
pip3 install python-pptx
```

> **작업공간 경로는 자유다.** `${WORKSPACE_ROOT}` 로 치환되므로 어디에 두어도 된다.
> 다만 경로에 공백이 있으면 명령에서 따옴표로 감싼다.

---

## 2. 스킬·에이전트·명령 배포 [install §2]<!--t823653478601-->

```powershell
git clone https://github.com/captainoh/ai-vv-dev.git
cd ai-vv-dev

Copy-Item .\local.config.example.yaml .\local.config.yaml   # 🔴 최초 1회 — 장치별 설정
pwsh install/install.ps1 -DryRun     # 변경 없이 계획만
pwsh install/install.ps1             # 실제 배포 (junction/copy/merge-block/transform)
pwsh install/install.ps1 -Validate   # 무결성 점검
```

| 옵션 | 뜻 |
|------|-----|
| `-DryRun` | 바꾸지 않고 **계획만** 출력한다 |
| `-Validate` | frontmatter 스키마 · 중복 `name` · 댕글링 junction · 미등록 자산(규칙이 맡는 자산 폴더 아래, `manifest.yaml` 의 어느 규칙에도 없는 파일)을 점검한다 — 결손이 있으면 0 이 아닌 종료 코드로 끝난다 |
| `-Prune` | 원본에서 **사라진 배포물**을 정리한다(§삭제·개명 — [workflow §2.1](workflow.md)<!--r904495258092-->) |
| `-ManifestPath` | `manifest.yaml` 경로를 지정한다. **기본은 저장소 루트**라 평소엔 쓰지 않는다 |
| `-Language` | 안내 문장의 언어 코드(`en` · `ko` — `scripts/messages/` 에 사전이 있는 것). **주지 않으면 영어**이고 첫 줄에 고르는 법을 알린다 · 모르는 값이면 영어로 내고 한 번 알린다. 배포하는 내용은 그대로다 |
| `-LinkSpecRepoInto` | 규격 저장소를 **그 작업공간 안으로 링크**한다. 배포가 아니라 «위상» 이라 다른 옵션과 섞이지 않는다 — [새 작업공간 채택](adopt_in_new_workspace.md)<!--r915970382932--> 의 [작업공간clone](adopt_in_new_workspace.md)<!--r279462950301--> |

> **hook 선언도 함께 배포된다**(2026-09-11 · `SDD` §18.5.2).
> `hooks/hooks.json` 하나를 **harness 꼴마다 변환해** 심는다 —
> 읽는 자리가 다르고 **같은 내용을 넣을 수도 없다**.
>
> | harness | 심는 자리 | 돌기 전에 |
> |---|---|---|
> | Claude | 변환하지 않는다 — plugin 이 원본을 읽는다 | `/reload-plugins` |
> | Codex | `~/.codex/hooks.json` | 🔴 **사람이 한 번 승인**한다 |
> | Antigravity | `~/.gemini/config/hooks.json` | 바로 돈다 |
>
> **산출물을 손으로 고치지 않는다** — 다음 배포에 덮인다. 고칠 곳은 `hooks/hooks.json` 이다.
> Codex 의 승인 절차는 [새 작업공간 채택](adopt_in_new_workspace.md)<!--r915970382932--> 의 [CLI배포](adopt_in_new_workspace.md)<!--r617824947187--> 가 갖는다.
>
> **Antigravity 에서 «안 도는» 것 같으면 그 파일에 남의 hook 이 섞였는지 본다** —
> 최상위 키는 **hook 이름** 자리라, 거기 문자열을 하나 두면 **파일 전체가 죽는다**(`SDD` §18.3.2).

### 2.1 macOS · Linux 도 «같은» 배포기를 쓴다 (2026-09-18)

**먼저 [install §1]<!--r614660224842--> 의 사전 준비를 마친다** — pwsh 7 · powershell-yaml 이 없으면 설치기가 «모듈 필요» 로 멈춘다. 설치 명령은 1.2 의 macOS 블록이 갖는다.

```bash
cp local.config.example.yaml local.config.yaml    # 🔴 최초 1회 — 장치별 값은 여기만
pwsh install/install.ps1 -DryRun
pwsh install/install.ps1
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간>
```

**`install.sh` 는 배포기가 아니다**(2026-11-20) — `install.ps1` 을 부르는 법과 언어를 고르는 법만 영어로 알리고, 배포하지 않았다는 뜻으로 0 이 아닌 종료 코드로 끝난다.
그때까지의 bash 배포기는 `copy`·`copy-file` 규칙을 흘리고 `local.config.yaml` 을 읽지 않고 `handler.ps1` 을 찾지 못해 걷었다(사람 결정 «가) 없앤다»).

**`install.ps1` 은 그 넷을 다 한다.** 윈도우 전제였던 두 곳은 2026-09-18 에 갈랐다 —
`Junction` 은 POSIX 에서 **`SymbolicLink`** 로, 없는 `$env:USERPROFILE` 은 **`$HOME`** 으로 떨어진다.
따로 줄 환경변수는 없다.

| 그 장치에 필요한 것 | 왜 |
|---|---|
| **pwsh 7 이상** | `bootstrap_profile.ps1` 이 `ConvertFrom-Json -AsHashtable`(6.0+)를 쓴다 |
| **powershell-yaml** | `manifest.yaml`·`local.config.yaml` 파싱 — 없으면 즉시 멈춘다 |
| **`python` 이나 `python3` 가 PATH 에(3.9 이상)** | hook 은 실행기(`hooks/run_python.sh`)를 거쳐 `python` 을 먼저, 없으면 `python3` 를 고른다 — macOS 기본의 `python3` 만 있어도 돈다. 하나도 못 찾으면 «python 을 찾지 못했다» 한 줄을 내고 작업은 막지 않는다. Codex · Antigravity 의 hook 은 배포할 때 이 장치에서 이름을 골라 박으므로 해석기를 바꾸면 다시 배포한다 |
| **저장소 경로에 공백이 없다** | Codex · Antigravity 의 hook 선언은 저장소 절대경로를 인용 없이 박는다 — 공백이 있으면 인자가 갈리므로 변환이 생성물을 쓰지 않고 배포를 멈춘다. 공백 없는 경로로 옮긴 뒤 다시 배포한다 |

> **Codex hook 의 명령 꼴도 갈린다** — 어댑터는 `command` 에 **POSIX 꼴**을, `commandWindows` 에만
> `cmd.exe /c` 꼴을 넣는다. 종전에는 둘 다 `cmd.exe` 라 **mac·linux 에서 hook 이 조용히 전부 죽었다**.
- 배포 모드별 동작은 [설계 문서](../SDD/010_SDD_deploy.md)<!--r993724034032--> §배포 모드 정의가 정본이다

---

## 3. Claude — 플러그인 등록 (최초 1회) [install §3]<!--t927160511843-->

**반드시 `marketplace add` → `install` 순서**다. 1단계를 건너뛰면
`'ai-vv-dev' not found in any marketplace` 오류가 난다.

```text
/plugin marketplace add <repo-경로>
/plugin install ai-vv-dev
```

- `<repo-경로>` 는 clone 한 실제 경로로 바꾼다(예: `D:\AI_WorkSpace\ai-vv-dev`)
- Claude 의 skills·agents·commands 는 **플러그인 번들로 로드**되므로 `~/.claude/` 에 junction 을 만들지 않는다(중복 로드 방지)
- `install.ps1` 은 Claude 에 대해 **`CLAUDE.md` merge-block 만** 수행한다
- 이후 편집·신규 추가는 **`/reload-plugins`** 만으로 반영된다 → [workflow.md](workflow.md)<!--r812776368279-->

**켤 범위를 고른다 — 저장소 하나에 켜는 길을 먼저 권한다**([SR-193]<!--r999064840503--> · [DD-TM-11]<!--r106299657131-->).

| 길 | 어떻게 | 결과 |
|---|---|---|
| **저장소 하나**(권장) | `pwsh install/enable_repo_plugin.ps1 -Repo <저장소> -DryRun` 으로 미리 보고, 괜찮으면 `-DryRun` 없이 돌린다 | 그 저장소 폴더로 연 세션에만 skill 과 검사가 실린다 · 커밋되는 파일은 안 바뀐다 · 표지(`.doccheck.json`)가 있는 저장소만 받는다 |
| 장치 전체 | `/plugin install` 에서 user 범위를 고른다 — `claude plugin install` 은 범위를 안 주면 user 다 | **이 체계를 쓰지 않는 폴더의 세션에도 skill 목록이 실린다** · 검사는 표지가 없는 폴더에서 아무것도 하지 않는다 |

- **끄는 법** — 같은 스크립트에 `-Disable`(켤 때 넣은 열쇠를 지운다). 장치 전체로 켰는데 한 저장소에서만 끄려면 그 저장소의 `.claude/settings.local.json` 의 `enabledPlugins` 에 `false` 를 둔다.
- **켜졌는지** — `python scripts/repo_plugin.py status --root <저장소>` · `check_all` 19 단계가 같은 것을 알린다(막지 않는다).

### 3.1 clone 없이 두 줄로 — Claude 만 (공개본)

**clone · `pwsh` · 설치기 없이 Claude 에서 바로 시작하는 길이다**(운용 [OC-0048]<!--r279413549044--> · 배포 [배포규칙]<!--r662925089628--> «두 줄 채택»).

```text
/plugin marketplace add captainoh/ai-vv-dev
/plugin install ai-vv-dev
```

```powershell
python -m pip install pyyaml     # 검사기가 쓴다 — plugin 이 깔 수 없다
```

- 그 다음 채택할 저장소 폴더로 새 세션을 열고 채택을 청한다 — `doc-adopt` 의 G0 «두 줄 채택» 이 깐 사본을 규격 저장소로 쓴다([DD-SK-20]<!--r233496784526-->).
- **이 길이 놓지 않는 것** — 작업 원칙(전역 지침의 merge-block) · 답변 형식(출력 스타일) · Codex · Antigravity 배포. 전부 받으려면 이 문서의 1 ~ 3 절(clone 과 설치기)로 간다.
- **깐 사본은 고치지 않는다** — Claude 설정 폴더 아래 놓이고(작업공간 밖), 다음 갱신(`/plugin marketplace update`)에 덮인다(overwrite). 편집은 clone 한 저장소에서 한다.
- **켤 범위** — 위 표와 같다. `/plugin install` 에서 user 범위를 고르면 이 체계를 쓰지 않는 폴더의 세션에도 skill 목록이 실린다.
- 작업공간에 규격 저장소를 따로 두면 그쪽이 먼저다 — 두 판이 섞이지 않는다.

**규격 저장소의 떼어 낸 작업 폴더를 준비한다**([SR-197]<!--r828456343667--> · [DD-TM-12]<!--r938986521241-->) — 규격 저장소의 작업자 AI 세션이 일할 worktree 다([DD-SK-12]<!--r510474408079-->).

- **준비** — `pwsh install/prepare_spec_worktree.ps1 -Repo <규격 저장소> -DryRun` 으로 미리 보고, 괜찮으면 `-DryRun` 없이 돌린다.
  `-Path` 를 안 주면 자리는 `<작업공간의 부모>/0.spec_worktrees/<가지 이름>` 이다(작업공간 = 규격 저장소의 부모). 작업공간 «안» 의 자리는 거부한다 — 따르는 저장소가 형제 저장소로 센다.
  자기 가지를 만들고(기본 이름 `<약자>-worker-<YYYYMMDD>` · `-Branch` 로 바꾼다) git 밖 설정 둘(`.claude/settings.local.json` · `.surface_check.json`)을 바이트 그대로 복사한다.
  밖 캐시(`documents/Tag_external.md`)는 원래 폴더에 있으면 함께 복사한다 — 없어도 실패가 아니다.
  작업 원칙의 사본 셋도 놓는다([SR-199]<!--r672352014415-->) — 작업공간 `CLAUDE.md` · `GEMINI.md` 는 떼어 낸 폴더의 부모(`0.spec_worktrees/`)에, 원래 폴더의 `AGENTS.md` 는 떼어 낸 폴더 안에. 다르면 새로 쓰고, 원본이 없으면 알리고 지나간다.
  사본은 준비할 때만 맞춘다 — 그 사이 작업공간 원칙을 고쳤으면 준비를 다시 돌린다(멱등이라 사본만 바뀐다).
  꾸러미 켜짐과 검토자 설정을 확인하고, 하나라도 없으면 **실패로 끝난다** — 그 폴더에서 일을 시작하지 않는다.
- **지우기** — 같은 스크립트에 `-Remove -Path <그 자리>`. 그 worktree 하나만 지우고 가지와 부모의 작업 원칙 사본은 남긴다(가지 삭제는 그때마다 사람에게 묻는다). 실패하면 git 이 낸 까닭을 그대로 보이고, 등록만 지워지고 폴더가 남았으면 그렇다고 알린다(다른 세션이 그 폴더를 쓰고 있을 수 있다).

---

## 4. 작업방식 프로필 적용 (선택)

위 `install.ps1` 은 **스킬·에이전트·명령어**를 배포한다.
작업 원칙·출력 스타일·모델·MCP 구성까지 재현하려면 이어서 실행한다.

```powershell
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로> -DryRun
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로>
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로> -Validate
```

| 옵션 | 뜻 |
|------|-----|
| `-WorkspaceRoot` | **필수**. 작업공간 루트. `${WORKSPACE_ROOT}` 치환값 |
| `-DryRun` | 변경 없이 계획만 출력 |
| `-SkipMcp` | MCP 등록 건너뜀 |
| `-Validate` | 적용 결과 점검 — 결손이 있으면 0 이 아닌 종료 코드로 끝난다 |
| `-Language` | 안내 문장의 언어 코드(`en` · `ko` — `scripts/messages/` 에 사전이 있는 것). **주지 않으면 영어**이고 첫 줄에 고르는 법을 알린다 · 모르는 값이면 영어로 내고 한 번 알린다. 배포하는 내용은 그대로다 |

### 4.1 알아 둘 동작

- **멱등이다.** 여러 번 돌려도 안전하고 바뀐 것이 없으면 `skip` 만 출력한다.
- `CLAUDE.md`·`GEMINI.md` 는 **merge-block** 으로 주입한다 — 마커 **안**(작업 원칙)만 교체하고
  마커 **밖**(변경이력·부록 A·CLI 고유 메모)은 손대지 않는다.
  원칙을 고치려면 `profiles/workspace/CLAUDE.template.md`(SSOT)를 고치고 다시 실행한다.
- **Codex 용으로 같은 구간을 저장소마다 `AGENTS.md` 에도 넣는다** — 작업공간 바로 아래에서 `.git` 을 가진 폴더다.
  그 파일은 `.git/info/exclude` 로 **git 에서 뺀다**(장치에만 둔다). **git 이 이미 추적하는 `AGENTS.md` 는 건드리지 않고 알린다.**
  왜 저장소마다인가 — Codex 는 저장소 폴더에서 연 세션이 작업공간 루트를 읽지 않는다([ADR-0040](../Decisions/0040_codex_principles_per_repo_local.md)<!--r495858475957-->).
- **권한 목록(`permissions.allow`)은 이식하지 않는다** → [SR-21](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->
- **MCP 는 `requires_path`·`requires_command` 가 없으면 건너뛴다** → [SR-24](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->.
  프로젝트 소스를 함께 옮기지 않은 장치에서는 그것이 **정상이다**.
- **무엇이 따라오고 무엇이 «안 오나» 는 [환경 이동성](environment_portability.md)<!--r563313518715--> 이 갖는다** — 경계 일곱과
  「재현 vs 이식」의 갈래가 거기 있다. 여기는 **명령과 옵션**만 갖는다.

### 4.2 MCP 서버 — **Claude 만 자동, 나머지는 직접 설치한다** [install §4.2]<!--t434246425512-->

**부트스트랩이 등록하는 것은 Claude 뿐이다**(`claude mcp add` 경유).
Codex·Antigravity 는 **범위 밖**이다 → [SR-29](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->.

| CLI | 어떻게 | 설정이 놓이는 곳 |
|---|---|---|
| **Claude Code** | 🟢 부트스트랩이 자동 등록 | `~/.claude.json` |
| **Codex** | 직접 — `codex mcp add <이름> -- <명령>` | `~/.codex/config.toml` |
| **Antigravity** | 직접 — 파일을 손으로 작성 | `~/.gemini/config/mcp_config.json` |

**어떤 서버를 넣을지는 선언이 정본이다** — `profiles/mcp/servers.yaml`.
그 파일이 서버마다 `command`·`args`·`enabled` 를 갖고 있으므로,
**Codex·Antigravity 에 넣을 때도 그 값을 그대로 옮기면 된다.**

```powershell
# 지금 선언된 서버와 실행 명령을 한눈에 (목록만 뽑는다)
Select-String -Path profiles/mcp/servers.yaml -Pattern '^\s*- name:|^\s*command:|^\s*args:|enabled:'
```

> **왜 자동화하지 않나 (2026-08-04 결정)** — 세 CLI 의 등록 방식이 서로 달라
> 배포기가 **CLI 별 분기**를 갖게 되고, 그 분기가 곧 [SR-20]<!--r974458169538--> 이 막은
> **「설정 파일 동기화」로 되돌아간다.** 검토안은 「선언 편입」을 권고했으나 채택하지 않았다
> → [검토안](../Works/mcp_integration/work_plan.md)<!--r324274611038-->.

---

## 5. 검토 화면 · Tag Peek — Obsidian 플러그인 둘 (선택) [install §5]<!--t397175342639-->

형제 플러그인 둘을 한 스크립트가 함께 놓는다. 둘 다 읽기만 한다 — AI 를 부르지 않고 네트워크를 쓰지 않는다.

| 플러그인 | 하는 일 | 짓기 |
|---|---|---|
| **Chain Review**(`aas-chain-review` · 설계 [DD-SK-13]<!--r437301324414-->) | 사슬 문서의 변경을 작업 폴더 여럿에 걸쳐 한 창에서 낱말 단위로 본다 — 고르면 꾸민 꼴(제목 · 표 · 목록이 그려진 모양) 위에서도 · 고른 작업 폴더의 대기열 문서 탭 · git 에 쓰지 않는다 · 데스크톱 전용 | Node 로 짓는다 |
| **Tag Peek**(`tag-peek` · 설계 [DD-TT-14]<!--r678006650716-->) | 읽는 화면에서 참조 번호를 가리키면 그 절이 팝업으로 뜨고, 누르면 그 절로 간다 · 새 창에서도 · Chain Review 꾸민 꼴의 참조 번호에도 · Tag 그래프 | 짓지 않는다 |

CLI 배포(`sync_all`)와 따로다. Node 가 없는 장치에서는 Chain Review 만 건너뛰고(스크립트가 까닭을 알린다) Tag Peek 은 놓는다.
다른 장치도 이 저장소를 받아(clone) 같은 스크립트로 놓는다 — 두 플러그인의 원본은 이 저장소 `obsidian/` 하나이고, 개인 보관함 저장소는 그 파일을 추적하지 않는다(BRAT 로 받지 않는다).

**준비** — Obsidian 데스크톱 · 이 장치에서 Obsidian 으로 한 번 연 보관함 · Chain Review 까지 놓으려면 Node 22.18 이상과 npm.

**(1) 놓을 보관함을 적는다** — `local.config.yaml`(git 밖)에 적는다. 꼴은 `local.config.example.yaml` 의 `obsidian.vaults` 다.

```yaml
obsidian:
  vaults:
    - D:/path/to/vault
```

**(2) 먼저 보고 놓는다** — Chain Review 를 처음 지을 때 한 번 `npm ci` 가 꾸러미 둘(`esbuild` · `obsidian` 형 정의)을 내려받는다.

```powershell
pwsh install/deploy_obsidian_plugin.ps1 -WhatIf -Language ko   # 어디에 무엇을 놓을지만 본다
pwsh install/deploy_obsidian_plugin.ps1 -Language ko
```

안내 문장의 언어는 `-Language` 로 고른다 — 다른 설치 스크립트와 같은 길이고, 주지 않으면 영어다.
`local.config.yaml` 이 없는 폴더(떼어 낸 작업 폴더 등)에서는 `-Vault <보관함 폴더>` 로 보관함을 준다.

보관함의 `.obsidian/plugins/aas-chain-review/` 와 `.obsidian/plugins/tag-peek/` 에 각각 `main.js` · `manifest.json` · `styles.css` 를 놓는다.
그 폴더의 다른 파일(`data.json` — 화면에서 고른 설정 · Tag Peek 의 `index-cache.json` — 색인 캐시)은 건드리지 않는다. 코드를 고친 뒤에는 같은 명령을 다시 돌린다.

**(3) 켠다 — 사람이 한다** — Obsidian 설정 › 커뮤니티 플러그인 › «제한 모드» 끄기 › «Chain Review» · «Tag Peek» 켜기.
제한 모드는 보관함 전체의 설정이라 AI 가 바꾸지 않는다.

**(4) 쓴다 — Tag Peek** — 읽기 화면에서 참조 표기 위에 mouse pointer 를 올리면 그 절이 팝업으로 뜨고, 누르면 그 절로 간다. 왼쪽 ribbon 의 갈래 아이콘 또는 명령 «Tag 그래프 열기» 로 Tag 로 이어진 관계를 본다.

**(4) 쓴다 — Chain Review** — 명령 팔레트의 «검토 화면 열기»(본 창 탭) · «검토 화면을 새 창으로». 플러그인 설정의 «저장소» 를 비워 두면 보관함 바로 아래의 git 저장소를 읽는다.
떼어 낸 작업 폴더는 git 이 알려 주므로 적지 않는다.
왼쪽 위는 작업 폴더별 변경 나무, 왼쪽 아래는 왼쪽 위에서 마지막으로 누른 저장소의 커밋 이력(가지 · 합침 그래프 — 커밋을 누르면 바뀐 파일) · 두 칸의 경계는 끌어서 바꾼다.
오른쪽은 탭 둘 — «변경»(diff) · «진행 상태»(작업 폴더가 바꾸는 일의 진척 · 열린 Phase 머리).
diff 는 배치(한 줄로 · 좌우 나란히)와 «파일 전체» 켬 · 끔을 따로 고른다. 좌우 나란히에서는 두 칸 사이 선을 끌거나(누른 뒤 ← → · Home 은 반반) 폭을 바꾼다.
«변경» 탭에서 미커밋 갈래의 마크다운 문서를 고르면 변경 보기가 곧 편집기다 — 더한 · 바뀐 줄 위에서 바로 고치고 «저장»(편집기 안에서 `Ctrl+S` · Mac 은 `Cmd+S`) 한다 · 지운 줄은 고칠 수 없는 덩어리로 보이고, 접힌 «… N줄 같음» 은 누르면 편다 · 좌우 나란히에서는 오른쪽 칸이 편집기다 · 꾸민 꼴에서는 블록을 누르면 그 문서만 편집기로 바뀐다 · «되돌리기» 는 저장하지 않은 고침을 버린다.
그 파일 하나만 쓰고 git 은 부르지 않으며, 편집기가 마지막으로 글을 받은 뒤 파일이 바뀌었으면 저장하지 않는다. 고쳤으면 조정자 AI 세션에게 말한다.
diff 칸 오른쪽 막대에 더함 · 지움 · 바뀜 자리가 색으로 보이고 누르면 그 자리로 간다 · 진행 상태는 저장소 · 작업 폴더 · 일 폴더 · 문서 단으로 접는다.
파일이나 커밋이 바뀌면 «새로고침» 없이 다시 읽는다 — 플러그인 설정 «저절로 갱신» 으로 끈다. 화면 글의 언어는 설정 «표시 언어»(비우면 Obsidian 을 따름).
diff 의 줄마다 옛 · 새 줄 번호가, 덩어리 위에 줄 범위와 가장 가까운 마크다운 제목이 보인다.
문서는 머리의 단추 둘로 연다 — «Obsidian 에서» 는 보관함이 symlink 로 그 파일에 닿을 때만 켜지고(떼어 낸 작업 폴더의 파일은 흐리다), «VSCode 에서» 는 `vscode://` 주소로 연다.

---

## 6. 다음 단계

| 하고 싶은 것 | 볼 곳 |
|---|---|
| **제대로 됐는지 확인** | [verify.md](verify.md)<!--r285635143294--> |
| 안 될 때 | [verify.md](verify.md)<!--r285635143294--> §문제 해결 |
| **이제 project 에 무엇을 하나** | **`doc-adopt` skill** — 갈래를 가른 뒤 `doc-seed`·`doc-migrate`·`doc-edition` 으로 보낸다 |
| 일상 편집 → 동기화 | [workflow.md](workflow.md)<!--r812776368279--> |
| 무엇을 안 받는지 | [SyRS §3 경계](../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133-->            |

> **설치는 «장치» 를 세운 것이지 «project» 를 들인 것이 아니다**(2026-09-17).
> 종전 이 표는 확인·운용만 가리켜, 설치를 마친 사람이 **채택 갈래를 스스로 찾아야 했다.**
> 갈래와 그 앞에 서야 할 것은 [새 작업공간 채택](adopt_in_new_workspace.md)<!--r915970382932--> 이 갖고,
> **부르는 자리**는 `doc-adopt` 다.

---

## 변경이력

- **2026-12-03 (2차)** — [install §5]<!--r397175342639--> Chain Review 쓰임 — 원문 상자 대신 변경 보기 자체가 편집기(지운 줄 덩어리 · 접힘 · 좌우는 오른쪽 칸 · 꾸민 꼴은 블록을 누르면 · 설계 [DD-SK-21]<!--r670836111717--> · 대기열 `Q-547` 계획 4차 · Phase 308 · Claude Opus 5.5).

- **2026-12-03** — [install §5]<!--r397175342639--> Chain Review 쓰임 — «고치기» 단추 대신 변경 보기 옆의 원문 상자(저장 단추와 상자 안 `Ctrl+S` · `Cmd+S` · 경계 끌기 · «되돌리기» · 설계 [DD-SK-21]<!--r670836111717--> · 대기열 `Q-547` · Phase 308 · Claude Opus 5.5).

- **2026-12-02 (2차)** — [install §5]<!--r397175342639--> Chain Review 쓰임 — «변경» 탭에서 미커밋 마크다운 문서를 «고치기» 로 고쳐 저장한다(그 파일 하나 · git 없음 · 바뀌었으면 저장 거절 · 고쳤으면 조정자에게 말함 · 설계 [DD-SK-21]<!--r670836111717--> · 대기열 `Q-546` · Phase 307 · Claude Opus 5.5).

- **2026-12-02** — [install §5]<!--r397175342639--> Chain Review 쓰임 — 왼쪽 아래 커밋 이력은 왼쪽 위에서 마지막으로 누른 저장소의 것이다(이력 칸의 저장소 고르기 상자를 걷었다 · 설계 [DD-SK-14]<!--r884316655371--> · Phase 306 · Claude Opus 5.5).

- **2026-12-01 (2차)** — 3.1 «clone 없이 두 줄로 — Claude 만(공개본)» 소절과 Quick Start 한 단락을 더했다 — 두 줄 · PyYAML 한 줄 · 이 길이 놓지 않는 것 · 사본은 고치지 않는다 · 켤 범위 · 작업공간 쪽이 먼저(대기열 `Q-538` · [OC-0048]<!--r279413549044--> · [DD-SK-20]<!--r233496784526--> · Claude Opus 5.5).

- **2026-12-01** — 1.4 에 «이 장치에 설치된 CLI 에만 배포한다(`detect` 폴더) · 처음 한 번 연 뒤 돌린다» 를 · 2.1 앞에 «1 절의 사전 준비를 먼저» 를 더했다 — 2026-11-30 Mac 회차가 Codex 없는 장치에 `~/.codex` 가 생기는 것과 그 빠진 안내를 짚었다(대기열 `Q-375` · [asset_sync Phase 15](../Implementation/deploy/asset_sync/feature_task/phase_15.md)<!--r819915079476--> · Claude Opus 5.5).

- **2026-11-26 (2차)** — [install §5]<!--r397175342639--> 에 한 줄 — 다른 장치도 이 저장소를 받아 같은 스크립트로 놓는다 · 원본은 이 저장소 하나(대기열 `Q-525` · 설계 [DD-TT-14]<!--r678006650716--> 배포 규범).

- **2026-11-26** — [install §5]<!--r397175342639--> Chain Review 쓰임에 «고른 작업 폴더의 대기열 문서 탭» 을 더했다(대기열 `Q-527` · Phase 291 · Claude Opus 5.5).

- **2026-11-25 (5차)** — [install §5]<!--r397175342639--> Tag Peek 쓰임에 «새 창에서도 · Chain Review 꾸민 꼴의 참조 번호에도» 를 더했다(대기열 `Q-527` · Phase 295 · Claude Opus 5.5 · 병렬 가지의 차수라 들이기 때 다시 매길 수 있다).

- **2026-11-25 (4차)** — [install §5]<!--r397175342639--> Chain Review 쓰임에 «고르면 꾸민 꼴 위에서도» 를 더했다(대기열 `Q-527` · Phase 290 · Claude Opus 5.5 · 병렬 가지의 차수라 들이기 때 다시 매길 수 있다).

- **2026-11-25 (3차)** — [install §5]<!--r397175342639--> Chain Review 쓰임에 좌우 두 칸 폭 조절을 더했다(대기열 `Q-512` · Phase 286 · Claude Opus 5.5).

- **2026-11-25 (2차)** — [install §5]<!--r397175342639--> Chain Review 쓰임에 변경 위치 색 표시 · 진행 상태 접기를 더했다(대기열 `Q-512` · Phase 285 · Claude Opus 5.5).

- **2026-11-25** — [install §5]<!--r397175342639--> 배포 명령에 `-Language` 와 `-Vault`(설정 파일 없는 폴더)를 적고, Chain Review 의 쓰임에 커밋 이력 · 오른쪽 탭 · 보기 고르기 · 저절로 갱신 · 표시 언어를 더했다(대기열 `Q-512` · `Q-526` · Phase 279 ~ 284 · Claude Opus 5.5).

- **2026-11-24** — [install §5]<!--r397175342639--> 를 형제 플러그인 둘(Chain Review · Tag Peek)로 넓혔다 — 한 스크립트가 함께 놓고 Node 가 없으면 Chain Review 만 건너뛴다(설계 [DD-SK-13]<!--r437301324414--> · [DD-TT-14]<!--r678006650716--> · Claude Opus 5.5 · `Q-522`).

- **2026-11-23** — 필수 패키지 표의 PowerShell 행과 [install §1.3]<!--r255062187652--> 을 «PowerShell 7 이상 · 5.1 은 지원하지 않음» 으로 고쳤다 — 실행 스크립트 첫 줄이 `#requires -Version 7.0` 이 되었다(Claude Opus 5.5 · `Q-523`).

- **2026-11-20 (2차)** — 배포기 · 적용기 옵션 표에 `-Language` 행 · Quick Start 에 한 문장 · `install.sh` 설명을 «영어 진입 몇 줄» 로(Claude Opus 5.5 · `Q-509` 묶음 2-2).

- **2026-11-20** — 영어 «Quick Start (English)» 절을 앞에 더했다 — 공개본을 받은 사람의 짧은 길 · 단계는 번호 절로 링크한다(Claude Opus 5.5 · `Q-509` 묶음 1 · [묶음 계획서](../Works/multilingual_pre_public/work_plan.md)<!--r348510132018-->).

- **2026-11-19 (3차)** — §2.1 «그 장치에 필요한 것» 표에 «저장소 경로에 공백이 없다» 행을 더했다 — hook 변환이 공백 경로에서 멈춘다(대기열 Q-502 · 감시 설계 [DD-RM-44]<!--r836101048345--> · Claude Opus 5.5).

- **2026-11-19 (2차)** — 배포기 옵션 표의 `-Validate` 행에 «미등록 자산» 을 더했다(대기열 Q-481 · 설계 [DD-TM-01]<!--r504749541962--> · Claude Opus 5.5).

- **2026-11-19** — 배포기 · 적용기 옵션 표의 `-Validate` 행에 «결손이면 0 이 아닌 종료 코드» 를 더했다(대기열 Q-479 · Claude Opus 5.5).

- **2026-11-17 (3차)** — §1 macOS 예시의 가상환경을 «선택»(PyYAML · pytest 를 깔 자리)으로 · «claude 는 가상환경을 켠 셸에서 띄운다» 줄을 «hook 은 가상환경 없이도 돈다» 로 · §2.1 «그 장치에 필요한 것» 표의 «`python` 이 PATH 에» 행을 «`python` 이나 `python3`(3.9 이상)» 로 — hook 이 실행기를 거쳐 장치에서 python 을 고른다(대기열 `Q-325` · 감시 설계 [DD-RM-85]<!--r679743071955-->)(Claude Opus 5.5).

- **2026-11-17 (2차)** — §5 «쓴다» — diff 줄 번호 · 덩어리 머리 · «Obsidian 에서» / «VSCode 에서» 단추 둘(Claude Opus 5.5). 경위: [계획서](../Works/chain_review_line_numbers/work_plan.md)<!--r929405298523-->.

- **2026-11-17** — §5 검토 화면(Obsidian 플러그인) 신설 · 다음 단계를 §6 으로(Claude Opus 5.5). 경위: [계획서](../Works/chain_review_app/work_plan.md)<!--r574612527439-->.

- **2026-11-13** — §3 떼어 낸 작업 폴더 — 작업 원칙의 사본 셋(부모의 `CLAUDE.md` · `GEMINI.md` · 폴더 안 `AGENTS.md`) · 준비할 때만 맞춘다 · 지우기는 부모 사본을 남긴다(Claude Opus 5.5). 경위: [Q-412 계획서](../Works/worktree_principles_loading/work_plan.md)<!--r724457907688-->.

- **2026-11-12 (2차)** — §3 떼어 낸 작업 폴더 — `-Path` 를 안 주면 `<작업공간의 부모>/0.spec_worktrees/<가지 이름>` · 작업공간 안 거부 · 밖 캐시 복사 · 지우기 실패 글(Claude Opus 5.5). 경위: [W1 계획서](../Works/worktree_first_snags/work_plan.md)<!--r843744718730-->.

- **2026-11-12** — §3 에 «규격 저장소의 떼어 낸 작업 폴더를 준비한다» — `prepare_spec_worktree.ps1` 의 준비 · 지우기(Claude Opus 5.5). 경위: [Q-404](../Works/spec_committed_read/work_plan.md)<!--r439236753753-->.

- **2026-11-11** — §3 에 «켤 범위를 고른다» — 저장소 하나에 켜는 길(`enable_repo_plugin.ps1`)을 먼저 · 장치 전체의 결과 · 끄는 법 · 켜졌는지 보는 법(SR-193 · DD-TM-11). 경위: [Q-370](../Works/repo_session_plugin_scope/work_plan.md)<!--r956446864673--> (Claude Opus 5.5 · 작업자 AI 세션)

- **2026-10-28 (2차)** — §1.2 의 Python 을 «3.9 이상» 으로 — macOS 기본 `python3`(3.9.6)에서 전체 시험 · `check_all` 이 통과했다(공개 전 Mac 재측정). 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6

- **2026-10-28** — §1 macOS 예시 세 줄 — git 은 Xcode 명령줄 도구에 있어 «없을 때만» · PATH 의 첫 `python3` 판 확인(conda 일 수 있다) · «claude 는 가상환경을 켠 셸에서 띄운다»(hook 이 `python` 을 부른다). 공개본 Mac 회차의 관찰이다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19» 의 6

- **2026-10-27 (4차)** — §1.2 필수 패키지에 `PyYAML` · `pytest` 를 더하고 설치 예시에 넣었다 — 검사기와 시험이 쓰는데 빠져 있었다(이 장치에는 깔려 있어 안 보였다). macOS 예시는 가상환경 안에서 깐다(Homebrew Python 의 PEP 668) — Mac 회차가 확인한다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19»

- **2026-10-27 (3차)** — 근거(`source:`)의 `local.config.yaml`(git 밖)을 커밋되는 견본 `local.config.example.yaml` 로 바꿨다 — 새 clone 에서 «근거 없음» 으로 울었다. 경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «새 clone 어긋남»

- **2026-10-27 (2차)** — clone 주소와 폴더 예시를 공개 저장소 `ai-vv-dev` 로 바꿨다(public_export [Phase 5](../Implementation/deploy/public_export/feature_task/phase_05.md)<!--r301014510450-->). 옛 이름 `ai_agent_skills` 는 작업 저장소의 이름이다 — 어느 이름으로 clone 해도 된다([지원 범위와 한계](support_and_limits.md)<!--r925536952542-->).

- **2026-10-27** — plugin 이름을 `ai-vv-dev` 로 바꿨다(public_release 결정 11 — 공개 저장소 이름에 맞춘다). 날짜 붙은 옛 기록 줄은 «(현 …)» 로 덧붙였다.

- **2026-09-26 (2차)** — §4.1 에 Codex 용 저장소 `AGENTS.md`(git 밖)를 적었다 — [profile_bootstrap Phase 15](../Implementation/deploy/profile_bootstrap/feature_task/phase_15.md)<!--r336902614866-->

- **2026-09-26** — **§1.4 Codex 배포 방식을 플랫폼별로 적었다** — 2026-09-18 macOS 적용부터 `install.ps1` 이 POSIX 에서 symbolic link 를 만든다. 경위: STALE 쓸이 2회차.

- **2026-09-17** — **§5 「다음 단계」에 채택 갈래를 넣었다** — `doc-adopt`.
  종전 표는 확인·운용만 가리켜 **설치를 마친 사람이 채택 갈래를 스스로 찾아야 했다.**
  경위: [`doc_adopt_skill`](../Works/doc_adopt_skill/work_plan.md)<!--r511936290015-->

- **2026-07-30** — 최초 작성. `guide_extraction` 1단계.
  원천은 **`HANDOVER.md` §3·§4 · 저장소 루트 `README.md` §부트스트랩·§프로필 적용·§Claude ·
  설계 문서 §5.0·§5.1** 이다.
  **근거는 옮기지 않고 `SyRS` 링크로 바꿨다**([체계 §4.9]<!--r467818249513-->: *"`Guide` 에는 «왜» 를 쓰지 않는다"*) —
  권한 목록·MCP 건너뛰기의 이유가 그것이다.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 부트스트랩 | 새 장치에서 처음부터 환경을 세우는 일 |
| 멱등(idempotent) | 여러 번 실행해도 결과가 같은 성질 |
| merge-block | 남의 설정 파일에 **우리 구간만** 마커로 감싸 끼워 넣는 방식 |
| junction | Windows 폴더 링크. 원본을 고치면 즉시 반영된다 |
| symlink(심링크) | mac·linux 의 링크. junction 과 **같은 자리에 쓰인다** — 배포기가 플랫폼을 보고 고른다 |
| `-DryRun` | 실제로 바꾸지 않고 **무엇을 할지만** 출력하는 모드 |
| graceful skip | 선택 패키지가 없을 때 **오류 없이 그 단계만 건너뛰는** 동작 |
| SR-nnnn | `SyRS` 의 요구 식별자. 이 문서의 *"왜"* 는 거기 있다 |
