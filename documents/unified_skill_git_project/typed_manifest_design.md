# 설계 문서: AI CLI 통합 Skill/Agent Git 저장소 — 타입형 manifest 아키텍처

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **상태**: 설계 골격 (구현 착수 전, 승인 대기)
- **선행 문서**: 동일 디렉터리의 `corrected_structure_and_maintainability.md`(실측 정정판), `unified_structure_report.md`(초안). 본 문서가 최신본이며 위 두 문서는 참조용으로 유지한다.

### 개정 이력 (최신이 위 — 규칙 [12])
- **2026-06-13 (rev.5, Claude Code Opus 4.8)**: 3개 CLI 구조 재조사(디스크+인터넷, `../cli_structure_reference/`) 반영(**§12 신설**) — (a) **[정정]** Codex 에이전트는 `~/.codex/agents/<name>.toml`(name/description/developer_instructions) → `agents-as-codex-yaml`(skill/yaml) 규칙을 **`agents-as-codex-toml`**(TOML)로 교체, 핸들러 신규 구현, (b) Codex 스킬 **심링크 공식 지원** 확인(junction 정당), (c) `.agents/skills`·`~/.agents/skills`가 **Antigravity·Codex 공통 경로**(통합 후보), (d) Antigravity subagent는 동적(정적 파일 폐기) 재확인.
- **2026-06-13 (rev.4, Claude Code Opus 4.8)**: 외부 검토(`manifest_design_improvements.md`) 반영(**§11 신설**) — 2.3 Junction 백업 타임스탬프화, 2.4 transform 자동커밋 폐기(생성만+CI diff-check, 규칙 [3.11] 정합), 2.5 파생물 DO-NOT-EDIT 헤더 강제, 2.6 gitignored `local.config.yaml` 장치별 오버라이드, 2.7 Codex `copy`+`skill_fm.strip` fallback 명문화 및 install.ps1 `copy` 모드 추가. (2.1·2.2는 rev.3에서 기해소)
- **2026-06-13 (rev.3, Claude Code Opus 4.8)**: **파일럿 검증 수행**(§10.3 재작성). 검증 결과로 설계/구현 정정 — (a) Codex 스킬은 폴더 존재로 인식(설치기는 다운로더일 뿐) → raw junction OK, 단 `~/.codex/skills/.system` 보존 위해 **per-item junction** 채택, (b) Codex frontmatter는 `name`/`description`만 허용(skill-creator 규격) → `version`/`allowed-tools` 위험 플래그, (c) Claude 플러그인은 skills뿐 아니라 **agents/commands까지 번들** → Claude는 junction **전면 제외**, (d) 메모리 경로 정정(`~/.claude/CLAUDE.md`·`~/.codex/AGENTS.md`), (e) Junction 무권한 생성 확인.
- **2026-06-13 (rev.2, Claude Code Opus 4.8)**: CLI별 버전관리 포맷 호환성 조사 결과 반영(**§10 신설**). **Claude 플러그인 패키징 채택**(§2.7·§3·§6) — repo를 Claude 플러그인/마켓플레이스 구조로도 구성해 네이티브 버전관리 UX 확보. 에이전트 transform 출력 포맷을 Codex용 **YAML**로 보정.
- **2026-06-13 (rev.1, Claude Code Opus 4.8)**: 최초 설계 골격 작성.

---

## 0. 한눈에 보기 (요약)

- **목표**: Claude Code · Antigravity · Codex 3개 AI CLI의 **본인 소유** Skill/Agent/Command/Memory를 단일 Git 저장소에서 버전관리하고 장치 간 동기화한다.
- **채택 구조**: **방식2(공통 디렉터리 / 단일 소스) + 타입형 manifest**. CLI별 복제(방식1)는 드리프트·멀티마스터 문제로 기각.
- **배포**: 동일 포맷 자산은 **Junction**(즉시 반영, 관리자 권한 불필요), 단일파일 룰은 **merge-block**, 포맷이 다른 자산만 **transform 핸들러**(단방향·온디맨드·git 커밋).
- **manifest**: 평면 경로표가 아닌 **`경로 + mode + handler + 조건 + 필드정책`** 타입형 선언. 차이의 약 80%를 선언만으로 흡수, 나머지는 핸들러 위임.
- **버전관리 호환**: 3개 CLI 모두 git/패키지 기반이라 본 설계와 충돌 없음(§10). **Claude 플러그인 패키징 채택** — repo에 `.claude-plugin/plugin.json` + `marketplace.json`(git ref+sha)을 두어 Claude 네이티브 버전관리 UX까지 동시 충족.
- **저장소 위치**: `<workspace>\ai_agent_skills` (OneDrive 비동기화 경로 → Junction 안전). remote: `github.com/captainoh/ai_agent_skills`.

