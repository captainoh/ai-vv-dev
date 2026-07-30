# ai_agent_skills

여러 AI CLI(**Claude Code · Antigravity · Codex**)에서 쓰는 **본인 소유** Skill / Agent / Command / 지침을
**단일 Git 저장소**에서 버전관리하고 장치 간 동기화하기 위한 저장소입니다.

여기에 더해 **AI 와 일하는 방식 자체**(작업 원칙 · 출력 스타일 · 모델 · MCP 연결)도 함께 옮깁니다 → `profiles/`.

> 단일 소스(SSOT) = 이 repo. 글로벌 폴더는 직접 편집하지 않고 CLI별 방식으로 연동합니다 —
> **Codex=junction**(즉시 반영) · **Antigravity=copy**(재배포 필요) · **Claude=플러그인**(`/reload-plugins` 로 반영).

## Quick Start

```powershell
git clone https://github.com/captainoh/ai_agent_skills.git
cd ai_agent_skills
pwsh install/install.ps1 -DryRun     # 계획만 확인 → 실제 배포는 -DryRun 제거
```

> 🔴 **사전 준비·프로필 적용·Claude 플러그인 등록이 더 있습니다.**
> 전체 절차는 **[documents/Guide/install.md](documents/Guide/install.md)** 가 정본입니다.

## 어디부터 읽나

| 순서 | 무엇 | 문서 |
|:---:|---|---|
| 1 | **설치** — 사전 준비부터 부트스트랩까지 | [Guide/install.md](documents/Guide/install.md) |
| 2 | **확인** — 무엇이 보이면 성공인가 · 안 될 때 | [Guide/verify.md](documents/Guide/verify.md) |
| 3 | **일상 운용** — 편집 → 동기화 · 재배포 트리거 | [Guide/workflow.md](documents/Guide/workflow.md) |
| 4 | **지켜야 할 것** — 깨면 어긋나는 규약 | [CLAUDE.md §1 불변식](CLAUDE.md) |

## 무엇을 받고, 무엇은 못 받는가

**받는 것** — 재사용 스킬 · 작업 원칙 · 출력 스타일·모델 · MCP 연결(조건이 맞는 것만) · 다중 CLI 배포기

**못 받는 것** — 일부러 뺐습니다. 권한 목록 · 자격증명·계정 정보 · 자동 메모리 **내용** · 프로젝트 소스 코드 · 외부 스킬

> 🔴 **각 항목의 이유와 정본은 [documents/SyRS/SyRS.md](documents/SyRS/SyRS.md) §3 경계**(SR-20~26)입니다.
> 여기 옮겨 적지 않습니다 — 두 벌이 되면 어긋납니다.

## 디렉터리 구조

```text
skills/         공통 SKILL.md 원본 (3개 CLI 공용)
agents/         Claude 서브에이전트 (.md)
commands/       slash command 원본
directives/     룰/페르소나 (common + CLI별 partial) — 옛 이름 `memory/`
adapters/       포맷 변환 핸들러 (agent md → codex TOML)
overrides/      특정 스킬이 특정 CLI에서만 달라야 할 때(예외)
install/        배포기 (install.ps1 / install.sh) + 프로필 적용기 (bootstrap_profile.ps1)
profiles/       작업방식 프로필 — 배포가 아니라 '적용' 대상
manifest.yaml   타입형 배포 선언 (무엇을→어디로→어떻게)
documents/      설계·요구·절차·결정 → 지도는 documents/README.md
.claude-plugin/ Claude 플러그인 패키징
```

> **`skills/` 와 `profiles/` 의 차이**: 스킬은 **파일을 그 자리에 두면 CLI 가 알아서 읽습니다**(junction·copy 배포).
> 프로필은 파일을 놓는다고 적용되지 않습니다 — 설정은 **병합**해야 하고, MCP 는 `claude mcp add` **명령을 실행**해야 하며,
> 작업 원칙은 작업공간 루트라는 **가변 경로**에 놓여야 합니다. 그래서 배포기가 아니라 별도 적용기가 담당합니다.

## 문서

| 알고 싶은 것 | 볼 곳 |
|---|---|
| **문서 지도** — 어디에 무엇이 있나 | [documents/README.md](documents/README.md) |
| 무엇을 만족해야 하나 · 무엇은 안 하나 | [documents/SyRS/SyRS.md](documents/SyRS/SyRS.md) |
| 배포 구조가 왜 이런가 | [documents/System_Design/typed_manifest_design.md](documents/System_Design/typed_manifest_design.md) |
| 왜 그렇게 정했나 (버린 대안 포함) | [documents/Decisions/](documents/Decisions/) |
| 지금 어디까지 왔나 | [documents/Project_Task.md](documents/Project_Task.md) |
| 이 용어가 무슨 뜻인가 | [documents/glossary.md](documents/glossary.md) |
| **왜** 프로필은 배포가 아니라 적용인가 | [profiles/README.md](profiles/README.md) |
| 작업 원칙 전문 | [profiles/workspace/CLAUDE.template.md](profiles/workspace/CLAUDE.template.md) |
| 자동 메모리 운영 규칙 | [profiles/memory_policy.md](profiles/memory_policy.md) |

> ⚠️ `documents/` 의 계획서·진척서·보고서는 **개발 기록**입니다.
> 폐기된 대안과 그 시점의 사실이 의도적으로 남아 있으므로(작업 원칙 `[21]`),
> **"지금 어떻게 하는가"의 답으로 읽지 마세요.** 그 답은 `documents/Guide/` 에 있습니다.

> 💡 `wiki/` 폴더가 비어 있어도 정상입니다. 이 저장소의 위키는 별도 `Dev_Wiki` 저장소에 보관되며
> git 추적에서 제외돼 있습니다(layout B).

## 버전관리

- repo: SemVer git 태그 + `CHANGELOG.md`
- Claude 네이티브: `.claude-plugin/plugin.json` semver + `marketplace.json`.
  로컬(`directory`) 추가 시엔 **라이브 로딩**이라 편집·신규가 `/reload-plugins` 로 반영됩니다(재설치 불필요).
  릴리스 단위 스냅샷은 원격 git URL 로 추가할 때만 적용됩니다.
- 스킬: `SKILL.md` frontmatter `version:`

---

> 📄 **이 문서가 담지 않는 것** — 절차 전문(→ `documents/Guide/`) · 요구·경계(→ `SyRS`) ·
> 설계 근거(→ `Decisions`) · 아키텍처(→ `System_Design`) · 불변식(→ `CLAUDE.md §1`).
> 근거: 문서 체계 **§3.11.2** — 이 파일은 문서 검사망 밖이므로 **링크만** 담습니다.
