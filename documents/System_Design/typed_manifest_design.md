---
type: sdd
updated: 2026-07-30
status: reviewed
---

# 설계 문서: AI CLI 통합 Skill/Agent Git 저장소 — 타입형 manifest 아키텍처

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **상태**: 설계 골격 (구현 착수 전, 승인 대기)
- **선행 문서**: 동일 디렉터리의 `corrected_structure_and_maintainability.md`(실측 정정판), `unified_structure_report.md`(초안). 본 문서가 최신본이며 위 두 문서는 참조용으로 유지한다.

### 개정 이력 (최신이 위 — 규칙 [12])
- **2026-07-30 (rev.18, Claude Opus 5)**: **자산 `memory` → `directives` 개명 반영**. manifest 자산 `id`·`src`·`overlay` 와 디렉터리 트리(§구조)·배포 모드 표(`merge-block` 사용 자산)·재배포 트리거 목록·Claude 행 각주 총 **6곳**을 새 이름으로 고쳤다. 개명 근거는 충돌이 아니라 **이름-내용 불일치** — 그 폴더는 기억이 아니라 **자동 로드 지침**을 담는다([ADR-0002](../Decisions/0002_memory_asset_rename.md)). **설계 자체는 바뀌지 않았다**(자산 종류·mode·배포 대상 동일) — 바뀐 것은 이름뿐이다. 검증: `install.ps1 -DryRun` 이 `rule 'directives' (mode=merge-block)` 로 **같은 3 CLI 대상**(AGENTS.md·GEMINI.md·CLAUDE.md)을 잡고 `-Validate` 통과.
- **2026-06-22 (rev.17, Claude Code Opus 4.8)**: **Claude 플러그인 로딩 모델 정정 — "스냅샷"→"directory 소스 라이브 로딩"**. 재검증(2026-06-22) 결과 rev.7~16의 "로컬 마켓플레이스=스냅샷 복사, 편집 시 `marketplace update`+재설치 필요" 결론이 **사실 오류**로 확정. 근거: `~/.claude/settings.json`의 `extraKnownMarketplaces.ai-agent-skills` 소스 타입이 **`directory`**(repo 절대경로) → Claude가 **라이브 repo 폴더를 직접 스캔**. 실측: 6/20 추가된 `wiki-consult`(version 0.2.0)가 6/22 세션에 description 본문까지 로딩됨에도 6/14 설치 캐시(`plugins/cache/.../0.1.0/skills/`)에는 폴더 자체가 부재 → 로딩이 캐시가 아닌 라이브 디렉터리에서 이뤄짐을 증명(콘텐츠·버전 모두 라이브 우선). **정정 결론**: 신규 스킬·기존 스킬 내용 편집 모두 **`/reload-plugins`(또는 새 세션)만으로 반영**되며 `marketplace update`·재설치·install.ps1 불필요. 단 **새 머신 최초 1회** `/plugin marketplace add`+`/plugin install`은 여전히 필요(settings.json은 repo 밖이라 git 미동기화). §5.1.1(A)·§5.2(통합 case 표 신설)·§5.5·§10.4.3 정정.
- **2026-06-15 (rev.16, Claude Code Opus 4.8)**: **§5.0 사전 설치 패키지(Prerequisites) 신설**. repo 실측 의존성 기반으로 정리 — 필수(Git / PowerShell 5.1+·pwsh / **powershell-yaml**[install.ps1 필수] / Python 3 / mac·linux는 bash+**yq**[install.sh 필수]), 대상 AI CLI 최소 1개(local.config `enabled` 기준), 선택(pandoc·python-pptx = pandoc-slide-optimizer 전용, 미설치 시 graceful). winget/Homebrew **설치 예 + 확인 명령** 포함(§5.0.1~5.0.3 **Windows·macOS 양쪽** 예시 — Node.js winget/brew, pandoc winget/brew 등). 근거=`install.ps1`(`#requires 5.1`·powershell-yaml 가드)·`install.sh`(yq)·각 스킬 `SKILL.md`/스크립트.
- **2026-06-15 (rev.15, Claude Code Opus 4.8)**: **Codex `/skills` 미표시 관찰 반영 — §5.1.1(B)·§10.4.1 정정**. 사용자 실측: Codex `/skills` 목록에 ai-agent-skills 스킬(pilot-hello·pandoc-slide-optimizer)이 **표시되지 않음**. 옛 라인 "`/skills` … 노출 확인 → 호출로 엔드투엔드 점검"은 목록 노출을 전제해 사실과 불일치 → **인식 검증을 '직접 호출(인사 출력)'로 갈음**(rev.7 PASS 근거가 본래 인사메시지였음), '배포' 검증은 PowerShell 파일시스템 확인으로 분리 명시. §10.4.1 절차 2단계의 `/skills` 목록 조회 가정도 동일 정정. (Claude·Codex 공통으로 **관리 대상 스킬은 `/skills` 목록 비대상** 패턴 재확인.)
- **2026-06-15 (rev.14, Claude Code Opus 4.8)**: **§5.1 부트스트랩에 CLI별 install.ps1 후속 작업 신설(§5.1.1)**. install.ps1은 파일시스템 배포까지만이고 런타임 로더 인식은 CLI별 추가 작업이 필요함을 명문화 — **Claude**(`/plugin marketplace add`+`/plugin install`·스냅샷 모델·update 후 재설치), **Codex**(`codex.enabled` 선행·완전 재시작=등록 트리거·`/skills` 확인·`/subagents` 미표시 대비 `Get-ChildItem agents *.toml` 파일시스템 확인), **Antigravity**(실폴더 copy·`reparse=False` 확인·재시작 스캔·즉시반영 불가) 별 **실행 예** 추가. 근거=§10.4·§12.5(신규 사실 없음, 분산 내용 통합). **[같은 날 정정]** (A) Claude 검증 명령 `/skills`→**`/plugin details` + namespace 직접 호출(`ai-agent-skills:<skill>`)**로 교체 — 실측(`/plugin list --enabled` PASS이나 `/skills` 목록 미표시)으로 **플러그인 스킬은 `/skills` 비대상(정상), `/plugin` 소관 + namespace 노출**임이 확인됨(claude-code-guide 검증).
- **2026-06-14 (rev.13, Claude Code Opus 4.8)**: **Codex `/subagents` 미표시 관찰 반영(§10.4.4-목적 A 판정 보정)**. rev.11의 "에이전트 목록 노출=PASS"는 실은 **파일시스템 목록(`Get-ChildItem`)** 확인이었고, Codex **`/subagents` 명령에는 미표시**임이 드러남 → 목적 A를 "배포·변환 검증 완료 / 런타임 `/subagents` 등록 미확정"으로 보정. **§10.4.5 신설**(관찰·워크어라운드 `Get-ChildItem … -Filter *.toml`·원인 후보·다음 진단), §8 한계표에 행 추가. 변환 파이프라인 자체는 정상(영향 밖).
- **2026-06-14 (rev.12, Claude Code Opus 4.8)**: **stale 배포물 정리 대응**(외부 리뷰 `subagent_review_stale_cleanup_issue.md`). (A안) §5.1·§5.2·§5.5 문구 정정 — install 재실행은 신규추가·내용변경 반영이고 **삭제·개명은 자동 정리 안 됨 → `install.ps1 -Prune`** 명시. (B안) `install.ps1`에 **`-Prune` 구현**(junction=링크만·copy=managed 실폴더·transform=DO-NOT-EDIT 헤더 SoT 소멸분만 제거, 사용자 수기 파일 보존, `-DryRun` 병용 시 후보만 출력). stale 3종 주입 테스트로 선택적 제거·사용자 파일 보존·`-Validate` 통과 확인.
- **2026-06-14 (rev.11, Claude Code Opus 4.8)**: **Codex 에이전트 TOML 실로드 검증 PASS**(§10.4.4-목적 A). `~/.codex/agents/pilot-reviewer.toml`이 Codex 커스텀 에이전트 목록에 노출 확인 + TOML 파싱·필수3필드·멀티라인 보존·재생성 IDENTICAL 사전검증 통과 → agent(md)→Codex TOML 파이프라인 엔드투엔드 완료. §10.4.4·`pilot_verification_report.md` §0.5 갱신.
- **2026-06-14 (rev.10, Claude Code Opus 4.8)**: **§5.2/§5.5 동기화 워크플로 정정**(rev.7 배포모델 변경 미반영분). 옛 문구 "junction 자산은 모든 CLI에 즉시 반영 / manifest 바꾼 경우에만 install 재실행"이 부정확 — 실제로는 **즉시 반영 = Codex(junction) + 기존 스킬 *내용* 편집** 조합에만 성립. Antigravity(copy)·Claude(plugin 스냅샷)는 항상 재배포 필요, **신규 스킬 추가는 Codex조차 per-item junction 생성 위해 install 필요**. §5.2에 재배포 필요 케이스 목록·§5.5 정정 추가.
- **2026-06-14 (rev.9, Claude Code Opus 4.8)**: **§12.3 `.agents/skills` 통합 후보 실로드 검증 → 기각**. `pilot-agent` 격리 배치 후 실구동: **Codex PASS**(`~/.agents/skills` 스캔 확인) / **Antigravity FAIL**(미스캔, `install.ps1`로 local-skills 복사 후에야 인식). 단일 경로 통합 불가 → **현 개별 경로(codex junction + gemini copy) 확정 유지**. §12.3 헤더·§12.3.1 결과표·§10.4.4-목적 B·§12.6 갱신. (부수: install.ps1이 신규 스킬도 멱등 배포 재확인)
- **2026-06-14 (rev.8, Claude Code Opus 4.8)**: **문서↔실코드 정합성 동기화 + §12.3 검증 셋업**. (a) **§4 manifest 스키마 블록을 실제 `manifest.yaml`과 동기화**(옛 rev.1~2 잔존 정정): gemini `skill_fm` passthrough, `skills`→`skills-codex`(junction)/`skills-gemini`(copy) 분리, `gemini-plugin-manifest`(copy-file) 추가, commands `{codex:prompts}`만, `agents` junction 규칙 제거, `agents-as-codex-yaml`→`agents-as-codex-toml`(TOML/generate_only), memory 경로 정정. 모드표에 `copy`/`copy-file` 추가. (b) §0·§6 marketplace `source` "git ref+sha"→`"./"` 정정(rev.7 반영). (c) §8 위험표 "Codex 미검증"→해소. (d) **§12.3.1 신설**: `~/.agents/skills` 통합 후보 검증용 `pilot-agent` 스킬 생성·격리 배치(.agents에만 실폴더 copy) + **검증 세부 절차 기술**(사전조건 재확인 명령 / 절차 A Antigravity·B Codex·C 결과기록 / 기대결과 / 정리 명령) — 양 CLI 재시작 인식 대기.
- **2026-06-14 (rev.7, Claude Code Opus 4.8)**: **실구동 검증 진행** — (a) Codex live load PASS(§10.4.1, 인사메시지 확인), (b) Claude 플러그인 설치 PASS(§10.4.3, `source` 타입 `git`→`./` 정정·스냅샷 모델 확정), (c) **Antigravity 스킬 미인식 원인분석 + 조치(§10.4.2)**: symlink 미추적 추정 → manifest `skills` 규칙을 `skills-codex`(junction)/`skills-gemini`(copy)로 분리, install.ps1 copy 모드 보강(reparse point 제거·StrictMode `$null` 가드). **Antigravity 재시작 후 2개 스킬 인식 PASS → 원인=symlink 확정.** 배포 매트릭스(§10.3·§12.5) gemini skills junction→copy 정정. **3개 CLI 실구동 검증 모두 완료.**
- **2026-06-14 (rev.6, Claude Code Opus 4.8)**: **§10.4 잔여 검증 세부 절차 보강**. Codex 배포 계층 실측 검증 결과(파일시스템 계층 전부 정상: per-item junction·`.system` 보존·transform TOML 결정성·merge-block 멱등)를 §10.4.0으로 확정 기록하고, 남은 3개 항목(Codex live load / Antigravity local-skills / Claude 플러그인 설치)을 각각 `목적/사전조건/절차/기대결과/판정/실패 시 조치` 형식의 실행 절차로 확장. §12.6 잔여(`~/.agents/skills` 통합, Codex `agents/*.toml` 실로드)도 §10.4.4로 흡수.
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
- **버전관리 호환**: 3개 CLI 모두 git/패키지 기반이라 본 설계와 충돌 없음(§10). **Claude 플러그인 패키징 채택** — repo에 `.claude-plugin/plugin.json` + `marketplace.json`(plugin `source: "./"` 자기참조; rev.7 정정, §10.4.3)을 두어 Claude 네이티브 버전관리 UX까지 동시 충족. 버전 핀은 마켓플레이스 git 추가 단계(ref/sha) + `plugin.json` semver로 수행.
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
├── directives/                        # 룰/페르소나 (v7.12 개명 — 옛 이름 `memory/`)
│   ├── common.md                      # 3개 CLI 공통 코어
│   ├── claude.partial.md              # CLI별 차이 조각
│   ├── gemini.partial.md
│   └── codex.partial.md
├── adapters/                          # transform 핸들러 (포맷이 다른 자산용)
│   └── agent_md_to_codex_toml/        # Claude agent(md) → Codex 커스텀 에이전트(TOML) 변환기 (handler.ps1)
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