---

## 1. 배경 및 디스크 실측 현황 (win32 / 사용자 `<user>`)

| 항목 | Claude Code (`~/.claude/`) | Antigravity (`~/.gemini/`) | Codex (`~/.codex/`) |
|---|---|---|---|
| Skill 경로 | `skills/<name>/SKILL.md` | `config/plugins/<plugin>/skills/<name>/SKILL.md` | `skills/` (신규 생성, 비어있음) |
| Skill frontmatter | `name`, `description`, **`user-invocable`, `allowed-tools`** | `name`, `description` | 검증 필요(동일 추정) |
| Agent/서브에이전트 | `agents/<name>.md` | 플러그인 단위 | `prompts/` 또는 `AGENTS.md` |
| Command | `commands/<name>.md` | — | `prompts/<name>.md` |
| 메모리/룰 | `CLAUDE.md` | `GEMINI.md` | `AGENTS.md` |
| 설정 | `settings.json`(JSON) | gemini settings | `config.toml`(TOML) |

**핵심 실측 발견**
1. Claude · Antigravity · (추정)Codex가 **동일한 `SKILL.md` 표준**(YAML frontmatter + `scripts/`)을 공유 → 스킬 원본 1벌로 3개 CLI 커버 가능. 차이는 "로드 경로"가 대부분.
2. 단, **frontmatter 필드는 다름**: Claude만 `allowed-tools`·`user-invocable`을 사용. (추가 키는 보통 타 CLI가 무시 → 대개 무해, 엄격검증 CLI만 필터 필요)
3. `~/.gemini/.../science/`의 스킬 39개는 **Google DeepMind 배포 외부 플러그인**(`google-deepmind/science-skills`, v1.1.0, 자체 업데이터 보유) → **본 저장소 마이그레이션 대상 아님**(업스트림 포크가 되어 충돌·중복 유발).
4. `<data>`는 OneDrive(`C:\Users\<user>\OneDrive`) 비동기화 경로 → **Junction이 클라우드 sync와 충돌하지 않음**.

---

## 2. 설계 결정과 근거 (Why)

각 결정은 검토한 대안과 기각 사유를 함께 기록한다.

### 2.1 방식2(공통 단일 소스) 채택 — 방식1(CLI별 분리) 기각
- **근거**: 3개 CLI가 동일 `SKILL.md` 표준을 공유하므로, CLI별로 스킬을 복제하면 순수 중복이 발생하고 복제본이 시간이 지나며 어긋나는 **드리프트**가 구조적으로 발생한다.
- **방식1 + LLM 주기 동기화 대안 기각**: CLI별 복제본을 LLM이 주기적으로 동기화하는 안을 검토했으나 — (a) **비결정성**(같은 입력에 다른 산출물, 특히 `scripts/` 실행코드 오염 위험), (b) **멀티마스터 충돌**(N개 편집 가능 지점 → SoT 소멸), (c) **조용한 손상**(frontmatter 누락·코드 변경이 비가시), (d) git이 이미 결정적으로 푸는 "추적·버전·동기화"의 재발명 — 으로 주 메커니즘으로는 부적합. git + 결정적 배포가 우위.
- **단, LLM의 진짜 가치(포맷 변환)는 보존**: 포맷이 본질적으로 다른 자산에 한해 **단방향·온디맨드·git 커밋되는 빌드 스텝**으로 좁혀 활용(§5.3 transform).

### 2.2 글로벌 폴더 직접 편집 금지, repo = 유일 실체
- **근거**: 드리프트의 원천은 "실체가 둘 이상"인 상태다. 글로벌 경로엔 링크만 두고 실체를 repo 하나로 고정하면 드리프트가 원천 차단된다.

### 2.3 배포 = Junction 우선
- **근거**: Windows 디렉터리 Junction(`New-Item -ItemType Junction`)은 **관리자 권한 불필요**하고, repo 편집이 **즉시 반영**된다. 심볼릭 링크는 관리자/개발자모드 필요로 열위. 복사 방식은 편집마다 재배포 필요 + 드리프트 위험으로 열위.
- **예외**: 사용자 수기 내용과 공존해야 하는 단일파일(룰)은 Junction 불가 → merge-block. 포맷이 다른 자산은 transform.

