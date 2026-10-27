---
type: sdd
updated: 2026-10-27
status: reviewed
entrypoint: directory
tag: t993724034032
implements: [SR-01, SR-02, SR-03, SR-04, SR-05, SR-06, SR-07, SR-08, SR-09,
             SR-10, SR-11, SR-12, SR-13, SR-14, SR-15, SR-16, SR-61,
             SR-128, SR-129,
             SR-132, SR-133, SR-134, SR-135, SR-136, SR-137, SR-138, SR-139,
             SR-148, SR-149, SR-150, SR-151, SR-152]
source:
  - install/install.ps1
  - install/sync_all.ps1
  - install/bootstrap_profile.ps1
  - manifest.yaml
  - adapters/
---

# 설계 문서: AI CLI 통합 Skill/Agent Git 저장소 — 타입형 manifest 아키텍처

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [`SDD_Top`](000_SDD_ai_agent_skills.md)<!--r480729162539--> — 어느 설계가 어느 Unit 을 받나 |
| **상위** | [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 요구 ID 는 frontmatter `implements` 가 갖는다([체계 §5.2.5]<!--r619387331328-->) |
| **하위** | **Unit `deploy` — Feature 둘.** 목록은 [`Implementation/deploy/`](../Implementation/deploy/) 가 갖는다 |
| **성격** | **갱신** — 배포 층이 살아 있는 동안 고쳐 나간다 |
| **상태** | **구현됨** — `install/` 배포기 **3종**이 돌고 Feature 둘이 실재한다(2026-08-17 정정) · **[§14]<!--r284570143940--> 공개본 내보내기는 설계만 있다**(2026-10-25) |
| **ID 접두** | **`TM`** — 이 설계의 항목은 `DD-TM-NN` 이다([체계 §5.2.5]<!--r619387331328-->) |
| **작성** | 2026-06-13 · Claude Code (Opus 4.8) — 이후 `rev.17` 까지 개정 |
| **선행 문서** | `corrected_structure_and_maintainability.md`(실측 정정판) · `unified_structure_report.md`(초안 · 참조용) |

> **「설계 골격 · 구현 착수 전 · 승인 대기」를 지웠다 (2026-08-17).**
> 그 서술은 2026-06-13 의 사실이고 그 뒤 배포기·적용기가 모두 구현됐다 —
> **문서가 「현재 상태」라 적은 것은 고친 뒤 지운다.**
> 경위: [`deploy_chain`](../Works/deploy_chain/work_plan.md)<!--r813886507332-->

---

## 0.1 어느 절이 어느 요구를 이행하나

> **이행 선언은 [이행선언](../Traceability.md)<!--r122822553334--> §4.2 가 갖는다** (2026-08-28 이동).
> **여기 표를 두지 않는다** 🔴 — 두면 같은 내용이 두 곳이 되어 한쪽만 고쳐진다
> ([체계 §4.4.2](../documentation_system/041_chain.md)<!--r399211200371-->).

> **이 표는 전수를 표방한다** — 요구가 늘었는데 행이 없으면 *"대응이 있다"* 로 잘못 읽힌다.
> **빈칸을 두지 않는다** — 절이 없으면 **「미충족」** 이라 적는다([체계 §5.9]<!--r333758366061--> 정신).
>
> **[SR-03]<!--r252337437180-->·`05`·`06`·`07` 은 본문에 ID 표기가 없었다** — 내용은 다루는데 요구 번호를 적지 않아
> `검사 D13`(사슬 대조)이 어긋남으로 짚었다. 이 표가 그 자리를 메운다.
> 경위: [`deploy_chain`](../Works/deploy_chain/work_plan.md)<!--r813886507332-->

---

## 0. 한눈에 보기 (요약)

- **목표**: Claude Code · Antigravity · Codex 3개 AI CLI의 **본인 소유** Skill/Agent/Command/**Directives**(옛 `Memory` — [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->)를 단일 Git 저장소에서 버전관리하고 장치 간 동기화한다.
- **실행 경로가 둘이다**: **배포기**(`install.ps1` — 파일을 놓는다) · **적용기**(`bootstrap_profile.ps1` — 병합·치환·명령 실행). 놓기만 해선 반영되지 않는 자산(설정 patch·MCP 선언·작업 원칙)이 있어 나뉜다 → **[DD-TM-02]<!--r924630875732-->**
- **채택 구조**: **방식2(공통 디렉터리 / 단일 소스) + 타입형 manifest**. CLI별 복제(방식1)는 드리프트·멀티마스터 문제로 기각.
- **배포**: 동일 포맷 자산은 **Junction**(즉시 반영, 관리자 권한 불필요), 단일파일 룰은 **merge-block**, 포맷이 다른 자산만 **transform 핸들러**(단방향·온디맨드·git 커밋).
- **manifest**: 평면 경로표가 아닌 **`경로 + mode + handler + 조건 + 필드정책`** 타입형 선언. 차이의 약 80%를 선언만으로 흡수, 나머지는 핸들러 위임.
- **버전관리 호환**: 3개 CLI 모두 git/패키지 기반이라 본 설계와 충돌 없음([SDD_deploy §10]<!--r509615461419-->). **Claude 플러그인 패키징 채택** — repo에 `.claude-plugin/plugin.json` + `marketplace.json`(plugin `source: "./"` 자기참조; rev.7 정정 · [§6]<!--r442098046017-->)을 두어 Claude 네이티브 버전관리 UX까지 동시 충족. 버전 핀은 마켓플레이스 git 추가 단계(ref/sha) + `plugin.json` semver로 수행.
- **저장소 위치**: `<workspace>\ai_agent_skills` (OneDrive 비동기화 경로 → Junction 안전). remote: `github.com/captainoh/ai_agent_skills`.

---

## 1. 배경 및 디스크 실측 현황 (win32 / 사용자 `<user>`)

| 항목 | Claude Code (`~/.claude/`) | Antigravity (`~/.gemini/`) | Codex (`~/.codex/`) |
|---|---|---|---|
| Skill 경로 | `skills/<name>/SKILL.md` | `config/plugins/<plugin>/skills/<name>/SKILL.md` | `skills/` (신규 생성, 비어있음) |
| Skill frontmatter | `name`, `description`, **`user-invocable`, `allowed-tools`** | `name`, `description` | 검증 필요(동일 추정) |
| Agent/서브에이전트 | `agents/<name>.md` | 플러그인 단위 | `prompts/` 또는 `AGENTS.md` |
| Command | `commands/<name>.md` | — | `prompts/<name>.md` |
| **directives**(룰·지침) | `CLAUDE.md` | `GEMINI.md` | `AGENTS.md` |
| 설정 | `settings.json`(JSON) | gemini settings | `config.toml`(TOML) |

> **이 행을 «메모리» 라고 부르지 않는다** (2026-07-30 정정).
> 이 세 파일은 **세션 시작에 자동 로드되는 지침**이지 «기억»이 아니다 — [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 가 개명한 근거가 그것이다.
> Claude 하네스가 스스로 쌓는 **자동 메모리**(`~/.claude/projects/<path>/memory/`)와 **다른 것**이다
> → 두 뜻의 구별은 [`Reference/claude_memory_system.md`](../Reference/claude_memory_system.md)<!--r827585985672-->.
> **배포 방식은 [배포매트릭스]<!--r759838578601-->** 가 갖는다(같은 세 파일을 같은 이름으로 부른다).

**핵심 실측 발견**
1. Claude · Antigravity · (추정)Codex가 **동일한 `SKILL.md` 표준**(YAML frontmatter + `scripts/`)을 공유 → 스킬 원본 1벌로 3개 CLI 커버 가능. 차이는 "로드 경로"가 대부분.
2. 단, **frontmatter 필드는 다름**: Claude만 `allowed-tools`·`user-invocable`을 사용. (추가 키는 보통 타 CLI가 무시 → 대개 무해, 엄격검증 CLI만 필터 필요)
3. `~/.gemini/.../science/`의 스킬 39개는 **Google DeepMind 배포 외부 플러그인**(`google-deepmind/science-skills`, 체계 v1.1.0, 자체 업데이터 보유) → **본 저장소 마이그레이션 대상 아님**(업스트림 포크가 되어 충돌·중복 유발).
4. 작업공간의 상위 폴더(`<data>`)는 OneDrive(`C:\Users\<user>\OneDrive`) 비동기화 경로 → **Junction이 클라우드 sync와 충돌하지 않음**(2026-06-13 실측).

---

## 2. 설계 결정과 근거 — `Decisions/` 가 정본이다 [설계결정]<!--t296870413911-->

**결정과 버린 대안은 여기 쓰지 않는다**([체계 §4.4]<!--r426141148480-->: SDD 는 갱신형, 결정은 박제).
설계가 바뀌어 본문을 덮어쓰면(overwrite) **옛 결정 이유가 함께 지워진다.**

| 무엇을 정했나 | 정본 |
|---|---|
| 단일 저장소 + junction 우선 + 타입형 manifest + Claude 플러그인 패키징 | [ADR-0003](../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> |
| 외부 검토 7건 처리(백업 타임스탬프 · `generate_only` · DO-NOT-EDIT · `local.config.yaml` · `copy` fallback) | [ADR-0004](../Decisions/0004_external_review_response.md)<!--r230222463273--> |
| Codex 에이전트 포맷 YAML → **TOML** 정정 | [ADR-0005](../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
| `~/.agents/skills` 단일 경로 통합 **기각** | [ADR-0006](../Decisions/0006_reject_shared_agents_path.md)<!--r473770034705--> |

**결정이 아닌 것은 다른 정본을 갖는다**

| 무엇 | 정본 |
|---|---|
| 글로벌 폴더 직접 편집 금지 — **불변식** | `ai_agent_skills/CLAUDE.md` §1 |
| 설정 파일 동기화 제외 · 외부 플러그인 비포함 — **`boundary`** | [`SyRS §3`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> SR-20[SR-20]<!--r974458169538--> · SR-25[SR-25]<!--r850340688487--> |

---

## 3. 저장소 디렉터리 구조 [저장소구조]<!--t950512311144-->

```text
ai_agent_skills/                       # = <workspace>\ai_agent_skills (생성됨)
├── skills/                            # ★ 공통 원본 (SoT). 3개 CLI 공용 SKILL.md
│   └── <skill_name>/
│       ├── SKILL.md                   # frontmatter(name, description, version, [allowed-tools…])
│       ├── scripts/                   # 실제 엔진 — 절대경로 금지, --input/--output 인자만
│       └── references/ · docs/        # (옵션)
├── agents/                            # Claude 서브에이전트 (.md) — Claude 전용 자산
│   └── <agent_name>.md
├── commands/                          # slash command 원본 (Claude commands ↔ Codex prompts)
│   └── <cmd_name>.md
├── directives/                        # 룰/페르소나 (옛 이름 `memory/` — ADR-0002)
│   ├── common.md                      # 3개 CLI 공통 코어
│   ├── claude.partial.md              # CLI별 차이 조각
│   ├── gemini.partial.md
│   └── codex.partial.md
├── adapters/                          # transform 핸들러 (포맷이 다른 자산용)
│   └── agent_md_to_codex_toml/        # Claude agent(md) → Codex 커스텀 에이전트(TOML) 변환기 (handler.ps1)
├── overrides/                         # 특정 스킬이 특정 CLI에서만 달라야 할 때(예외적)
│   └── <cli>/<skill_name>/SKILL.md
├── profiles/                          # ★ 작업방식 프로필 — 🔴 배포 대상이 아니다(mode: none)
│   ├── README.md                      # 🔴 「왜 배포가 아니라 적용인가」의 정본 — 적용 동작 없음
│   ├── workspace/CLAUDE.template.md   # [적용 3] 작업 원칙 전문 (SSOT) — 작업공간 루트에 merge-block 주입
│   ├── claude/settings.patch.json     # [적용 1] 전역 설정 patch (병합용 — 전체 복사 아님)
│   ├── claude/settings.local.patch.json # [적용 2] 작업공간 설정 patch (출력 스타일)
│   ├── claude/output-styles/*.md      # [적용 4] 출력 스타일 실물 — 매 턴 재주입되는 자리
│   ├── mcp/servers.yaml               # [적용 5] MCP 선언 — `${WORKSPACE_ROOT}` 플레이스홀더
│   └── memory_policy.md               # 자동 메모리 운영 규칙 — 읽기 전용, 적용 동작 없음
│                                      #   └ 파일 7개 ↔ 적용 5단계의 대응은 §13.2
├── install/
│   ├── install.ps1                    # 배포기 — Windows·macOS·Linux(pwsh 7+) (링크/merge/transform, 멱등)
│   │                                  #   └ 링크는 Windows junction · POSIX symbolic link(2026-09-18)
│   ├── install.sh                     # 보조 배포기 (symlink) — copy·copy-file mode 를 못 다룬다
│   ├── bootstrap_profile.ps1          # ★ 프로필 «적용기» — 배포기와 다른 실행 경로 (§13)
│   ├── sync_all.ps1                   # 배포 + 검증 원클릭
│   └── lib/                           # 마커 인식·교체 공통 함수(merge_block.ps1) — 배포기·적용기가 함께 부른다(§13.4.1)
├── scripts/
│   └── check_docs.py                  # 문서 무결성 검사기 (배포 대상 아님 — 저장소 자체 도구)
├── packaging/gemini/plugin.json       # Antigravity 플러그인 등록 메타 (copy-file 대상)
├── documents/                         # 요구·설계·결정·절차 — 문서 지도는 documents/README.md
├── manifest.yaml                      # ★ 타입형 선언 (무엇을→어디로→어떻게)
├── local.config.example.yaml          # 장치별 override 예시 → local.config.yaml (gitignored)
├── CLAUDE.md                          # 이 저장소 작업 지침 + §1 불변식
├── .claude-plugin/                    # ★ Claude 플러그인 패키징 (rev.2)
│   ├── plugin.json                    # name·description·semver version (Claude 네이티브)
│   └── marketplace.json               # git source(ref+sha)로 자기 자신을 플러그인으로 등록
├── .gitignore                         # auth.json, *.sqlite, credentials 제외
├── .gitleaks.toml                     # 비밀값 검사기 예외 — 공개본 관문이 읽는다(§14.5)
├── CHANGELOG.md                       # semver 이력 (최신이 위 — 규칙 [12])
├── LICENSE                            # MIT — 공개본과 함께 나간다
└── README.md                          # 첫 화면 — Overview · Quick Start · 링크만(절차는 documents/Guide/)
```

---

## 4. 타입형 manifest 스키마 (DD-TM-03) [DD-TM-03]<!--t471504244070-->

> **canonical = 실제 `manifest.yaml`** (본 블록은 그 요약·동기본, 이 문서 rev.8 시점 실코드 반영). 세부는 repo `manifest.yaml`를 따른다.

```yaml
version: 1

# 1) CLI 정의 — root 경로, 활성 여부, 스킬 frontmatter 정책
clis:
  claude:
    root: "~/.claude"
    enabled: true
    skill_fm: passthrough            # Claude 전용 필드 보존
    skills_deploy: plugin            # 스킬은 .claude-plugin 패키징으로 로드 → junction 전면 제외
  gemini:
    root: "~/.gemini/config/plugins/local-skills"   # 기본관리 폴더(science 등)와 분리
    enabled: true
    skill_fm: passthrough            # 추가키(version 등) 무해 확인 → strip 불필요(엄격검증 판명 시에만 전환)
  codex:
    root: "~/.codex"
    enabled: false                   # 사용 장치는 local.config.yaml 로 true override(개선 2.6)
    skill_fm: passthrough            # 실로드 PASS(§10.4.1): version 키 수용 → strip 불필요
    # Fallback(개선 2.7): frontmatter 거부 시 skill_fm:{strip:[...]} + skills-codex 를 mode:copy 로 전환

# 2) 배포 규칙 — 각 rule이 mode/handler/조건을 가진다
rules:
  # Antigravity 플러그인 등록용 plugin.json 배치(폴더+plugin.json 스캔, 중앙 레지스트리 없음 — 실측)
  - id: gemini-plugin-manifest
    src: packaging/gemini/plugin.json
    map: { gemini: "plugin.json" }
    mode: copy-file

  # [skills] claude=플러그인(제외). codex=junction(심링크 공식지원, 즉시반영) / gemini=copy(Go 스캐너 symlink 미추적, §10.4.2)
  - id: skills-codex
    src: skills/
    map: { codex: skills }
    mode: junction
    granularity: per-item            # 폴더별 → Codex ~/.codex/skills/.system 보존
  - id: skills-gemini
    src: skills/
    map: { gemini: skills }
    mode: copy                       # 실폴더 복사(즉시반영 불가 → 편집 후 install 재실행)
    granularity: per-item

  # claude commands 는 플러그인 제공 → 제외. codex 만 prompts 로 junction
  - id: commands
    src: commands/
    map: { codex: prompts }
    mode: junction

  # [포맷 상이] Claude agent(md) → Codex 커스텀 에이전트(TOML). (rev.5 정정: skill/yaml → agents/toml)
  - id: agents-as-codex-toml
    src: agents/
    map: { codex: agents }           # → ~/.codex/agents/<name>.toml
    mode: transform
    handler: adapters/agent_md_to_codex_toml
    output_format: toml
    direction: one-way               # SoT(agents/) → 파생물. 역방향 금지
    generate_only: true              # 개선 2.4: 생성만(자동커밋 없음) → 리뷰 후 커밋, CI diff-check
    warn_header: true                # 개선 2.5: 산출물 최상단 DO-NOT-EDIT 헤더 강제

  # [단일파일 병합] 사용자 수기 내용과 마커 블록으로 공존
  - id: directives
    src: directives/common.md
    map:
      claude: "CLAUDE.md"            # ~/.claude/CLAUDE.md
      gemini: "../../../GEMINI.md"   # ~/.gemini/GEMINI.md
      codex:  "AGENTS.md"            # ~/.codex/AGENTS.md
    mode: merge-block
    markers: { begin: "# >>> ai_agent_skills >>>", end: "# <<< ai_agent_skills <<<" }
    overlay: { claude: directives/claude.partial.md, gemini: directives/gemini.partial.md, codex: directives/codex.partial.md }

  # [적용 대상] 배포기가 «의도적으로» 지나친다. 파일을 놓는 것만으로 반영되지 않는 자산이다.
  #   경계와 이유는 §13 · profiles/README.md 가 갖는다.
  - id: profiles
    src: profiles/
    map: {}                            # 배포 대상 없음
    mode: none
    note: "install.ps1 비대상. install/bootstrap_profile.ps1 의 입력."
```

### 배포 모드 정의
| mode | 동작 | 사용 자산 | 권한 |
|---|---|---|---|
| `junction` | repo→글로벌 디렉터리 링크(즉시 반영) | codex skills/commands | 불필요 |
| `copy` | per-item 실폴더 복사(+옵션 `skill_fm.strip`) | gemini skills(symlink 미추적 회피) | 불필요 |
| `copy-file` | 단일 파일 복사 | gemini plugin.json | 불필요 |
| `merge-block` | 마커 사이 블록만 갱신(복사·공존) | directives/룰 파일 | 불필요 |
| `transform` | handler 호출로 포맷 변환 후 산출(단방향·생성만) | agent→codex TOML | 불필요 |
| **`none`** | **아무것도 하지 않는다** — 배포기가 선언을 읽고 **지나친다** | `profiles/`(적용기가 따로 처리 — **[DD-TM-02]<!--r924630875732-->**) | 불필요 |

> **`none` 은 «선언하지 않은 것» 과 다르다.**
> 선언에서 빼면 *"등록을 잊었나"* 와 구별되지 않는다.
> `mode: none` 은 **«배포하지 않기로 결정했다»** 를 기계가 읽을 수 있게 남긴 것이다 —
> `-Validate` 가 미등록 자산을 찾을 때 이 항목을 **누락으로 오탐하지 않는** 근거가 된다.

---

## 5. Workflow — 절차는 `Guide/` 가 정본이다 (DD-TM-01) [DD-TM-01]<!--t504749541962-->

**체계 v7.13 이후 절차의 정본은 [`documents/Guide/`](../Guide/install.md)<!--r701349874799--> 다.**
이 절에는 **설계 관점에서만 의미가 있는 것**을 남긴다 — 절차를 여기 다시 적으면 두 벌이 된다([체계 §5.3]<!--r578290112078-->).

| 하고 싶은 것 | 정본 |
|---|---|
| 사전 준비 · 새 장치 부트스트랩 · 프로필 적용 · Claude 플러그인 등록 | [`documents/Guide/`](../Guide/install.md)<!--r701349874799--> |
| 일상 편집 → 동기화 · **재배포 트리거** · 신규 스킬/CLI · transform 빌드 | [Guide/workflow.md](../Guide/workflow.md)<!--r812776368279--> |
| 설치 후 확인 · 문제 해결 | [Guide/verify.md](../Guide/verify.md)<!--r285635143294--> |

### 5.1 필수 패키지의 근거 — 왜 그것이 필요한가

설치 명령·확인 방법은 [install §1](../Guide/install.md)<!--r614660224842--> 이 갖는다.
여기 남기는 것은 **각 패키지가 왜 필수인지의 근거**다(코드 추적용).

| 패키지 | 근거(repo) |
|---|---|
| **Git** | repo clone/pull |
| **PowerShell** 5.1+ *(pwsh 7+ 권장)* | `install.ps1` 헤더 `#requires -Version 5.1` |
| **powershell-yaml** 모듈 | `install.ps1`: 모듈 없으면 **즉시 에러** 후 중단 |
| **Python 3.x** | `pilot-hello/hello.py` · `pandoc-slide-optimizer/optimize_slides.py` |
| *(mac/linux)* **bash + yq** | `install.sh`: `command -v yq` |
| **Pandoc** · **python-pptx** *(선택)* | `pandoc-slide-optimizer/SKILL.md` · `optimize_slides.py` 의 graceful skip |

> **CLI 자체의 설치는 범위 밖이다** → [SR-25 계열](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->.
> 이 저장소는 **이미 설치된** CLI 의 글로벌 경로에 배포만 한다.

### 5.2 `install.ps1` 의 내부 동작 — 설계 [적용기내부]<!--t433968925621-->

절차가 아니라 **배포기가 무엇을 하는가**다.

```text
pwsh install/install.ps1
   → $USERPROFILE 감지 → manifest 의 ~ 해석
   → .claude/.gemini/.codex 설치 여부 자동 감지(enabled override)
   → junction 생성 / merge-block 갱신 / transform 핸들러 실행
```

| 스위치 | 무엇을 하나 |
|---|---|
| `-Validate` | frontmatter 스키마 · 중복 name · 댕글링 링크 점검 |
| `-DryRun` | 변경 없이 계획만 출력 |
| `-Prune` | source 에서 삭제·개명된 stale 배포물 제거(안전장치 적용) |

> **최초 1회 `local.config.yaml` 생성**이 필요하다(`local.config.example.yaml` 복사).
> 절차는 [install §2](../Guide/install.md)<!--r823653478601--> 가 갖는다.

### 5.3 transform 은 단방향·온디맨드다 — 설계 원칙 [SDD_deploy §5.3]<!--t989512209874-->

**원칙**: 주기 폴링 ✗ / 양방향 ✗ / **산출물 직접 편집 ✗** — 항상 SoT 에서 재생성한다.
비결정적 생성을 **결정적 아티팩트로 고정**하려고 `git diff` 리뷰 후 커밋한다.

절차는 [workflow §5.2](../Guide/workflow.md)<!--r632889912168--> 가 갖는다.

### 5.4 신규 CLI 추가 — 설계상 고려사항 [SDD_deploy §5.4]<!--t674045653667-->

절차는 [workflow §5.3](../Guide/workflow.md)<!--r540927048433--> 이 갖는다.
여기서는 **설계가 무엇을 허용하는가**만 적는다.

| 새 CLI 가 | 설계상 필요한 것 |
|---|---|
| `SKILL.md` 표준을 따른다 | 기존 rule 의 `map` 에 **한 줄 추가로 끝난다** |
| 포맷이 다르다 | `adapters/<handler>` + `transform` rule 1개 — **스키마는 바뀌지 않는다** |

> **이것이 타입형 manifest 의 검증 기준이다.** 새 CLI 를 붙일 때
> **manifest 스키마를 고치지 않아도 되는가** — [ADR-0003](../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 이 기각한 평면 경로표는 매번 고쳐야 했다.

---


### 5.5 원문과 배포본 — 누가 고치나

**배포된 자리는 «읽는 자리» 다.** 고쳐도 다음 배포가 덮는다(cover).

| 자리 | 무엇을 담나 | 누가 고치나 |
|---|---|---|
| 원문(템플릿) | 규약 본문 · **이름의 원본** | 사람 |
| 배포본 | 규약 본문의 **사본** | **아무도** — 배포기가 덮는다 |

**읽는 사람은 두 자리를 구분하지 못한다** — 화면에 보이는 글은 같기 때문이다.
구분은 **검색 결과가 하나인가**로만 드러난다.

**그래서 절 참조가 여러 자리를 주면 안 된다** — 어느 것이 원본인지 고를 수 없어
사본을 고치고 그 수정이 다음 배포에 사라진다.
운용은 [`OCD`](../OCD/000_OCD_ai_agent_skills.md)<!--r268616193816--> `OC-0008` 이 갖는다.

## 6. 버전 관리 전략 [버전관리전략]<!--t442098046017-->

- **저장소 레벨**: semver Git 태그(`v1.3.0`) + `CHANGELOG.md`(최신이 위, 규칙 WP-12[WP-12]<!--r778184272634-->).
- **Claude 네이티브 레벨 (rev.2, rev.7, rev.17 정정)**: `.claude-plugin/plugin.json`의 semver `version` + `marketplace.json`의 plugin `source: "./"`(자기참조). 버전 핀은 **마켓플레이스를 git URL로 추가하는 단계의 `ref`/`sha`**로 수행(플러그인 source 자체는 상대경로). **로컬 경로(`directory`) 추가 시엔 라이브 로딩**이라 편집/신규가 `/reload-plugins`로 반영된다(`§10.4.3` rev.17 — 과거 "cache 스냅샷·릴리스 단위" 기술은 오류). 원격 git URL 추가 시에만 `ref`/`sha` 핀 기반의 "릴리스 단위" 스냅샷 모델이 적용된다. **repo 태그 push 시 `plugin.json.version`도 함께 올린다**(단일 버전 정책).
- **스킬 레벨**: 각 `SKILL.md` frontmatter `version:` 필드로 개별 추적(Claude 인식, 타 CLI 무시 → 안전).
- **이식성 1순위 규칙**: 스크립트에 절대경로(`C:/Users/...`, `D:/Data/...`) 금지. 데이터 경로는 `--input`/`--output` 런타임 인자로만 받는다. (과거 `SKILL_v8`의 이중 하드코딩이 동기화 최대 걸림돌이었음)
- **CI(후속, GitHub Actions)**: frontmatter 스키마 검사 + 스크립트 lint + `install.ps1 -DryRun` 검증.

---

## 7. 마이그레이션 단계

1. repo 스캐폴딩: [저장소구조]<!--r950512311144--> 구조 + `.gitignore` + `manifest.yaml` 골격 + `install.ps1` 골격.
2. **파일럿 스킬 1개**로 Claude + Antigravity + Codex 동시 junction 검증 + **Codex의 `SKILL.md` 지원 여부 실측**.
3. 검증 성공 시 본인 소유 스킬/에이전트/커맨드를 순차 이관(외부 플러그인 제외).
4. **directives** 조각(`common.md` + CLI별 partial) 구성 및 merge-block 검증.
5. transform 핸들러(필요 시) 추가, CI 도입.

---

## 8. 위험 요소 및 한계

| 항목 | 내용 | 완화 |
|---|---|---|
| ~~Codex SKILL.md 지원 미검증~~ → **해소** | 실로드 PASS(§10.4.1): per-item junction 인식 + `version` frontmatter 수용 + 인사메시지 확인 | (완료) |
| Junction 댕글링 | repo 이동/삭제 시 링크 깨짐 | `install -Validate`로 주기 점검 |
| CLI 업데이터의 글로벌 폴더 덮어쓰기 | Antigravity가 `plugins/` 관리 | CLI 기본관리 폴더와 분리된 `plugins/local-skills`에 junction |
| frontmatter 엄격검증 CLI | 추가 키 거부 가능성 | `skill_fm.strip` 정책으로 필터(copy 모드) |
| transform 비결정성 | LLM 핸들러 산출물 변동 | 단방향·git 커밋·diff 리뷰로 고정 |
| Codex `/subagents` 커스텀 에이전트 미표시 | `~/.codex/agents/*.toml` 배포는 정상인데 `/subagents` UI에 안 떴다(2026-07-30 기록 · 원인 미진단 — [ADR-0005](../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 「결과」) | 파일시스템으로 확인한다 — `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`. 재확인 트리거는 대기열 `Q-12` 가 갖는다 |

## 9. 범위 밖 (Non-Goals) — `SyRS` 가 정본이다 [범위밖]<!--t957727272078-->

`boundary` 진술은 **요구 문서**가 갖는다 → [`SyRS §3`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> **SR-20[SR-20]<!--r974458169538--> ~ SR-26[SR-26]<!--r363013313210--> · SR-29**[SR-29]<!--r499982228672-->.

여기 다시 적지 않는다 — 2026-07-30 대조에서 이 절의 3항목이 **SR-20[SR-20]<!--r974458169538-->·22·25 와 전부 중복**임이 확인됐다.

**[SR-29]<!--r499982228672-->(MCP 를 Claude 밖으로 넓히지 않는다)에 대응하는 설계는 «없다» — 그것이 맞다.**
2026-08-04 에 신설된 `boundary` 이고, **만들지 않기로 한 것**이라 이행 절이 생기지 않는다.
적용 5단계(§7)가 `claude mcp add` **하나만** 부르는 것이 그 결정의 실물이며,
Codex·Antigravity 용 분기는 **일부러 없다** — 그 분기가 곧 [SR-20]<!--r974458169538--> 이 막은
「설정 파일 동기화」로 되돌아간다.
어느 서버를 어느 CLI 에 넣는지는 [install §4.2](../Guide/install.md)<!--r434246425512--> 가 목록으로 갖는다.

> [SR-27]<!--r239583953602-->·[SR-28]<!--r760533883870--> 이 여기 없는 것도 같은 이유다 — 그 둘은 **감시 층**의 `boundary` 라
> [Traceability §4.2](../Traceability.md)<!--r770347958625--> 의 감시 층 행이 갖는다(2026-08-28 에 감시 층 `SDD` 의 `§0` 표에서 옮겨 갔다).

---

## 10. CLI별 호환성 판정 [SDD_deploy §10]<!--t509615461419-->

> **실측 자료와 검증 결과는 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | 각 CLI 의 파일 구조·포맷·버전 추적 (**현재값**) | [`Reference/claude_structure.md`](../Reference/claude_structure.md)<!--r423836016114--> · [`antigravity_structure.md`](../Reference/antigravity_structure.md)<!--r314771297109--> · [`codex_structure.md`](../Reference/codex_structure.md)<!--r543143367129--> |
> | 파일럿 검증 결과 · 잔여 검증 완료 여부 | [`Integration_Test/results/2026-06-14.md`](../Integration_Test/results/2026-06-14.md)<!--r257430676829--> |
> | 현재 배포 매트릭스 | 아래 **[§12]<!--r759838578601-->** |
>
> **옛 `§10.1`(실측 포맷 나열)은 삭제했다** — `Reference/` 가 같은 내용을 갖고 있고,
> 그 절의 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 가 정정한 낡은 정보**였다.

### 10.1 본 설계와의 호환성 판정

| CLI | 네이티브 버전관리 | 본 설계와의 관계 |
|---|---|---|
| **Claude** | git ref + SHA 핀 + `plugin.json` semver | ✅ **정합** — repo 가 git 이므로 메타파일 2개로 네이티브 UX 를 얻는다([ADR-0003](../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 결정 4) |
| **Antigravity** | 패키지 버전 ↔ `installed_version.json` 분리 추적 | ⚠️ **동등 표준 없음** — junction 미추적이라 `copy` 배포([ADR-0004](../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.7) |
| **Codex** | 스킬 폴더 존재로 인식 · 심링크 공식 지원 | ✅ **정합** — per-item junction. frontmatter 엄격 시 `skill_fm.strip` fallback |

**공통 판정**: 세 CLI 모두 `SKILL.md` 표준을 공유하므로 **단일 원본 + CLI별 배포 방식**이 성립한다(SR-01[SR-01]<!--r510676956053-->·SR-02[SR-02]<!--r606710443839-->).

---

## 11. 외부 검토 반영 — 설계에 남은 것

**처리 결정은 [ADR-0004](../Decisions/0004_external_review_response.md)<!--r230222463273--> 가 정본이다.**
여기에는 그 결과로 **설계가 어떻게 바뀌었는지**만 적는다.

### 11.1 배포 모드 `copy`

| mode | 동작 | 용도 |
|---|---|---|
| `copy` | per-item 복사 + (옵션)`skill_fm.strip` 으로 `SKILL.md` frontmatter 키 제거 | junction 미지원 / frontmatter 엄격 CLI용 **fallback** |

### 11.2 transform 산출물의 버전관리 정책

**배포기는 자동 커밋하지 않는다** — 생성만 한다.

```text
빌드(생성) → git diff 리뷰 → 커밋 → CI 가 "SoT 재생성 결과 vs 커밋된 산출물" diff 검사
```

- 근거는 **결정성 고정**이다 → [ADR-0004](../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.4
- 커밋은 diff 를 리뷰한 «다음» 작업자가 한다 — 누가 하는지는 작업 원칙 [WP-3.11]<!--r251911173712--> 이 정하고 배포기는 정하지 않는다

---

## 12. 배포 매트릭스 — 현재 설계 [배포매트릭스]<!--t759838578601-->

> **조사 기록·기각된 대안은 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | Codex 에이전트 포맷 정정(YAML → TOML) | [ADR-0005](../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
> | `~/.agents/skills` 단일 경로 통합 **기각**과 그 검증 | [ADR-0006](../Decisions/0006_reject_shared_agents_path.md)<!--r473770034705--> |
> | 각 CLI 의 스캔 경로·frontmatter 규격 | [`codex_structure.md`](../Reference/codex_structure.md)<!--r543143367129--> |

| 자산 | Claude | Antigravity | Codex |
|---|---|---|---|
| skills | 플러그인 | **per-item copy**(`plugins/local-skills` — Go 스캐너 symlink 미추적) | **per-item junction**(`~/.codex/skills` — 심링크 공식 지원) |
| agents | 플러그인 | — **(동적)** | **transform → `~/.codex/agents/<name>.toml`** |
| commands / prompts | 플러그인 | — | junction → `~/.codex/prompts` |
| **directives** | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

- **표의 `junction` 은 `manifest.yaml` 의 방식 이름이다**(2026-09-18 기준) — 실제로 놓이는 링크는
  Windows 에서 junction, macOS·Linux 에서 symbolic link 다. 판정은 배포기의 «0. 플랫폼 상수» 가 한다.
- **Antigravity 의 `agents` 가 «—» 인 이유**: 정적 에이전트 파일을 폐기하고 **런타임 동적 오케스트레이션**으로 갔다.
  우리 `agents/` 를 Antigravity 대상에서 제외한 설계가 정확하다.
- **자산명 `directives`**: 옛 이름은 `memory` 였다 → [ADR-0002](../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

---

## 13. 프로필 «적용기» 아키텍처 — 두 번째 실행 경로 (DD-TM-02) [DD-TM-02]<!--t924630875732-->

> **이 절이 없어서 설계도가 절반이었다.** `§1`~`§12` 는 전부 **배포기**(`install.ps1`) 이야기다.
> 이 저장소에는 실행 경로가 **둘** 있다.
>
> | 무엇 | 정본 |
> |---|---|
> | **왜** 배포가 아니라 적용인가 | [`profiles/README.md`](../../profiles/README.md) — 여기 옮겨 적지 않는다 |
> | **무엇을** 만족해야 하나 | [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> SR-08[SR-08]<!--r780487409877-->·09·13~16 · [SR-128]<!--r202652121437-->·[SR-129]<!--r736723529876--> |
> | 실행 **절차·명령** | [`documents/Guide/`](../Guide/install.md)<!--r701349874799--> |
>
> 이 절이 갖는 것은 **구조**다 — 무엇이 무엇을 입력으로 받고, 어떤 제약이 설계에 박혀 있는가.

### 13.1 배포기 ↔ 적용기 구조 대비

| | **배포기** `install.ps1` | **적용기** `bootstrap_profile.ps1` |
|---|---|---|
| 입력 | `manifest.yaml` + 자산 폴더 | `profiles/` (manifest 는 `mode: none` 으로 지나침) |
| 대상 경로 | CLI 글로벌 루트 (**고정**) | 작업공간 루트 (**가변** — 인자로 받는다) |
| 하는 일 | 파일을 **놓는다** | 병합 · 치환 · **명령 실행** |
| 결과 확인 | 파일이 그 자리에 있나 | 설정 **키**가 있나 · MCP 가 **연결되나** |
| 왜 나뉘나 | — | 놓기만 해선 반영되지 않는 자산이 있다 (SR-08[SR-08]<!--r780487409877-->) |

**한쪽으로 합치지 않은 이유**: 적용기는 **되돌리기 어려운 일**(남의 설정 파일 병합, 외부 명령 실행)을 한다.
배포기는 자산을 지우고 다시 깔면 복구된다. **위험 등급이 다른 것을 한 명령에 묶으면 `-DryRun` 의 뜻이 흐려진다.**

### 13.2 적용 5단계와 각 단계의 설계 제약 [적용5단계]<!--t592819346003-->

#### 무엇이 어느 단계로 가나 — **파일 7개 ↔ 단계 5개**

**개수가 맞지 않는다.** 파일 둘은 **적용 동작이 없다** — 이것을 모르면 *"7단계겠지"* 로 오해한다.

| 입력 (`profiles/`) | 단계 | 출력 | 제약 |
|---|:--:|---|---|
| `claude/settings.patch.json` | **1** | `~/.claude/settings.json` | **patch 병합** — 전체 복사 금지 |
| `claude/settings.local.patch.json` | **2** | `<workspace>/.claude/settings.local.json` | **작업공간 단위** 값이라 전역과 섞지 않는다 |
| `workspace/CLAUDE.template.md` | **3** | `<workspace>/CLAUDE.md` **·** `GEMINI.md` **·** 각 저장소 `AGENTS.md`(Codex) | **마커 구간만** · **2개 파일 동시**(SR-09[SR-09]<!--r950549017240-->) · 저장소 쪽은 [DD-TM-06]<!--r216361529123--> |
| `claude/output-styles/*.md` | **4** | `~/.claude/output-styles/` | **전체 파일 교체**(마커 없음) · **이름만 가리키고 실물이 없으면 조용히 기본값으로 돌아간다** |
| `mcp/servers.yaml` | **5** | `claude mcp add` **실행** | `enabled: false` 는 **건너뛴다** |
| `memory_policy.md` | — | **없음** | **읽기 전용 규약** — 사람이 읽는다 |
| `README.md` | — | **없음** | 「왜 적용인가」의 **정본**([`profiles/README.md`](../../profiles/README.md)) |

> **4단계와 2단계는 짝이다 (2026-07-31).** 2단계가 `outputStyle` 에 **이름**을 쓰고
> 4단계가 그 이름의 **실물**을 놓는다. 둘 중 하나만 돌면 **아무 오류 없이 기본 스타일로 돌아간다** —
> SR-14[SR-14]<!--r561515173240--> 가 기록한 *"간접층은 실패를 조용히 통과시킨다"* 와 같은 구조라, `-Validate` 가 **실물 존재를 함께 확인**한다.

> **각 파일이 «무엇을 담는가» 는 여기 적지 않는다** → [`profiles/README.md`](../../profiles/README.md) §구성.
> **축이 다르다** — 그 문서는 **경로** 순으로 *"이 파일이 무엇인가"* 에 답하고,
> 이 표는 **단계** 순으로 *"입력이 어디로 가나"* 에 답한다. 내용을 여기 옮기면 두 벌이 된다.

#### 단계별 설계 제약

`0` 은 사전 점검이므로 번호 밖이다.

| 단계 | 무엇 | 설계 제약 |
|---|---|---|
| **0** | 사전 점검 | PowerShell 7 을 **명시 요구**(`#requires`) — JSON 병합에 `-AsHashtable`(6.0+)이 필요하다. 5.1 에서 `PSCustomObject` 를 재귀 병합하는 코드는 길고 깨지기 쉬워 **실패를 이른 시점으로 당긴다**(SR-12[SR-12]<!--r581489737230-->) |
| **1** | 전역 설정 | `~/.claude/settings.json` 에 **patch 병합**. `~/.claude.json` 은 **직접 쓰지 않는다** — `machineID`·`userID`·`oauthAccount` 가 같은 파일에 있어 오염 위험(SR-20[SR-20]<!--r974458169538-->) |
| **2** | 작업공간 설정 | `<workspace>/.claude/settings.local.json` — **작업공간 단위** 값(출력 스타일)이라 전역과 섞지 않는다 |
| **3** | 작업 원칙 | **merge-block 주입**, 대상 **2개 파일**(`CLAUDE.md`·`GEMINI.md`) — SR-09[SR-09]<!--r950549017240-->. 최초 실행에만 **사용자 소유 뼈대**(변경이력·부록 A)를 만들고 이후엔 마커 구간만 교체. **같은 구간을 각 저장소 `AGENTS.md` 에도 넣는다** — 추적에서 빼고, 이미 추적 중이면 건너뛰고 알린다([DD-TM-06]<!--r216361529123-->) |
| **4** | Output Style | **왜 `CLAUDE.md` 가 아닌가** — `CLAUDE.md` 는 세션 시작에 **한 번** 주입되지만 output style 은 harness 가 **매 턴** 되돌려준다. 형식 규칙처럼 **매번 지켜야 하는 것**은 재주입되는 자리에 두어야 감쇠하지 않는다 |
| **5** | MCP | 반드시 `claude mcp add` **명령을 경유**한다. `enabled: false` 인 선언은 **건너뛴다** — 장치 종속 값이 필요한 서버는 사용자가 직접 등록(SR-24[SR-24]<!--r817421952459-->) |
| 끝 | 잔여 안내 | 슬래시 명령은 CLI 세션 안에서만 동작해 **스크립트가 실행할 수 없다** → 목록으로 알린다(SR-16[SR-16]<!--r450574559537-->) |

**옵션**: `-WorkspaceRoot`(필수) · `-DryRun` · `-SkipMcp`(SR-15[SR-15]<!--r932381583886-->) · `-Validate`(SR-13[SR-13]<!--r848351712714-->).

### 13.3 규약 3층 — 같은 원칙을 왜 세 곳에 두나 [규약3층]<!--t114306707585-->

**중복이 아니다. 로드 시점과 분량이 다르다.**

| 층 | 무엇 | 언제 읽히나 | 분량 |
|---|---|---|---|
| **전역** `directives/common.md` | 요약 | **모든 세션** | 짧게 — 매 세션 토큰을 쓴다 |
| **작업공간** `profiles/workspace/CLAUDE.template.md` | 전문 | 이 작업공간 세션 — Codex 는 **저장소 폴더 세션**([DD-TM-06]<!--r216361529123-->) | 길어도 된다 — 다만 Codex 상한(32,768)과 **저장소 고유 지시가 함께** 그 안이어야 한다 |
| **repo** 각 프로젝트 `CLAUDE.md` | 프로젝트 고유 | 그 저장소 작업 | 그 프로젝트 것만 |

**전문을 전역에 두면 모든 세션이 그 비용을 낸다.**
반대로 전역에 아무것도 없으면 작업공간 밖에서 규약이 사라진다.
그래서 **전역은 «있다는 것을 알리는» 요약**이고, 전문은 작업공간 층이 갖는다.

- 배포 방식도 층마다 다르다 — 전역은 **배포**(`merge-block`, 3개 CLI), 작업공간은 **적용**(가변 경로)

#### 13.3.1 Codex 에는 저장소마다 — 작업공간 층을 저장소 폴더로 내린다 ([SR-128]<!--r202652121437--> · [SR-129]<!--r736723529876--> · DD-TM-06) [DD-TM-06]<!--t216361529123-->

**Codex 는 작업공간 층을 그 «자리» 로 받지 못한다** — 루트 표지가 `.git` 이라, 저장소 폴더에서 연 세션은 그 위의 작업공간 루트를 보지 않는다
([Codex 루트 표지와 상한](../Analysis/codex_agents_md_discovery.md)<!--r270762799194-->).
그래서 같은 마커 구간을 **각 저장소 루트의 `AGENTS.md`** 로 내린다.
결정과 버린 대안은 [ADR-0040](../Decisions/0040_codex_principles_per_repo_local.md)<!--r495858475957--> 이 갖는다.

| 무엇 | 설계 |
|---|---|
| 대상 | 작업공간 루트 **바로 아래**에서 `.git` 을 가진 폴더 — Codex 가 프로젝트 루트로 삼는 자리와 같다. 더 깊이 중첩된 저장소는 대상 밖 |
| 쓰는 것 | `<저장소>/AGENTS.md` 의 **작업공간 마커 구간**([마커2종]<!--r949639983795-->) — `CLAUDE.md`·`GEMINI.md` 와 **같은 바이트**다. 마커 밖은 건드리지 않는다([DD-TM-05]<!--r739298124456-->) |
| 추적 | **하지 않는다** — 적용기가 `.git/info/exclude` 에 `AGENTS.md` 한 줄을 더한다(없을 때만) |
| 이미 추적 중이면 | **쓰지 않고 알린다** — 추적 파일에 쓰면 커밋 대상이 된다 |
| 크기 | 파일 전체가 **32,768 바이트 안** — Codex 가 프로젝트 층을 **합쳐서** 자른다. 넘으면 적용기가 알리고 `-Validate` 가 실패로 본다 |
| 차례 | 마커 구간이 **앞**, 저장소 고유 지시(마커 밖)가 **뒤** — 잘리면 뒤가 잘리므로 크기 판정이 [SR-129]<!--r736723529876--> 를 지킨다 |

**새 단계를 세우지 않는다 — 3단계의 출력 자리가 늘었을 뿐이다.** 입력(템플릿)과 마커가 `CLAUDE.md`·`GEMINI.md` 와 같다.

### 13.4 마커가 2종인 이유 [마커2종]<!--t949639983795-->

| 마커 | 관리 대상 | 형식 |
|---|---|---|
| `# >>> ai_agent_skills >>>` | **전역** 규약 (`directives`) | 주석 기호 — 대상 파일이 여러 형식 |
| `<!-- >>> ai_agent_skills profile >>> -->` | **작업공간** 작업 원칙 | HTML 주석 — 마크다운에서 **화면에 보이지 않는다** |

**일부러 다르게 뒀다.** 같으면 두 배포 경로가 **서로의 구간을 자기 것으로 오인해 덮어쓴다.**

#### 13.4.1 마커를 어떻게 알아보나 — 마커 밖은 바이트 그대로 ([SR-03]<!--r252337437180--> · [SR-04]<!--r203713749482--> · DD-TM-05) [DD-TM-05]<!--t739298124456-->

**우리 구간만 갈아 끼우고, 그 밖의 바이트는 한 글자도 바꾸지 않는다.** 두 마커([§13.4]<!--r949639983795-->) 모두에 같은 규칙이 선다.

| 무엇 | 규칙 | 어기면 |
|---|---|---|
| 마커 줄 | **줄 전체가 마커인 줄만** — 앞뒤 공백 · 탭 · CR 은 허용하고, 줄바꿈은 마커에 넣지 않는다 | 본문에 인용된 마커 문자열에서 잘라 블록 뒷부분이 두 벌 남는다 · 줄바꿈을 먹으면 마커 앞뒤 빈 줄과 파일 끝 줄바꿈이 사라진다 |
| 교체 범위 | 시작 마커 줄의 첫 글자부터 끝 마커 줄의 마지막 CR 까지 — 그 밖은 그대로 이어 붙인다 | CRLF 파일의 마커 밖 줄끝이 LF 로 바뀐다 |
| 끝 마커가 없다 | **파일을 고치지 않고 알린다** | 끝을 모른 채 자르면 사용자 내용을 지운다 · 블록을 덧붙이면 다음 실행이 옛 시작 마커부터 새 끝 마커까지 지운다 |
| 마커가 없다 | 블록을 둔다 — **자리는 경로마다 다르다**(배포기는 파일 뒤 · 적용기는 앞, 최초면 뼈대와 함께) | — |
| 다시 돌린다 | **바이트까지 같다** — 덧붙일 때 넣은 줄바꿈도 다음 실행이 먹지 않는다 | 2회차에 한 번 더 바뀐다 |

**인식과 교체는 한 벌이다** — PowerShell 의 두 경로(배포기 · 적용기)가 같은 함수를 부르고, 마커가 없을 때의 자리만 각자 정한다.
bash 배포기는 언어가 달라 같은 규칙을 따로 구현한다. **둘을 묶는 것은 같은 사례를 두 구현에 돌리는 시험이다** — 규칙이 코드 주석에만 있으면 한쪽만 고쳐진다.

**실물 전후 비교로는 검증하지 않는다** — 결함은 첫 한두 번만 흔적을 남기고 멈춰, 여러 번 배포된 파일에서는 전후가 같다.
그래서 처음 보는 파일을 합성해 돌린다.

**계기(2026-09-15)** — 적용기는 2026-08-05 사고 뒤 줄 전체 인식과 CR 허용을 갖췄는데, 배포기의 PowerShell 판은 줄바꿈까지 먹는 꼴 그대로였다.
합성한 사례로 재 보니 그 판은 마커 밖을 바꾸고 멱등도 어겼고, bash 판은 끝 마커가 없을 때 사용자 줄을 지웠다.
규칙이 설계에 없고 두 스크립트의 주석에만 있었다.

### 13.5 치환 순서 제약 — 형식마다 다르다 [치환순서]<!--t498024843046-->

**[SDD_deploy §5.3]<!--r989512209874-->(transform 은 단방향)과 같은 층의 설계 원칙이다.** 코드 주석에만 두면 다음 형식을 추가할 때 다시 밟는다.

| 대상 | 치환 시점 | 왜 |
|---|---|---|
| **YAML** | **파싱한 «뒤»** — 자료구조 순회 | 텍스트 단계에서 Windows 경로를 끼우면 그 값이 **YAML 문법으로 해석된다.** `"C:\Users\..."` 의 `\U` 가 8자리 유니코드 이스케이프로 읽혀 파싱이 깨진다(실제 발생) |
| **JSON** | 텍스트 단계에서 가능 | 치환 함수가 백슬래시를 `\\` 로 이스케이프해 같은 함정을 피한다 |
| **마크다운** | 텍스트 단계 | 문법 해석이 없다 |

**멱등을 지키는 장치 2개** (SR-04[SR-04]<!--r203713749482-->):

- **파일 쓰기는 «있는 그대로»** — `Set-Content` 는 값 끝에 개행을 **자동으로 덧붙인다.**
  쓴 직후 다시 읽어 원본과 비교하면 한 글자가 달라 **매번 «변경됨»** 이 되어 멱등이 깨진다(실제 발생).
  JSON 쪽은 파싱→재직렬화 결과끼리 비교하므로 이 문제가 드러나지 않는다.
- **patch 병합은 재귀** — `patch` 가 `base` 를 덮되 `base` 의 다른 키는 보존한다.
  `$` 로 시작하는 키(`$comment`)는 **주석이므로 병합 대상에서 뺀다** — 선언 파일에 설명을 달 수 있게 하는 장치다.

### 13.7 배포본의 닻을 낮춘다 — [SR-61]<!--r805214130710--> (DD-TM-04) [DD-TM-04]<!--t633091377038-->

**규칙은 [`SDD_documentation_system`](040_SDD_documentation_system.md)<!--r808011663892--> 의 [DD-DS-12](040_SDD_documentation_system/030_traceability.md)<!--r790384449790--> 가 갖는다.**
여기는 *"그 규칙을 이 적용기가 **어떻게** 지키나"* 만 정한다.

| 성질 | 값 |
|---|---|
| 시점 | 치환(`Expand-PlaceholderRaw`) **뒤**, 마커로 감싸기 **앞** |
| 대상 | 주입할 **블록 문자열** — 원본 템플릿 파일이 아니다 |
| 변환 | `<!--t번호-->` → `<!--r번호-->` (번호는 **그대로**) |
| 범위 | `$WorkspaceDocs` 전부 — 한 블록을 두 파일이 공유한다 |

**원본을 고치지 않는다.** 템플릿은 원문이라 닻이 **있어야** 하고,
거기서 빼면 그 번호를 가리키는 참조가 전부 갈 곳을 잃는다([DD-DS-12]<!--r790384449790-->).

**번호를 바꾸지 않는다.** 배포본의 참조가 **원문과 같은 번호**로 남아야
읽는 사람이 그 번호로 검색해 템플릿에 닿는다.

#### 왜 «주입 직전» 인가

| 자리 | 되나 | 왜 |
|---|---|---|
| 템플릿 파일 | 아니다 | 원문에서 닻이 사라진다 |
| **주입 직전 블록** | **맞다** | 사본에만 걸리고 한 번으로 두 파일을 덮는다 |
| 배포 후 되훑기 | 아니다 | 마커 밖까지 훑게 되어 사용자 소유 구역을 건드린다 |

#### 멱등성에 영향이 없다

마커 구간은 **매 실행 통째로 갈아 끼운다**([DD-TM-02]<!--r924630875732-->). 변환은 그 구간을 만드는 도중에 걸리므로
같은 입력이면 **사본의 상태와 무관하게 같은 결과**가 나온다.

**마커 밖은 그대로다.** 변환 대상은 블록 문자열뿐이라 부록 A·변경이력에 닿지 않는다.
`-DryRun` 은 기존 관례대로 **쓰지 않고 보여 준다.**

### 13.6 검증 상태 [검증상태]<!--t301070620400-->

| | 무엇 | 상태 |
|---|---|---|
| V1~V7 | 병합·주입·치환·멱등 | 🟢 통과 |
| **V8** | **음성 검증** — 이식하지 않기로 한 것이 넘어가지 않는가 | **미완**(2026-08-04 기준) — 새 장치가 필요하다 |
| **V9** | 새 장치에서 규약이 실제로 로드되는가 | **미완**(2026-08-04 기준) — 새 장치가 필요하다 |
| **V10** | Codex 가 저장소 폴더 세션에서 작업 원칙 전문을 싣는가 — [DD-TM-06]<!--r216361529123--> | 🟢 여섯 저장소(2026-09-26 기준 · 세션 기록으로 잼) — `triangle_game` 은 `AGENTS.md` 를 git 이 추적해 **빠진다**(`triangle_game` 의 Q-229) |

세부는 [workspace_profile_portability](../Works/workspace_profile_portability/walkthrough.md)<!--r720299963524--> 가 갖는다.

---

## 14. 공개본 내보내기 — 정리한 사본을 비공개 스테이징에 올린다 (DD-TM-07) [DD-TM-07]<!--t284570143940-->

**작업 저장소는 건드리지 않는다**([SR-147]<!--r873251336250-->). 작업 저장소의 사본을 떠서 정리하고, 그 결과만 공개용 원격으로 보낸다.
배포기([§5]<!--r504749541962-->) · 적용기([§13]<!--r924630875732-->)와 **세 번째 실행 경로**다 — 대상이 CLI 의 전역 경로가 아니라 **다른 사람**이다.

| 요소 | 무엇 | 하지 않는 것 |
|---|---|---|
| 내보내기 도구 | 사본 뜨기 → 정리 → 대응표 → 관문 → 공개 전 검토 → 원격 보내기 | 작업 저장소의 이력 · 작업 트리를 바꾸지 않는다 |
| 정리 규칙 | 메일 대응 · 문자열 치환 — **장치에만 있다**(아래) | 규칙 값을 저장소에 커밋하지 않는다 — 값 자체가 개인 정보다 |
| 뺄 경로 | **정책 문서가 정한다** — «안 냄» 등급 폴더와 그 파일들의 지난 경로([DD-DS-31]<!--r162171137738-->) | 장치 설정에 손으로 적지 않는다 |
| 공개 전 검토 | 바뀐 공개 영역의 비공개 요소 후보 → AI 판독 → 사람 판정([§14.8]<!--r461320478885-->) | 도구가 판정하지 않는다 |
| 비밀값 예외 목록 | 저장소 루트 `.gitleaks.toml` — **경로와 값의 꼴**로 적는다 | 발견 하나의 «지문» 으로 적지 않는다 — 지문은 커밋 SHA 를 품어 정리마다 바뀐다 |
| 대응표 가지 | 공개용 원격의 별도 가지 `history-map` 에 옛 → 새 커밋 대응 한 파일 | 공개본의 `main` 에 커밋을 얹지 않는다 — 얹으면 다음 갱신이 fast-forward 로 이어지지 않는다 |
| 공개 전환 | — | **도구가 하지 않는다** — 가시성은 사람이 바꾼다([OC-0037]<!--r247832808336--> 흐름 9 · 10) |

**코드 자리**: 도구는 `scripts/export_public.py` 하나다 — 배포기와 달리 PowerShell 이 아니다(파이썬 검사기 · 정리 도구와 한 언어로 둔다).
**정리 규칙의 자리**: `local.config.yaml`(git 밖)의 `public_export:` 구역 — 공개용 원격 · noreply 주소 · 이름 · 메일 대응 · 치환 규칙 · 비밀값 검사기 경로.

### 14.1 동작 — 한 번 내보내기의 차례 [SDD_deploy §14.1]<!--t505962367531-->

1. **사본을 뜬다** — 작업 저장소를 `git clone --no-local` 로 저장소 밖 임시 폴더에 받는다. 커밋된 `main` 만 온다([SR-132]<!--r197321930535-->).
   - 작업 트리에 미커밋 변경이 있으면 «담기지 않는다» 고 알리고 계속한다 — 사본은 원래 그것을 안 담는다.
   - 내보내는 ref 는 `main` 하나다 — 태그 · 다른 가지는 내보내지 않는다.
2. **정리한다** — 정리 도구(`git filter-repo`)를 한 번 돈다([§14.2]<!--r142470163266-->).
3. **대응표를 만든다** — 정리 도구가 남긴 옛 → 새 대응으로 표 파일을 짓는다([§14.3]<!--r308453377920-->).
4. **관문을 돈다** — 비밀값 · 개인 정보 · 닻 번호 · 공개본 자체 검사([§14.5]<!--r278285981390-->). 하나라도 실패하면 **여기서 멈추고 원격에 아무것도 보내지 않는다.**
5. **공개 전 검토를 돈다** — 후보를 고르고 보고서를 낸다([§14.8]<!--r461320478885-->). 판정이 빈 항목이 있으면 `--push` 가 멈춘다.
6. **이어지는지 본다** — 공개용 원격의 `main` 끝이 새 `main` 의 조상인지 본다([§14.6]<!--r639521885576-->). 아니면 멈춘다.
7. **보낸다** — `--push` 를 준 때만 `main` 과 `history-map` 을 보낸다. 주지 않으면 1 ~ 6 까지만 돌고 보고한다.

### 14.2 정리 규칙 — 무엇을 어떻게 바꾸나 [SDD_deploy §14.2]<!--t142470163266-->

| 무엇 | 정리 도구의 장치 | 받는 요구 |
|---|---|---|
| 작성자 · 커미터 이메일과 이름 | 메일 대응 파일(`--mailmap`) — 실제 주소 → GitHub noreply · 이름은 장치 설정의 이름 하나로 모은다(이름 칸에 장치 사용자명이 남는다 — 2026-10-27 연습 정리) | [SR-134]<!--r557604691700--> |
| 개인 경로 · 사용자 이름 | 문자열 치환(`--replace-text`) — **정규식 · 대소문자 무시 · 구분자 하나 이상**(`[\\/]+`) | [SR-134]<!--r557604691700--> |
| «안 냄» 등급의 문서 | 경로 제외(`--invert-paths --paths-from-file`) — 그 등급 폴더와, 그 폴더 파일들의 **지난 경로**까지 이력 전체에서 | [SR-148]<!--r693704114690--> |
| 빈 커밋 | **지우지 않는다**(`--prune-empty never`) — 가린 문서만 바꾼 커밋도 남긴다 | [SR-135]<!--r981985207597--> |
| 메시지 속 커밋 표기 | 정리 도구가 새 표기로 고친다(기본 동작) | [SR-135]<!--r981985207597--> |

- **지난 경로를 모으는 법** — 정책([DD-RM-61]<!--r988001389307--> 의 `read_policy`)에서 «안 냄» 등급을 고르고, 그 폴더의 파일마다 `git log --follow --name-only --format=` 로 거쳐 온 경로를 모아 뺄 경로 파일에 쓴다.
  등급 폴더로 옮기기 «전» 의 판이 옛 커밋에 옛 경로로 남기 때문이다. 이름이 크게 바뀌어 `--follow` 가 놓치는 경로는 관문(닻 번호 · 공개본 자체)이 드러낸다.
- **치환 규칙을 글자 그대로 두지 않는다** — 2026-10-24 사전 실험에서 소문자 드라이브(`c:/…`)와 JSON 이스케이프(`C:\\…`)를 놓쳤다.
- 정리 도구는 같은 입력 · 같은 규칙이면 같은 SHA 를 낸다(2026-10-24 사전 실험 · 커밋 1,302개) — [§14.6]<!--r639521885576--> 이 그 성질에 기댄다.
- **Tag 닻 · 숨은 열쇠를 건드리지 않는다** — frontmatter `tag:` · `<!--t번호-->` · `<!--r번호-->` 의 번호는 그대로다([SR-135]<!--r981985207597--> 의 «바뀌는 것» 밖이다).
  치환 규칙이 그 주석 안을 바꾸지 않는지는 관문이 잰다([§14.5]<!--r278285981390-->).
  - 근거: 공개본의 맥락은 번호로 이어진다 — 다른 AI 가 `--context` 로 따라가는 길이고, 공개본을 원본으로 쓰는 사이트(`cloudflare_proj` 의 규격 문서 게시 · 2026-10-25 요청)도 그 번호로 절 주소를 짓는다.
- **문서 자리는 옮기지 않는다** — `documents/documentation_system/` 과 `.doccheck.json` 의 `doc_system_version` 이 공개본에도 같은 자리에 있다. 바뀌는 경로는 «안 냄» 등급의 문서뿐이다(빠질 뿐 옮겨지지 않는다).

### 14.3 대응표 — 옛 커밋 표기를 푸는 자리 [SDD_deploy §14.3]<!--t308453377920-->

**문서 «안» 의 커밋 표기는 정리 도구가 고치지 않는다**(2026-10-24 사전 실험) — 그래서 대응이 따로 있어야 한다([SR-136]<!--r283057796325-->).

| 무엇 | 값 |
|---|---|
| 원본 | 정리 도구가 남기는 `.git/filter-repo/commit-map`(옛 SHA · 새 SHA) |
| 파일 | `commit_map.tsv` — 열 둘(옛 SHA · 새 SHA) · 옛 SHA 순 정렬 |
| 자리 | 공개용 원격의 가지 `history-map` — 내보낼 때마다 그 가지 끝 위에 커밋 하나를 얹는다 |
| 찾는 법 | `git show origin/history-map:commit_map.tsv` 에서 8자리 앞머리로 찾는다 — 공개본 `README` 가 이 한 줄을 갖는다 |

- **`main` 에 두지 않는 까닭**: 표가 담긴 커밋을 `main` 에 얹으면 그 커밋은 다음 정리 결과에 없어 갱신이 fast-forward 로 안 이어진다([SR-137]<!--r527967190321-->).

### 14.4 가린 문서와 그것을 가리키던 참조 [SDD_deploy §14.4]<!--t338891494350-->

**가린 문서는 «커밋 · 안 냄» 등급 폴더에 둔다** — 이 저장소는 `level_2` 다([DD-DS-31]<!--r162171137738--> · 2026-10-26 결정).
작업 저장소에서 그 폴더로 옮기는 보통 커밋 하나를 두고, 정리가 지금 자리와 옛 자리를 이력 전체에서 지운다([§14.2]<!--r142470163266-->).
**그것을 가리키던 참조는 비밀 참조로 남는다**([DD-DS-32]<!--r452004738415-->) — 공개본에서는 «의도된 부재» 다([DD-RM-62]<!--r524222906977-->).

- **사본 끝의 생성물을 사본에서 맞추지 않는다** — 작업 저장소의 생성물이 이미 비밀 폴더를 세지 않으므로([DD-RM-61]<!--r988001389307--> · [DD-TT-13]<!--r131723856081-->) 사본 끝도 그대로 맞는다([SR-138]<!--r497011963933-->).
  공개본에서 생성기를 다시 돌려 «맞춤 커밋» 을 얹으면 그 커밋은 다음 정리 결과에 없어 갱신이 fast-forward 로 안 이어진다([§14.6]<!--r639521885576-->).
- **옛 커밋들의 생성물은 맞지 않은 채 남는다** — 검사는 끝에서만 돈다. 지난 커밋의 생성물을 고치지 않는다.

### 14.5 관문 — 보내기 전에 넷을 다 통과한다 [SDD_deploy §14.5]<!--t278285981390-->

| 관문 | 어떻게 | 실패하면 |
|---|---|---|
| 비밀값 | 비밀값 검사기(`gitleaks git`)를 사본 이력 전수에 · 저장소의 `.gitleaks.toml` 예외만 지난다([SR-133]<!--r705258598120-->) | 멈춘다 · 자리를 가려 보고한다(`--redact`) |
| 개인 정보 | 정리 규칙의 값 전부를 사본 이력 전수(`git log --all -p`)에서 대소문자 무시로 찾는다 — 0건이어야 한다([SR-134]<!--r557604691700-->) | 멈춘다 · 남은 꼴을 보고한다 |
| 닻 번호 | 사본 끝과 작업 저장소 끝에서 비밀 폴더 밖 문서의 닻 번호 집합을 견준다 — **같아야 한다**([SR-135]<!--r981985207597-->) | 멈춘다 · 달라진 번호를 보고한다 |
| 공개본 자체 | 사본 끝에서 `check_all` 과 전체 시험을 돈다 — 끊긴 참조가 작업 저장소보다 늘지 않아야 한다([SR-138]<!--r497011963933-->) | 멈춘다 |

- 예외 목록 `.gitleaks.toml` 의 첫 항목: `documents/.doc_provenance.json` 의 16진 해시 — 이름에 «token» 이 든 문서의 내용 해시를 API 키로 읽었다(2026-10-24 오탐 1건).

### 14.6 갱신 — 앞선 공개본 위에 이어진다 [SDD_deploy §14.6]<!--t639521885576-->

**매번 전체 이력을 처음부터 다시 정리한다** — 앞선 공개본에 새 커밋만 덧붙이지 않는다.
정리가 결정적이라([§14.2]<!--r142470163266-->) 앞 상태까지는 같은 SHA 가 나오므로, 결과가 앞선 공개본을 앞부분으로 갖는다([SR-137]<!--r527967190321-->).

- **보내기 전 확인**: 공개용 원격 `main` 의 끝이 새 `main` 의 조상이어야 한다(`git merge-base --is-ancestor`). 아니면 멈춘다 — **force push 하지 않는다.**
- 조상이 아니게 되는 경우: 정리 규칙이 바뀌었다 · 작업 저장소의 지난 이력이 바뀌었다. 그때는 사람에게 묻는다(작업 원칙 [WP-3.11]<!--r251911173712--> 의 되돌릴 수 없는 명령).

### 14.7 공개 전 검증 — 받은 그대로 돈다 [SDD_deploy §14.7]<!--t153899241775-->

**두 겹이다**([SR-139]<!--r473781334833-->) — **2겹은 «A 등급» 릴리스에만 선다**([ADR-0043](../Decisions/0043_release_verification_tiers.md)<!--r860753275525--> · 2026-10-27).

| 겹 | 어디서 | 무엇 |
|---|---|---|
| 1 · 이 장치 — 매 릴리스 | 스테이징 원격을 새로 clone · `USERPROFILE` · `HOME` 을 임시 폴더로 돌린다 · 빈 Python 가상환경 · 빈 Claude 설정 폴더 | 배포기([§5]<!--r504749541962-->) · 적용기([§13]<!--r924630875732-->)를 돌려 `-Validate` · `check_all` 오류 0 · 전체 시험 통과 · Claude Code 새 세션에서 plugin 설치 → 빈 project 채택 → 본문 언어 맞추기 → 작업 하나 시작 · 마감 → 커밋 |
| 2 · Mac — A 등급만 | Mac 장치 · `HOME` 을 임시 폴더로 | 운영체제 갈림길 — hook 의 실행 명령 · 배포기의 연결 종류와 홈 · 적용기의 홈 · Codex hook 명령 꼴 |

- **등급은 앞선 공개본 이후 «바뀐 경로» 로 가른다** — 갈림길 코드의 경로가 하나라도 있으면 A 다. 목록과 근거는 ADR 이 갖는다.
- 1겹의 설치 · 검사 · 시험은 내보내기 도구의 `--verify` 가 돈다. Claude Code 회차와 2겹은 사람이 보는 절차라 `Guide/` 가 갖는다.
- **`--verify` 가 받는 곳은 «보내기 전» 이어야 한다** — 첫 공개는 비공개 스테이징 원격, 공개 뒤에는 `--push` 없이 내보낸 사본이다. 공개 뒤의 원격은 이미 나간 것이다.
  정리가 결정적이라([§14.2]<!--r142470163266-->) 잰 사본과 뒤에 보내는 이력은 같은 SHA 다.
- **이 장치의 Claude Code 회차는 빈 설정 폴더로 연다** — 그러지 않으면 이 장치의 plugin · hook 이 작업 저장소를 가리켜 «무엇이 돌았나» 를 가를 수 없다(종전 «이 장치에서 2겹을 하지 않는다» 의 까닭).
- **빈 가상환경이 «이 장치에 쌓인 것» 을 걷는다** — 전역에 깔린 패키지 때문에 안내에서 빠진 의존이 안 보였다(2026-10-27 · `PyYAML` · `pytest`).

### 14.8 공개 전 비공개 요소 검토 — [SR-149]<!--r710252314919-->~[SR-152]<!--r738560632298--> 이행 (DD-TM-08) [DD-TM-08]<!--t461320478885-->

**도구가 후보를 고르고, AI 가 읽고, 사람이 판정한다** — 판정이 다 끝나기 전에는 보내지 않는다.
꼴이 정해진 비밀값은 관문([§14.5]<!--r278285981390-->)이 잡는다. 이 절은 **꼴이 없는 것**(사업 수치 · 내부 사정)의 마지막 그물이다.

| 단 | 누가 | 무엇 |
|---|---|---|
| 1 범위 | 도구 | 정리한 사본에서 공개용 원격 `main` 끝 «뒤» 의 커밋들 — 첫 공개면 이력 전체. 커밋마다 «더한 줄» 만 본다 |
| 2 후보 | 도구 | 더한 줄에 검토 규칙(낱말 · 꼴)을 건다 — 이미 판정된 내용은 «판정됨» 으로 따로 모은다 |
| 3 판독 | AI | 후보마다 앞뒤 줄을 읽고 «무엇이 · 왜 비공개로 보이나» 와 권고(옮긴다 · 그대로 낸다)를 적는다 |
| 4 판정 | 사람 | 항목마다 판정 칸을 채운다 — «옮긴다» 면 작업 저장소에서 등급 폴더로 옮기고 [§14.1]<!--r505962367531--> 의 1 부터 다시 돈다 |
| 5 문 | 도구 | `--push` 앞에서 보고서를 읽는다 — 판정이 빈 항목이 있거나 «옮긴다» 항목이 사본에 남아 있으면 멈춘다 |

**데이터 소유** — 셋 다 «커밋 · 안 냄» 등급(`level_2`)의 `public_review/` 에 둔다. 장치 사이로 이어지고, 공개본에는 실리지 않는다([SR-152]<!--r738560632298--> · [SR-148]<!--r693704114690-->).

| 파일 | 무엇 | 누가 쓰나 |
|---|---|---|
| `rules.yaml` | 검토 규칙 — 낱말 목록과 꼴(통화 · 금액 · 백분율 등) | 사람 — 낱말 자체가 비밀일 수 있다(고객 이름) |
| `<날짜>_report.md` | 항목마다 자리(파일 · 줄 · 커밋) · 무엇 · 왜 · 권고 · 판정 | 도구(후보) · AI(판독) · 사람(판정) |
| `verdicts.tsv` | 열: 내용 해시 · 판정 · 날짜 · 처음 본 자리 | 도구가 보고서의 판정을 옮겨 쌓는다 |

- **판정의 열쇠는 «내용 해시» 다**([SR-151]<!--r139418639291-->) — 더한 줄에서 앞뒤 공백을 걷은 글자의 해시다. 같은 글자가 다시 나오면 자리가 달라도 «판정됨» 이고, 글자를 고치면 다시 묻는다.
- **범위의 기준점이 따로 필요 없다** — 정리가 결정적이라 공개용 원격 `main` 끝이 새 사본에 같은 SHA 로 있다([§14.6]<!--r639521885576-->).
- **중간 커밋에서 지운 것도 잡힌다** — 끝 상태가 아니라 커밋마다 «더한 줄» 을 보기 때문이다([SR-149]<!--r710252314919-->).
- **판독에 새 외부 호출을 더하지 않는다** — 이 저장소에서 일하는 AI 세션이 한다. 비밀 후보를 다른 모델로 또 보내면 퍼지는 곳이 하나 늘어난다. 절차는 `Guide/` 가 갖는다.
- **도구는 판정하지 않는다**([SR-28]<!--r760533883870-->) — 후보와 근거만 낸다.
- 첫 공개는 이력 전체라 후보가 많을 수 있다 — 양은 재지 않았다(2026-10-26). 규칙을 좁히고 «판정됨» 이 쌓이면 다음부터 준다.

---

## 변경이력

- **2026-10-27 (5차)** — 본문의 장치 경로 둘을 자리표 · 일반 예시로 바꿨다(§1 실측 발견의 OneDrive 비동기화 근거 · [버전관리전략]<!--r442098046017--> 의 «절대경로 금지» 예시) — 공개본 정리 규칙에 작업공간 밖 폴더의 경로 꼴(`<data>`)을 더하자, 이 문서를 근거로 둔 문서가 공개본에서 STALE 로 떴다(근거의 내용 해시가 정리로 바뀐다). 뜻은 그대로다.
  §1 의 그 줄에는 실측 날짜(2026-06-13 · 저장소 첫 커밋)를 붙였다 — 표면 검토 `C2`(현재를 말하는 문장에 «언제» 가 없다).
  경위: [public_export Phase 7](../Implementation/deploy/public_export/feature_task/phase_07.md)<!--r169462772734-->

- **2026-10-27 (4차)** — §14.7 에 «`--verify` 가 받는 곳은 보내기 전이어야 한다» 를 더했다 — 공개 뒤에는 원격이 곧 공개본이라 `--push` 없이 내보낸 사본을 잰다(public_export Phase 6 구현 중 드러남).

- **2026-10-27 (3차)** — §14.7 의 겹을 릴리스 등급에 맞췄다 — 1겹은 매 릴리스 이 장치(격리 폴더 · 빈 가상환경 · 빈 Claude 설정), 2겹은 운영체제 갈림길이 바뀐 «A 등급» 만 Mac 에서([ADR-0043](../Decisions/0043_release_verification_tiers.md)<!--r860753275525--> · 사용자 결정).
  경위: [public_release 진척](../Works/public_release/work_task.md)<!--r917204758454--> «차례 19»

- **2026-10-27 (2차)** — 저장소 구조 나무에 `LICENSE` 를 넣고 `README.md` 의 설명을 «링크만» 으로 맞췄다 — 공개본에 받는 사람의 문서를 붙였다(루트 `README` 규칙 체계 `§4.12.2`).
  경위: [public_export Phase 5](../Implementation/deploy/public_export/feature_task/phase_05.md)<!--r301014510450-->

- **2026-10-27** — 공개본 내보내기를 구현하며 맞췄다 — 저장소 구조 나무에 `.gitleaks.toml` · §14.2 메일 대응이 **이름도** 하나로 모은다(연습 정리에서 이름 칸에 장치 사용자명이 남았다) · §14 «정리 규칙의 자리» 에 이름.
  **본문의 개인 경로 넷을 자리표로 바꿨다**(`<user>` · `<workspace>`) — 끝 판에 개인 값이 있으면 정리가 이 파일의 내용 해시를 바꿔, 이 파일을 근거로 둔 문서가 공개본에서 STALE 로 뜬다(2026-10-27 실측 · 사용자 결정 «살아 있는 문서만»).
  경위: [public_export Phase 3](../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-10-26 (3차)** — **§14.8 을 세웠다 — 공개 전 비공개 요소 검토([DD-TM-08]<!--r461320478885-->)** — [SR-149]<!--r710252314919-->~[SR-152]<!--r738560632298--> 을 받는다. 차례에 «공개 전 검토» 를 넣어 §14.1 이 일곱 걸음이 됐다.
  **§14.2 · §14.4 · §14.5 를 비밀 등급에 맞췄다** — 뺄 경로는 장치 설정이 아니라 정책 문서가 정하고 지난 경로까지 뺀다([SR-148]<!--r693704114690-->) · 가린 문서는 `level_2` 에 두고 참조는 비밀 참조로 남긴다 · 닻 번호 관문은 «같아야 한다» 로 단순해졌다(비밀 폴더의 닻은 두 쪽 사전에 다 없다).
  판독에 외부 모델을 더하지 않았다 — 비밀 후보를 보낼 곳이 하나 늘어난다.
  경위: [비밀 등급 분석](../Analysis/secret_level_folders.md)<!--r270607382171--> · [public_release 계획서](../Works/public_release/work_plan.md)<!--r213213563302-->

- **2026-10-26 (2차)** — §14 요소 표가 가리키는 [OC-0037]<!--r247832808336--> 의 흐름 번호를 맞췄다(7 · 8 → 9 · 10) — 운용에 «공개 전 비공개 요소 검토» 흐름 둘이 더해졌다. 그 검토의 설계는 비밀 등급 설계 층에서 정한다.

- **2026-10-26** — **§14.4 의 «가린 문서의 자리» 를 미뤘다** — 비밀 등급 폴더 체계가 정한다(사용자 결정 · 2026-10-26).
  2026-10-25 에 적었던 «작업 저장소에서 먼저 저장소 밖으로 옮긴다» 는 접었다 — 문서가 앞으로의 git 기록을 잃는다. 사업 문서 셋은 `level_2`(커밋하되 내보내지 않음)로 간다.
  «사본에서 생성물을 맞추지 않는다» 는 그대로 남겼다. 경위: [비밀 등급 분석](../Analysis/secret_level_folders.md)<!--r270607382171-->

- **2026-10-25** — **§14 를 세웠다 — 공개본 내보내기([DD-TM-07]<!--r284570143940-->)** — [SR-132]<!--r197321930535-->~[SR-139]<!--r473781334833--> 을 받는다.
  배포기 · 적용기에 이은 세 번째 실행 경로다 — 작업 저장소의 사본을 정리해 비공개 스테이징에 올리고, 공개 전환은 사람이 한다.
  설계를 가른 근거 셋은 2026-10-24 · 25 사전 실험이다 — 정리의 결정성 · 문서 «안» 커밋 표기는 안 고쳐짐 · 가린 문서만 바꾼 커밋이 이번 이력에는 없음.
  «닻 번호를 건드리지 않는다» 와 그 관문은 `cloudflare_proj` 세션의 요청(2026-10-25)을 받아 밝혔다 — 그 사이트가 공개본의 번호로 절 주소를 짓는다.
  경위: [public_release 계획서](../Works/public_release/work_plan.md)<!--r213213563302-->

- **2026-10-23** — **§11.2 의 근거에서 «커밋은 사람이 한다» 를 걷었다** — 작업공간 기본값이 «Git 작업은 AI 가 한다» 로 바뀌었다.
  배포기가 자동 커밋하지 않는 근거는 **결정성 고정** 하나로 두고, 누가 커밋하나는 작업 원칙 [WP-3.11]<!--r251911173712--> 에 맡겼다.
  §4 의 manifest 발췌와 `manifest.yaml` 주석 셋에서 «사용자» 를 뺐다.
  경위: [git_ai_default 계획서](../Works/git_ai_default/work_plan.md)<!--r443226902065-->

- **2026-09-26 (4차)** — §13.6 에 **V10** 을 더했다 — [DD-TM-06]<!--r216361529123--> 를 적용한 뒤 Codex 세션 기록으로 쟀다. 여섯 저장소 통과 · `triangle_game` 은 추적 파일이라 빠진다.

- **2026-09-26 (3차)** — **§13.3.1 을 세웠다 — Codex 에는 작업 원칙을 저장소마다 둔다**([DD-TM-06]<!--r216361529123-->).
  [SR-128]<!--r202652121437--> · [SR-129]<!--r736723529876--> 을 받는다 — `implements` 에 더했다. §13.2 의 3단계 두 행과 §13.3 표의 작업공간 행에 저장소 `AGENTS.md` 를 적었다.
  **새 단계는 세우지 않았다** — 입력과 마커가 같고 출력 자리만 늘었다. 결정(안 A · 장치에만)은 [ADR-0040](../Decisions/0040_codex_principles_per_repo_local.md)<!--r495858475957--> 이 갖는다.

- **2026-09-26 (2차)** — **`source:` 를 처음 걸었다** — 배포기 · 래퍼 · 적용기 · `manifest.yaml` · `adapters/` 다섯.
  `Implementation/deploy` 의 Feature 셋이 맡은 코드이며, **`profiles/` 는 뺐다** — 한 달 24회 변경 중 21회가 템플릿·출력 스타일 문장이라 이 설계의 몫(적용기 구조)이 아니다. 그 폴더는 `profile_bootstrap` 계획서가 근거로 건다.
  **계획서를 근거로 걸지 않았다** — 계획서가 이미 이 문서를 근거로 걸어 서로를 부르게 된다.
  첫 기준선 전에 설계를 마지막으로 크게 고친 2026-09-15 이후 다섯의 변경을 대조했고, **구조도의 `lib/` 설명이 실물과 달랐다** —
  폴더가 생기기 전의 예정(«타깃 해석·검증») 그대로였는데, 2026-09-15 에 생긴 실물은 마커 인식·교체 함수 하나다. 고쳤다.

- **2026-09-26** — **구조도의 `install.ps1`·`install.sh` 설명을 고쳤다** — 2026-09-18 macOS 적용부터 `install.ps1` 이 세 플랫폼의 배포기이고
  (POSIX 링크는 symbolic link), `install.sh` 는 copy 계열 mode 를 못 다뤄 보조다(`Guide/install` §1.2 와 같은 사실).
  🔴 **이 문서는 `source:` 가 없어 신선도 검사가 이 어긋남을 알리지 못했다** — STALE 쓸이 2회차에서 이웃 근거를 읽다 찾았다.
  같은 날 `§12` 배포 매트릭스 아래에 «`junction` 은 방식 이름이고 POSIX 에서는 symbolic link» 한 줄을 더했다(표면 검사 `C2` 가 날짜 없는 현재 서술로 짚은 자리).

- **2026-08-25** — **`§0.1` 제목에서 날짜를 걷었다.**
  걷기 전에 사실을 옮긴다 — **`§0.1` 이행표는 2026-08-17 신설**이다.
  근거는 `doc-sdd` §7 10번이며, 경위는
  [`chain_timepoint_writing`](../Works/chain_timepoint_writing/work_plan.md)<!--r357795266395-->.


**[`typed_manifest/CHANGELOG.md`](010_SDD_deploy/CHANGELOG.md)<!--r652601066923--> 로 옮겼다** — 2026-08-08 · 체계 v8.29 「분리만」.

분리 전에는 이 문서 **맨 앞**에 `### 개정 이력` 이라는 이름으로 있었다. 체계 v7.20 이 정한 «끝» 을 어긴 채였고,
규격 낱말(「변경이력」)을 쓰지 않아 `grep` 으로도 걸리지 않았다. 그 구역이 문서의 **36.6%** 였다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 타입형 manifest | 평면 경로표가 아니라 `경로 + mode + handler + 조건 + 필드정책`으로 선언하는 방식 |
| 배포기 / 적용기 | 파일을 **놓는** 실행 경로(`install.ps1`) / 규약·설정을 **적용**하는 경로(`bootstrap_profile.ps1`) |
| junction | 윈도우의 디렉터리 링크 — 원본을 고치면 즉시 반영된다 |
| merge-block | 남의 설정 파일에 우리 블록만 안전하게 끼워 넣는 마커 구간 |
| transform | 원본 자산을 CLI 형식으로 바꿔 내보내는 단방향·온디맨드 변환 |
| 멱등(idempotent) | 여러 번 돌려도 결과가 같은 성질 — [SR-04]<!--r203713749482--> 가 요구한다 |
| stale 정리 | 원본에서 사라진 배포물을 지우는 일(`-Prune`) — [SR-06]<!--r522389881670--> |
