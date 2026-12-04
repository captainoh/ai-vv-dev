---
name: doc-adopt
description: "Decide how to bring this documentation system into a project (seed, migrate, or follow an edition) and ask the six values only a human can answer. Use when starting on a new device or project and unsure whether to seed, migrate, or follow an edition. project 에 이 문서 체계를 «들이는 길» 을 가른다 — 장치 · 작업공간 · project 상태 세 축을 물어 doc-seed·doc-migrate·doc-edition 중 어디로 갈지 정하고, 그 앞에 서야 할 것을 먼저 세운다. 🔴 절차 전문은 담지 않는다 — 게이트와 «명령 줄» 과 «사람에게 물을 값 여섯» 만 갖는다. 주인이 없는 갈래 넷은 여기서 끝내고(이미 적용된 project 를 새 장치에서 연다 · 규격 저장소가 이 장치에 없다 · 문서가 반쯤 있다 · 작업공간 자신의 설정) 주인이 있는 갈래는 한 줄로 넘긴다. 사용 시점 — 새 장치에서 일을 시작할 때, 새 project 를 작업공간에 clone 한 직후, 이미 규격을 따르는 project 를 다른 장치에서 열 때, 규격 저장소가 이 작업공간에 없을 때, 'seed 인가 migrate 인가' 싶을 때, 'Case 몇 번인가' 싶을 때, check_all 이 «seed 를 심으면 이 단계가 살아난다» 고 알렸을 때. 🔴 어느 갈래인지 이미 안다면 그 skill 을 바로 부른다 — 이 skill 은 «모를 때» 의 자리다."
---

# doc-adopt — 채택의 «어느 길인가» 를 가른다

**절차를 갖지 않는다. 절차로 «가는 길» 을 갖는다.**

> [!IMPORTANT]
> **규칙 전문은 여기 없다.** 정본은 `<ai_agent_skills>/documents/documentation_system/README.md`<!--r788597774391--> 다.
> **도구 사용법 전문도 여기 없다.** 정본은 `documents/Guide/install.md`<!--r701349874799--> ·
> `documents/Guide/adopt_in_new_workspace.md`<!--r915970382932--> · `documents/Guide/workflow.md`<!--r812776368279--> 다.
> **절차 전문도 여기 없다** — [`doc-seed`](../doc-seed/SKILL.md) · [`doc-migrate`](../doc-migrate/SKILL.md) · [`doc-edition`](../doc-edition/SKILL.md) 이 갖는다.
> 이 문서는 **그 앞에 서는 판정**이며 명령은 **줄만** 갖는다 — 옮겨 적으면 갈라진다(SSOT).
>
> 이 skill 이 푸는 문제는 *"규칙을 모른다"* 가 아니라 **"그 순간에 떠오르지 않는다"** 이다.

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음·통과** 는 🟢 · **없다** 는 ⬜

> **제3자가 읽고 파악할 수 있게 쓴다**([체계 §5.0]<!--r724535839762-->) —
> 이 문서를 읽는 사람은 그것을 쓰지 않은 사람이다. 몇 달 뒤의 자신도 그렇다.
> **판정 한 줄 — *"이 문서만 읽고 다른 문서를 열지 않아도 다음 skill 까지 갈 수 있나."***

---

## 언제 부르나

| 시점 | 무엇을 하나 |
|---|---|
| project 에 이 문서 체계를 **처음 들일** 때 · 들일 길을 모를 때 | [doc-adopt §0]<!--r322428296055--> 의 게이트로 길을 가른다 |
| **새 장치 · 새 작업공간** 에서 규격 저장소나 skill 이 안 잡힐 때 | 게이트 `G1` · `G2` 가 먼저다 |
| 문서는 있는데 판이 없을 때 · 판이 밀렸는지 모를 때 | 게이트 `G3` 가 `doc-migrate` · `doc-edition` 으로 보낸다 |
| 사람에게 **물을 값** 을 모을 때 | [doc-adopt §4]<!--r307686968480--> 여섯 |

**부르지 않는다** — 길이 이미 정해졌으면 그 skill 을 바로 부른다. 일상 문서 작업은 `doc-work` 다.

---

## 0. 게이트 — case 를 세지 않고 «상태» 를 잰다 [doc-adopt §0]<!--t322428296055-->

