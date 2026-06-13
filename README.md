# ai_agent_skills

여러 AI CLI(**Claude Code · Antigravity · Codex**)에서 사용하는 **본인 소유** Skill / Agent / Command / Memory를
**단일 Git 저장소**에서 버전관리하고 장치 간 동기화하기 위한 저장소입니다.

> 단일 소스(Single Source of Truth) = 이 repo. 글로벌 폴더는 직접 편집하지 않고, repo를 가리키는 **Junction**(또는 플러그인 패키징)으로만 연동합니다.

## 설계 문서
- `documents/unified_skill_git_project/typed_manifest_design.md` — **최신 설계(rev.2)**. 결정 근거·워크플로·호환성 포함.

## 디렉터리 구조
```
skills/        공통 SKILL.md 원본 (3개 CLI 공용)
agents/        Claude 서브에이전트 (.md)
commands/      slash command 원본
memory/        룰/페르소나 (common + CLI별 partial)
adapters/      포맷 변환 핸들러 (예: agent md → codex yaml)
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

# 실제 배포 (Junction/merge-block/transform)
pwsh install/install.ps1

# 무결성 점검
pwsh install/install.ps1 -Validate
```
macOS / Linux: `bash install/install.sh` (symlink 사용).

### Claude (플러그인 패키징)
Claude Code에서는 스킬을 **플러그인으로 설치**해 네이티브 버전관리(업데이트 알림)를 받습니다:
```
/plugin marketplace add <workspace>\ai_agent_skills
/plugin install ai-agent-skills
```
> Claude의 스킬은 플러그인으로 로드되므로 `~/.claude/skills`에 junction을 **중복 생성하지 않습니다**(중복로드 방지).
> agents/commands 는 `install.ps1`이 junction으로 배포합니다.

## 일상 워크플로
1. repo에서 직접 편집 → junction 자산은 즉시 반영.
2. `git add/commit/push` (커밋·푸시는 사용자가 직접).
3. 타 장치에서 `git pull` → junction이 이미 가리키므로 자동 반영(`manifest.yaml` 변경 시에만 install 재실행).

## 버전관리
- repo: SemVer git 태그 + `CHANGELOG.md`.
- Claude 네이티브: `.claude-plugin/plugin.json` semver + `marketplace.json` git ref/sha.
- 스킬: `SKILL.md` frontmatter `version:`.

## 범위 밖
- 설정 파일(`settings.json` ↔ `config.toml`) 동기화.
- 외부 배포 플러그인(예: Google `science`) — 각 업스트림 업데이터에 위임.
- 자격증명(`auth.json` 등) — `.gitignore`로 제외.
