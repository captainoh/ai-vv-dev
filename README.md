# ai_agent_skills

**여러 AI CLI 를 쓰면서 «작업 방식» 을 한 곳에서 관리하고 장치 간에 옮기기 위한 저장소입니다.**

---

## Overview

AI CLI 를 두 개 이상 쓰면 스킬·규약이 **CLI 마다 따로 쌓이고, 장치를 바꾸면 처음부터 다시 세팅**해야 합니다.
이 저장소는 그 실체를 **하나로 고정**하고, 각 CLI 에는 **링크·복사·병합** 중 맞는 방식으로 내보냅니다.
그래서 **한 번 편집하면 3개 CLI 에 반영**되고, **새 장치에서 명령 두 개로 작업 방식이 재현**됩니다.

| 한눈에 | |
|---|---|
| **대상 CLI** | Claude Code · Antigravity · Codex |
| **세 가지 기능** | **(1) 배포** — 스킬·에이전트·명령어를 3개 CLI 로 내보냅니다<br>**(2) 적용** — 작업 원칙·출력 스타일·모델·MCP 연결을 새 장치에 되살립니다<br>**(3) 문서 체계** — 문서의 위치·형식·수명주기를 규칙으로 고정하고, 지켜지는지 기계가 봅니다 |
| **옮기지 않는 것** | 자격증명 · 권한 목록 · 장치 종속 값 · 프로젝트 소스 코드 |
| **핵심 장치** | [`manifest.yaml`](manifest.yaml) 이 **선언**하고 [`install/`](install/) 의 **두 스크립트**가 실행합니다 |
| **검증 상태** | 🟢 **3개 CLI 실구동 PASS** (2026-06-14) · 프로필 적용은 **새 장치 검증이 남아 있습니다** |

> 🔴 **왜 «배포» 와 «적용» 이 나뉘나** — 스킬은 파일을 그 자리에 두면 CLI 가 알아서 읽습니다.
> 반면 설정은 **병합**해야 하고, MCP 는 **명령을 실행**해야 하며, 작업 원칙은 **작업공간 루트라는 가변 경로**에 놓여야 합니다.
> 놓기만 해선 반영되지 않는 것이 있어 실행 경로가 둘입니다 →
> [이유](profiles/README.md) · [구조](documents/System_Design/typed_manifest_design.md) §13

### 이 저장소가 푸는 문제

AI CLI 를 두 개 이상 쓰면 같은 것이 **CLI 마다 따로 쌓입니다.**

| 문제 | 그대로 두면 |
|---|---|
| 스킬·규약이 CLI 별 글로벌 폴더에 흩어진다 | 같은 스킬을 세 번 고치고, 결국 **세 판이 서로 어긋난다** |
| 각 CLI 의 배포 방식이 다르다 | 어디에 무엇을 놓아야 하는지 매번 찾아야 한다 |
| 장치를 바꾸면 처음부터 다시 세팅 | 작업 원칙·MCP 구성이 **머릿속에만** 있어 재현되지 않는다 |
| 개인 설정과 공유할 규약이 섞여 있다 | 자격증명·장치 경로가 함께 옮겨가 **오염된다** |

**해결 방식**: 실체를 이 저장소 **하나**로 고정하고, 각 CLI 로는 **링크·복사·병합** 중 맞는 방식으로 내보냅니다.
글로벌 폴더는 직접 편집하지 않습니다.

> 설계 근거와 버린 대안은 [ADR-0003](documents/Decisions/0003_single_repo_typed_manifest.md) 이 갖습니다 —
> *"CLI 별로 복제하고 LLM 이 주기 동기화"* 안을 왜 기각했는지도 거기 있습니다.

### 무엇을 할 수 있게 되나

- **한 번 편집 → 3개 CLI 반영.** 스킬 하나를 고치면 배포기가 각 CLI 방식으로 내보냅니다
- **새 장치 재현.** clone 후 명령 두 개로 스킬·작업 원칙·출력 스타일·MCP 를 되살립니다
- **작업 원칙이 갈라지지 않는다.** 한 템플릿에서 여러 CLI 의 로드 파일에 **동시 주입**합니다 —
  손으로 맞추던 시절에 실제로 한 달 가까이 어긋난 적이 있습니다
- **경계가 지켜진다.** 자격증명·권한 목록·장치 종속 값은 **일부러 옮기지 않습니다**

### 어떻게 동작하나

**실행 경로가 둘입니다.** 자산의 성질이 달라서입니다.

```text
[편집]   이 저장소  ← 실체는 여기 하나뿐 (SSOT)
              │
      ┌───────┴────────────────────────┐
      │ skills/ agents/ commands/      │ profiles/
      │ directives/                    │ (설정·MCP·작업 원칙)
      ▼                                ▼
[배포] install/install.ps1      [적용] install/bootstrap_profile.ps1
      manifest.yaml 선언대로            -WorkspaceRoot <작업공간>
      파일을 «놓는다»                   병합 · 치환 · 명령 실행
      ┌──────┼─────────┐                  │
   Codex  Antigravity Claude               ├─ 설정 patch 병합
  junction   copy    플러그인              ├─ 작업 원칙 merge-block 주입
 (즉시반영)(재배포필요)(/reload-plugins)    └─ claude mcp add 실행
```