```text
먼저 이 작업공간에 규격 저장소가 있나 ──그렇다──▶ 그것이 <ai_agent_skills> 다 · G0 를 묻지 않고 G1 로 (G2 는 🟢)
              │ 아니오
G0  Claude 에서 marketplace 로만 깔았나 ──그렇다──▶ 아래 «두 줄 채택» → G3 로 간다
              │ 아니오
G1  이 장치에 배포기가 돌았나        ──아니오──▶ §1 장치를 세운다
     └ 낡았나(pull 만 했다)          ──그렇다──▶ §1.2 다시 배포한다
              │ 🟢
G2  이 작업공간에 규격 저장소가 있나  ──아니오──▶ §2 링크로 잇는다 (없으면 clone 이 먼저)
              │ 🟢
G3  이 project 는 어느 상태인가      ──▶ §3 이 넷으로 가른다
              ├ 문서 ⬜ · 판 ⬜  →  doc-seed
              ├ 문서 🟢 · 판 ⬜  →  doc-migrate
              ├ 판 🟢 · 밀렸다   →  doc-edition
              └ 판 🟢 · 최신     →  doc-work (일상)
```

**case 를 나열하지 않는 근거는 축의 곱이다** — 장치·규격 저장소·문서 상태·시점 넷을 곱하면
**27 갈래**가 된다. 게이트 G1 ~ G3 은 그것을 **세 번의 예/아니오**로 받는다 · G0 은 그 앞에서 Claude 의 두 줄 채택만 가른다.

**셋 다 기계가 답한다** — 파일이 있나와 [doc-adopt §3]<!--r237446180684--> 의 명령 하나다.

```powershell
# G1 — 배포기가 돌았나: 쓰는 CLI 의 전역 지침에 merge-block 표지가 있나(install.ps1 이 심는다)
Select-String -Path "$HOME\.claude\CLAUDE.md" -Pattern '# >>> ai_agent_skills >>>' -SimpleMatch -Quiet
#      Codex 는 $HOME\.codex\AGENTS.md · Antigravity 는 $HOME\.gemini\GEMINI.md 를 같은 표지로 본다
#      CLAUDE_CONFIG_DIR 로 설정 폴더를 바꿨으면 이 답은 그 폴더를 대변하지 않는다 — 설치기가 기본 폴더에만 심는다(Guide/support_and_limits 의 알려진 한계)
# G2 — 규격 저장소가 이 작업공간에 있나: 그 폴더(링크여도 된다)에 규격 조각이 있나
Test-Path C:\<작업공간>\<저장소 폴더>\documents\documentation_system
```

- **규격 저장소 폴더를 세션이 읽고 부를 수 있어야 한다** — Claude Code 세션은 연 폴더만 허용한다.
  규격 저장소가 작업 폴더 밖이면 그 폴더를 세션에 더하거나(`/add-dir <규격 저장소>`) 작업공간 루트에서 세션을 연다 — 안 하면 첫 스크립트 호출부터 막힌다.
- **명령은 경로를 풀어 친다** — `$HOME` 을 그 장치의 실제 홈 경로로 바꿔 친다. Claude Code 의 권한 검사는 변수 펼침이 든 명령을 거부한다.
- **설정 폴더를 바꾼 환경(`CLAUDE_CONFIG_DIR`)이면** G1 은 기본 폴더(`<홈>\.claude\CLAUDE.md`)의 표지로 «배포기가 돌았다» 만 판정한다.
  바꾼 설정 폴더에는 작업 원칙이 실리지 않는다 — 그 사실을 사람에게 알리고 G2 로 간다(지원 범위 안내의 «Claude 설정 폴더 바꾸기» 한계).
- 셋 다 2026-11-30 공개본 Claude Code 회차에서 실제로 막힌 자리다.

