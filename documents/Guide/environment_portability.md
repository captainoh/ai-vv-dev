---
type: guide
updated: 2026-11-17
status: reviewed
tag: t563313518715
source:
  - install/bootstrap_profile.ps1
  - install/install.ps1
  - profiles/mcp/servers.yaml
  - profiles/workspace/CLAUDE.template.md
  - manifest.yaml
  - .gitignore
---

# 환경 이동성 — 다른 장치·새 작업공간에 «다시 세운다»

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **이 문서가 답하는 것** | *"이 작업공간의 환경을 다른 장치에 어떻게 옮기나"* · *"무엇이 따라오고 무엇이 안 오나"* |
| **답하지 않는 것** | **명령 사용법**([install](install.md)<!--r701349874799-->) · **채택 순서**([adopt](adopt_in_new_workspace.md)<!--r915970382932-->) · **문서 폴더 이사**([doc_migration](doc_migration.md)<!--r386066372161-->) |
| **상위** | [SR-05]<!--r936106556288--> 재현 · [SR-08]<!--r780487409877--> 적용 · [SR-20]<!--r974458169538-->~[SR-26]<!--r363013313210--> 경계 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->):
> 🟢 **따라온다** · ⬜ **안 따라온다** — 본문의 강조는 **볼드**가 맡는다

---

## 1. 한 줄 결론 — 「재현」이지 「이식」이 아니다

**이 저장소에는 «지금 장치의 상태를 떠서 보내는» 기능이 없다.** 일부러 없다.

| 갈래 | 무엇 | 이 저장소는 |
|---|---|---|
| **재현**(reproduce) | 저장소에 **적힌 대로** 새 장치에 다시 세운다 | 🟢 **이것을 한다** |
| **이식**(transfer) | 지금 장치의 상태를 **떠서 옮긴다** | ⬜ **하지 않는다** |

[SR-05]<!--r936106556288--> 의 낱말이 *「새 장치에서 규약·설정·MCP 를 **재현**할 수 있다」* 다.
「이식한다」가 아니다.
그 차이를 [SR-20]<!--r974458169538-->~[SR-26]<!--r363013313210--> 일곱이 **경계로 못 박는다**([environment_portability §4]<!--r684467553309-->).

### 1.1 왜 뜨지 않나

**뜨는 순간의 오염까지 함께 가기 때문이다.**

[SR-21]<!--r726447997241--> 이 드는 예가 그것이다 — 일회성 실험으로 허용한 명령이 권한 목록에 남아 있는데,
통째로 옮기면 **새 장치에서 확인 없이 실행된다.**

**방향을 뒤집으면 판정이 선다** — 「지금 상태」가 아니라 **「의도한 상태」를 저장소에 적어 두고**
새 장치가 그것을 읽어 세운다.
두 장치가 갈라져도 **저장소가 옳고 장치가 따라간다.**
상태를 뜨는 방식에서는 어느 쪽이 옳은지가 정해지지 않는다.

---

## 2. 기구 셋 — 무엇이 무엇을 나르나

| 기구 | 명령 | 무엇을 나르나 |
|---|---|---|
| **git** | `git clone` | 저장소 전체 — skill·규약·배포기 |
| **배포기** | `install/install.ps1` | skill·agent·command 를 **CLI 자리에 놓는다** |
| **적용기** | `install/bootstrap_profile.ps1` | 규약·설정·출력 스타일·MCP 를 **적용한다** |

### 2.1 「배포」와 「적용」이 갈리는 근거

**파일을 놓는 것만으로 반영되지 않는 자산이 있다** — [SR-08]<!--r780487409877--> 이 그것을 정한다.

| 자산 | 왜 놓기만 하면 안 되나 |
|---|---|
| `claude/settings.patch.json` | 기존 설정과 **병합**해야 한다 — 덮으면 사용자 설정이 사라진다 |
| `mcp/servers.yaml` | `claude mcp add` **명령을 실행**해야 한다 |
| `workspace/CLAUDE.template.md` | **작업공간 루트**라는 가변 경로에 놓여야 한다 |