### 2.4 타입형 manifest (평면 경로표 기각)
- **근거**: 경로 매핑만으로는 ④frontmatter 필드, ⑤자산 부재(agent→prompt), ⑥단일파일 병합 같은 차이를 표현할 수 없다. 각 rule에 **`mode`/`handler`/`조건`/`필드정책`**을 둔 타입형으로 설계하면 차이의 약 80%를 선언만으로 흡수하고, 나머지는 "어떤 핸들러를 쓸지"만 선언하고 변환을 위임할 수 있다. 신규 CLI 추가 시 `clis` 한 항목 + rule 몇 줄로 확장된다.

### 2.5 설정 파일(JSON↔TOML) 동기화 제외
- **근거**: `settings.json`↔`config.toml`은 문법·의미 변환 위험이 크고, 대개 장치 고유(경로·자격증명) 설정이라 동기화 가치가 낮다. **범위 밖**으로 두어 위험을 줄인다.

### 2.6 외부 플러그인(science 등) 비포함
- **근거**: 자체 업스트림·업데이터가 있는 배포형 플러그인을 repo로 옮기면 포크·중복·업데이트 충돌이 발생한다. repo 스코프는 **본인이 작성/소유하고 동기화하려는 자산**으로 한정.

### 2.7 Claude 플러그인 패키징 채택 (rev.2)
- **근거**: 실측 결과 Claude의 네이티브 버전관리 모델은 **git ref + 커밋 SHA 핀**(`marketplace.json`의 `source`) + `.claude-plugin/plugin.json`의 semver `version`이다(§10). 우리 repo가 어차피 git이므로, repo에 **`.claude-plugin/plugin.json` + `marketplace.json`을 추가**하면 *동일한 junction 동기화*를 유지하면서도 Claude에서는 **플러그인으로 설치/업데이트(네이티브 버전 UX)**까지 받을 수 있다. 추가 비용이 작고(메타파일 2개), git 핀 모델이라 본 설계의 semver 태그와 정합한다.
- **검토한 대안 / 적용 범위**: Antigravity·Codex에는 동등한 "git-ref 플러그인" 표준이 없으므로 이들에는 종전대로 junction(개인 스킬 경로)로 배포한다. 즉 **Claude만 추가로 네이티브 패키징 이득**을 얻고, 나머지는 변화 없음(이중 구조 아님 — 동일 `skills/` 원본을 Claude는 플러그인 메타로도 노출).

---

## 3. 저장소 디렉터리 구조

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
├── memory/                            # 룰/페르소나
│   ├── common.md                      # 3개 CLI 공통 코어
│   ├── claude.partial.md              # CLI별 차이 조각
│   ├── gemini.partial.md
│   └── codex.partial.md
├── adapters/                          # transform 핸들러 (포맷이 다른 자산용)
│   └── agent_to_prompt/               # 예: Claude agent → Codex prompt 변환기(템플릿 또는 LLM 빌드스텝)
├── overrides/                         # 특정 스킬이 특정 CLI에서만 달라야 할 때(예외적)
│   └── <cli>/<skill_name>/SKILL.md
├── install/
│   ├── install.ps1                    # Windows 배포기 (Junction/merge/transform, 멱등)
│   ├── install.sh                     # macOS/Linux 배포기 (symlink)
│   └── lib/                           # 타깃 해석·검증 공통 함수
├── manifest.yaml                      # ★ 타입형 선언 (무엇을→어디로→어떻게)
├── .claude-plugin/                    # ★ Claude 플러그인 패키징 (rev.2)
│   ├── plugin.json                    # name·description·semver version (Claude 네이티브)
│   └── marketplace.json               # git source(ref+sha)로 자기 자신을 플러그인으로 등록
├── .gitignore                         # auth.json, *.sqlite, credentials 제외
├── CHANGELOG.md                       # semver 이력 (최신이 위 — 규칙 [12])
└── README.md                          # 부트스트랩/운영 안내
```

---

## 4. 타입형 manifest 스키마

```yaml
version: 1

