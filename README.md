# ai_agent_skills

여러 AI CLI(**Claude Code · Antigravity · Codex**)에서 사용하는 **본인 소유** Skill / Agent / Command / Memory를
**단일 Git 저장소**에서 버전관리하고 장치 간 동기화하기 위한 저장소입니다.

여기에 더해 **AI 와 일하는 방식 자체**(작업 원칙 27개 · 출력 스타일 · 모델 · MCP 연결)도 함께 옮깁니다 → `profiles/`.

> 📦 **이 저장소를 처음 받으셨다면 [HANDOVER.md](./HANDOVER.md) 부터 보세요** —
> 무엇을 받는지 · 무엇을 준비하는지 · 제대로 됐는지 확인하는 법 · 안 될 때 대처법이 정리돼 있습니다.
> (아래 README 는 절차의 정본이자 유지보수자용 문서입니다.)

> 단일 소스(Single Source of Truth) = 이 repo. 글로벌 폴더는 직접 편집하지 않고, CLI별 방식으로 연동합니다 — **Codex=Junction**(즉시 반영), **Antigravity=copy**(재배포 필요), **Claude=플러그인 패키징**(directory 소스 라이브 — `/reload-plugins`로 반영).

## 설계 문서
- `documents/unified_skill_git_project/typed_manifest_design.md` — **최신 설계**. 결정 근거·워크플로·호환성 포함.
- `documents/unified_skill_git_project/pilot_verification_report.md` — 실구동 검증 결과(3개 CLI PASS).

## 디렉터리 구조
```
skills/        공통 SKILL.md 원본 (3개 CLI 공용)
agents/        Claude 서브에이전트 (.md)
commands/      slash command 원본
memory/        룰/페르소나 (common + CLI별 partial)
adapters/      포맷 변환 핸들러 (agent md → codex TOML: agent_md_to_codex_toml)
overrides/     특정 스킬이 특정 CLI에서만 달라야 할 때(예외)
install/       배포기 (install.ps1 / install.sh) + 프로필 적용기 (bootstrap_profile.ps1)
profiles/      작업방식 프로필 — 배포 대상이 아니라 '적용' 대상 (작업원칙 템플릿·설정 patch·MCP 선언)
manifest.yaml  타입형 배포 선언 (무엇을→어디로→어떻게)
.claude-plugin/ Claude 플러그인 패키징(plugin.json, marketplace.json)
```

> **`skills/` 와 `profiles/` 의 차이**: 스킬은 **파일을 그 자리에 두면 CLI 가 알아서 읽는다**(junction·copy 배포).
> 프로필은 파일을 놓는다고 적용되지 않는다 — 설정은 기존 값과 **병합**해야 하고, MCP 는 `claude mcp add` **명령을 실행**해야 하며,
> 작업 원칙은 작업공간 루트라는 **가변 경로**에 놓여야 한다. 그래서 배포기가 아니라 별도 적용기가 담당한다.

## 부트스트랩 (신규 장치)
```powershell
git clone https://github.com/captainoh/ai_agent_skills.git
cd ai_agent_skills

# (사전) YAML 모듈 1회 설치
Install-Module powershell-yaml -Scope CurrentUser

# 변경 없이 계획만 확인
pwsh install/install.ps1 -DryRun

# 실제 배포 (junction/copy/merge-block/transform)
pwsh install/install.ps1

# 무결성 점검
pwsh install/install.ps1 -Validate
```
macOS / Linux: `bash install/install.sh` (symlink 사용).

### 작업방식 프로필 적용 (선택 — 규약·설정·MCP까지 옮길 때)

위 `install.ps1` 은 **스킬·에이전트·명령어**를 배포한다.
작업 원칙 27개·출력 스타일·모델·MCP 구성까지 새 장치에 재현하려면 아래를 이어서 실행한다.

```powershell
# 계획만 확인
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로> -DryRun

# 실제 적용 (설정 병합 · CLAUDE.md/GEMINI.md 주입 · MCP 등록)
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로>

# 점검
pwsh install/bootstrap_profile.ps1 -WorkspaceRoot <작업공간-경로> -Validate
```

