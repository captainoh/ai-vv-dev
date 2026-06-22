# ai_agent_skills

여러 AI CLI(**Claude Code · Antigravity · Codex**)에서 사용하는 **본인 소유** Skill / Agent / Command / Memory를
**단일 Git 저장소**에서 버전관리하고 장치 간 동기화하기 위한 저장소입니다.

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
install/       배포기 (install.ps1 / install.sh)
manifest.yaml  타입형 배포 선언 (무엇을→어디로→어떻게)
.claude-plugin/ Claude 플러그인 패키징(plugin.json, marketplace.json)
```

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
- 설정 파일(`settings.json` ↔ `config.toml`) 동기화.
- 외부 배포 플러그인(예: Google `science`) — 각 업스트림 업데이터에 위임.
- 자격증명(`auth.json` 등) — `.gitignore`로 제외.