> **canonical = 실제 `manifest.yaml`** (본 블록은 그 요약·동기본, rev.8 시점 실코드 반영). 세부는 repo `manifest.yaml`를 따른다.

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
    generate_only: true              # 개선 2.4: 생성만(자동커밋 없음) → 사용자 리뷰 후 커밋, CI diff-check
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
```

### 배포 모드 정의
| mode | 동작 | 사용 자산 | 권한 |
|---|---|---|---|
| `junction` | repo→글로벌 디렉터리 링크(즉시 반영) | codex skills/commands | 불필요 |
| `copy` | per-item 실폴더 복사(+옵션 `skill_fm.strip`) | gemini skills(symlink 미추적 회피) | 불필요 |
| `copy-file` | 단일 파일 복사 | gemini plugin.json | 불필요 |
| `merge-block` | 마커 사이 블록만 갱신(복사·공존) | directives/룰 파일 | 불필요 |
| `transform` | handler 호출로 포맷 변환 후 산출(단방향·생성만) | agent→codex TOML | 불필요 |

---

## 5. Workflow

### 5.0 사전 설치 패키지 (Prerequisites)
> `install.ps1`/`install.sh` 실행과 스킬 스크립트 구동에 필요한 패키지. **필수**는 배포 자체에, **선택**은 특정 스킬에만 필요하다. 각 항목의 *확인 명령*으로 설치 여부를 점검한 뒤 §5.1로 진행한다.

#### 5.0.1 필수 (배포 공통)
| 패키지 | 용도 | 근거(repo) |
|---|---|---|
| **Git** | repo clone/pull | §5.1 부트스트랩 |
| **PowerShell** 5.1+ *(pwsh 7+ 권장)* | `install.ps1` 실행 | `install.ps1` 헤더 `#requires -Version 5.1`. 본 문서 예제는 `pwsh` 사용 |
| **powershell-yaml** 모듈 | `manifest.yaml`/`local.config.yaml` 파싱 | `install.ps1`: 모듈 없으면 **즉시 에러** 후 중단 |
| **Python 3.x** | 스킬 `scripts/` 실행(코어 스킬은 표준 라이브러리만) | `pilot-hello/hello.py`·`pandoc-slide-optimizer/optimize_slides.py` |
| *(mac/linux)* **bash + yq** | `install.sh` 실행 + YAML 파싱 | `install.sh`: `command -v yq … "brew install yq / snap install yq"` |