**두 줄 채택 — G0 가 «그렇다» 일 때**(운용 [OC-0048]<!--r279413549044--> · 설계 [DD-SK-20]<!--r233496784526-->)
- **가르는 법** — 작업공간에 규격 저장소가 없고, 이 skill 본문 앞의 «Base directory for this skill» 이 Claude 설정 폴더의 `plugins/` 아래를 가리킨다.
- **규격 저장소 자리** — 그 «Base directory» 의 두 단계 위다. 아래 명령의 `<ai_agent_skills>` 를 그 경로로 바꿔 친다. G1 · G2 는 건너뛴다 — 설치기 · 링크 · clone 이 들지 않는다. 그 자리는 늘 작업 폴더 밖이다 — 세션에 더하거나(`/add-dir <그 경로>`) 읽기를 허락한다. 안 하면 첫 검사기 호출에서 막힌다.
- **빠진 것을 사람에게 알린다** — 이 길은 작업 원칙(전역 지침의 merge-block) · 답변 형식(출력 스타일) · Claude 밖 CLI 배포를 놓지 않는다 · 검사에는 PyYAML 이 든다(`python -m pip install pyyaml`). 전부 받으려면 [doc-adopt §1]<!--r272759132355--> 설치기 길로 간다.
- **사본은 고치지 않는다** — 원본은 공개본 저장소다. 다음 갱신(`/plugin marketplace update`)에 덮인다(overwrite).
- **작업공간을 «먼저» 잰다** — G0 를 묻기 전에 아래 G2 명령으로 작업공간에 규격 저장소가 있나를 본다. 있으면 그것이 `<ai_agent_skills>` 이고 G0 는 묻지 않는다 — 깐 사본보다 그쪽이 먼저다([DD-SK-20]<!--r233496784526-->). «Base directory» 만 보고 사본으로 가지 않는다(2026-12-01 시험 회차에서 그렇게 갔다).

**그래서 사람에게 물을 것이 여섯으로 준다**([doc-adopt §4]<!--r307686968480-->).

**이미 어느 갈래인지 안다면 이 skill 을 건너뛴다** — 그 skill 을 바로 부르면 된다.

---

## 1. G1 · 장치를 세운다 [doc-adopt §1]<!--t272759132355-->

**«왜» 는 여기 없다** — [`install`](../../documents/Guide/install.md)<!--r701349874799--> 과
[`adopt_in_new_workspace`](../../documents/Guide/adopt_in_new_workspace.md)<!--r915970382932--> 의 [장치세우기](../../documents/Guide/adopt_in_new_workspace.md)<!--r508007576606--> 가 갖는다.
**여기는 차례와 명령 줄만** 갖는다 — 링크로만 둔 명령은 실험에서 **하나도 안 돌았다**(`Q-250`).

### 1.1 처음 세우는 장치 [doc-adopt §1.1]<!--t386942272402-->

```powershell
# 1) 사전 준비 — 하나라도 없으면 멈춘다 (install §1)
git --version; pwsh -v; python --version; node -v
Get-Module -ListAvailable powershell-yaml     # 없으면 Install-Module powershell-yaml -Scope CurrentUser

# 2) 작업공간과 clone — 작업공간은 git 저장소가 «아니어도» 된다
New-Item -ItemType Directory -Force C:\<작업공간>
git -C C:\<작업공간> clone <이 저장소>    # 그 폴더가 아래의 <ai_agent_skills> 다 — 공개본이면 C:\<작업공간>\ai-vv-dev

# 3) 배포 — 계획을 «먼저» 본다
Set-Location <ai_agent_skills>
Copy-Item local.config.example.yaml local.config.yaml      # 🔴 최초 1회 — 장치별 값은 여기만
pwsh install\install.ps1 -DryRun
pwsh install\install.ps1
pwsh install\bootstrap_profile.ps1 -WorkspaceRoot C:\<작업공간>    # 🔴 -WorkspaceRoot 는 필수

# 4) 도는지 본다 — 요약의 «마지막 줄» 까지 읽는다
python <ai_agent_skills>\scripts\check_all.py --root . --quiet

# 5) (선택) Obsidian 플러그인 둘(Chain Review · Tag Peek)을 쓸 때 — install §5
#    보관함은 local.config.yaml 의 obsidian.vaults 에 적는다(없으면 -Vault <보관함 폴더>) · 켜기는 사람이 한다
pwsh install\deploy_obsidian_plugin.ps1 -WhatIf -Language ko   # 어디에 무엇을 놓을지만 본다
pwsh install\deploy_obsidian_plugin.ps1 -Language ko
```