# 1) CLI 정의 — root 경로, 활성 여부, 스킬 frontmatter 정책
clis:
  claude:
    root: "~/.claude"
    enabled: true
    skill_fm: passthrough                      # Claude 전용 필드 보존
    skills_deploy: plugin                       # rev.2: 스킬은 플러그인 패키징으로 로드(.claude-plugin)
                                                #        → 개인경로 junction과 병용 금지(중복로드 방지, §10.3-3)
                                                #        agents/commands는 종전대로 junction
  gemini:
    root: "~/.gemini/config/plugins/local-skills"   # CLI 기본관리 폴더(science 등)와 분리
    enabled: true
    skill_fm: { strip: [allowed-tools, user-invocable] }  # 엄격검증 시에만 필터(기본 무해)
  codex:
    root: "~/.codex"
    enabled: false                             # 미사용 시 자동 제외(설치기 감지로 override)
    skill_fm: passthrough

# 2) 배포 규칙 — 각 rule이 mode/handler/조건을 가진다
rules:
  # [동일 포맷] 순수 경로 매핑 → manifest 단독, 변환 불필요
  # 주의: claude는 .claude-plugin 패키징으로 로드하므로 junction 대상에서 제외(중복로드 방지)
  - id: skills
    src: skills/
    map: { gemini: skills, codex: skills }
    mode: junction

  - id: commands
    src: commands/
    map: { claude: commands, codex: prompts }
    mode: junction

  # [Claude 전용 자산]
  - id: agents
    src: agents/
    map: { claude: agents }
    mode: junction

  # [포맷 상이] Claude agent(md) → Codex agent(YAML). manifest는 핸들러만 선언
  - id: agents-as-codex-yaml
    src: agents/
    map: { codex: skills }                      # Codex는 skill 내 agents/*.yaml 형태로 수용
    mode: transform
    handler: adapters/agent_md_to_codex_yaml    # md frontmatter → YAML 변환
    output_format: yaml                          # Codex 에이전트는 YAML (실측: imagegen/agents/openai.yaml)
    direction: one-way                          # SoT(agents/) → 파생물. 역방향 금지
    commit_output: true                         # 산출물을 git에 커밋해 비결정성 고정

  # [단일파일 병합] 사용자 수기 내용과 공존
  - id: memory
    src: memory/common.md
    map:
      claude: "../CLAUDE.md"                    # root 기준 상대 → ~/.claude/../CLAUDE.md = ~/CLAUDE.md
      gemini: "../../GEMINI.md"
      codex:  "../AGENTS.md"
    mode: merge-block
    markers: { begin: "# >>> ai_agent_skills >>>", end: "# <<< ai_agent_skills <<<" }
    overlay: { claude: memory/claude.partial.md, gemini: memory/gemini.partial.md, codex: memory/codex.partial.md }
```

### 배포 모드 정의
| mode | 동작 | 사용 자산 | 권한 |
|---|---|---|---|
| `junction` | repo→글로벌 디렉터리 링크(즉시 반영) | skills, agents, commands | 불필요 |
| `merge-block` | 마커 사이 블록만 갱신(복사·공존) | memory/룰 파일 | 불필요 |
| `transform` | handler 호출로 포맷 변환 후 산출(단방향·git 커밋) | agent→prompt 등 | 불필요 |

---

## 5. Workflow

### 5.1 신규 장치 부트스트랩
```
git clone github.com/captainoh/ai_agent_skills
cd ai_agent_skills
pwsh install/install.ps1            # (Win)  /  bash install/install.sh (mac·linux)
   → $USERPROFILE 감지 → manifest의 ~ 해석
   → .claude/.gemini/.codex 설치 여부 자동 감지(enabled override)
   → junction 생성 / merge-block 갱신 / transform 핸들러 실행
   → -Validate: frontmatter 스키마·중복 name·댕글링 링크 점검
   → -DryRun:   변경 없이 계획만 출력
```

### 5.2 일상 편집 → 동기화
```
[편집]   repo의 skills/<name>/ 직접 수정
            └─ junction 자산은 모든 CLI에 즉시 반영(복사 불필요)
[저장]   git add / commit / push        ← 커밋·푸시는 사용자가 직접 수행 (규칙 [3.11])
[타 장치] git pull
            └─ junction은 이미 repo를 가리키므로 자동 반영
            └─ manifest를 바꾼 경우에만 install 재실행
