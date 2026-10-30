---
type: sdd
updated: 2026-10-30
status: reviewed
entrypoint: directory
tag: t993724034032
implements: [SR-01, SR-02, SR-03, SR-04, SR-05, SR-06, SR-07, SR-08, SR-09,
             SR-10, SR-11, SR-12, SR-13, SR-14, SR-15, SR-16, SR-61,
             SR-128, SR-129,
             SR-132, SR-133, SR-134, SR-135, SR-136, SR-137, SR-138, SR-139,
             SR-148, SR-149, SR-150, SR-151, SR-152,
             SR-164, SR-165, SR-166, SR-167, SR-168, SR-169, SR-184]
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
| **이 파일** | **진입점이다** — `§3` ~ `§14` 의 본문은 짝 폴더의 조각들이 갖는다([SDD_deploy §15]<!--r609022077134--> 파일 지도) |
| **상위** | [`SyRS`](../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 요구 ID 는 frontmatter `implements` 가 갖는다([체계 §5.2.5]<!--r619387331328-->) |
| **하위** | **Unit `deploy` — Feature 둘.** 목록은 [`Implementation/deploy/`](../Implementation/deploy/) 가 갖는다 |
| **성격** | **갱신** — 배포 층이 살아 있는 동안 고쳐 나간다 |
| **상태** | **구현됨** — `install/` 배포기 **3종**이 돌고 Feature 둘이 실재한다(2026-08-17 정정) · **[DD-TM-07]<!--r284570143940--> 공개본 내보내기는 설계만 있다**(2026-10-25) |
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
- **버전관리 호환**: 3개 CLI 모두 git/패키지 기반이라 본 설계와 충돌 없음([SDD_deploy §10]<!--r509615461419-->). **Claude 플러그인 패키징 채택** — repo에 `.claude-plugin/plugin.json` + `marketplace.json`(plugin `source: "./"` 자기참조; 설계도 rev.7 정정 · [버전관리전략]<!--r442098046017-->)을 두어 Claude 네이티브 버전관리 UX까지 동시 충족. 버전 핀은 마켓플레이스 git 추가 단계(ref/sha) + `plugin.json` semver로 수행.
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

## 15. 파일 지도 — 어느 절이 어느 파일에 있나 [SDD_deploy §15]<!--t609022077134-->

**`§3` ~ `§14` 의 본문은 짝 폴더 [`010_SDD_deploy/`](010_SDD_deploy/) 의 조각이 갖는다** — 이 파일이 한 번에 안 읽혀 나눴다(2026-10-29).

| 절 | 다루는 것 | 파일 |
|---|---|---|
| §0.1 · §0 · §1 · §2 · §15 | 이행 선언 자리 · 요약 · 배경과 실측 · 설계 결정의 정본 · 이 지도 | 이 파일 |
| §3 ~ §12 | **배포기** — 저장소 구조 · 타입형 manifest · Workflow · 버전 관리 · 마이그레이션 · 위험 · 범위 밖 · CLI 호환성 · 외부 검토 · 배포 매트릭스 | [030_deployer](010_SDD_deploy/030_deployer.md)<!--r872807045730--> |
| §13 | **프로필 적용기** — 두 번째 실행 경로 · 적용 5단계 · 마커 · 치환 순서 | [130_applicator](010_SDD_deploy/130_applicator.md)<!--r265661258160--> |
| §14 | **공개본 내보내기** — 세 번째 실행 경로 · 정리 규칙 · 관문 · 검증 겹 · 출력 밖 기록 · 출력 정리 | [140_exporter](010_SDD_deploy/140_exporter.md)<!--r722526924383--> |
| 변경이력 | 이 설계의 이력 전부 — 이 파일은 갖지 않는다 | [`CHANGELOG.md`](010_SDD_deploy/CHANGELOG.md)<!--r652601066923--> |

---

## 변경이력

**이 설계의 이력은 [`CHANGELOG.md`](010_SDD_deploy/CHANGELOG.md)<!--r652601066923--> 가 갖는다** — 절 번호(`§13.4`)나 설계 항목 ID(`DD-TM-05`)로 검색한다.
여기 다시 적으면 두 벌이 되어 갈라진다(작업 원칙 [WP-21]<!--r476959438020-->) — 2026-08-25 ~ 10-27 에 이 절에 다시 쌓였던 15건을 2026-10-29 에 그리로 모았다.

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
