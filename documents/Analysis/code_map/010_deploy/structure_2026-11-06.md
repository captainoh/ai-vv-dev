---
type: analysis
updated: 2026-11-06
status: reviewed
tag: t962317193692
basis_commit: ecad7bd8
covers:
  - manifest.yaml
  - install/install.ps1
  - install/install.sh
  - install/sync_all.ps1
  - install/bootstrap_profile.ps1
  - install/lib/merge_block.ps1
  - adapters/
  - profiles/
  - .claude-plugin/
  - packaging/gemini/plugin.json
  - local.config.example.yaml
---

# 저장소 구조 · manifest · 적용 단계 — 코드 읽기 지도 (2026-11-06 스냅샷)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **물음** | 저장소에 무엇이 어디 있나 · 배포 선언이 어떻게 생겼나 · 배포기가 어떻게 돌고 무엇을 입력으로 받나 |
| **짝 규범** | [배포규칙]<!--r662925089628--> · [DD-TM-03]<!--r471504244070--> · [적용5단계]<!--r592819346003--> · [버전관리전략]<!--r442098046017--> · [배포매트릭스]<!--r759838578601--> — 규범은 그쪽이 정본이다 |
| **요청** | 설계를 «규범» 만 담게 고치는 회차의 첫 옮김 — 사용자 2026-11-06 «Q-358 deploy 표 — 권고대로» · 경위는 [계획서](../../../Works/spec_repo_sdd_normative/work_plan.md)<!--r356886782143--> 가 갖는다 |
| **성격** | **박제** — 그때의 코드다. 지금의 정본은 코드다 · 색인은 [README](../README.md)<!--r616108860493--> |

> **본문은 2026-06-13 ~ 2026-10-27 에 설계 때 썼다 — 코드와 대조하지 않았다.**
> 옮긴 곳: `SDD/010_SDD_deploy.md` 의 §0 · §1, `SDD/010_SDD_deploy/` 의 §3 · §4 · §5.1 · §5.2 · §6 · §8 · §10 · §13.2 · §13.6(2026-11-06).
> 기준 커밋 `ecad7bd8` 은 옮긴 줄 가운데 가장 이른 회차다 — `git blame` 으로 재어 쪼개기 · 링크 열쇠 같은 기계적 커밋을 건너뛰었다.
> 절 번호와 닻은 설계에 있을 때 그대로다 — 밖의 참조가 끊기지 않게 함께 옮겼다. 줄마다 대조 여부가 섞였다 — «규범과 어긋난 곳» 에 밝힌다.

## 0. 저장소 위치

- **저장소 위치**: `<workspace>\ai_agent_skills` (OneDrive 비동기화 경로 → Junction 안전). remote: `github.com/captainoh/ai_agent_skills`.

## 1. 배경 및 디스크 실측 현황 (win32 / 사용자 `<user>`)

| 항목 | Claude Code (`~/.claude/`) | Antigravity (`~/.gemini/`) | Codex (`~/.codex/`) |
|---|---|---|---|
| Skill 경로 | `skills/<name>/SKILL.md` | `config/plugins/<plugin>/skills/<name>/SKILL.md` | `skills/` (신규 생성, 비어있음) |
| Skill frontmatter | `name`, `description`, **`user-invocable`, `allowed-tools`** | `name`, `description` | 검증 필요(동일 추정) |
| Agent/서브에이전트 | `agents/<name>.md` | 플러그인 단위 | `prompts/` 또는 `AGENTS.md` |
| Command | `commands/<name>.md` | — | `prompts/<name>.md` |
| **directives**(룰·지침) | `CLAUDE.md` | `GEMINI.md` | `AGENTS.md` |
| 설정 | `settings.json`(JSON) | gemini settings | `config.toml`(TOML) |