- **`manifest.yaml` 이 선언**하고 **배포기가 실행**합니다. 배포 방식이 6종(`junction`·`copy`·`copy-file`·`merge-block`·`transform`·`none`)이라 **CLI 별 차이를 선언으로 흡수**합니다
- `profiles/` 는 그 선언에서 **`mode: none`** 입니다 — *"등록을 잊은 것"* 이 아니라
  **«배포하지 않기로 결정했다»** 를 기계가 읽을 수 있게 남긴 것입니다
- **적용기는 되돌리기 어려운 일**(남의 설정 병합·외부 명령 실행)을 하므로 배포기와 분리돼 있습니다.
  실제 변경 전에 `-DryRun` 으로 계획만 볼 수 있습니다
- 전체 배포 매트릭스는 [설계 문서](documents/System_Design/typed_manifest_design.md) §12 ·
  **적용기 구조**는 같은 문서 [§13](documents/System_Design/typed_manifest_design.md) ·
  CLI 별 파일 구조는 [`documents/Reference/`](documents/Reference/) 가 갖습니다

### 무엇이 아닌가

| 아닌 것 | 왜 |
|---|---|
| 스킬 **마켓플레이스** | **본인이 만들고 소유한** 자산만 둡니다. 외부 배포 플러그인은 각 업스트림에 위임 |
| **프로젝트 소스 코드** 저장소 | 이 저장소는 **«방식»만** 담습니다 |
| AI CLI **설치 도구** | 이미 설치된 CLI 의 경로에 자산을 **배포만** 합니다 |
| 설정 파일 **전체 동기화** | 장치·계정 고유 값이 섞여 있어 복사하면 오염됩니다. 바꿔야 할 키만 병합 |

> 경계의 정본은 [`documents/SyRS/SyRS.md`](documents/SyRS/SyRS.md) **§3**(SR-20~26)입니다.
> 여기 옮겨 적지 않습니다 — 두 벌이 되면 어긋납니다.

### 현재 상태

- **3개 CLI 실구동 검증 전부 PASS** (2026-06-14) → [검증 결과](documents/Integration_Test/results/2026-06-14.md)
- 배포되는 스킬은 [`skills/`](skills/) 에 있고, 무결성은 `install/install.ps1 -Validate` 가 점검합니다
- 🔴 **프로필 적용은 이 장치에서만 검증됐습니다.** 「이식하지 않기로 한 것이 정말 안 넘어가는가」와
  「새 장치에서 규약이 실제로 로드되는가」는 **다른 장치가 있어야 확인됩니다** →
  [설계 문서 §13.6](documents/System_Design/typed_manifest_design.md)
- 진행·예정은 [`documents/Project_Task.md`](documents/Project_Task.md) 가 정본입니다

---

## Quick Start

```powershell
git clone https://github.com/captainoh/ai_agent_skills.git
cd ai_agent_skills
pwsh install/install.ps1 -DryRun     # 계획만 확인 → 실제 배포는 -DryRun 제거
```

> 🔴 **사전 준비 · 프로필 적용 · Claude 플러그인 등록이 더 있습니다.**
> 전체 절차는 **[documents/Guide/install.md](documents/Guide/install.md)** 가 정본입니다.

## 어디부터 읽나

| 순서 | 무엇 | 문서 |
|:---:|---|---|
| 1 | **설치** — 사전 준비부터 부트스트랩까지 | [Guide/install.md](documents/Guide/install.md) |
| 2 | **확인** — 무엇이 보이면 성공인가 · 안 될 때 | [Guide/verify.md](documents/Guide/verify.md) |
| 3 | **일상 운용** — 편집 → 동기화 · 재배포 트리거 | [Guide/workflow.md](documents/Guide/workflow.md) |
| 4 | **지켜야 할 것** — 깨면 어긋나는 규약 | [CLAUDE.md §1 불변식](CLAUDE.md) |

## 디렉터리 구조

| 폴더·파일 | 무엇 |
|---|---|
| [`skills/`](skills/) | 공통 `SKILL.md` 원본 — **3개 CLI 공용** |
| [`agents/`](agents/) | Claude 서브에이전트(`.md`). Codex 로는 TOML 로 변환 배포 |
| [`commands/`](commands/) | slash command 원본 |
| [`directives/`](directives/) | 룰·페르소나 — `common.md` + CLI별 partial. 옛 이름 `memory/`([ADR-0002](documents/Decisions/0002_memory_asset_rename.md)) |
| [`adapters/`](adapters/) | 포맷 변환 핸들러 (agent md → Codex TOML) |
| [`overrides/`](overrides/) | 특정 스킬이 특정 CLI 에서만 달라야 할 때(예외) |
| [`install/`](install/) | 배포기 `install.ps1`·`install.sh` + 프로필 적용기 `bootstrap_profile.ps1` + 원클릭 `sync_all.ps1` |
| [`profiles/`](profiles/README.md) | 작업방식 프로필 — 배포가 아니라 **«적용»** 대상 |
| [`scripts/`](scripts/) | 문서 무결성 검사기 `check_docs.py` |
| [`packaging/`](packaging/) | CLI별 패키징 메타 (Antigravity `plugin.json`) |
| [`documents/`](documents/README.md) | 설계·요구·절차·결정 — **문서 지도는 여기** |
| [`manifest.yaml`](manifest.yaml) | **타입형 배포 선언** (무엇을 → 어디로 → 어떻게) |
| [`CLAUDE.md`](CLAUDE.md) | 이 저장소 작업 지침 + **§1 불변식** |
| [`CHANGELOG.md`](CHANGELOG.md) | 릴리스 이력 |
| [`.claude-plugin/`](.claude-plugin/) | Claude 플러그인 패키징 (`plugin.json`·`marketplace.json`) |
| `local.config.example.yaml` | 장치별 설정 예시 — 복사해 `local.config.yaml` 로 씁니다(gitignored) |