**`~/.claude.json` 을 직접 편집하지 않는다** — `machineID`·`userID`·`oauthAccount` 가
같은 파일에 있어 직접 쓰면 **오염된다**([SR-20]<!--r974458169538-->).
반드시 CLI 명령을 경유한다.

### 2.2 적용기가 밟는 다섯 단계

```text
[1/5] Claude 전역 설정      ~/.claude/settings.json 에 patch 를 «병합»
[2/5] 작업공간 설정         <작업공간>/.claude/settings.local.json
[3/5] 작업 원칙 배치        CLAUDE.md · GEMINI.md · 저장소 AGENTS.md 의 «마커 안» 만 교체
[4/5] Output Style 배치     ~/.claude/output-styles/
[5/5] MCP 서버 등록         claude mcp add 를 호출
```

**멱등이다** — 여러 번 돌려도 안전하고 바뀐 것이 없으면 `skip` 만 낸다.

---

## 3. 따라오는 것

### 3.1 `profiles/` — 적용기가 읽는 여덟

| 파일 | 무엇 |
|---|---|
| `workspace/CLAUDE.template.md` | 작업 원칙 전문 — 마커 주입의 원본(SSOT) |
| `claude/settings.patch.json` | 전역 설정 **패치**(병합) |
| `claude/settings.local.patch.json` | 작업공간 설정 패치 |
| `claude/output-styles/readable-explanatory.md` | 출력 스타일 |
| `mcp/servers.yaml` | MCP **선언** — 등록은 명령이 한다 |
| `memory_policy.md` · `README.md` | 운영 규칙 |

### 3.2 변수는 `${WORKSPACE_ROOT}` 하나뿐이다

적용기가 `-WorkspaceRoot` 값으로 치환한다.
그래서 새 장치의 작업공간 경로가 달라도 MCP 의 `requires_path`·`args` 가 따라온다.

**간접층을 두지 않는다** — 한때 `vars:` 에 짧은 별칭을 정의하고 본문이 그것을 참조하게 했는데,
적용기는 `${WORKSPACE_ROOT}` 만 치환하므로 **별칭을 읽는 주체가 아무도 없었다.**
치환되지 않은 리터럴이 그대로 경로로 쓰일 뻔했다(`requires_path` 검사 덕에 사고는 면했다).
**변수의 정의는 적용기 한 곳에만 둔다.**

### 3.3 배포기가 나르는 것

`manifest.yaml` 이 선언한다 — `skills/`·`commands/`·`agents/`·`directives/`·`packaging/`.

**`documents/` 와 `scripts/` 는 배포 대상이 아니다** — 도구는 저장소 «안» 에 산다.

---

## 4. 따라오지 «않는» 것 — 경계 일곱 [environment_portability §4]<!--t684467553309-->

| 요구 | 안 나르는 것 | 왜 |
|---|---|---|
| [SR-20]<!--r974458169538--> | CLI 설정 파일 **전체 동기화** | 장치·계정 고유 값이 섞여 **복사하면 오염된다** |
| [SR-21]<!--r726447997241--> | 권한 목록(`permissions.allow`) | 일회성 실험 명령이 **확인 없이 실행된다** |
| [SR-22]<!--r173552441202--> | 자격증명(`auth.json`·`*.key`·`.env*`) | `.gitignore` 로 제외한다 |
| [SR-23]<!--r696691495862--> | 개인 대화 이력·자동 메모리 **내용** | 운영 **규칙**만 `memory_policy.md` 로 옮긴다 |
| [SR-24]<!--r817421952459--> | MCP 의 **장치 종속 값**(절대경로 등) | 선언에 `enabled: false` 로 두고 **사용자가 등록** |
| [SR-25]<!--r850340688487--> | 외부 배포 플러그인 관리 | 각 업스트림 업데이터에 위임한다 |
| [SR-26]<!--r363013313210--> | **프로젝트 소스 코드** | 이 저장소는 **«방식» 만 담는다** |

**[SR-26]<!--r363013313210--> 의 근거가 특히 세다** — 소스를 담으면 **저장소의 성격이 바뀐다.**

### 4.1 `.gitignore` 가 앞에서 거른다

장치 고유 상태는 **애초에 저장소에 안 들어온다.**

```text
auth.json · oauth_creds.json · *.key · *.pem · .env*
*.sqlite* · history.jsonl · local.config.yaml · *_backup_*
documents/secret/level_1/
```