**설치 예 — Windows (winget + PowerShell)**
```powershell
winget install --id Git.Git -e                       # Git
winget install --id Microsoft.PowerShell -e          # PowerShell 7 (pwsh)
winget install --id Python.Python.3.12 -e            # Python 3
Install-Module powershell-yaml -Scope CurrentUser    # YAML 파서 (install.ps1 필수, 관리자 불필요)
# 확인
git --version; pwsh --version; python --version
Get-Module -ListAvailable powershell-yaml | Select-Object Name, Version
```
**설치 예 — macOS (Homebrew)**
```bash
brew install git python yq          # yq = install.sh 의 YAML 파서
git --version && python3 --version && yq --version
```

#### 5.0.2 대상 AI CLI (최소 1개 — 배포 대상)
배포는 `local.config.yaml`의 `enabled: true`인 CLI에만 수행된다(§2.6). 사용하는 CLI를 먼저 설치한다.

| CLI | 배포 방식(§12.5) | 설치 / 확인 |
|---|---|---|
| **Claude Code** | 플러그인 | `npm install -g @anthropic-ai/claude-code` *(Win/macOS 공통, Node.js 18+ 필요)* → `claude --version` |
| **Codex** | junction | 공식 설치 안내 따름 → `codex --version` |
| **Antigravity** | copy | 공식 설치 안내 따름 |

> CLI 설치 채널·명령은 버전에 따라 바뀌므로 **각 공식 문서 기준**으로 설치한다. 본 저장소는 *이미 설치된* CLI의 글로벌 경로에 자산을 배포만 한다(설치 자체는 범위 밖).
> Node.js 선행 설치 — **Windows**: `winget install --id OpenJS.NodeJS.LTS -e` / **macOS**: `brew install node`.

#### 5.0.3 선택 (특정 스킬 전용)
| 패키지 | 필요 스킬 | 없을 때 | 근거 |
|---|---|---|---|
| **Pandoc** *(PATH 등록)* | `pandoc-slide-optimizer` | PPTX 미생성(마크다운 최적화는 동작) | `SKILL.md`: "PPTX generation (optional): `pandoc` on PATH" |
| **python-pptx** | `pandoc-slide-optimizer` | 간격 후처리만 **graceful skip** | `optimize_slides.py`: "`python-pptx` is not installed. Skipping…" |

**설치 예 — Windows (winget + pip)**
```powershell
winget install --id JohnMacFarlane.Pandoc -e    # pandoc (PPTX 생성)
pip install python-pptx                          # PPTX 간격 후처리(선택)
pandoc --version
```
**설치 예 — macOS (Homebrew + pip)**
```bash
brew install pandoc            # pandoc (PPTX 생성)
pip3 install python-pptx       # PPTX 간격 후처리(선택)
pandoc --version
```

### 5.1 신규 장치 부트스트랩
```
git clone github.com/captainoh/ai_agent_skills
cd ai_agent_skills
copy .\local.config.example.yaml .\local.config.yaml
pwsh install/install.ps1            # (Win)  /  bash install/install.sh (mac·linux)
   → $USERPROFILE 감지 → manifest의 ~ 해석
   → .claude/.gemini/.codex 설치 여부 자동 감지(enabled override)
   → junction 생성 / merge-block 갱신 / transform 핸들러 실행
   → -Validate: frontmatter 스키마·중복 name·댕글링 링크 점검
   → -DryRun:   변경 없이 계획만 출력
   → -Prune:    source에서 삭제·개명된 stale 배포물 제거(안전장치 적용; -DryRun 병용 시 후보만 출력)
```

#### 5.1.1 install.ps1 이후 CLI별 추가 작업 (런타임 로더 인식)
> `install.ps1`은 **파일시스템 배포**(junction/copy/merge-block/transform)까지만 수행한다. 각 CLI의 **런타임 로더가 배포물을 인식**하려면 아래 CLI별 후속 작업이 추가로 필요하다(배포 매트릭스 §12.5, 검증 근거 §10.4).
> **공통 전제**: 각 CLI를 **완전 종료 후 재시작**해야 기동 시 스킬 인덱스를 다시 스캔한다. 아래 경로의 `<workspace>\ai_agent_skills`는 본 장치의 repo 위치(§0)이며, 장치마다 clone 경로로 치환한다.

**(A) Claude Code — 플러그인 등록 (junction 미사용)**
Claude는 skills·agents·commands를 모두 **플러그인으로** 로드하므로 install.ps1의 junction을 사용하지 않는다(§10.3-5). 최초 1회 마켓플레이스 등록 + 설치가 필요하다.
```
# Claude Code 세션 안에서 (slash command)
/plugin marketplace add <workspace>\ai_agent_skills
/plugin install ai-agent-skills
# 확인
/plugin                              # ai-agent-skills 가 enabled(✔) 인지
/plugin details ai-agent-skills      # 번들된 skills/agents/commands 노출 확인
/ai-agent-skills:pilot-hello         # 플러그인 스킬은 namespace 붙여 직접 호출
```
>**주의(2026-06-15 재정정)**: ~~플러그인 번들 스킬은 **`/skills` 목록에는 나타나지 않는다**(정상).~~ (실제로는 `/reload-plugins` 후 `/skills` 목록에 노출됨 — 아래 참조) `/skills` 메뉴는 standalone(프로젝트·개인) 스킬의 *가시성 override*(`skillOverrides`) 관리용이고, 플러그인 스킬은 `/plugin` 소관 + **`<플러그인명>:<스킬명>` namespace**(예: `ai-agent-skills:pilot-hello`)로만 노출/호출된다. 
- /reload-plugins 후 /skills 보면 skill 목록이 보임.
- **로딩 모델 = directory 소스 라이브 로딩**(§10.4.3, 2026-06-22 재검증 정정). `~/.claude/settings.json`의 `extraKnownMarketplaces.ai-agent-skills` 소스 타입이 **`directory`**(repo 절대경로)라 Claude가 **라이브 repo 폴더를 직접 스캔**한다. → repo 편집(신규 스킬·기존 내용 모두)은 **`/reload-plugins`(또는 새 세션)만으로 반영**되며 `marketplace update`·재설치는 불필요(과거 "스냅샷" 결론은 오류 — `~/.claude/plugins/cache/`의 1회 복사본은 로딩에 미사용).
```
/reload-plugins
/skills     # 변경(신규/편집) 반영된 skill 목록 확인 — 재설치 불필요
```