**핵심 실측 발견**
1. Claude · Antigravity · (추정)Codex가 **동일한 `SKILL.md` 표준**(YAML frontmatter + `scripts/`)을 공유 → 스킬 원본 1벌로 3개 CLI 커버 가능. 차이는 "로드 경로"가 대부분.
2. 단, **frontmatter 필드는 다름**: Claude만 `allowed-tools`·`user-invocable`을 사용. (추가 키는 보통 타 CLI가 무시 → 대개 무해, 엄격검증 CLI만 필터 필요)
3. `~/.gemini/.../science/`의 스킬 39개는 **Google DeepMind 배포 외부 플러그인**(`google-deepmind/science-skills`, 체계 v1.1.0, 자체 업데이터 보유) → **본 저장소 마이그레이션 대상 아님**(업스트림 포크가 되어 충돌·중복 유발).
4. 작업공간의 상위 폴더(`<data>`)는 OneDrive(`C:\Users\<user>\OneDrive`) 비동기화 경로 → **Junction이 클라우드 sync와 충돌하지 않음**(2026-06-13 실측).

## 3. 저장소 디렉터리 구조 [저장소구조]<!--t950512311144-->

```text
ai_agent_skills/                       # = <workspace>\ai_agent_skills (생성됨)
├── skills/                            # ★ 공통 원본 (SoT). 3개 CLI 공용 SKILL.md
│   └── <skill_name>/
│       ├── SKILL.md                   # frontmatter(name, description, [allowed-tools…])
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

## 4. manifest 발췌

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

## 5.1 필수 패키지의 근거 — 왜 그것이 필요한가

설치 명령·확인 방법은 [install §1](../../../Guide/install.md)<!--r614660224842--> 이 갖는다.
여기 남기는 것은 **각 패키지가 왜 필수인지의 근거**다(코드 추적용).

| 패키지 | 근거(repo) |
|---|---|
| **Git** | repo clone/pull |
| **PowerShell** 5.1+ *(pwsh 7+ 권장)* | `install.ps1` 헤더 `#requires -Version 5.1` |
| **powershell-yaml** 모듈 | `install.ps1`: 모듈 없으면 **즉시 에러** 후 중단 |
| **Python 3.x** | `pilot-hello/hello.py` · `pandoc-slide-optimizer/optimize_slides.py` |
| *(mac/linux)* **bash + yq** | `install.sh`: `command -v yq` |
| **Pandoc** · **python-pptx** *(선택)* | `pandoc-slide-optimizer/SKILL.md` · `optimize_slides.py` 의 graceful skip |