| 옵션 | 뜻 |
|------|-----|
| `-WorkspaceRoot` | **필수**. 작업공간 루트. `${WORKSPACE_ROOT}` 치환값 |
| `-DryRun` | 변경 없이 계획만 출력 |
| `-SkipMcp` | MCP 등록 건너뜀 |
| `-Validate` | 적용 결과 점검 |

- **멱등**이다. 여러 번 돌려도 안전하고, 바뀐 것이 없으면 `skip` 만 출력한다.
- `CLAUDE.md`·`GEMINI.md` 는 **merge-block** 으로 주입한다 — 마커 안(작업 원칙)만 교체하고
  마커 밖(변경이력·부록 A·CLI 고유 메모)은 손대지 않는다. 원칙을 고치려면 `profiles/workspace/CLAUDE.template.md`(SSOT)를 고치고 다시 실행한다.
- **권한 목록(`permissions.allow`)은 이식하지 않는다.** 일회성 실험 명령이 섞이면 새 장치에서 확인 없이 실행되기 때문이다 — 각자 축적한다.
- MCP 는 `requires_path`·`requires_command` 가 없으면 **건너뛴다**. 프로젝트 소스를 함께 옮기지 않은 장치에서는 그것이 정상이다.

### Claude (플러그인 패키징)
Claude Code에서는 스킬을 **플러그인으로 설치**해 네이티브 버전관리(업데이트 알림)를 받습니다.
**반드시 1)marketplace add → 2)install 순서**로 실행합니다. 1단계를 건너뛰면 `'ai-agent-skills' not found in any marketplace` 오류가 납니다.
`<repo-경로>`는 clone한 실제 경로로 바꾸세요(예: `D:\AI_WorkSpace\ai_agent_skills`):
```
/plugin marketplace add <repo-경로>
/plugin install ai-agent-skills
```
> Claude의 skills·agents·commands는 **플러그인 번들로 로드**되므로 `~/.claude/`에 junction을 생성하지 않습니다(중복로드 방지). `install.ps1`은 Claude에 대해 `CLAUDE.md` merge-block만 수행합니다.
> 스킬 편집·신규 추가는 **directory 소스 라이브 로딩**이라 `/reload-plugins`(또는 새 세션)만으로 반영됩니다 — 재설치 불필요(최초 1회만 위 marketplace add+install).

## 일상 워크플로
> **재시작/reload 없는 즉시 반영은 "Codex(junction) + 기존 스킬 *내용* 편집" 조합에만 성립합니다.** Antigravity(copy)는 install 재배포가, Claude(plugin·directory 소스 라이브)는 `/reload-plugins`가 필요합니다. 신규 스킬 추가는 Codex·Antigravity는 install이 필요하나 Claude는 `/reload-plugins`만으로 됩니다.

> **권장(원클릭 동기화)**: 편집 후 `pwsh install/sync_all.ps1` 한 번이면 ① 배포(install.ps1) → ② `-Validate` 검증 → ③ Claude 후속 안내까지 한 사이클로 처리한다. 삭제·개명 정리는 `pwsh install/sync_all.ps1 -Prune`(실삭제 전 후보 미리보기 자동). 미리보기만 보려면 `-DryRun`. 아래는 그 내부에서 일어나는 단계 설명이다.

1. repo에서 직접 편집.
   - **Codex**(junction): 기존 스킬의 *내용* 편집만 즉시 반영.
   - **Claude**(plugin·directory 소스 라이브): `/reload-plugins`(또는 새 세션)만으로 반영 — install/재설치 불필요.
   - **Antigravity**(copy): 즉시 반영 안 됨 → 아래 install.ps1 재배포 필요.