**(B) Codex — 재시작으로 스킬/프롬프트 등록**
Codex는 junction된 `~/.codex/skills/<name>` 폴더 **존재만으로 인식**하나(§10.3-2), 등록 트리거는 재시작이다. 선행조건으로 `local.config.yaml`에 `codex.enabled: true`가 있어야 install.ps1이 codex 배포를 수행한다.
```powershell
# 1) (PowerShell) 배포 확인 — 링크 타입/타깃, .system 공존
Get-Item "$env:USERPROFILE\.codex\skills\pilot-hello" | Select-Object Name, LinkType, Target
Get-ChildItem "$env:USERPROFILE\.codex\skills"          # .system 가려지지 않고 공존하는지
```
```
# 2) Codex 완전 종료 후 재시작 ("Restart Codex to pick up")
# 3) Codex 세션에서 스킬을 직접 호출해 엔드투엔드 확인(인사 문자열 출력) — §10.4.1 PASS 방식
#    ※ Codex `/skills` 목록에는 ai-agent-skills 스킬(pilot-hello·pandoc-slide-optimizer)이
#      표시되지 않음(2026-06-15 관찰). → '인식' 검증은 호출(동작)로, '배포' 검증은 위 1) PowerShell로.
```
- 커스텀 에이전트(transform 산출 TOML)는 현재 `/subagents` UI에 **미표시**(§10.4.5). 배포 확인은 파일시스템으로 한다.
```powershell
Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml" | Select-Object Name
```

**(C) Antigravity (gemini) — 재시작으로 local-skills 스캔**
Antigravity(Go 스캐너)는 symlink를 미추적하므로 install.ps1이 **실폴더 copy**로 배포한다(§10.4.2). 재시작 시 `local-skills` 플러그인을 스캔한다.
```powershell
# 1) (PowerShell) 배포 확인 — plugin.json + 실폴더(reparse=False) 여야 함
$g = "$env:USERPROFILE\.gemini\config\plugins\local-skills"
Test-Path "$g\plugin.json"                              # True
Get-ChildItem "$g\skills"                               # 복사된 스킬 폴더 목록
[bool]((Get-Item "$g\skills\pilot-hello" -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)  # False(실폴더)
```
```
# 2) Antigravity 완전 종료 후 재시작
# 3) 스킬/플러그인 목록에서 local-skills 와 그 하위 스킬(pilot-hello 등) 노출 확인
# 4) /skills 로 skill 노출확인 가능
```
- copy 모델이라 **즉시 반영 안 됨** — repo 편집 후에는 항상 `install.ps1` 재실행 + 재시작이 필요하다(§5.2).

### 5.2 일상 편집 → 동기화
> **[rev.17 정정 2026-06-22]** 옛 문구 "Claude(plugin 스냅샷)는 항상 재배포 필요"는 **오류**다. Claude는 directory 소스 라이브 로딩이라 **`/reload-plugins`만으로 신규/편집 반영**(재설치·install.ps1 불필요). 변경 유형별 반영 방법을 CLI별로 정리하면:
>
> | 변경 유형 | Codex (junction) | Antigravity (copy) | Claude (plugin·directory 소스) |
> |---|---|---|---|
> | 기존 스킬 *내용* 편집 | 재시작 → 반영 (install 불필요) | install.ps1 재실행 + 재시작 | `/reload-plugins`(또는 새 세션) → 반영 |
> | 신규 스킬 추가 | install.ps1(per-item junction) + 재시작 | install.ps1 + 재시작 | `/reload-plugins`(또는 새 세션) → 반영 |
> | 스킬 삭제·개명 | install.ps1 **-Prune** + 재시작 | install.ps1 **-Prune** + 재시작 | `/reload-plugins`(또는 새 세션) → 반영 (라이브 폴더 직독) |
> | **최초 1회(새 머신 부트스트랩)** | `local.config` enabled + install.ps1 | install.ps1 | `/plugin marketplace add`+`/plugin install` (settings.json은 repo 밖이라 git 미동기화 — install.ps1로는 등록 불가) |
>
> ※ **Claude 행은 install.ps1과 무관**하다 — install.ps1은 Claude엔 `CLAUDE.md` merge-block만 수행하고 skills/agents/commands는 플러그인(라이브 directory)이 담당. directives/agents 등 비-스킬 자산의 동기화는 종전대로(아래).
> ※ 즉시 반영(재시작/reload 없이)은 **"Codex(junction) + 기존 스킬 *내용* 편집"** 조합에만 성립. 그 외는 각 CLI의 재시작/reload 또는 install 재실행이 필요.
```
[편집]   repo의 skills/<name>/ 직접 수정
            └─ Codex(junction): 기존 스킬 '내용' 편집만 즉시 반영(재배포 불필요)
            └─ Claude(plugin·directory 소스): /reload-plugins(또는 새 세션)만으로 반영 — install/재설치 불필요
            └─ Antigravity(copy): 즉시 반영 안 됨 → 아래 install.ps1 재배포 필요

[재배포]  install.ps1 재실행이 필요한 경우(아래 중 하나라도):
            • 스킬/커맨드/에이전트 신규 추가  ← Codex도 신규 per-item junction 생성 위해 필요
            • Antigravity 스킬 '내용' 편집 반영(copy 재복사)
            • manifest.yaml 변경
            • directives/*.md 변경(merge-block 재주입)
            • agents/*.md 변경(transform TOML 재생성)
          ※ Claude 는 위 install.ps1 재배포 대상 아님 — directory 소스 라이브라 /reload-plugins(또는 새 세션)만으로 반영(최초 1회 marketplace add+install 제외)

[삭제·개명]  일반 install 은 stale target 을 자동 제거하지 않음(source 순회 생성만).
            → install.ps1 -Prune 사용(먼저 -Prune -DryRun 으로 후보 확인).
              안전장치: junction=링크만 제거(실폴더 보존) · copy=managed 전용경로 실폴더 제거
                       · transform=DO-NOT-EDIT 헤더의 SoT 가 사라진 산출물만 제거(사용자 수기 파일 보존)

[저장]   git add / commit / push        ← 커밋·푸시는 사용자가 직접 수행 (규칙 [3.11])

[타 장치] git pull → install.ps1 재실행 (삭제·개명 pull 시 -Prune 동반)
            └─ Codex junction이 가리키는 '기존' 스킬 내용은 pull 즉시 반영되나,
               신규 스킬·copy(gemini)·merge-block·transform 은 install 재실행,
               Claude(plugin·directory 소스)는 /reload-plugins(또는 새 세션)로 반영(재설치 불필요),
               삭제·개명 반영은 -Prune 이 필요(Claude는 reload 로 반영)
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
   → install.ps1 재실행 필요(즉시 반영 아님 — 신규 폴더라 배포 산출물이 없음):
       • Codex   : 신규 폴더의 per-item junction 생성  (부모 ~/.codex/skills 는 실폴더라 폴더별 junction 필요)
       • gemini  : 신규 폴더 copy
       • Claude  : install.ps1 무관 — /reload-plugins(또는 새 세션)만으로 반영(directory 소스 라이브)
   ※ '즉시 반영'은 기존 스킬의 '내용'을 고칠 때 + Codex 에 한함(§5.2). Claude는 신규 스킬도 /reload-plugins 만으로 반영(install.ps1 비대상).
   ※ 반대로 스킬을 '삭제·개명'하면 install.ps1 -Prune 으로 stale 배포물을 정리한다(§5.2).
```