```

### 5.3 포맷이 다른 자산(transform) 빌드 — 단방향·온디맨드
```
SoT(예: agents/foo.md) 수정
   → install 또는 별도 `build` 시 handler(agents-as-codex-prompt) 1회 실행
   → codex/prompts/foo.md 산출
   → git diff로 리뷰 후 커밋(비결정성을 결정적 아티팩트로 고정)
[원칙] 주기 폴링 ✗ / 양방향 ✗ / 산출물 직접편집 ✗ (항상 SoT에서 재생성)
```

### 5.4 신규 CLI 추가
```
1. clis: 에 <new_cli> 항목 추가(root, skill_fm)
2. 해당 CLI가 SKILL.md 표준이면 → 기존 rule의 map에 한 줄 추가로 끝
3. 포맷이 다르면 → adapters/<handler> 추가 + transform rule 1개 추가
```

### 5.5 신규 스킬 추가
```
skills/<new_skill>/{SKILL.md, scripts/} 생성
   → frontmatter에 name·description·version 기재, 절대경로 금지
   → 이미 junction된 skills/ 하위라 별도 배포 불필요(즉시 반영)
```

---

## 6. 버전 관리 전략

- **저장소 레벨**: semver Git 태그(`v1.3.0`) + `CHANGELOG.md`(최신이 위, 규칙 [12]).
- **Claude 네이티브 레벨 (rev.2)**: `.claude-plugin/plugin.json`의 semver `version` + `marketplace.json`의 git `ref`/`sha` 핀. Claude는 이 메타로 플러그인 설치·업데이트를 네이티브 처리. **repo 태그 push 시 `plugin.json.version`도 함께 올린다**(단일 버전 정책).
- **스킬 레벨**: 각 `SKILL.md` frontmatter `version:` 필드로 개별 추적(Claude 인식, 타 CLI 무시 → 안전).
- **이식성 1순위 규칙**: 스크립트에 절대경로(`C:/Users/...`, `<data>/...`) 금지. 데이터 경로는 `--input`/`--output` 런타임 인자로만 받는다. (과거 `SKILL_v8`의 이중 하드코딩이 동기화 최대 걸림돌이었음)
- **CI(후속, GitHub Actions)**: frontmatter 스키마 검사 + 스크립트 lint + `install.ps1 -DryRun` 검증.

---

## 7. 마이그레이션 단계

1. repo 스캐폴딩: §3 구조 + `.gitignore` + `manifest.yaml` 골격 + `install.ps1` 골격.
2. **파일럿 스킬 1개**로 Claude + Antigravity + Codex 동시 junction 검증 + **Codex의 `SKILL.md` 지원 여부 실측**.
3. 검증 성공 시 본인 소유 스킬/에이전트/커맨드를 순차 이관(외부 플러그인 제외).
4. memory 조각(common + CLI별 partial) 구성 및 merge-block 검증.
5. transform 핸들러(필요 시) 추가, CI 도입.

---

## 8. 위험 요소 및 한계

| 항목 | 내용 | 완화 |
|---|---|---|
| Codex SKILL.md 지원 미검증 | `~/.codex/skills/`가 비어있어 포맷 호환 미확정 | 파일럿(§7-2)에서 실측, 미지원 시 adapters/codex로 전환 |
| Junction 댕글링 | repo 이동/삭제 시 링크 깨짐 | `install -Validate`로 주기 점검 |
| CLI 업데이터의 글로벌 폴더 덮어쓰기 | Antigravity가 `plugins/` 관리 | CLI 기본관리 폴더와 분리된 `plugins/local-skills`에 junction |
| frontmatter 엄격검증 CLI | 추가 키 거부 가능성 | `skill_fm.strip` 정책으로 필터(copy 모드) |
| transform 비결정성 | LLM 핸들러 산출물 변동 | 단방향·git 커밋·diff 리뷰로 고정 |

## 9. 범위 밖 (Non-Goals)

- 설정 파일(`settings.json` ↔ `config.toml`) 동기화 — 장치 고유로 유지.
- 외부 배포 플러그인(science 등) 관리 — 각 업스트림/마켓 업데이터에 위임.
- 자격증명(`auth.json`, `oauth_creds.json`, `*.sqlite`) — `.gitignore`로 영구 제외.

---

## 10. CLI별 버전관리 포맷 호환성 (실측 조사, rev.2)

### 10.1 실측한 각 CLI의 버전관리 포맷

**Claude Code — git ref + SHA 핀 (가장 정교)**
- 배포/버전 모델: `marketplace.json`이 플러그인을 **git source로 핀**.
  ```json
  "source": { "source": "git-subdir", "url": "...git",
              "ref": "v1.5.5", "sha": "bc781f96be8ce17a2972e8a9a3ef38b1ca7e8cc4" }
  ```
- 패키지 버전: `.claude-plugin/plugin.json`의 semver `version`(예 `0.0.4`).
- 스킬 버전: `SKILL.md` frontmatter의 **선택적 `version:`**(공식 스킬 13개가 `0.1.0`/`0.2.0`/`1.0.0` 사용).
- 에이전트: `agents/*.md` frontmatter = `name`/`description`/`tools`, **버전 필드 없음**.

**Antigravity — 패키지 버전 + 설치버전 분리**
- `plugin.json.version`(업스트림 `1.1.0`) ↔ `installed_version.json`(`1.0.4`)을 분리 추적해 업데이트 감지.
- 개별 스킬 `SKILL.md`는 `name`/`description`만(버전 미사용).

**Codex — 네이티브 스킬 시스템 보유(신규 확인)**
- `~/.codex/skills/.system/`에 `skill-creator`·**`skill-installer`**·`plugin-creator`·`imagegen` 등 시스템 스킬 존재.
- 레이아웃 = `SKILL.md` + `references/` + `assets/` + **`agents/*.yaml`** → SKILL.md 표준 채택, 단 **에이전트는 YAML**.
- `skill-installer`·`.codex-system-skills.marker` 존재 → **설치기 기반 등록 모델**일 가능성(raw 폴더 인식 여부 미검증).

| 계층 | Claude | Antigravity | Codex |
|---|---|---|---|
| 배포/버전 모델 | **git ref + sha 핀** | 패키지 ver + `installed_version.json` | **skill-installer**(등록형 추정) |
| 패키지 버전 | `.claude-plugin/plugin.json` | `plugin.json` + `installed_version.json` | (매니페스트 추정) |
| 스킬 버전 | `SKILL.md` `version:` (선택) | 미사용 | TBD(파일럿) |
| 에이전트 | md, 버전 없음 | 플러그인 단위 | **YAML** |

### 10.2 본 설계와의 호환성 판정

| 항목 | 호환성 | 근거 |
|---|---|---|
| `SKILL.md`의 `version:` | ✅ 완전 호환 | Claude 인식 선택 필드, 타 CLI 추가키 무시 |
| git 기반 버전관리 | ✅ 오히려 정합 | Claude 네이티브 모델 자체가 git ref+sha |
| 개인 스킬 경로 junction | ✅ 호환 | 개인 경로엔 경쟁 네이티브 버전기구 없음 → 충돌 상대 부재 |
| **Claude 플러그인 패키징(rev.2 채택)** | ✅ 네이티브 충족 | `.claude-plugin/plugin.json` + `marketplace.json`(git ref+sha)로 Claude 네이티브 버전 UX 확보 |
| 에이전트 | 🟡 transform 필요 | Claude=md / Codex=YAML → `agents-as-codex-yaml` 핸들러(§4). Antigravity는 개별 에이전트 없음 |

**결론**: 본 설계는 **세 CLI 모두와 충돌하지 않는다.** 동기화 대상을 각 CLI의 개인(user) 스킬 경로로 잡아 네이티브 패키지-버전 기구와 분리했고, **Claude에 한해 플러그인 패키징을 추가 채택**해 네이티브 버전관리 UX까지 확보한다.

### 10.3 파일럿 검증 결과 (rev.3, 2026-06-13)

`skills/pilot-hello` 1개 스킬 + 샌드박스 Junction 테스트 + `install.ps1 -DryRun/-Validate` 라이브 실행으로 검증.

| # | 검증 항목 | 결과 | 조치 |
|---|---|---|---|
| 1 | Junction 무권한 생성 | ✅ IsAdmin=False에서 생성·해석 성공 | 설계 §2.3 확정 |
| 2 | Codex 스킬 인식 모델 | ✅ `~/.codex/skills/<name>/` **폴더 존재로 인식**(skill-installer는 다운로더, "Restart Codex to pick up") | `mode: install-codex` **불필요**, junction 유지 |
| 3 | Codex `.system` 보존 | ⚠️→✅ 전체-디렉터리 junction 시 `.system` 가려짐 | **per-item junction**으로 변경(폴더별) |
| 4 | Codex frontmatter 스키마 | ⚠️ skill-creator 규격: **`name`/`description`만**, "다른 필드 넣지 말 것"(L356). UI메타는 `agents/openai.yaml` | `version`/`allowed-tools`는 **무시될 가능성 높음(미검증)**. 엄격 거부 시 codex만 `skill_fm.strip`+copy. 공유 frontmatter 최소화 권장 |
| 5 | Claude 플러그인 번들 범위 | ⚠️→✅ 플러그인이 skills뿐 아니라 **agents·commands까지 제공** | Claude는 junction **전면 제외**(skills/agents/commands 모두 플러그인). install.ps1이 claude+junction 조합 자동 스킵 |
| 6 | 글로벌 메모리 경로 | 🐛→✅ `~/.gemini/GEMINI.md` 실존(4323B) 정확 / Claude·Codex는 잘못 매핑 발견 | `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`로 정정 |
| 7 | 스크립트 이식성 | 🐛→✅ pilot 스크립트 em-dash가 cp949 콘솔서 크래시 | ASCII로 정정(절대경로 금지 원칙과 동일 맥락) |
| 8 | install.ps1 `-Validate` | 🐛→✅ StrictMode `.Count` 크래시 | `@()` 배열 래핑으로 수정 |

**확정된 배포 매트릭스 (파일럿 반영)**
| 자산 | Claude | Antigravity(gemini) | Codex |
|---|---|---|---|
| skills | **플러그인**(.claude-plugin) | per-item junction | per-item junction(.system 보존) |
| agents | 플러그인 | — (subagent 동적, 정적 파일 없음) | **transform → TOML** (`~/.codex/agents/<name>.toml`) |
| commands | 플러그인 | — | junction → `prompts/` |
| memory | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

### 10.4 잔여 검증 (사용자 환경에서 실행 필요 — CLI 실구동)
1. **Antigravity local-skills 플러그인 등록**: `plugins/local-skills/`가 plugin.json 없이도 스킬을 로드하는지(아닐 경우 `local-skills/.gemini-plugin/plugin.json` 또는 `.codex`식 매니페스트 필요) — Antigravity 실행해 확인.
2. **Codex live load**: codex `enabled: true`로 배포 후 Codex 재시작 → `pilot-hello` 인식 + `version` frontmatter 거부 여부 확인.
3. **Claude 플러그인 설치 방식**: `/plugin marketplace add <로컬경로>` → 설치가 **git clone(스냅샷)인지 로컬 참조(라이브)인지** 확인. clone이면 Claude는 "릴리스 단위"(pull→reinstall), 라이브면 즉시 반영. 버전관리 의도와 정합하나 편집 즉시성에는 차이.

---

## 11. 외부 검토 반영 (rev.4) — `manifest_design_improvements.md`

7개 제안 중 5개를 반영, 2개는 rev.3에서 기해소. (분석 근거는 `pilot_verification_report.md` §3.3 참조)

| # | 제안 | 처리 | 반영 내용 |
|---|---|---|---|
| 2.1 | Claude 패키징/junction 모순 | ✅ 기해소(rev.3) | Claude는 skills+agents+commands 모두 플러그인 로드 → junction 전면 제외. (제안의 "내부 junction"은 불필요: repo 루트=플러그인 루트가 표준) |
| 2.2 | gemini 메모리 경로 | ✅ 기해소(rev.3) | `~/.gemini/GEMINI.md` 실측·검증 |
| 2.3 | Junction 백업 데이터 유실 | ✅ 반영 | 고정 접미사 → **타임스탬프**(`_backup_yyyyMMdd_HHmmss`). 다회 실행 시 이전 백업 보존 |
| 2.4 | transform 자동커밋 폐기 | ✅ 반영 | manifest `commit_output` → `generate_only: true`. 산출물 **생성만**, 사용자 리뷰 후 커밋, CI가 diff-check. **규칙 [3.11] 정합** |
| 2.5 | 파생물 경고 헤더 | ✅ 반영 | manifest `warn_header: true` + 핸들러 계약(adapters README)에 **DO-NOT-EDIT 헤더** 강제 |
| 2.6 | 로컬 전용 설정 분리 | ✅ 반영 | gitignored **`local.config.yaml`**(예시: `local.config.example.yaml`)로 장치별 `enabled`/`root` 오버라이드. install.ps1이 manifest 위에 병합 |
| 2.7 | Codex fallback 명문화 | ✅ 반영 | install.ps1에 **`copy` 모드 + `skill_fm.strip`** 추가. junction/frontmatter 거부 시 codex skills를 `mode: copy`로 전환하면 복사 배포 + 비표준 키 제거(manifest codex 주석에 절차 명문화) |

### 11.1 새 배포 모드: `copy`
| mode | 동작 | 용도 |
|---|---|---|
| `copy` | per-item 복사 + (옵션)`skill_fm.strip`으로 SKILL.md frontmatter 키 제거 | junction 미지원/frontmatter 엄격 CLI용 fallback |

### 11.2 갱신된 버전관리 정책 (2.4 반영)
transform 산출물은 **자동 커밋하지 않는다.** 워크플로: 빌드(생성) → `git diff` 리뷰 → 사용자 커밋(규칙 [3.11]) → CI가 "SoT로 재생성한 결과와 커밋된 산출물의 diff"를 검사해 불일치 시 실패.

---

## 12. CLI 구조 재조사 반영 (rev.5) — `../cli_structure_reference/`

3개 CLI(Claude/Antigravity/Codex)를 디스크 실측 + 인터넷 공식문서로 재조사한 결과를 반영.

### 12.1 [정정] Codex 에이전트 = TOML
- **발견(공식)**: Codex 커스텀 서브에이전트는 `~/.codex/agents/<name>.toml`(개인)·`.codex/agents/`(프로젝트), 필수 `name`/`description`/`developer_instructions`.
- **조치**: manifest `agents-as-codex-yaml`(→skill/openai.yaml) **오류 → `agents-as-codex-toml`로 교체**. map `{ codex: agents }`, output `toml`. 신규 핸들러 `adapters/agent_md_to_codex_toml/handler.ps1`(결정적·생성만·DO-NOT-EDIT 헤더). 구 yaml 어댑터 삭제.

### 12.2 Codex 스킬 심링크 공식 지원
- 공식 문서가 **symlinked skill 폴더 지원** 명시 + `~/.codex/skills`/`~/.agents/skills`/`.agents/skills` 스캔, frontmatter **name/description만(version 없음)**. → 우리 per-item junction + (엄격 시) `skill_fm.strip` fallback이 정당함을 재확인.

### 12.3 `.agents/skills` — Antigravity·Codex 공통 경로(통합 후보)
- **발견**: `~/.agents/skills`(개인)·`.agents/skills`(워크스페이스)를 **Antigravity와 Codex가 공유**.
- **시사점**: 두 CLI를 **단일 `~/.agents/skills` junction**으로 동시 커버할 잠재력 → manifest를 향후 다음과 같이 단순화 검토(현재는 검증된 개별 경로 유지):
  ```yaml
  # (후보) 통합 경로 — 한 번의 per-item junction으로 gemini+codex 동시
  #   clis.shared_agents: { root: "~/.agents/skills" }
  #   skills rule map: { shared_agents: "" }  (junction, per-item)
  ```
  단, 이 장치엔 `~/.agents/`가 아직 없어 **실로드 검증 후 전환**(§10.4에 추가).

### 12.4 Antigravity subagent 동적 — 비대상 재확인
- Antigravity는 정적 에이전트 파일을 폐기(런타임 동적 오케스트레이션) → 우리 `agents/`를 Antigravity 대상에서 제외한 설계가 정확.

### 12.5 갱신된 배포 매트릭스(요약)
| 자산 | Claude | Antigravity | Codex |
|---|---|---|---|
| skills | 플러그인 | per-item junction (plugins/local-skills 또는 ~/.agents/skills 후보) | per-item junction(`~/.codex/skills`, 심링크 공식 지원) |
| agents | 플러그인 | — (동적) | **transform → `~/.codex/agents/<name>.toml`** |
| commands/prompts | 플러그인 | — | junction → `~/.codex/prompts` |
| memory | `~/.claude/CLAUDE.md` | `~/.gemini/GEMINI.md` (+워크스페이스 `AGENTS.md` 검토) | `~/.codex/AGENTS.md` |

### 12.6 잔여(실구동) 추가
- `~/.agents/skills` 단일 경로의 Antigravity+Codex 동시 인식 검증 → 성공 시 manifest 통합.
- Codex `agents/*.toml` 실로드 + Antigravity 워크스페이스 `AGENTS.md` 적용 검증.
