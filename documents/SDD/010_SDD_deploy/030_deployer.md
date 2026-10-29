---
type: sdd
updated: 2026-10-29
status: reviewed
tag: t872807045730
source:
  - install/install.ps1
  - install/sync_all.ps1
  - manifest.yaml
  - adapters/
---

# §3 ~ §12 — 배포기 — 저장소 구조 · manifest · Workflow · 버전 · 호환성 · 배포 매트릭스

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [배포 설계](../010_SDD_deploy.md)<!--r993724034032--> — 어느 절이 어느 파일인지 |
| **이 파일** | `SDD_deploy §3 ~ §12` |
| **용어** | [용어 요약표](../010_SDD_deploy.md)<!--r993724034032--> — 진입 파일 끝에 있다 |
| **변경이력** | 진입 파일 끝 · 옛 이력은 [`CHANGELOG.md`](CHANGELOG.md)<!--r652601066923--> — 이 파일은 갖지 않는다 |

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

**체계 v7.13 이후 절차의 정본은 [`documents/Guide/`](../../Guide/install.md)<!--r701349874799--> 다.**
이 절에는 **설계 관점에서만 의미가 있는 것**을 남긴다 — 절차를 여기 다시 적으면 두 벌이 된다([체계 §5.3]<!--r578290112078-->).

| 하고 싶은 것 | 정본 |
|---|---|
| 사전 준비 · 새 장치 부트스트랩 · 프로필 적용 · Claude 플러그인 등록 | [`documents/Guide/`](../../Guide/install.md)<!--r701349874799--> |
| 일상 편집 → 동기화 · **재배포 트리거** · 신규 스킬/CLI · transform 빌드 | [Guide/workflow.md](../../Guide/workflow.md)<!--r812776368279--> |
| 설치 후 확인 · 문제 해결 | [Guide/verify.md](../../Guide/verify.md)<!--r285635143294--> |

### 5.1 필수 패키지의 근거 — 왜 그것이 필요한가

설치 명령·확인 방법은 [install §1](../../Guide/install.md)<!--r614660224842--> 이 갖는다.
여기 남기는 것은 **각 패키지가 왜 필수인지의 근거**다(코드 추적용).

| 패키지 | 근거(repo) |
|---|---|
| **Git** | repo clone/pull |
| **PowerShell** 5.1+ *(pwsh 7+ 권장)* | `install.ps1` 헤더 `#requires -Version 5.1` |
| **powershell-yaml** 모듈 | `install.ps1`: 모듈 없으면 **즉시 에러** 후 중단 |
| **Python 3.x** | `pilot-hello/hello.py` · `pandoc-slide-optimizer/optimize_slides.py` |
| *(mac/linux)* **bash + yq** | `install.sh`: `command -v yq` |
| **Pandoc** · **python-pptx** *(선택)* | `pandoc-slide-optimizer/SKILL.md` · `optimize_slides.py` 의 graceful skip |