---

## 6. 버전 관리 전략

- **저장소 레벨**: semver Git 태그(`v1.3.0`) + `CHANGELOG.md`(최신이 위, 규칙 [12]).
- **Claude 네이티브 레벨 (rev.2, rev.7, rev.17 정정)**: `.claude-plugin/plugin.json`의 semver `version` + `marketplace.json`의 plugin `source: "./"`(자기참조). 버전 핀은 **마켓플레이스를 git URL로 추가하는 단계의 `ref`/`sha`**로 수행(플러그인 source 자체는 상대경로). **로컬 경로(`directory`) 추가 시엔 라이브 로딩**이라 편집/신규가 `/reload-plugins`로 반영된다(§10.4.3 rev.17 — 과거 "cache 스냅샷·릴리스 단위" 기술은 오류). 원격 git URL 추가 시에만 `ref`/`sha` 핀 기반의 "릴리스 단위" 스냅샷 모델이 적용된다. **repo 태그 push 시 `plugin.json.version`도 함께 올린다**(단일 버전 정책).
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
| ~~Codex SKILL.md 지원 미검증~~ → **해소** | 실로드 PASS(§10.4.1): per-item junction 인식 + `version` frontmatter 수용 + 인사메시지 확인 | (완료) |
| Junction 댕글링 | repo 이동/삭제 시 링크 깨짐 | `install -Validate`로 주기 점검 |
| CLI 업데이터의 글로벌 폴더 덮어쓰기 | Antigravity가 `plugins/` 관리 | CLI 기본관리 폴더와 분리된 `plugins/local-skills`에 junction |
| frontmatter 엄격검증 CLI | 추가 키 거부 가능성 | `skill_fm.strip` 정책으로 필터(copy 모드) |
| transform 비결정성 | LLM 핸들러 산출물 변동 | 단방향·git 커밋·diff 리뷰로 고정 |
| Codex `/subagents` 커스텀 에이전트 미표시 | `~/.codex/agents/*.toml` 배포는 정상이나 `/subagents` UI에 미노출(원인 미진단, §10.4.5) | 현재는 `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`로 확인. 진단 보류(트랙2) |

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
| skills | **플러그인**(.claude-plugin) | **per-item copy**(symlink 미추적, §10.4.2) | per-item junction(.system 보존) |
| agents | 플러그인 | — (subagent 동적, 정적 파일 없음) | **transform → TOML** (`~/.codex/agents/<name>.toml`) |
| commands | 플러그인 | — | junction → `prompts/` |
| memory | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

### 10.4 잔여 검증 — 세부 절차 (CLI 실구동 필요, rev.6)

§10.3(파일럿)·§12(구조 재조사)로 **파일시스템 계층은 확정**되었다. 남은 것은 각 CLI를 **실제 구동**해 배포물이 런타임에 인식되는지(=네이티브 로더 동작)뿐이다. 아래는 그 절차를 재현 가능하게 기술한다. 모든 절차의 공통 원칙: **(a)** 글로벌 폴더를 직접 편집하지 않는다(규칙 [3.11]·§2.2), **(b)** 변경은 repo SoT에만 가하고 `install.ps1`로만 재배포, **(c)** 검증 후 결과를 본 문서/`pilot_verification_report.md`에 기록.

#### 10.4.0 [✅ 완료 2026-06-14] Codex 배포 계층 실측 (파일시스템)
런타임 검증의 사전 토대로, Codex 배포 4종을 디스크에서 검증해 **전부 정상**임을 확인했다(분석: 본 세션). 아래 런타임 절차(10.4.1)는 이 토대 위에서 "로더 인식"만 남은 상태다.

| 점검 | 방법 | 결과 |
|---|---|---|
| skills per-item junction | `Get-Item ~/.codex/skills/<name>` `LinkType` | ✅ `Junction`(symlink 아님), SoT 정확 타겟 |
| `.system` 보존 | `~/.codex/skills` 목록 | ✅ `.system` 공존(가려지지 않음) |
| agents transform→TOML 결정성 | 핸들러 재생성 후 배포본과 `Compare-Object` | ✅ IDENTICAL, 필수필드(name/description/developer_instructions)·DO-NOT-EDIT 헤더 유효 |
| commands→prompts junction | `Get-Item ~/.codex/prompts` `LinkType` | ✅ `Junction` → `commands/`(현재 콘텐츠는 README뿐 — 콘텐츠 공백, 결함 아님) |
| memory merge-block 멱등 | `~/.codex/AGENTS.md` 마커블록 vs 기대블록 | ✅ 동일(재실행 무변경) |
| install 멱등/검증 | `install.ps1 -DryRun` / `-Validate` | ✅ junction `(skip)`, 검증 경고 0 |

#### 10.4.1 Codex live load (frontmatter `version` 수용 여부 — 최우선)
- **목적**: Codex 재시작 후 `pilot-hello` 스킬이 로드되는지, 그리고 SKILL.md의 비표준 키 `version:`(공식 규격은 name/description만, §12.2)이 **무시되는지/거부되는지**를 확정. 이 결과가 `skill_fm.strip` fallback(§11.1, manifest codex 주석) 활성화 여부를 결정한다.
- **사전조건**: `local.config.yaml`에 `codex.enabled: true`(현 장치 기적용) → `pwsh install/install.ps1` 1회 실행으로 `~/.codex/skills/pilot-hello` junction 존재(10.4.0에서 확인).
- **절차**:
  1. Codex를 **완전 종료 후 재시작**(데몬/CLI 모두 — "Restart Codex to pick up" 메시지가 등록 트리거, §10.3-2).
  2. **[2026-06-15 정정]** Codex `/skills` 목록에는 ai-agent-skills 스킬이 **표시되지 않음(사용자 실측)** → 목록 조회로는 검증 불가. 인식 검증은 3단계(직접 호출)로 갈음한다. (Claude도 플러그인 스킬은 `/skills` 비대상 — 동일 패턴.)
  3. `pilot-hello`를 호출해 `scripts/hello.py`가 인사 문자열을 출력하는지 확인(엔드투엔드 — **본 PASS 근거**, rev.7).
  4. **frontmatter 수용 판정**: 시작 로그/경고에 `version` 키 관련 경고·파싱 에러가 있는지 점검.
- **기대결과**: 스킬 2개 인식 + 호출 성공 + `version` 경고 없음.
- **판정**:
  - **PASS(무시)**: `version` 경고 없이 로드 → 현행 `skill_fm: passthrough` 유지. fallback 불필요.
  - **FAIL(거부/경고)**: `version`으로 인해 스킬 누락·파싱 실패 → 10.4.1-조치.