2. **`install.ps1` 재실행이 필요한 경우** (아래 중 하나라도 해당):
   - 스킬/커맨드/에이전트 **신규 추가** ← Codex도 신규 per-item junction 생성 위해 필요
   - **Antigravity 스킬 내용** 편집 반영(copy 재복사)
   - `manifest.yaml` 변경
   - `memory/*.md` 변경(merge-block 재주입)
   - `agents/*.md` 변경(transform TOML 재생성)
   - **Claude**는 install.ps1 대상이 아님 — `/reload-plugins`(또는 새 세션)만으로 반영(directory 소스 라이브, 재설치 불필요).
   - ⚠️ **스킬/에이전트 삭제·개명은 일반 install로 자동 정리되지 않습니다.** stale 배포물(gemini copied 실폴더·codex junction·transform TOML)이 남아 계속 로드될 수 있으므로 **`install.ps1 -Prune`** 을 사용하세요(`-Prune -DryRun`으로 삭제 후보 먼저 확인). 안전장치: junction은 링크만, transform은 DO-NOT-EDIT 헤더의 SoT가 사라진 산출물만 제거하며 사용자 수기 파일은 보존.
3. `git add/commit/push` (커밋·푸시는 사용자가 직접).
4. 타 장치에서 `git pull` → **`install.ps1` 재실행**(삭제·개명을 pull했다면 `-Prune` 동반).
   - Codex junction이 가리키는 *기존* 스킬 내용은 pull 즉시 반영되나, 신규 스킬·gemini(copy)·memory·transform 은 install 재실행이, Claude(plugin·directory 소스)는 `/reload-plugins`가 필요하고, **삭제·개명 반영은 `-Prune`** 이 필요합니다.

## 버전관리
- repo: SemVer git 태그 + `CHANGELOG.md`.
- Claude 네이티브: `.claude-plugin/plugin.json` semver + `marketplace.json` plugin `source: "./"`(자기참조). 버전 핀은 마켓플레이스를 git URL로 추가하는 단계의 ref/sha로 수행. **로컬(`directory`) 추가 시엔 라이브 로딩**이라 편집/신규가 `/reload-plugins`로 반영(재설치 불필요); 릴리스 단위 스냅샷은 원격 git URL 추가 시에만 적용([정정 2026-06-22]).
- 스킬: `SKILL.md` frontmatter `version:`.

## 범위 밖

> **[갱신 2026-07-27]** 과거에는 "설정 파일 동기화"가 통째로 범위 밖이었으나,
> `profiles/` + `bootstrap_profile.ps1` 로 **일부가 편입**되었다. 아래는 갱신된 경계다.
> (근거: `decisions/mcp-integration` ADR 의 조건부 채택 — 선언만 SoT, 장치 종속 값은 플레이스홀더, 비밀 비커밋)

**편입됨** — `profiles/` 가 관리한다:
- 작업 원칙(`CLAUDE.md`·`GEMINI.md` 의 마커 구간), 모델·테마·출력 스타일, marketplace 등록, MCP **선언**.

**여전히 범위 밖**:
- **CLI 설정 파일 전체 동기화**(`settings.json` ↔ `config.toml`) — 바꿔야 할 키만 patch 로 병합할 뿐, 파일을 통째로 옮기지 않는다.
  장치·계정 고유 값(`machineID`·`userID`·`oauthAccount`·`installLocation`)이 섞여 있어 복사하면 오염된다.
- **권한 목록(`permissions.allow`)** — 일회성 실험 명령이 섞이면 새 장치에서 확인 없이 실행된다.
- **자격증명**(`auth.json`·`.credentials.json` 등) — `.gitignore` 로 제외.
- **개인 대화 이력·자동 메모리 내용** — 운영 **규칙**만 `profiles/memory_policy.md` 로 옮긴다.
- **MCP 의 장치 종속 값**(conda 환경의 python 절대경로 등) — 선언에 `enabled: false` 로 두고 사용자가 직접 등록.
- **외부 배포 플러그인**(예: Google `science`, hyperframes 스킬) — 각 업스트림 업데이터에 위임(`npx hyperframes skills update`).