> **CLI 자체의 설치는 범위 밖이다** → [SR-25 계열](../../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->.
> 이 저장소는 **이미 설치된** CLI 의 글로벌 경로에 배포만 한다.

## 5.2 `install.ps1` 의 내부 동작 — 설계 [적용기내부]<!--t433968925621-->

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
> 절차는 [install §2](../../../Guide/install.md)<!--r823653478601--> 가 갖는다.

## 6. Claude 플러그인 로딩

- **Claude 네이티브 레벨 (rev.2, rev.7, rev.17 정정)**: `.claude-plugin/plugin.json`의 semver `version` + `marketplace.json`의 plugin `source: "./"`(자기참조). 버전 핀은 **마켓플레이스를 git URL로 추가하는 단계의 `ref`/`sha`**로 수행(플러그인 source 자체는 상대경로). **로컬 경로(`directory`) 추가 시엔 라이브 로딩**이라 편집/신규가 `/reload-plugins`로 반영된다(`§10.4.3` rev.17 — 과거 "cache 스냅샷·릴리스 단위" 기술은 오류). 원격 git URL 추가 시에만 `ref`/`sha` 핀 기반의 "릴리스 단위" 스냅샷 모델이 적용된다. **repo 태그 push 시 `plugin.json.version`도 함께 올린다**(단일 버전 정책).

## 8. 위험 요소 및 한계

| 항목 | 내용 | 완화 |
|---|---|---|
| Junction 댕글링 | repo 이동/삭제 시 링크 깨짐 | `install -Validate`로 주기 점검 |
| frontmatter 엄격검증 CLI | 추가 키 거부 가능성 | `skill_fm.strip` 정책으로 필터(copy 모드) |
| transform 비결정성 | LLM 핸들러 산출물 변동 | 단방향·git 커밋·diff 리뷰로 고정 |
| Codex `/subagents` 커스텀 에이전트 미표시 | `~/.codex/agents/*.toml` 배포는 정상인데 `/subagents` UI에 안 떴다(2026-07-30 기록 · 원인 미진단 — [ADR-0005](../../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 「결과」) | 파일시스템으로 확인한다 — `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`. 재확인 트리거는 대기열 `Q-12` 가 갖는다 |

## 10. CLI별 호환성 판정 [SDD_deploy §10]<!--t509615461419-->

> **실측 자료와 검증 결과는 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | 각 CLI 의 파일 구조·포맷·버전 추적 (**현재값**) | [`Reference/claude_structure.md`](../../../Reference/claude_structure.md)<!--r423836016114--> · [`antigravity_structure.md`](../../../Reference/antigravity_structure.md)<!--r314771297109--> · [`codex_structure.md`](../../../Reference/codex_structure.md)<!--r543143367129--> |
> | 파일럿 검증 결과 · 잔여 검증 완료 여부 | [`Integration_Test/results/2026-06-14.md`](../../../Integration_Test/results/2026-06-14.md)<!--r257430676829--> |
> | 현재 배포 매트릭스 | `SDD_deploy` **[배포매트릭스]<!--r759838578601-->** |
>
> **옛 `§10.1`(실측 포맷 나열)은 삭제했다** — `Reference/` 가 같은 내용을 갖고 있고,
> 그 절의 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 가 정정한 낡은 정보**였다.

### 10.1 본 설계와의 호환성 판정

| CLI | 네이티브 버전관리 | 본 설계와의 관계 |
|---|---|---|
| **Claude** | git ref + SHA 핀 + `plugin.json` semver | ✅ **정합** — repo 가 git 이므로 메타파일 2개로 네이티브 UX 를 얻는다([ADR-0003](../../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 결정 4) |
| **Antigravity** | 패키지 버전 ↔ `installed_version.json` 분리 추적 | ⚠️ **동등 표준 없음** — junction 미추적이라 `copy` 배포([ADR-0004](../../../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.7) |
| **Codex** | 스킬 폴더 존재로 인식 · 심링크 공식 지원 | ✅ **정합** — per-item junction. frontmatter 엄격 시 `skill_fm.strip` fallback |

**공통 판정**: 세 CLI 모두 `SKILL.md` 표준을 공유하므로 **단일 원본 + CLI별 배포 방식**이 성립한다(SR-01[SR-01]<!--r510676956053-->·SR-02[SR-02]<!--r606710443839-->).

## 13.2 무엇이 어느 단계로 가나 — 파일 7개 ↔ 단계 5개

**개수가 맞지 않는다.** 파일 둘은 **적용 동작이 없다** — 이것을 모르면 *"7단계겠지"* 로 오해한다.

| 입력 (`profiles/`) | 단계 | 출력 | 제약 |
|---|:--:|---|---|
| `claude/settings.patch.json` | **1** | `~/.claude/settings.json` | **patch 병합** — 전체 복사 금지 |
| `claude/settings.local.patch.json` | **2** | `<workspace>/.claude/settings.local.json` | **작업공간 단위** 값이라 전역과 섞지 않는다 |
| `workspace/CLAUDE.template.md` | **3** | `<workspace>/CLAUDE.md` **·** `GEMINI.md` **·** 각 저장소 `AGENTS.md`(Codex) | **마커 구간만** · **2개 파일 동시**(SR-09[SR-09]<!--r950549017240-->) · 저장소 쪽은 [DD-TM-06]<!--r216361529123--> |
| `claude/output-styles/*.md` | **4** | `~/.claude/output-styles/` | **전체 파일 교체**(마커 없음) · **이름만 가리키고 실물이 없으면 조용히 기본값으로 돌아간다** |
| `mcp/servers.yaml` | **5** | `claude mcp add` **실행** | `enabled: false` 는 **건너뛴다** |
| `memory_policy.md` | — | **없음** | **읽기 전용 규약** — 사람이 읽는다 |
| `README.md` | — | **없음** | 「왜 적용인가」의 **정본**([`profiles/README.md`](../../../../profiles/README.md)) |

> **4단계와 2단계는 짝이다 (2026-07-31).** 2단계가 `outputStyle` 에 **이름**을 쓰고
> 4단계가 그 이름의 **실물**을 놓는다. 둘 중 하나만 돌면 **아무 오류 없이 기본 스타일로 돌아간다** —
> SR-14[SR-14]<!--r561515173240--> 가 기록한 *"간접층은 실패를 조용히 통과시킨다"* 와 같은 구조라, `-Validate` 가 **실물 존재를 함께 확인**한다.

> **각 파일이 «무엇을 담는가» 는 여기 적지 않는다** → [`profiles/README.md`](../../../../profiles/README.md) §구성.
> **축이 다르다** — 그 문서는 **경로** 순으로 *"이 파일이 무엇인가"* 에 답하고,
> 이 표는 **단계** 순으로 *"입력이 어디로 가나"* 에 답한다. 내용을 여기 옮기면 두 벌이 된다.

**옵션**: `-WorkspaceRoot`(필수) · `-DryRun` · `-SkipMcp`(SR-15[SR-15]<!--r932381583886-->) · `-Validate`(SR-13[SR-13]<!--r848351712714-->).

## 13.6 검증 상태 [검증상태]<!--t301070620400-->

| | 무엇 | 상태 |
|---|---|---|
| V1~V7 | 병합·주입·치환·멱등 | 🟢 통과 |
| **V8** | **음성 검증** — 이식하지 않기로 한 것이 넘어가지 않는가 | **미완**(2026-08-04 기준) — 새 장치가 필요하다 |
| **V9** | 새 장치에서 규약이 실제로 로드되는가 | **미완**(2026-08-04 기준) — 새 장치가 필요하다 |
| **V10** | Codex 가 저장소 폴더 세션에서 작업 원칙 전문을 싣는가 — [DD-TM-06]<!--r216361529123--> | 🟢 여섯 저장소(2026-09-26 기준 · 세션 기록으로 잼) — `triangle_game` 은 `AGENTS.md` 를 git 이 추적해 **빠진다**(`triangle_game` 의 Q-229) |

세부는 [workspace_profile_portability](../../../Works/workspace_profile_portability/walkthrough.md)<!--r720299963524--> 가 갖는다.

## 규범과 어긋난 곳

옮김 — 대조하지 않았다.
다시 재지 않고 설계가 적은 그대로 옮겼다.

- 설계가 코드와 대조했다고 적은 줄 — §1 의 실측 표(2026-06-13 디스크) · §4 의 발췌(`rev.8` 실코드 반영) · §13.6 의 V1 ~ V10(줄마다 날짜).
- 옮길 때 뺀 것 — §3 나무의 `SKILL.md` frontmatter `version` · §6 의 스킬 판([ADR-0024](../../../Decisions/0024_retire_skill_version_field.md)<!--r759469513600--> 으로 회수됐다) · §8 의 해소 행 · §8 의 전역 폴더 행(규범으로 갔다).
- 함께 읽을 것 — §4 발췌의 `generate_only` 주석 «리뷰 후 커밋, CI diff-check» 의 흐름은 설계에서 걷었다(2026-11-06 사용자 결정).

## 변경이력

- **2026-11-06** — 첫 옮김 — 사용자 «Q-358 deploy 표 — 권고대로». 머리말 · 머리글 · 배너 · «규범과 어긋난 곳» 만 새로 썼고 본문은 그대로다 — §3 나무의 `version` 과 §8 의 두 행을 뺐고 §10 표의 «아래» 를 설계 이름으로 바꿨다(`Q-358` · Claude Opus 5.5).

## 용어 요약표

본문의 낱말은 [`SDD_deploy` 용어 요약표](../../../SDD/010_SDD_deploy.md)<!--r993724034032--> 를 따른다.

| 용어 | 쉬운 설명 |
|---|---|
| 박제 지도 | 날짜를 밝히고 고치지 않는 «그때의 코드 읽기» — 틀리면 새 날짜로 다시 그린다 |
| 기준 커밋(`basis_commit`) | 이 서술을 코드와 대조한 마지막 커밋 — 색인이 그 뒤 바뀐 근거 파일을 센다 |
| 첫 옮김 | 설계 문서의 서술 칸을 그대로 옮겨 지도로 만든 것 — 새로 그린 것이 아니다 |