- **실패 시 조치**: `local.config.yaml`의 codex 블록에서 주석 해제 →
  ```yaml
  clis:
    codex:
      enabled: true
      skill_fm: { strip: [version, allowed-tools, user-invocable] }
  ```
  그리고 manifest `skills` 규칙의 codex 배포를 `mode: junction` → **`copy`로 전환**(§11.1). `install.ps1`이 복사 후 각 SKILL.md에서 키를 제거한다. 재배포 후 2~3단계 재검.

#### 10.4.2 Antigravity local-skills 플러그인 등록
> **[원인분석 + 조치 2026-06-14]** 1차 검증서 스킬 2개 **미인식**. 정상 스킬 플러그인(science·android-cli)과 비교한 결과 결정적 차이는 **(1순위) skills 하위가 symlink(junction) vs 실제 디렉터리** — Antigravity(Go) 스캐너가 symlink 디렉터리를 미추적하는 것으로 추정(Codex는 symlink 공식 지원이라 §10.4.1 PASS와 대비). (2순위) `installed_version.json` 부재.
> **조치(변형 A)**: manifest `skills` 규칙을 **`skills-codex`(junction) / `skills-gemini`(copy)** 로 분리, gemini만 실제 디렉터리 복사. install.ps1 보강 2건: (a) copy 시 기존 reparse point(junction) 제거 후 복사(SoT 역유입 방지), (b) copy 모드 `$stripKeys.Count` StrictMode `$null` 크래시 가드. 배포 결과 gemini skills 2개 실폴더화·SoT 무손상·codex junction 유지 확인.
> **[✅ PASS 2026-06-14]** Antigravity 재시작 후 `pilot-hello`·`pandoc-slide-optimizer` **2개 모두 인식 확인**. → **원인=symlink 미추적 확정**(1순위 적중, `installed_version.json` 불필요/변형 B 불요). 운영 정책: gemini 스킬은 `copy` 유지 — junction과 달리 즉시 반영 안 되므로 **repo 편집 후 `install.ps1` 재실행으로 재배포** 필요.

- **목적**: `~/.gemini/config/plugins/local-skills/`가 `packaging/gemini/plugin.json`(현재 `copy-file`로 배치됨, manifest `gemini-plugin-manifest` 규칙) 기반으로 스킬을 로드하는지, 아니면 별도 매니페스트(`.gemini-plugin/plugin.json` 등)가 필요한지 확정.
- **사전조건**: `install.ps1` 실행으로 (a) `local-skills/plugin.json` 배치, (b) `local-skills/skills/<name>` per-item junction 생성됨.
- **절차**:
  1. Antigravity(gemini) 재시작.
  2. 스킬/플러그인 목록에서 `local-skills` 플러그인과 그 하위 `pilot-hello`·`pandoc-slide-optimizer` 인식 확인.
  3. 미인식 시: 기존 동작 플러그인(예 science)의 디렉터리 구조와 `local-skills/`를 비교해 누락 매니페스트(폴더 위치·필드)를 식별.
- **기대결과**: `local-skills` 플러그인 등록 + 스킬 2개 노출.
- **판정/실패 시 조치**: 미인식이면 `packaging/gemini/plugin.json`의 스키마(이름·skills 경로 키)를 동작 플러그인 기준으로 정정하거나, 요구 위치(`local-skills/.gemini-plugin/plugin.json` 등)로 `map` 대상을 변경하고 재배포 후 재검.

#### 10.4.3 Claude 플러그인 설치 방식 (clone vs 라이브 참조) — **[라이브 확정 2026-06-22]**
> **[설치 성공 2026-06-14]** `/plugin install` 1차 실패 → 원인=`marketplace.json` 플러그인 `source` 타입 무효. Claude 지원 타입은 **상대경로 문자열 / `github` / `url` / `git-subdir` / `npm`** 5종이며 `"git"`은 무효(원격은 `"url"`). repo 루트=플러그인 루트이므로 **`"source": "./"`(자기참조 상대경로)** 로 정정함(로컬·git URL 추가 양쪽 호환). `"./"` 정정본으로 재설치 성공 확인.
> **[로딩 모델 정정 2026-06-22]** rev.7~16의 "스냅샷 복사(라이브 아님)" 결론은 **오류**였다. 로컬 경로로 추가한 마켓플레이스는 `~/.claude/settings.json`에 **`extraKnownMarketplaces … source: "directory"`** 로 등록되어 Claude가 **라이브 repo 폴더를 직접 스캔**한다(`plugins/cache/`의 1회 복사본은 로딩에 미사용). **증거**: 6/20 추가된 `wiki-consult`(version 0.2.0)가 6/22 세션에 description 본문까지 로딩됨에도 6/14 캐시(`cache/.../0.1.0/skills/`)에는 폴더 부재 → 캐시가 아닌 라이브에서 로딩, 버전도 라이브 0.2.0이 캐시 0.1.0을 이김. **결론**: 편집/신규 반영은 `/reload-plugins`(또는 새 세션)만으로 충분, `marketplace update`+재설치 불필요. (과거 "스냅샷" 추정은 `github`/`url` 등 원격 소스의 clone 동작을 `directory` 소스에 잘못 일반화한 것.)

- **목적**: `/plugin marketplace add <repo 로컬경로>` 설치가 **git clone(스냅샷)**인지 **로컬 디렉터리 라이브 참조**인지 확정. 이는 편집 즉시성(라이브) ↔ 릴리스 단위 버전관리(clone)의 운영 모델을 가른다.
- **사전조건**: repo에 `.claude-plugin/plugin.json`·`marketplace.json` 존재(생성됨). Claude는 junction 전면 제외(§10.3-5)이므로 플러그인 경로만 사용.
- **절차**:
  1. Claude Code에서 `/plugin marketplace add <workspace>\ai_agent_skills` 후 `/plugin install ai-agent-skills`.
  2. `skills/pilot-hello/SKILL.md`의 description 한 줄을 repo에서 수정·저장.
  3. Claude 세션에서 변경이 **재설치 없이 즉시 반영**되는지 확인.
- **기대결과 / 판정** → **[확정 2026-06-22] 라이브 참조**:
  - **라이브 참조(확정)**: `directory` 소스라 신규 스킬·기존 내용 편집이 `/reload-plugins`(또는 새 세션)로 반영. 버전관리는 git 태그로 별도 수행. (위 wiki-consult 증거)
  - ~~**clone(스냅샷)**: 즉시 반영 안 됨 → "릴리스 단위" 모델, update/reinstall 필요~~ → **기각**(이는 `github`/`url` 등 원격 소스에 해당).
- **운영 명시**: §5.1.1(A)·§5.2에 "Claude = directory 소스 라이브, 편집 반영 = `/reload-plugins`(재설치 불필요), 최초 1회만 `marketplace add`+install" 로 기재 완료.

