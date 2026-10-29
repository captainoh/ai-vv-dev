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
- **버전관리 호환**: 3개 CLI 모두 git/패키지 기반이라 본 설계와 충돌 없음([SDD_deploy §10]<!--r509615461419-->). **Claude 플러그인 패키징 채택** — repo에 `.claude-plugin/plugin.json` + `marketplace.json`(plugin `source: "./"` 자기참조; rev.7 정정 · [버전관리전략]<!--r442098046017-->)을 두어 Claude 네이티브 버전관리 UX까지 동시 충족. 버전 핀은 마켓플레이스 git 추가 단계(ref/sha) + `plugin.json` semver로 수행.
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
| §14 | **공개본 내보내기** — 세 번째 실행 경로 · 정리 규칙 · 관문 · 검증 겹 | [140_exporter](010_SDD_deploy/140_exporter.md)<!--r722526924383--> |
| 변경이력 | 최근 이력은 이 파일 끝 · 옛 이력 | [`CHANGELOG.md`](010_SDD_deploy/CHANGELOG.md)<!--r652601066923--> |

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