**`documents/secret/level_1/` 은 «커밋 안 함» 비밀 등급이다**(2026-10-26 · [비밀등급]<!--r657903605243-->) —
그 안의 문서는 clone 으로 새 장치에 오지 않는다. 옮기려면 저장소 밖 길로 손으로 복사한다.

**`local.config.yaml` 이 장치별 차이를 받는다** — `manifest.yaml` 의 `clis.<이름>.<열쇠>` 를
덮어쓰고 git 이 추적하지 않으므로,
**장치별 차이가 공유 설정을 오염시키지 않는다.**

---

## 5. 새 장치에서 «손으로» 둘 것

### 5.1 저장소마다 셋

목록 정본은 [system_internals §6](system_internals.md)<!--r471284716543--> 이다.

| 파일 | 왜 손인가 |
|---|---|
| `.gitattributes` | **가장 값싸고 크다** — 없으면 CRLF 로 떨어져 `검사 E5` 가 대량으로 뜬다 |
| `.surface_check.json` | **장치별 절대경로**라 git 제외 |
| `change_contract.yaml` | 그 저장소 **고유** 연쇄 규칙 |

### 5.2 Claude 세션 안에서 두 줄

**적용기가 자동으로 못 한다** — 세션 밖에서 부를 수 없는 명령이다.

```text
/plugin marketplace add <저장소 경로>
/plugin install ai-vv-dev
```

이후 skill 편집·신규는 `/reload-plugins` 만으로 반영된다.

**1단계를 건너뛰면 `not found in any marketplace` 오류가 난다.**

### 5.3 실패한 MCP 등록

적용기가 등록에 실패한 것을 **명령으로 그대로 찍어 준다** — 사람이 직접 실행한다.

---

## 6. 절차 [environment_portability §6]<!--t219308426757-->

```powershell
# 1) 작업공간을 만들고 clone 한다
New-Item -ItemType Directory -Force C:\<새작업공간>
Set-Location C:\<새작업공간>
git clone <이 저장소> ai_agent_skills
git clone <다른 project> <이름>

# 2) 장치별 값을 연다
Set-Location C:\<새작업공간>\ai_agent_skills
Copy-Item local.config.example.yaml local.config.yaml

# 3) skill 을 각 CLI 자리에 배포한다
.\install\install.ps1 -DryRun
.\install\install.ps1

# 4) 규약·설정·MCP 를 적용한다
pwsh .\install\bootstrap_profile.ps1 -WorkspaceRoot C:\<새작업공간> -DryRun
pwsh .\install\bootstrap_profile.ps1 -WorkspaceRoot C:\<새작업공간>
pwsh .\install\bootstrap_profile.ps1 -WorkspaceRoot C:\<새작업공간> -Validate
```

**`-WorkspaceRoot` 는 필수다** — 없으면 그 자리에서 멈춘다.
순서 전문은 [adopt §1](adopt_in_new_workspace.md)<!--r915970382932--> 이 갖는다.

### 6.1 규격 저장소를 이미 다른 작업공간에 둔 경우