#### 10.4.4 (§12.6 흡수) Codex `agents/*.toml` 실로드 + `~/.agents/skills` 통합 후보
- **목적 A (TOML 에이전트 실로드)** — **[배포·변환 검증 완료 / `/subagents` 미표시 2026-06-14]**:
  - **검증된 것(파일시스템·변환)**: `~/.codex/agents/pilot-reviewer.toml`(transform 산출) 디스크 배치 확인, TOML 파싱 성공·필수 3필드(name/description/developer_instructions) 완비·추가 키 없음·멀티라인 보존·재생성 IDENTICAL(결정성). → **agent(md) → Codex TOML 변환 파이프라인은 엔드투엔드 정상.**
  - **⚠️ 미확정(런타임 등록)**: Codex의 **`/subagents` 명령에는 `pilot-reviewer`가 표시되지 않음**. 현재 배포된 커스텀 에이전트는 **파일시스템에서만** 확인 가능:
    ```powershell
    Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml" | Select-Object Name
    ```
    → `/subagents` UI에 노출되지 않는 원인(명령 범위·TOML 헤더·Codex 버전·캐시 등)은 **미진단**(트랙2 보류, §10.4.5). TOML 자체는 스키마 유효하므로 변환 파이프라인 책임은 아니다.
  - (추후) 핸들러 수정 시 파싱 문제 발생하면 `developer_instructions` `"""` 이스케이프·필수필드 점검.
- **목적 B (`~/.agents/skills` 통합)** — **[완료/기각 2026-06-14, §12.3.1]**: `pilot-agent`를 `~/.agents/skills`에만 격리 배치해 검증한 결과 **Codex PASS / Antigravity FAIL**(Antigravity 미스캔). → 단일 경로 통합 **기각**, 검증된 개별 경로(`~/.codex/skills` junction, `~/.gemini/.../local-skills/skills` copy) **확정 유지**.

#### 10.4.5 Codex `/subagents` 커스텀 에이전트 미표시 (관찰됨, 진단 보류 — 트랙2)
- **관찰(2026-06-14)**: `~/.codex/agents/pilot-reviewer.toml`이 디스크에 정상 배치(TOML 유효)되어 있으나, Codex의 **`/subagents` 명령 목록에는 나타나지 않는다.**
- **현재 확인 방법(워크어라운드)**: 배포된 커스텀 에이전트는 파일시스템에서 확인한다.
  ```powershell
  Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml" | Select-Object Name
  ```
- **원인 후보(미진단)**: ① `/subagents`가 개인(`~/.codex/agents`) 스코프를 표시하지 않거나 프로젝트 스코프(`.codex/agents`)만 보는 경우, ② 산출물 상단 `# DO-NOT-EDIT` / `# Auto-generated …` 주석 헤더를 로더가 거르는 경우, ③ Codex 버전·등록 캐시 이슈.
- **다음 진단(재개 시)**: 주석 헤더 없는 **최소 TOML**(`name`/`description`/`developer_instructions`만)을 임시 배치 → Codex 재시작 → `/subagents` 재확인으로 ②를 우선 가린다. 그래도 미표시면 프로젝트 스코프(`.codex/agents`) 배치로 ①을 검증.
- **영향 범위**: 변환 파이프라인(md→TOML)·파일시스템 배포는 정상이므로 본 설계의 배포 책임 밖. `/subagents` UI 노출은 Codex 런타임 동작에 의존.

> **기록 의무**: 위 절차 수행 후 PASS/FAIL과 조치를 본 절 표 또는 `pilot_verification_report.md`에 추가하고, 설계 변경이 따르면 manifest/`install.ps1`에 반영 후 개정 이력을 올린다.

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

## 12. CLI 구조 재조사 반영 (rev.5) — `../Reference/`

3개 CLI(Claude/Antigravity/Codex)를 디스크 실측 + 인터넷 공식문서로 재조사한 결과를 반영.

### 12.1 [정정] Codex 에이전트 = TOML
- **발견(공식)**: Codex 커스텀 서브에이전트는 `~/.codex/agents/<name>.toml`(개인)·`.codex/agents/`(프로젝트), 필수 `name`/`description`/`developer_instructions`.
- **조치**: manifest `agents-as-codex-yaml`(→skill/openai.yaml) **오류 → `agents-as-codex-toml`로 교체**. map `{ codex: agents }`, output `toml`. 신규 핸들러 `adapters/agent_md_to_codex_toml/handler.ps1`(결정적·생성만·DO-NOT-EDIT 헤더). 구 yaml 어댑터 삭제.

### 12.2 Codex 스킬 심링크 공식 지원
- 공식 문서가 **symlinked skill 폴더 지원** 명시 + `~/.codex/skills`/`~/.agents/skills`/`.agents/skills` 스캔, frontmatter **name/description만(version 없음)**. → 우리 per-item junction + (엄격 시) `skill_fm.strip` fallback이 정당함을 재확인.

### 12.3 `.agents/skills` — Antigravity·Codex 공통 경로(통합 후보) — **[기각 2026-06-14]**
> **검증 결과(§12.3.1)**: Codex는 `~/.agents/skills`를 스캔(PASS)하나 **Antigravity는 미스캔(FAIL)** — `plugins/local-skills` 경로만 사용. 따라서 "두 CLI 공유"라는 전제가 이 장치에서 성립하지 않아 **단일 경로 통합은 기각**. 아래 §12.3 발견/스니펫은 *조사 기록*으로만 보존하며, **현 개별 경로(codex junction + gemini copy) 유지**가 확정 결론이다.
- **발견(조사 시점)**: `~/.agents/skills`(개인)·`.agents/skills`(워크스페이스)를 **Antigravity와 Codex가 공유**(문서 근거) — 단 실로드 검증서 Antigravity 측은 미성립으로 판명.
- **시사점**: 두 CLI를 **단일 `~/.agents/skills` junction**으로 동시 커버할 잠재력 → manifest를 향후 다음과 같이 단순화 검토(현재는 검증된 개별 경로 유지):
  ```yaml
  # (후보) 통합 경로 — 한 번의 per-item junction으로 gemini+codex 동시
  #   clis.shared_agents: { root: "~/.agents/skills" }
  #   skills rule map: { shared_agents: "" }  (junction, per-item)
  ```
  단, 이 장치엔 `~/.agents/`가 아직 없어 **실로드 검증 후 전환**(§10.4에 추가).

#### 12.3.1 검증 셋업 (pilot-agent, 2026-06-14)
- **목적**: `~/.agents/skills`가 **Antigravity·Codex 양쪽에서 스캔되는지** 확인(§12.3 통합 후보의 실로드 검증).
- **격리 설계**: pilot-agent를 일반 배포 경로(`~/.codex/skills`·local-skills)에 두지 **않고** `~/.agents/skills`에만 배치 → 인식되면 출처가 `.agents`로 **확정**(혼선 차단). Antigravity가 symlink 미추적(§10.4.2)이므로 **실폴더 copy**로 배치(symlink 교란 제거).
- **현황(파일시스템)**: `skills/pilot-agent/`(SoT) 생성 → `~/.agents/skills/pilot-agent`로 실폴더 복사 완료. 격리 확인(codex/gemini 일반경로에 부재), 스크립트 동작 확인. **양 CLI 재시작 후 인식 여부는 사용자 확인 대기.**