**작업공간 표지는 3) 의 부트스트랩이 심는다** — 루트의 `CLAUDE.md` · `GEMINI.md` 쌍이다(체계 `v8.169`).
**세션 재개 폴더(`session_handoff/`)는 미리 만들지 않는다** — 첫 재개 문서를 쓸 때 생긴다. 빈 폴더는 규격이 금지하고([체계 §2.1]<!--r675127520621-->) git 에도 안 남는다.
종전 이 자리의 «재개 폴더를 만든다» 걸음은 표지가 그 폴더이던 때의 것이다 — 공개본을 처음 받은 세션이 짚었다(2026-10-27).

**CLI 마다 «심는 것» 과 «도는 것» 이 다르다** — 3) 뒤에 이것이 남는다.

| CLI | 남은 걸음 |
|---|---|
| **Claude** | `/plugin marketplace add <repo 경로>` → `/plugin install ai-vv-dev` — **이 순서다**(최초 1회) |
| **Codex** | 🔴 `codex` 첫 화면의 *「New hook - review required」* 에서 **`Trust all and continue`** — 안 고르면 감시가 **조용히 꺼진다** |
| **Antigravity** | 승인이 없다. 대신 **틀리면 오류 없이 꺼진다** — 안 돌면 `adopt_in_new_workspace §1-3` 의 증상 셋을 본다 |

### 1.2 이미 선 장치인데 «낡았다» [doc-adopt §1.2]<!--t836586001482-->

**「기존 장치」가 두 뜻이라 여기서 가른다** — 배포가 최신이면 [doc-adopt §2]<!--r316137370207--> 로 바로 간다.

```powershell
git -C <ai_agent_skills> pull
pwsh install\install.ps1            # 신규 skill · Antigravity(copy) · directives · transform
pwsh install\install.ps1 -Prune     # 삭제·개명을 pull 했다면
# Claude 는 /reload-plugins — 그 명령이 없는 판이면 /reload-skills
pwsh install\deploy_obsidian_plugin.ps1 -Language ko   # Obsidian 플러그인을 쓰면 — 다시 놓아야 새 판이 뜬다(Obsidian 에서 껐다 켠다)
```

**이 걸음을 빠뜨리면 새로 만든 skill 자체가 그 장치에서 안 보인다.**
Antigravity 는 copy 배포라 특히 그렇다 — 목록은 조용하고 호출만 실패한다.

### 1.3 작업공간 «자신» 의 설정 — project 축이 아니다

**저장소 루트에 `.doccheck.json` 을 두기로 했으면 «작업공간 루트에도» 같은 것을 둔다.**
한쪽에만 두면 **문서와 답변이 다른 잣대로 재진다** — 답변 검사(`hook H5`)는 작업공간 루트를 본다.

**임계값만이면 대개 두지 않는다** — 기본값이 곧 현재 동작이다([doc-seed §4.1]<!--r737479398039-->).

---

## 2. G2 · 규격 저장소가 이 작업공간에 있나 [doc-adopt §2]<!--t316137370207-->

**없으면 아래 `<ai_agent_skills>` 명령을 부를 길도, 문서가 그 저장소를 가리키는 상대 링크도 서지 않는다.**