**다시 clone 하지 않는다** — 링크로 잇는다
([ADR-0036](../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308-->).

```powershell
pwsh <규격저장소>\install\install.ps1 -LinkSpecRepoInto C:\<새작업공간>
```

---

## 7. 검증 — `-Validate` 가 재는 것

| 무엇 | 통과 조건 |
|---|---|
| marketplace 등록 | 전역 `settings.json` 에 `extraKnownMarketplaces` 가 있다 |
| 작업 원칙 배치 | `CLAUDE.md`·`GEMINI.md` 에 **마커가 있다** |
| 작업공간 `GEMINI.md` 크기(Antigravity) | 파일 전체가 24,000 바이트 안이다 — 넘으면 앞에서부터 싣는 Antigravity 가 꼬리(부록 A 부터)를 잘라 **실패로 알린다**(2026-09-15 실측 상한) |
| 저장소 `AGENTS.md`(Codex) | 작업공간 바로 아래 저장소마다 구간이 `CLAUDE.md` 와 **같고** 32,768 바이트 안이다 — git 이 추적하는 `AGENTS.md` 는 적용하지 않아 **실패로 알린다** |
| 출력 스타일 | `settings.local.json` 의 `outputStyle` · 실물 배치 |
| MCP | 등록된 목록을 찍는다 |

**「파일이 있다」가 아니라 「마커가 있다」를 잰다** — 파일만 있고 마커가 없으면
**적용기가 만든 것이 아니라 사람이 손으로 쓴 것**이고, 다음 실행에 덮이지 않는다.

---

## 8. 층이 셋이다 — 어느 층에서도 «복사하지» 않는다

**전역·작업공간·project 셋이 하는 일이 다르고, 고치는 법도 층마다 다르다.**
위 둘은 배포기·적용기가 세우고 **셋째만 사람이 직접 쓴다** —
셋 다 이름이 `CLAUDE.md` 라 **어느 층인지 모르면 정확히 거꾸로 하게 된다.**

**전문은 [적용 범위](application_scope.md)<!--r389222983588--> 가 갖는다** —
층별 기구 · 마커가 다른 근거 · skill 의 3층 · [SR-61]<!--r805214130710--> 의 범위별 판정이 거기 있다.
여기 옮겨 적으면 두 벌이 되어 갈라진다.

## 변경이력

- **2026-11-17** — `-Validate` 의 작업공간 `GEMINI.md` 크기(Antigravity 상한 24,000) 한 줄을 더했다(대기열 `Q-376` · 요구 SR-219 · Claude Opus 5.5).

- **2026-10-27** — plugin 이름을 `ai-vv-dev` 로 바꿨다(public_release 결정 11 — 공개 저장소 이름에 맞춘다). 날짜 붙은 옛 기록 줄은 «(현 …)» 로 덧붙였다.

- **2026-09-26** — 적용 3단계 출력 예와 검증 표에 저장소 `AGENTS.md`(Codex)를 더했다 — [profile_bootstrap Phase 15](../Implementation/deploy/profile_bootstrap/feature_task/phase_15.md)<!--r336902614866-->

- **2026-09-09** — 최초 작성. 흩어져 있던 세 자리를 한 장에 모았다 —
  절차는 [install §4](install.md)<!--r701349874799--> 에,
  순서는 [adopt §1](adopt_in_new_workspace.md)<!--r915970382932--> 에, 경계는 `SyRS §3` 에 있었다.
  **어디에도 없던 것이 둘이다** — **「재현 vs 이식」의 틀**과 **경계 일곱의 전수**다.
  *「왜 통째로 안 옮기나」* 는 새 장치를 세우는 사람이 가장 먼저 묻는 물음인데
  그 답이 요구 문서에만 있었다.
  **「배포기 vs 적용기」** 도 스크립트 주석에만 있어 `Guide/` 로 내려온 적이 없다.

- **2026-09-09 (2차)** — **§8 의 3층 표 둘을 [적용 범위](application_scope.md)<!--r389222983588--> 로 옮겼다.**
  그 문서가 층별 기구와 [SR-61]<!--r805214130710--> 판정까지 갖게 되어 **정본이 그쪽**이다.
  여기는 *「셋이 다르고 고치는 법도 다르다」* 한 줄과 포인터만 남긴다(SSOT).

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 재현(reproduce) | 저장소에 **적힌 대로** 새 장치에 다시 세우는 것 |
| 이식(transfer) | 지금 장치의 상태를 **떠서 옮기는** 것. 이 저장소는 하지 않는다 |
| 배포기 | 파일을 **자리에 놓는** 도구(`install.ps1`) |
| 적용기 | 놓는 것으로 안 끝나는 자산을 **병합·명령 실행**으로 반영하는 도구 |
| 패치(patch) | 남의 설정에 **우리 값만 얹는** 조각. 통째로 덮지 않는다 |
| 멱등 | 여러 번 돌려도 **결과가 같은** 성질 |
| 마커 | 배포기가 **자기 구간을 알아보는** 표시. 그 안만 덮는다 |
| 장치 고유 값 | `machineID`·절대경로처럼 **그 장치에서만 맞는** 값 |
| 경계(boundary) | **하지 않는 것**을 적은 요구. `SyRS §3` 이 갖는다 |