- **사전조건 (배치 상태 — 이미 충족)**:
  - `~/.agents/skills/pilot-agent/SKILL.md` 가 **실폴더**(reparse=False)로 존재.
  - 격리: `~/.codex/skills/pilot-agent`·`~/.gemini/config/plugins/local-skills/skills/pilot-agent` **부재**.
  - 재확인 명령(PowerShell):
    ```powershell
    $a = "$env:USERPROFILE\.agents\skills\pilot-agent"
    Test-Path "$a\SKILL.md"                                   # True 여야 함
    [bool]((Get-Item $a -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)   # False(실폴더) 여야 함
    Test-Path "$env:USERPROFILE\.codex\skills\pilot-agent"     # False(격리) 여야 함
    Test-Path "$env:USERPROFILE\.gemini\config\plugins\local-skills\skills\pilot-agent"  # False(격리)
    ```

- **절차 A — Antigravity 인식 확인**:
  1. Antigravity(CLI/IDE)를 **완전 종료 후 재시작**(스킬 인덱스는 기동 시 스캔).
  2. 스킬 목록을 연다(명령 팔레트의 skill 목록 또는 세션에서 스킬 인덱스 조회).
  3. **`pilot-agent`** 가 목록에 보이는지 확인. 보이면 → Antigravity가 `~/.agents/skills`를 스캔함(출처 확정, 격리 때문).
  4. (가능 시) 호출해 `hello, <name> - pilot-agent skill is reachable via ~/.agents/skills.` 출력 확인(엔드투엔드).
  5. 기동 로그에 `~/.agents` 관련 경고/스킵 메시지가 있으면 함께 기록.

- **절차 B — Codex 인식 확인**:
  1. Codex를 **완전 종료 후 재시작**("Restart Codex to pick up", §10.3-2).
  2. 스킬 목록 조회(`/skills` 또는 스킬 인덱스). **`pilot-agent`** 노출 여부 확인.
  3. 호출해 인사 문자열 출력 확인(엔드투엔드).
  4. **주의(교차오염 차단)**: 이 테스트 동안 `install.ps1` 전체 실행 금지 — 실행 시 pilot-agent가 `~/.codex/skills`(junction)·local-skills(copy)에도 배포되어 출처가 `.agents`인지 분간 불가해진다. 부득이 실행했다면 정리(아래) 후 재셋업.

- **절차 C — 결과 기록**: A·B의 PASS/FAIL을 §12.3.1 표(신설) 또는 `pilot_verification_report.md`에 기입:
  | CLI | pilot-agent 인식 | 호출 성공 | 비고(로그) |
  |---|---|---|---|
  | Antigravity | ☐ | ☐ | |
  | Codex | ☐ | ☐ | |

- **기대결과**: 두 CLI 모두 `pilot-agent` 노출 + 인사 출력. (가설: §12.2가 Codex의 `~/.agents/skills` 스캔을 명시하므로 Codex는 PASS 유력, Antigravity는 미확정 — 본 테스트의 핵심 관문.)

- **[결과 2026-06-14] — `.agents` 통합 가설 기각**:
  | CLI | `~/.agents/skills`에서 pilot-agent 인식 | 판정 |
  |---|---|---|
  | Codex | ✅ 보임(.agents에만 배치된 상태에서 인식) | **PASS** — Codex는 `~/.agents/skills` 스캔(§12.2 재확인) |
  | Antigravity | ❌ 안 보임. `install.ps1` 실행으로 **local-skills에 copy된 뒤에야** 인식 | **FAIL** — `~/.agents/skills` 미스캔, plugins/local-skills 경로만 사용 |
  - **결론**: Antigravity가 `~/.agents/skills`를 스캔하지 않으므로 **단일 `.agents/skills`로 두 CLI 동시 커버 불가 → §12.3 통합 후보 기각.** 현 개별 경로(codex=junction `~/.codex/skills`, gemini=copy `local-skills`) 유지가 정답.
  - **부수 확인**: install.ps1 실행 시 pilot-agent가 codex(junction)·gemini(copy) 일반경로에 정상 배포됨 → `skills-codex`/`skills-gemini` 규칙이 신규 스킬에도 멱등 동작함을 재확인(격리는 이 시점에 의도적으로 해제됨).

- **정리 [✅ 완료 2026-06-14]**: 통합 기각에 따라 pilot-agent를 **4개 위치 전부 제거**(repo SoT + `~/.agents/skills` + `~/.codex/skills` junction[링크만] + local-skills copy). codex junction은 링크만 제거해 SoT 미손상, 잔존 스킬(pilot-hello·pandoc-slide-optimizer) 무손상·검증 통과 확인.
- **정리 절차(참고 — 테스트 종료 후 격리본/배포본 제거)**:
  ```powershell
  # 1) .agents 격리 배치 제거(실폴더이므로 -Recurse 안전; SoT 아님)
  Remove-Item -Recurse -Force "$env:USERPROFILE\.agents\skills\pilot-agent"
  # 2) (통합 폐기 시) repo SoT 도 제거 — 통합 채택 시엔 유지하고 manifest 에 정식 규칙 추가
  #    Remove-Item -Recurse -Force "<workspace>\ai_agent_skills\skills\pilot-agent"
  ```
  > `~/.agents/skills`가 비면 폴더 자체는 남겨도 무방(다른 통합 후보 재사용). repo `skills/pilot-agent` 제거 여부는 아래 판정에 따른다.

- **판정 후 조치**:
  - **양쪽 PASS** → `~/.agents/skills`로 통합 가치 있음. 단 trade-off: 양쪽 모두 copy(즉시반영 상실) — Codex의 junction 즉시반영 이점을 잃으므로, "단일경로(copy) vs 개별경로(codex junction+gemini copy)"를 비교해 결정.
  - **Codex만 PASS** → §12.2대로 Codex는 `~/.agents/skills` 가능하나 통합 이점 없음. 현 개별경로 유지.
  - **양쪽 FAIL** → 이 장치에선 `.agents` 스캔 비활성. 현 설계 유지, 통합 후보 폐기.

### 12.4 Antigravity subagent 동적 — 비대상 재확인
- Antigravity는 정적 에이전트 파일을 폐기(런타임 동적 오케스트레이션) → 우리 `agents/`를 Antigravity 대상에서 제외한 설계가 정확.

### 12.5 갱신된 배포 매트릭스(요약)
| 자산 | Claude | Antigravity | Codex |
|---|---|---|---|
| skills | 플러그인 | **per-item copy** (plugins/local-skills; Go 스캐너 symlink 미추적 — §10.4.2 실증) | per-item junction(`~/.codex/skills`, 심링크 공식 지원) |
| agents | 플러그인 | — (동적) | **transform → `~/.codex/agents/<name>.toml`** |
| commands/prompts | 플러그인 | — | junction → `~/.codex/prompts` |
| memory | `~/.claude/CLAUDE.md` | `~/.gemini/GEMINI.md` (+워크스페이스 `AGENTS.md` 검토) | `~/.codex/AGENTS.md` |

### 12.6 잔여(실구동) 추가
> 세부 절차는 **§10.4.4로 통합**(rev.6). 아래는 요약 포인터.
- ~~`~/.agents/skills` 단일 경로의 Antigravity+Codex 동시 인식 검증~~ → **완료(기각, §12.3.1)**: Codex만 스캔, Antigravity 미스캔 → 개별 경로 유지.
- Codex `agents/*.toml` 실로드 (절차: §10.4.4-목적 A) + Antigravity 워크스페이스 `AGENTS.md` 적용 검증.