> **CLI 자체의 설치는 범위 밖이다** → [SR-25 계열](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742-->.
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
> 절차는 [install §2](../../Guide/install.md)<!--r823653478601--> 가 갖는다.

### 5.3 transform 은 단방향·온디맨드다 — 설계 원칙 [SDD_deploy §5.3]<!--t989512209874-->

**원칙**: 주기 폴링 ✗ / 양방향 ✗ / **산출물 직접 편집 ✗** — 항상 SoT 에서 재생성한다.
비결정적 생성을 **결정적 아티팩트로 고정**하려고 `git diff` 리뷰 후 커밋한다.

절차는 [workflow §5.2](../../Guide/workflow.md)<!--r632889912168--> 가 갖는다.

### 5.4 신규 CLI 추가 — 설계상 고려사항 [SDD_deploy §5.4]<!--t674045653667-->

절차는 [workflow §5.3](../../Guide/workflow.md)<!--r540927048433--> 이 갖는다.
여기서는 **설계가 무엇을 허용하는가**만 적는다.

| 새 CLI 가 | 설계상 필요한 것 |
|---|---|
| `SKILL.md` 표준을 따른다 | 기존 rule 의 `map` 에 **한 줄 추가로 끝난다** |
| 포맷이 다르다 | `adapters/<handler>` + `transform` rule 1개 — **스키마는 바뀌지 않는다** |

> **이것이 타입형 manifest 의 검증 기준이다.** 새 CLI 를 붙일 때
> **manifest 스키마를 고치지 않아도 되는가** — [ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 이 기각한 평면 경로표는 매번 고쳐야 했다.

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
운용은 [`OCD`](../../OCD/000_OCD_ai_agent_skills.md)<!--r268616193816--> `OC-0008` 이 갖는다.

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
| Codex `/subagents` 커스텀 에이전트 미표시 | `~/.codex/agents/*.toml` 배포는 정상인데 `/subagents` UI에 안 떴다(2026-07-30 기록 · 원인 미진단 — [ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 「결과」) | 파일시스템으로 확인한다 — `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`. 재확인 트리거는 대기열 `Q-12` 가 갖는다 |

## 9. 범위 밖 (Non-Goals) — `SyRS` 가 정본이다 [범위밖]<!--t957727272078-->

`boundary` 진술은 **요구 문서**가 갖는다 → [`SyRS §3`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> **SR-20[SR-20]<!--r974458169538--> ~ SR-26[SR-26]<!--r363013313210--> · SR-29**[SR-29]<!--r499982228672-->.

여기 다시 적지 않는다 — 2026-07-30 대조에서 이 절의 3항목이 **SR-20[SR-20]<!--r974458169538-->·22·25 와 전부 중복**임이 확인됐다.

**[SR-29]<!--r499982228672-->(MCP 를 Claude 밖으로 넓히지 않는다)에 대응하는 설계는 «없다» — 그것이 맞다.**
2026-08-04 에 신설된 `boundary` 이고, **만들지 않기로 한 것**이라 이행 절이 생기지 않는다.
적용 5단계(§7)가 `claude mcp add` **하나만** 부르는 것이 그 결정의 실물이며,
Codex·Antigravity 용 분기는 **일부러 없다** — 그 분기가 곧 [SR-20]<!--r974458169538--> 이 막은
「설정 파일 동기화」로 되돌아간다.
어느 서버를 어느 CLI 에 넣는지는 [install §4.2](../../Guide/install.md)<!--r434246425512--> 가 목록으로 갖는다.

> [SR-27]<!--r239583953602-->·[SR-28]<!--r760533883870--> 이 여기 없는 것도 같은 이유다 — 그 둘은 **감시 층**의 `boundary` 라
> [Traceability §4.2](../../Traceability.md)<!--r770347958625--> 의 감시 층 행이 갖는다(2026-08-28 에 감시 층 `SDD` 의 `§0` 표에서 옮겨 갔다).

---

## 10. CLI별 호환성 판정 [SDD_deploy §10]<!--t509615461419-->

> **실측 자료와 검증 결과는 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | 각 CLI 의 파일 구조·포맷·버전 추적 (**현재값**) | [`Reference/claude_structure.md`](../../Reference/claude_structure.md)<!--r423836016114--> · [`antigravity_structure.md`](../../Reference/antigravity_structure.md)<!--r314771297109--> · [`codex_structure.md`](../../Reference/codex_structure.md)<!--r543143367129--> |
> | 파일럿 검증 결과 · 잔여 검증 완료 여부 | [`Integration_Test/results/2026-06-14.md`](../../Integration_Test/results/2026-06-14.md)<!--r257430676829--> |
> | 현재 배포 매트릭스 | 아래 **[§12]<!--r759838578601-->** |
>
> **옛 `§10.1`(실측 포맷 나열)은 삭제했다** — `Reference/` 가 같은 내용을 갖고 있고,
> 그 절의 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> 가 정정한 낡은 정보**였다.

### 10.1 본 설계와의 호환성 판정

| CLI | 네이티브 버전관리 | 본 설계와의 관계 |
|---|---|---|
| **Claude** | git ref + SHA 핀 + `plugin.json` semver | ✅ **정합** — repo 가 git 이므로 메타파일 2개로 네이티브 UX 를 얻는다([ADR-0003](../../Decisions/0003_single_repo_typed_manifest.md)<!--r298886917933--> 결정 4) |
| **Antigravity** | 패키지 버전 ↔ `installed_version.json` 분리 추적 | ⚠️ **동등 표준 없음** — junction 미추적이라 `copy` 배포([ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.7) |
| **Codex** | 스킬 폴더 존재로 인식 · 심링크 공식 지원 | ✅ **정합** — per-item junction. frontmatter 엄격 시 `skill_fm.strip` fallback |

**공통 판정**: 세 CLI 모두 `SKILL.md` 표준을 공유하므로 **단일 원본 + CLI별 배포 방식**이 성립한다(SR-01[SR-01]<!--r510676956053-->·SR-02[SR-02]<!--r606710443839-->).

---

## 11. 외부 검토 반영 — 설계에 남은 것

**처리 결정은 [ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 가 정본이다.**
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

- 근거는 **결정성 고정**이다 → [ADR-0004](../../Decisions/0004_external_review_response.md)<!--r230222463273--> 2.4
- 커밋은 diff 를 리뷰한 «다음» 작업자가 한다 — 누가 하는지는 작업 원칙 [WP-3.11]<!--r251911173712--> 이 정하고 배포기는 정하지 않는다

---

## 12. 배포 매트릭스 — 현재 설계 [배포매트릭스]<!--t759838578601-->

> **조사 기록·기각된 대안은 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | Codex 에이전트 포맷 정정(YAML → TOML) | [ADR-0005](../../Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
> | `~/.agents/skills` 단일 경로 통합 **기각**과 그 검증 | [ADR-0006](../../Decisions/0006_reject_shared_agents_path.md)<!--r473770034705--> |
> | 각 CLI 의 스캔 경로·frontmatter 규격 | [`codex_structure.md`](../../Reference/codex_structure.md)<!--r543143367129--> |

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
- **자산명 `directives`**: 옛 이름은 `memory` 였다 → [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724-->

---

## 변경이력

**이 조각의 이력은 [배포 설계](../010_SDD_deploy.md)<!--r993724034032--> 끝이 갖는다** — 옛 이력은 [`CHANGELOG.md`](CHANGELOG.md)<!--r652601066923--> 다.
여기 다시 적으면 두 벌이 되어 갈라진다(작업 원칙 [WP-21]<!--r476959438020-->).