| 그 저장소가 | 무엇을 하나 |
|---|---|
| **다른 작업공간에 있다** | 링크로 잇는다 — 다시 clone 하지 않는다([ADR-0036](../../documents/Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->) |
| **이 장치에 아예 없다** | 🔴 **clone 이 먼저다** — 링크는 가리킬 원본이 있어야 선다 |
| **Claude 에서 marketplace 로만 깔았다** | 여기 오지 않는다 — [doc-adopt §0]<!--r322428296055--> 의 G0 «두 줄 채택» 이 깐 사본을 규격 저장소로 쓴다 |

```powershell
# 다른 작업공간에 있다 — 자리는 «사람이» 준다(도구가 고르지 않는다)
pwsh <규격저장소>\install\install.ps1 -LinkSpecRepoInto C:\<작업공간>

# 이 장치에 아예 없다 — clone 뒤에 [doc-adopt §1]<!--r272759132355--> 로 돌아간다
git -C C:\<작업공간> clone <이 저장소>
```

- **멱등이다** — 이미 같은 곳을 가리키면 아무것도 안 한다
- **끊어지면 세션 시작에 `hook H1` 이 알린다** — 다만 **배포 뒤에만** 돈다([doc-adopt §1]<!--r272759132355--> 이 먼저인 이유다)
- **지울 때는 링크만 뗀다** — `Remove-Item -Recurse` 는 **가리키던 원본까지 지운다**
- **링크는 설치기로 건다 — 설치기는 설정 폴더 바꿈(`CLAUDE_CONFIG_DIR`)을 따르지 않고 기본 설정 폴더에 쓴다.**
  설정 폴더를 바꿔 실제 설정을 건드리지 않으려는 환경이면 링크를 고르기 전에 사람에게 이 사실을 알린다(지원 범위 안내의 «Claude 설정 폴더 바꾸기» 한계).

```powershell
[System.IO.Directory]::Delete('C:\<작업공간>\<저장소 폴더>')    # 링크 이름은 원본 폴더 이름과 같다
```

---

## 3. G3 · 이 project 는 어느 상태인가 [doc-adopt §3]<!--t237446180684-->

**폴더 이름이 아니라 «상태» 가 가른다.** 한 명령이 그 상태를 찍는다.

```powershell
python <ai_agent_skills>\scripts\check_docs.py --root <project> --print-config
```

값과 **출처**가 함께 나온다. 출처가 **「없다 — 모름」** 이면 아직 이 체계를 따르지 않는 것이다.

| `doc_system_version` | `documents/` | 가는 곳 |
|---|---|---|
| ⬜ 없다 — 모름 | ⬜ 없다 | [`doc-seed`](../doc-seed/SKILL.md) |
| ⬜ 없다 — 모름 | 🟢 있다 | [`doc-migrate`](../doc-migrate/SKILL.md) |
| 🟢 있다 | — · `검사 D46` 이 **밀렸다** | [`doc-edition`](../doc-edition/SKILL.md) |
| 🟢 있다 | — · 최신 | [`doc-work`](../doc-work/SKILL.md) — 채택은 끝났다. 일상이다 |

**「없는 것은 «최신» 이 아니라 «모름» 이다」** — 그래서 이 열쇠가 판정의 축이 된다([SR-91]<!--r920698034488-->).

### 3.1 🔴 문서가 «반쯤» 있다 — 이분법이 안 받는 자리

`documents/` 는 있는데 규격 밖이거나, 규격 폴더가 일부만 있는 project 가 실제로 많다.

**판정 한 줄 — «옮길 것이 있나».**

| 그 project 에 | 가는 곳 | 왜 |
|---|---|---|
| 자리를 **옮겨야 할 문서가 있다** | `doc-migrate` | 재분류가 **일의 본체**다 |
| 빈 자리만 있고 옮길 것이 ⬜ 없다 | `doc-seed` | 멱등이라 **있는 파일은 안 건드린다** |

**섞지 않는다** — 빈 project 에 옮김 절차를 밟으면 [체계 §11.2]<!--r978976547801--> 의 2단계(백업 복사)부터 성립하지 않는다.

### 3.2 이미 «따르는» project 를 새 장치에서 연다 [doc-adopt §3.2]<!--t532876151960-->

**가장 흔한데 어느 skill 도 갖지 않던 자리다.** 여기서 끝난다.

**git 에서 뺀 설정은 clone 으로 안 온다** — `.surface_check.json` 이 그렇다(절대경로가 든다).
**표면 검토 대상(`MRS`·`OCD`·`SyRS`·`SDD`)을 가진 저장소마다** 다시 둔다.

```powershell
Set-Content -Path <project>\.surface_check.json -Value '{ "cmd": "<검토기 실행 명령>" }'
python <ai_agent_skills>\scripts\check_all.py --root <project> --quiet
```

- **값은 [doc-adopt §4]<!--r307686968480--> 가 «묻는다»** — 자리표시자를 그대로 두지 않는다
- **요약 «끝 줄» 을 읽는다** — *「갖춰야 할 것이 없다(`검사 D35`)」* 가 거기 뜬다. 표시 언어가 달라도 그 줄에 `D35` 가 찍힌다(알림 이름 `check_all.d35_gaps`).
  경고라 단계 줄은 «통과» 로 보인다
- 검토기가 `agy` 면 `"log_file_arg": "--log-file"` 도 둔다 — 없으면 몫 소진 때 Stop 마다 3분 넘게 막힌다
- **꾸러미 켜기는 장치의 로컬 설정이라 따라오지 않는다** — 새 장치에서는 이 project 에서 다시 켤지 사람에게 묻는다([DD-SK-11]<!--r341076145645-->): `install/enable_repo_plugin.ps1 -Repo <저장소> -DryRun` → 허락 → `-DryRun` 없이

---

## 4. 사람에게 «물을 값» 여섯 [doc-adopt §4]<!--t307686968480-->

**기계가 못 답하는 것은 이 여섯뿐이다.** 게이트 셋이 나머지를 다 받는다.

**자리표시자를 «채워 넣지» 않는다** — `<검토기 실행 명령>` 은
사람에게는 「물어보라」로 읽히지만 **AI 에게는 「채워 넣어라」로 읽힌다.** 지어내면 그 장치에서 안 돈다.

| # | 값 | 언제 묻나 | 어떻게 묻나 |
|:-:|---|---|---|
| 1 | **project 유형** | seed·migrate **둘 다** | 도구가 셋을 보이게 하고 고르게 한다(아래) |
| 2 | **검토기 실행 명령** | 사슬 문서를 둘 때 | *「이 장치에서 쓰는 검토기와 그 실행 명령」* 을 묻는다 |
| 3 | **따를 규격버전** | 채택 직후 첫 값 | 규격 저장소의 **최신 판**을 보이고 그 값으로 할지 묻는다 |
| 4 | **project 이름** | 폴더 이름이 규격 밖일 때만 | 도구가 **멈추고 안내한다** — `--project-name` |
| 5 | **문서 본문 언어** | seed «앞» | *「문서 본문을 어느 언어로 쓰나」* 를 묻는다 — 한국어가 아니면 값을 먼저 적고 심은 뒤 본문은 [`doc-language`](../doc-language/SKILL.md) 로 넘긴다 |
| 6 | **분류 번호를 켤지** | seed 때만(옮기기 · 판 따라가기에서는 묻지 않는다) | *「사슬 번호의 앞 두 자리를 큰 분류, 뒤 두 자리를 그 분류 안의 순번으로 쓸까요 — 끄면 자릿수를 project 가 고릅니다」* 를 묻는다 |

```powershell
# 1) 유형 — 인자 없이 부르면 심지 않고 셋과 «각각이 만들 것» 을 보여 준다
python <ai_agent_skills>\scripts\seed_docs.py --root <project>

# 3) 따를 판 — 규격 저장소의 최신 변경로그가 그 값이다
Get-ChildItem <ai_agent_skills>\documents\documentation_system\Changelog | Select-Object -Last 3
```

- **1 을 AI 가 고르지 않는다** — 고르면 그 project 의 구조가 **도구의 기본값으로 굳는다**
- **2 에는 템플릿이 없다** — 명령이 **장치마다 다르다.** 실물은 규격 저장소의 것을 본다
- **3 은 `--next` 로 못 만든다** — 첫 값은 `--done` 으로 사람이 정한 값을 친다.
  함정 여섯은 [`doc-edition`](../doc-edition/SKILL.md) 이 갖는다
- **4 는 신설 직후가 고치기 가장 싼 시점이다** — `My-App 2026` 같은 폴더 이름은 **파일명에 공백이 든다**
- **5 를 AI 가 짐작하지 않는다** — 사용자와 나눈 말이 영어여도 문서 언어는 따로 묻는다. 값은 `.doccheck.json` 의 `doc_language` 에 적힌다
- **5 는 seed «앞» 에 적는다** — seed 가 그 값을 읽어 구조 낱말(구역 제목 · 머리글 표 열쇠)을 그 언어 표의 낱말로 심는다([DD-DS-30](../../documents/SDD/040_SDD_documentation_system/031_seed.md)<!--r821061272031-->). 심은 뒤에 적으면 구조 낱말이 한국어로 남는다
- **6 은 켤 때만 적는다** — 켜면 `.doccheck.json` 에 `"chain_id_scheme": "category2_serial2"` 를 적고 `doc-seed` 가 심는 사슬 진입 파일마다 빈 분류표 절을 둔다 · 끄면 아무것도 적지 않는다([DD-SK-22]<!--r342843345185--> · 꼴은 체계 [분류번호]<!--r212515911799-->)
- **6 의 뜻을 AI 가 채우지 않는다** — 분류표의 행(큰 분류와 그 뜻)은 사람이 정한다. 이미 번호를 매긴 project 에는 묻지 않는다(사람 결정 «새 Project에서부터»)

---

## 5. 주인이 있는 갈래 — 한 줄로 넘긴다 [doc-adopt §5]<!--t434387562144-->

**여기 적는 것은 «있는 줄 알게» 하려는 것뿐이다.** 밟는 법은 그 주인이 갖는다.

| 이런 상황이면 | 부를 것 |
|---|---|
| 이 project 를 **상위 제품에 흡수**할 것인가 | `subtree-absorb` 가 **먼저**다 — 흡수 뒤에 문서를 재배치한다 |
| 한 저장소에 **문서 루트가 여럿**인가 | `doc-edition` — 설정과 판을 **루트마다 따로** 밟는다 |
| CLI 를 **나중에 하나 더** 깔았나 | [doc-adopt §1.2]<!--r836586001482--> 로 재배포 · Codex 는 hook 승인 |
| 🔴 **되돌려야 하나** | `doc-migrate` 의 `pre-doc-migration` 태그.<br>**링크는 `Directory.Delete` 로만 뗀다 — `Remove-Item -Recurse` 는 원본까지 지운다** |
| 채택이 **끝났다** — 이제 무엇을 하나 | `doc-work` — 작업의 시작·종료 절차가 거기 있다 |

---

## 6. 갈래 대조표 — 흔히 말하는 «case» 가 어디로 가나 [doc-adopt §6]<!--t360840490391-->

**이 표는 «지름길» 이지 판정이 아니다.** 판정은 [doc-adopt §0]<!--r322428296055--> 의 게이트 셋이 한다.

| 말로 하면 | 밟는 차례 |
|---|---|
| 새 장치 · 같은 작업공간 · 문서 ⬜ | [doc-adopt §1.1]<!--r386942272402--> → [doc-adopt §3]<!--r237446180684--> → `doc-seed` |
| 새 장치 · 같은 작업공간 · 문서 🟢 | [doc-adopt §1.1]<!--r386942272402--> → [doc-adopt §3]<!--r237446180684--> → `doc-migrate` |
| 새 장치 · 규격 저장소가 밖에 있다 | [doc-adopt §1.1]<!--r386942272402--> → [doc-adopt §2]<!--r316137370207--> → [doc-adopt §3]<!--r237446180684--> |
| 기존 장치 · 새 project | 배포가 낡았으면 [doc-adopt §1.2]<!--r836586001482--> → [doc-adopt §3]<!--r237446180684--> |
| 기존/새 장치 · 이미 따르는 project | [doc-adopt §3.2]<!--r532876151960--> 장치별 설정 → 밀렸으면 `doc-edition` |
| 규격 판이 올랐다 | `doc-edition` — 내는 쪽과 따르는 쪽 **둘 다** 그 skill 이다 |

---

## 7. `doc-seed`·`doc-migrate` 와 가르는 선

| 이 skill | 저 둘 |
|---|---|
| **어느 길인가** 를 가른다 | **그 길을 밟는다** |
| 장치·작업공간 축을 **묻는다** | project 축만 본다 |
| 명령 **줄만** 갖는다 | 실행 **순서**를 갖는다 |

**절차를 옮겨 적지 않는 것이 이 skill 의 제약이다** — 옮기면 두 벌이 되어 한쪽이 조용히 낡는다.
설계 근거는 [`SDD_skills`](../../documents/SDD/030_SDD_skills.md)<!--r455557823047--> 의 [채택게이트]<!--r609750303863--> 가 갖는다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 게이트(gate) | 다음으로 갈 길을 가르는 **판정 물음** |
| greenfield / brownfield | 문서가 **없는** / **이미 가진** project |
| 작업공간 | 여러 project 를 담는 폴더. **git 저장소가 아니어도 된다** |
| 링크(directory link) | 규격 저장소를 다시 복사하지 않고 **가리켜 두는** 것 |
| 멱등(idempotent) | 여러 번 돌려도 결과가 같은 것 |
| 자리표시자 | `<검토기 실행 명령>` 처럼 나중에 채울 자리로 남긴 글 |
| 장치별 설정 | 기계마다 값이 달라 **git 에서 빼 두는** 설정. clone 해도 안 따라온다 |
| 표면 검토 대상 | `MRS`·`OCD`·`SyRS`·`SDD` — 밖의 검토자가 문장을 읽는 문서. 사슬 문서 중 시험 문서는 들지 않는다 |