> **[`skills/`](skills/) 와 [`profiles/`](profiles/README.md) 의 차이**:
> 스킬은 **파일을 그 자리에 두면 CLI 가 알아서 읽습니다**(junction·copy 배포).
> 프로필은 놓는다고 적용되지 않습니다 — 설정은 **병합**해야 하고, MCP 는 `claude mcp add` **명령을 실행**해야 하며,
> 작업 원칙은 작업공간 루트라는 **가변 경로**에 놓여야 합니다. 그래서 배포기가 아니라 별도 적용기가 담당합니다.

## 문서

| 알고 싶은 것 | 볼 곳 |
|---|---|
| **문서 지도** — 어디에 무엇이 있나 | [documents/README.md](documents/README.md) |
| 무엇을 만족해야 하나 · 무엇은 안 하나 | [documents/SyRS/SyRS.md](documents/SyRS/SyRS.md) |
| 배포 구조가 왜 이런가 | [documents/System_Design/typed_manifest_design.md](documents/System_Design/typed_manifest_design.md) |
| **적용기는 어떤 구조인가** — 4단계·규약 3층·마커 2종 | [같은 문서 §13](documents/System_Design/typed_manifest_design.md) |
| **왜 그렇게 정했나** (버린 대안 포함) | [documents/Decisions/](documents/Decisions/) |
| CLI별 파일 구조·경로 조회 | [documents/Reference/](documents/Reference/) |
| 되풀이되는 배포 시험 | [documents/Integration_Test/](documents/Integration_Test/Integration_Test.md) |
| 지금 어디까지 왔나 | [documents/Project_Task.md](documents/Project_Task.md) |
| 이 용어가 무슨 뜻인가 | [documents/glossary.md](documents/glossary.md) |
| 문서를 어떤 규칙으로 관리하나 | [documents/documentation_system/README.md](documents/documentation_system/README.md) |
| **왜** 프로필은 배포가 아니라 적용인가 | [profiles/README.md](profiles/README.md) |
| 작업 원칙 전문 | [profiles/workspace/CLAUDE.template.md](profiles/workspace/CLAUDE.template.md) |
| 자동 메모리 운영 규칙 | [profiles/memory_policy.md](profiles/memory_policy.md) |

> ⚠️ `documents/` 의 계획서·진척서·보고서는 **개발 기록**입니다.
> 폐기된 대안과 그 시점의 사실이 의도적으로 남아 있으므로(작업 원칙 `[21]`),
> **"지금 어떻게 하는가"의 답으로 읽지 마세요.** 그 답은 [`documents/Guide/`](documents/Guide/install.md) 에 있습니다.

> 💡 옛 `wiki/` 폴더는 **2026-07-30 에 삭제**됐습니다. 프로젝트 위키는 2026-07-27 부로 동결되어
> 갱신되지 않았고, 그 시점 스냅샷은 별도 `Dev_Wiki` 저장소에 남아 있습니다.
> **현재 사실은 [`documents/`](documents/README.md) 와 코드가 갖습니다.**

## 버전관리

- repo: SemVer git 태그 + [`CHANGELOG.md`](CHANGELOG.md)
- Claude 네이티브: [`plugin.json`](.claude-plugin/plugin.json) semver + [`marketplace.json`](.claude-plugin/marketplace.json).
  로컬(`directory`) 추가 시엔 **라이브 로딩**이라 편집·신규가 `/reload-plugins` 로 반영됩니다(재설치 불필요).
  릴리스 단위 스냅샷은 원격 git URL 로 추가할 때만 적용됩니다.
- 스킬: `SKILL.md` frontmatter `version:`

---

> 📄 **이 문서가 담지 않는 것** — 절차 전문(→ [`Guide/`](documents/Guide/install.md)) ·
> 요구·경계(→ [`SyRS`](documents/SyRS/SyRS.md)) · 설계 근거(→ [`Decisions/`](documents/Decisions/)) ·
> 아키텍처(→ [`System_Design/`](documents/System_Design/typed_manifest_design.md)) · 불변식(→ [`CLAUDE.md §1`](CLAUDE.md)).
> 근거: 문서 체계 **§3.11.2** — 이 파일은 문서 검사망 밖이므로 **Overview 와 링크만** 담습니다.
