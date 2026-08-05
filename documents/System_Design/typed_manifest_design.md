---
type: sdd
updated: 2026-07-31
status: reviewed
---

# 설계 문서: AI CLI 통합 Skill/Agent Git 저장소 — 타입형 manifest 아키텍처

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **상태**: 설계 골격 (구현 착수 전, 승인 대기)
- **선행 문서**: 동일 디렉터리의 `corrected_structure_and_maintainability.md`(실측 정정판), `unified_structure_report.md`(초안). 본 문서가 최신본이며 위 두 문서는 참조용으로 유지한다.

### 개정 이력 (최신이 위 — 규칙 [12])
- **2026-07-31 (rev.24, Claude Opus 5)**: **적용기에 5번째 단계 「Output Style 배치」를 넣었다.** `profiles/claude/output-styles/*.md` → `~/.claude/output-styles/`. §13.2 의 흐름표(파일 6 ↔ 단계 4 → **파일 7 ↔ 단계 5**)·단계별 제약 표·§3 트리를 함께 고쳤다. **왜 `CLAUDE.md` 가 아니라 별도 자리인가** — `CLAUDE.md` 는 세션 시작에 **한 번** 주입되지만 output style 은 harness 가 **매 턴** 리마인더로 되돌려준다. 2026-07-31 실측에서 같은 세션의 `CLAUDE.md [3.6]` 규칙은 **누락**됐고 output style 지시는 **한 번도 새지 않았다** — 차이는 규칙의 중요도가 아니라 **재주입 여부**였다. 그래서 «매번 지켜야 하는 것»(출력 형식)은 이 자리에 둔다. **2단계와 4단계는 짝이다** — 2단계가 `outputStyle` 에 **이름**을 쓰고 4단계가 그 이름의 **실물**을 놓는다. 하나만 돌면 **아무 오류 없이 기본 스타일로 되돌아간다**(SR-14 가 기록한 *"간접층은 실패를 조용히 통과시킨다"* 와 같은 구조) → `-Validate` 에 **실물 존재 확인**을 추가했다. 근거 측정: [answer_format_readability](../Analysis/answer_format_readability.md)(박제). 경위: [rule_monitoring](../Implementation/rule_monitoring/implementation_plan.md) §2.2.
- **2026-07-30 (rev.23, Claude Opus 5)**: **같은 것을 한 문서 안에서 두 이름으로 부르고 있었다.** §1 실측 표는 `CLAUDE.md`·`GEMINI.md`·`AGENTS.md` 를 **「메모리/룰」**, §12 배포 매트릭스는 **똑같은 세 파일**을 **「directives」** 로 불렀다. §1 행 이름을 **`directives`(룰·지침)** 로 통일하고, **«메모리라고 부르지 않는 이유» 각주**를 달았다 — 이 세 파일은 **세션 시작에 자동 로드되는 지침**이지 «기억»이 아니며([ADR-0002](../Decisions/0002_memory_asset_rename.md) 의 개명 근거가 그것이다), Claude 하네스가 스스로 쌓는 **자동 메모리**(`~/.claude/projects/<path>/memory/`)와 **다른 것**이다. 함께 **§7 마이그레이션 4단계의 `memory 조각` → `directives 조각`** 을 고쳤다. **여기서 «계수의 신뢰성» 문제가 드러났다** — rev.18 이 *"총 **6곳**을 새 이름으로 고쳤다"* 고 적었으나 그 뒤 **세 번에 걸쳐 누락이 나왔다**: rev.21 이 §0 요약(7번째) · rev.23 이 §1 표(8번째)와 §7(9번째). **손으로 센 «몇 곳» 은 믿을 수 없다**(작업 원칙 `[21]`). 대응: **개명 작업에서는 계수를 적지 말고 grep 전수 결과를 근거로 남긴다** — 이 교훈은 [체계 §5.3 (b)](../documentation_system/README.md) v7.18 의 *"쓰기 전에 갈래를 세어 본다"* 와 같은 부류다. **개정 이력의 「메모리」 표기는 고치지 않았다** — 누적형 구역이며 그때의 사실이다.
- **2026-07-30 (rev.22, Claude Opus 5)**: **§3 은 파일을 나열하고 §13.2 는 단계를 나열하는데 «둘이 이어지지 않았다».** §13.2 의 4단계 표에 `settings.patch.json`·`servers.yaml`·`CLAUDE.template.md` 가 **한 번도 나오지 않았다**(grep 0건) — 각 단계는 *"어디에 쓰나"*(출력)만 적고 **«무엇을 읽나»(입력)를 적지 않았다.** 제3자는 §3 에서 파일을 보고 §13.2 에서 단계를 보지만 **`settings.local.patch.json` 이 몇 번 단계에서 쓰이는지 알 수 없었다.** → **§13.2 에 「무엇이 어느 단계로 가나」 흐름표 신설**(입력 → 단계 → 출력 → 제약). **파일 6개 ↔ 단계 4개로 개수가 맞지 않는다** — `memory_policy.md`(읽기 전용 규약)와 `README.md`(「왜 적용인가」 정본)는 **적용 동작이 없다.** 그 사실이 어디에도 없어 *"6단계겠지"* 로 오해할 여지가 있었다. 함께 **§3 트리에서 `profiles/README.md` 누락을 정정**했다(rev.21 이 6파일 중 **5개만** 적었고, 빠진 그것이 하필 **`boundary` 설명의 정본**이었다) + 각 파일에 `[적용 N]` 단계 표시. **「무엇을 담는가」는 넣지 않았다** — 그것은 [`profiles/README.md`](../../profiles/README.md) §구성 이 갖는다. **축이 다르다**: 그쪽은 **경로** 순으로 *"이 파일이 무엇인가"*, 이 표는 **단계** 순으로 *"입력이 어디로 가나"*. 내용을 옮기면 **8번째 중복**이 된다. **새 절을 만들지 않고 §13.2 «안»에 넣었다** — `glossary`(§13.3)·루트 `README`(§13.6)가 하위 절을 참조하고 있어 번호를 밀면 끊어진다. 원천: [workspace_profile_portability §4.2](../Works/workspace_profile_portability/implementation_plan.md) — 다만 그 트리의 **자산 라벨 `(B)(J)(H)` 는 옮기지 않았다.** 그것은 **박제 스냅샷(§2.1)의 행 번호**이므로 갱신형 설계도로 오면 **뜻을 알기 위해 개발 기록을 읽어야** 한다.
- **2026-07-30 (rev.21, Claude Opus 5)**: **이 설계도는 절반이었다 — «적용기»가 한 번도 나오지 않았다**(`profile_layer_upstream`). `profiles`·`bootstrap_profile` grep 결과 **0건**. §1~§12 는 전부 배포기(`install.ps1`) 이야기이고, 실행 경로가 둘이라는 사실이 설계도에 없었다. **§13 신설** — 배포기↔적용기 구조 대비 · 적용 4단계와 각 단계의 설계 제약 · **규약 3층** · **마커 2종**의 근거 · **치환 순서 제약**(YAML 은 파싱 «후») · 멱등 장치 2개 · 검증 상태(V8·V9 미완). **담지 않은 것** — *"왜 배포가 아닌가"*(→ [`profiles/README.md`](../../profiles/README.md)) · 절차(→ [`Guide/install.md`](../Guide/install.md)) · 이식 제외(→ [`SyRS §3`](../SyRS/SyRS.md)). **§3 디렉터리 구조에서 실재하는 항목 6개가 빠져 있었다** — `profiles/`·`scripts/`·`packaging/`·`documents/`·`CLAUDE.md`·`local.config.example.yaml`, 그리고 `install/` 은 **4파일 중 2개만** 적혀 있었다(`bootstrap_profile.ps1`·`sync_all.ps1` 누락). §4 는 **배포 모드가 6종인데 5종만** 있었다 — **`none` 행과 `profiles` 규칙을 추가**했다. **`none` 누락이 `profiles/` 누락의 원인이다** — *"배포되지 않는 자산"* 이라는 범주가 표에 없어 그것을 적을 자리도 없었다. **§0 요약의 `Memory` 를 `Directives` 로 정정**(rev.18 이 6곳을 고칠 때 놓친 7번째). 요구 쪽 반영은 [`SyRS`](../SyRS/SyRS.md) SR-08·09·14~16.
- **2026-07-30 (rev.20, Claude Opus 5)**: **§2·§9·§10·§11·§12 에서 «설계가 아닌 것»을 각자의 정본으로 보냈다** (`sdd_decomposition` 3단계). **605행 → 385행**(-36% · 63 KB → 35 KB). **이 문서에 5종이 섞여 있었다** — ADR(§2·§11·§12.1·§12.3) · `boundary`(§9) · Reference(§10.1) · 시험 결과(§10.3·§12.3.1) · 절차(§10.4). 보낸 곳: **ADR-0003~0006** 신설 · `boundary` → [`SyRS §3`](../SyRS/SyRS.md) · 실측 자료 → [`Reference/`](../Reference/codex_structure.md) · 검증 결과 → [`results/2026-06-14.md`](../Integration_Test/results/2026-06-14.md). **삭제한 것** — §10.1 은 `Reference/` 와 중복이며 그 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../Decisions/0005_codex_agent_toml.md) 가 TOML 로 정정한 낡은 정보**였다. §10.3·§10.4 는 `results` 가 이미 대체했다(그쪽 §3.1 이 *"§10.4 전부 완료"*). §12.2 는 `codex_structure.md` 와 중복. **남긴 것** — 구조(§3)·스키마(§4)·Workflow 설계 관점(§5)·버전관리(§6)·마이그레이션(§7)·한계(§8)·**호환성 판정(§10.1)**·`copy` 모드와 transform 정책(§11)·**배포 매트릭스(§12.5→§12)**. **§12 매트릭스의 자산명을 `memory` → `directives` 로 정정**했다([ADR-0002](../Decisions/0002_memory_asset_rename.md) 미반영분). 원문자 `④⑤⑥` 는 ADR 로 옮길 때 `(4)(5)(6)` 으로 고쳤다(§0.1).
- **2026-07-30 (rev.19, Claude Opus 5)**: **§5 Workflow 를 `Guide/` 로 넘기고 설계 관점만 남겼다** (`guide_extraction` 3단계). **199행 → 67행**(문서 736 → 604행 · 73 KB → 62 KB). **이 절은 SDD 가 담을 것이 아니었다** — 절차이며, 그 목록 중 **재배포 트리거 5항목은 저장소 루트 `README.md` 와 문자 그대로 중복**되어 `ADR-0002` 개명에서 **양쪽을 다 고쳐야 했다**. 남긴 것은 넷이다 — (1) **필수 패키지의 근거**(코드 추적용. 설치 명령은 Guide) (2) **`install.ps1` 내부 동작·스위치**(배포기가 무엇을 하는가) (3) **transform 단방향 원칙** (4) **신규 CLI 추가의 설계상 고려사항** — *"스키마를 고치지 않아도 되는가"* 는 §2.4 타입형 manifest 채택의 **검증 기준**이므로 설계에 남는다. 정본: [Guide/install.md](../Guide/install.md) · [workflow.md](../Guide/workflow.md) · [verify.md](../Guide/verify.md). 옮기다 흘린 `local.config.yaml` 생성 단계는 Guide 에 보충했다.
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

- **목표**: Claude Code · Antigravity · Codex 3개 AI CLI의 **본인 소유** Skill/Agent/Command/**Directives**(옛 `Memory` — [ADR-0002](../Decisions/0002_memory_asset_rename.md))를 단일 Git 저장소에서 버전관리하고 장치 간 동기화한다.
- **실행 경로가 둘이다**: **배포기**(`install.ps1` — 파일을 놓는다) · **적용기**(`bootstrap_profile.ps1` — 병합·치환·명령 실행). 놓기만 해선 반영되지 않는 자산(설정 patch·MCP 선언·작업 원칙)이 있어 나뉜다 → **§13**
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
| **directives**(룰·지침) | `CLAUDE.md` | `GEMINI.md` | `AGENTS.md` |
| 설정 | `settings.json`(JSON) | gemini settings | `config.toml`(TOML) |

> **이 행을 «메모리» 라고 부르지 않는다** (2026-07-30 정정).
> 이 세 파일은 **세션 시작에 자동 로드되는 지침**이지 «기억»이 아니다 — [ADR-0002](../Decisions/0002_memory_asset_rename.md) 가 개명한 근거가 그것이다.
> Claude 하네스가 스스로 쌓는 **자동 메모리**(`~/.claude/projects/<path>/memory/`)와 **다른 것**이다
> → 두 뜻의 구별은 [`Reference/claude_memory_system.md`](../Reference/claude_memory_system.md).
> **배포 방식은 §12** 가 갖는다(같은 세 파일을 같은 이름으로 부른다).

**핵심 실측 발견**
1. Claude · Antigravity · (추정)Codex가 **동일한 `SKILL.md` 표준**(YAML frontmatter + `scripts/`)을 공유 → 스킬 원본 1벌로 3개 CLI 커버 가능. 차이는 "로드 경로"가 대부분.
2. 단, **frontmatter 필드는 다름**: Claude만 `allowed-tools`·`user-invocable`을 사용. (추가 키는 보통 타 CLI가 무시 → 대개 무해, 엄격검증 CLI만 필터 필요)
3. `~/.gemini/.../science/`의 스킬 39개는 **Google DeepMind 배포 외부 플러그인**(`google-deepmind/science-skills`, v1.1.0, 자체 업데이터 보유) → **본 저장소 마이그레이션 대상 아님**(업스트림 포크가 되어 충돌·중복 유발).
4. `<data>`는 OneDrive(`C:\Users\<user>\OneDrive`) 비동기화 경로 → **Junction이 클라우드 sync와 충돌하지 않음**.

---

## 2. 설계 결정과 근거 — `Decisions/` 가 정본이다

**결정과 버린 대안은 여기 쓰지 않는다**(체계 §3.3: SDD 는 갱신형, 결정은 박제).
설계가 바뀌어 본문을 덮어쓰면 **옛 결정 이유가 함께 지워진다.**

| 무엇을 정했나 | 정본 |
|---|---|
| 단일 저장소 + junction 우선 + 타입형 manifest + Claude 플러그인 패키징 | [ADR-0003](../Decisions/0003_single_repo_typed_manifest.md) |
| 외부 검토 7건 처리(백업 타임스탬프 · `generate_only` · DO-NOT-EDIT · `local.config.yaml` · `copy` fallback) | [ADR-0004](../Decisions/0004_external_review_response.md) |
| Codex 에이전트 포맷 YAML → **TOML** 정정 | [ADR-0005](../Decisions/0005_codex_agent_toml.md) |
| `~/.agents/skills` 단일 경로 통합 **기각** | [ADR-0006](../Decisions/0006_reject_shared_agents_path.md) |

**결정이 아닌 것은 다른 정본을 갖는다**

| 무엇 | 정본 |
|---|---|
| 글로벌 폴더 직접 편집 금지 — **불변식** | `ai_agent_skills/CLAUDE.md` §1 |
| 설정 파일 동기화 제외 · 외부 플러그인 비포함 — **`boundary`** | [`SyRS §3`](../SyRS/SyRS.md) SR-20 · SR-25 |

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
│   ├── install.ps1                    # Windows 배포기 (Junction/merge/transform, 멱등)
│   ├── install.sh                     # macOS/Linux 배포기 (symlink)
│   ├── bootstrap_profile.ps1          # ★ 프로필 «적용기» — 배포기와 다른 실행 경로 (§13)
│   ├── sync_all.ps1                   # 배포 + 검증 원클릭
│   └── lib/                           # 타깃 해석·검증 공통 함수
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
| **`none`** | **아무것도 하지 않는다** — 배포기가 선언을 읽고 **지나친다** | `profiles/`(적용기가 따로 처리 — **§13**) | 불필요 |

> **`none` 은 «선언하지 않은 것» 과 다르다.**
> 선언에서 빼면 *"등록을 잊었나"* 와 구별되지 않는다.
> `mode: none` 은 **«배포하지 않기로 결정했다»** 를 기계가 읽을 수 있게 남긴 것이다 —
> `-Validate` 가 미등록 자산을 찾을 때 이 항목을 **누락으로 오탐하지 않는** 근거가 된다.

---

## 5. Workflow — 절차는 `Guide/` 가 정본이다

**v7.13 이후 절차의 정본은 [`documents/Guide/`](../Guide/install.md) 다.**
이 절에는 **설계 관점에서만 의미가 있는 것**을 남긴다 — 절차를 여기 다시 적으면 두 벌이 된다(체계 §4.3).

| 하고 싶은 것 | 정본 |
|---|---|
| 사전 준비 · 새 장치 부트스트랩 · 프로필 적용 · Claude 플러그인 등록 | [Guide/install.md](../Guide/install.md) |
| 일상 편집 → 동기화 · **재배포 트리거** · 신규 스킬/CLI · transform 빌드 | [Guide/workflow.md](../Guide/workflow.md) |
| 설치 후 확인 · 문제 해결 | [Guide/verify.md](../Guide/verify.md) |

### 5.1 필수 패키지의 근거 — 왜 그것이 필요한가

설치 명령·확인 방법은 [Guide/install.md](../Guide/install.md) §1 이 갖는다.
여기 남기는 것은 **각 패키지가 왜 필수인지의 근거**다(코드 추적용).

| 패키지 | 근거(repo) |
|---|---|
| **Git** | repo clone/pull |
| **PowerShell** 5.1+ *(pwsh 7+ 권장)* | `install.ps1` 헤더 `#requires -Version 5.1` |
| **powershell-yaml** 모듈 | `install.ps1`: 모듈 없으면 **즉시 에러** 후 중단 |
| **Python 3.x** | `pilot-hello/hello.py` · `pandoc-slide-optimizer/optimize_slides.py` |
| *(mac/linux)* **bash + yq** | `install.sh`: `command -v yq` |
| **Pandoc** · **python-pptx** *(선택)* | `pandoc-slide-optimizer/SKILL.md` · `optimize_slides.py` 의 graceful skip |

> **CLI 자체의 설치는 범위 밖이다** → [SR-25 계열](../SyRS/SyRS.md).
> 이 저장소는 **이미 설치된** CLI 의 글로벌 경로에 배포만 한다.

### 5.2 `install.ps1` 의 내부 동작 — 설계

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
> 절차는 [Guide/install.md](../Guide/install.md) §2 가 갖는다.

### 5.3 transform 은 단방향·온디맨드다 — 설계 원칙

**원칙**: 주기 폴링 ✗ / 양방향 ✗ / **산출물 직접 편집 ✗** — 항상 SoT 에서 재생성한다.
비결정적 생성을 **결정적 아티팩트로 고정**하려고 `git diff` 리뷰 후 커밋한다.

절차는 [Guide/workflow.md](../Guide/workflow.md) §5.2 가 갖는다.

### 5.4 신규 CLI 추가 — 설계상 고려사항

절차는 [Guide/workflow.md](../Guide/workflow.md) §5.3 이 갖는다.
여기서는 **설계가 무엇을 허용하는가**만 적는다.

| 새 CLI 가 | 설계상 필요한 것 |
|---|---|
| `SKILL.md` 표준을 따른다 | 기존 rule 의 `map` 에 **한 줄 추가로 끝난다** |
| 포맷이 다르다 | `adapters/<handler>` + `transform` rule 1개 — **스키마는 바뀌지 않는다** |

> **이것이 타입형 manifest 의 검증 기준이다.** 새 CLI 를 붙일 때
> **manifest 스키마를 고치지 않아도 되는가** — §2.4 에서 기각한 평면 경로표는 매번 고쳐야 했다.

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
| Codex `/subagents` 커스텀 에이전트 미표시 | `~/.codex/agents/*.toml` 배포는 정상이나 `/subagents` UI에 미노출(원인 미진단, §10.4.5) | 현재는 `Get-ChildItem "$env:USERPROFILE\.codex\agents" -Filter "*.toml"`로 확인. 진단 보류(트랙2) |

## 9. 범위 밖 (Non-Goals) — `SyRS` 가 정본이다

`boundary` 진술은 **요구 문서**가 갖는다 → [`SyRS §3`](../SyRS/SyRS.md) **SR-20 ~ SR-26 · SR-29**.

여기 다시 적지 않는다 — 2026-07-30 대조에서 이 절의 3항목이 **SR-20·22·25 와 전부 중복**임이 확인됐다.

**`SR-29`(MCP 를 Claude 밖으로 넓히지 않는다)에 대응하는 설계는 «없다» — 그것이 맞다.**
2026-08-04 에 신설된 `boundary` 이고, **만들지 않기로 한 것**이라 이행 절이 생기지 않는다.
적용 5단계(§7)가 `claude mcp add` **하나만** 부르는 것이 그 결정의 실물이며,
Codex·Antigravity 용 분기는 **일부러 없다** — 그 분기가 곧 `SR-20` 이 막은
「설정 파일 동기화」로 되돌아간다.
어느 서버를 어느 CLI 에 넣는지는 [`Guide/install`](../Guide/install.md) §4.2 가 목록으로 갖는다.

> `SR-27`·`SR-28` 이 여기 없는 것도 같은 이유다 — 그 둘은 **감시 층**의 `boundary` 라
> [rule_monitoring_design](rule_monitoring_design.md) §0 표가 갖는다.

---

## 10. CLI별 호환성 판정

> **실측 자료와 검증 결과는 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | 각 CLI 의 파일 구조·포맷·버전 추적 (**현재값**) | [`Reference/claude_structure.md`](../Reference/claude_structure.md) · [`antigravity_structure.md`](../Reference/antigravity_structure.md) · [`codex_structure.md`](../Reference/codex_structure.md) |
> | 파일럿 검증 결과 · 잔여 검증 완료 여부 | [`Integration_Test/results/2026-06-14.md`](../Integration_Test/results/2026-06-14.md) |
> | 현재 배포 매트릭스 | 아래 **§12.5** |
>
> **옛 §10.1(실측 포맷 나열)은 삭제했다** — `Reference/` 가 같은 내용을 갖고 있고,
> 그 절의 Codex 항목(*"에이전트 = YAML"*)은 **[ADR-0005](../Decisions/0005_codex_agent_toml.md) 가 정정한 낡은 정보**였다.

### 10.1 본 설계와의 호환성 판정

| CLI | 네이티브 버전관리 | 본 설계와의 관계 |
|---|---|---|
| **Claude** | git ref + SHA 핀 + `plugin.json` semver | ✅ **정합** — repo 가 git 이므로 메타파일 2개로 네이티브 UX 를 얻는다([ADR-0003](../Decisions/0003_single_repo_typed_manifest.md) 결정 4) |
| **Antigravity** | 패키지 버전 ↔ `installed_version.json` 분리 추적 | ⚠️ **동등 표준 없음** — junction 미추적이라 `copy` 배포([ADR-0004](../Decisions/0004_external_review_response.md) 2.7) |
| **Codex** | 스킬 폴더 존재로 인식 · 심링크 공식 지원 | ✅ **정합** — per-item junction. frontmatter 엄격 시 `skill_fm.strip` fallback |

**공통 판정**: 세 CLI 모두 `SKILL.md` 표준을 공유하므로 **단일 원본 + CLI별 배포 방식**이 성립한다(SR-01·SR-02).

---

## 11. 외부 검토 반영 — 설계에 남은 것

**처리 결정은 [ADR-0004](../Decisions/0004_external_review_response.md) 가 정본이다.**
여기에는 그 결과로 **설계가 어떻게 바뀌었는지**만 적는다.

### 11.1 배포 모드 `copy`

| mode | 동작 | 용도 |
|---|---|---|
| `copy` | per-item 복사 + (옵션)`skill_fm.strip` 으로 `SKILL.md` frontmatter 키 제거 | junction 미지원 / frontmatter 엄격 CLI용 **fallback** |

### 11.2 transform 산출물의 버전관리 정책

**자동 커밋하지 않는다.**

```text
빌드(생성) → git diff 리뷰 → 사용자 커밋 → CI 가 "SoT 재생성 결과 vs 커밋된 산출물" diff 검사
```

- 근거는 작업 원칙 `[3.11]`(커밋은 사람이 한다)과 **결정성 고정**이다 → [ADR-0004](../Decisions/0004_external_review_response.md) 2.4

---

## 12. 배포 매트릭스 — 현재 설계

> **조사 기록·기각된 대안은 여기 없다** (2026-07-30 정리).
>
> | 무엇 | 정본 |
> |---|---|
> | Codex 에이전트 포맷 정정(YAML → TOML) | [ADR-0005](../Decisions/0005_codex_agent_toml.md) |
> | `~/.agents/skills` 단일 경로 통합 **기각**과 그 검증 | [ADR-0006](../Decisions/0006_reject_shared_agents_path.md) |
> | 각 CLI 의 스캔 경로·frontmatter 규격 | [`Reference/`](../Reference/codex_structure.md) |

| 자산 | Claude | Antigravity | Codex |
|---|---|---|---|
| skills | 플러그인 | **per-item copy**(`plugins/local-skills` — Go 스캐너 symlink 미추적) | **per-item junction**(`~/.codex/skills` — 심링크 공식 지원) |
| agents | 플러그인 | — **(동적)** | **transform → `~/.codex/agents/<name>.toml`** |
| commands / prompts | 플러그인 | — | junction → `~/.codex/prompts` |
| **directives** | merge-block `~/.claude/CLAUDE.md` | merge-block `~/.gemini/GEMINI.md` | merge-block `~/.codex/AGENTS.md` |

- **Antigravity 의 `agents` 가 «—» 인 이유**: 정적 에이전트 파일을 폐기하고 **런타임 동적 오케스트레이션**으로 갔다.
  우리 `agents/` 를 Antigravity 대상에서 제외한 설계가 정확하다.
- **자산명 `directives`**: 옛 이름은 `memory` 였다 → [ADR-0002](../Decisions/0002_memory_asset_rename.md)

---

## 13. 프로필 «적용기» 아키텍처 — 두 번째 실행 경로

> **이 절이 없어서 설계도가 절반이었다.** §1~§12 는 전부 **배포기**(`install.ps1`) 이야기다.
> 이 저장소에는 실행 경로가 **둘** 있다.
>
> | 무엇 | 정본 |
> |---|---|
> | **왜** 배포가 아니라 적용인가 | [`profiles/README.md`](../../profiles/README.md) — 여기 옮겨 적지 않는다 |
> | **무엇을** 만족해야 하나 | [`SyRS`](../SyRS/SyRS.md) SR-08·09·13~16 |
> | 실행 **절차·명령** | [`Guide/install.md`](../Guide/install.md) |
>
> 이 절이 갖는 것은 **구조**다 — 무엇이 무엇을 입력으로 받고, 어떤 제약이 설계에 박혀 있는가.

### 13.1 배포기 ↔ 적용기 구조 대비

| | **배포기** `install.ps1` | **적용기** `bootstrap_profile.ps1` |
|---|---|---|
| 입력 | `manifest.yaml` + 자산 폴더 | `profiles/` (manifest 는 `mode: none` 으로 지나침) |
| 대상 경로 | CLI 글로벌 루트 (**고정**) | 작업공간 루트 (**가변** — 인자로 받는다) |
| 하는 일 | 파일을 **놓는다** | 병합 · 치환 · **명령 실행** |
| 결과 확인 | 파일이 그 자리에 있나 | 설정 **키**가 있나 · MCP 가 **연결되나** |
| 왜 나뉘나 | — | 놓기만 해선 반영되지 않는 자산이 있다 (SR-08) |

**한쪽으로 합치지 않은 이유**: 적용기는 **되돌리기 어려운 일**(남의 설정 파일 병합, 외부 명령 실행)을 한다.
배포기는 자산을 지우고 다시 깔면 복구된다. **위험 등급이 다른 것을 한 명령에 묶으면 `-DryRun` 의 뜻이 흐려진다.**

### 13.2 적용 5단계와 각 단계의 설계 제약

#### 무엇이 어느 단계로 가나 — **파일 7개 ↔ 단계 5개**

**개수가 맞지 않는다.** 파일 둘은 **적용 동작이 없다** — 이것을 모르면 *"7단계겠지"* 로 오해한다.

| 입력 (`profiles/`) | 단계 | 출력 | 제약 |
|---|:--:|---|---|
| `claude/settings.patch.json` | **1** | `~/.claude/settings.json` | **patch 병합** — 전체 복사 금지 |
| `claude/settings.local.patch.json` | **2** | `<workspace>/.claude/settings.local.json` | **작업공간 단위** 값이라 전역과 섞지 않는다 |
| `workspace/CLAUDE.template.md` | **3** | `<workspace>/CLAUDE.md` **·** `GEMINI.md` | **마커 구간만** · **2개 파일 동시**(SR-09) |
| `claude/output-styles/*.md` | **4** | `~/.claude/output-styles/` | **전체 파일 교체**(마커 없음) · **이름만 가리키고 실물이 없으면 조용히 기본값으로 돌아간다** |
| `mcp/servers.yaml` | **5** | `claude mcp add` **실행** | `enabled: false` 는 **건너뛴다** |
| `memory_policy.md` | — | **없음** | **읽기 전용 규약** — 사람이 읽는다 |
| `README.md` | — | **없음** | 「왜 적용인가」의 **정본**([`profiles/README.md`](../../profiles/README.md)) |

> **4단계와 2단계는 짝이다 (2026-07-31).** 2단계가 `outputStyle` 에 **이름**을 쓰고
> 4단계가 그 이름의 **실물**을 놓는다. 둘 중 하나만 돌면 **아무 오류 없이 기본 스타일로 돌아간다** —
> SR-14 가 기록한 *"간접층은 실패를 조용히 통과시킨다"* 와 같은 구조라, `-Validate` 가 **실물 존재를 함께 확인**한다.

> **각 파일이 «무엇을 담는가» 는 여기 적지 않는다** → [`profiles/README.md`](../../profiles/README.md) §구성.
> **축이 다르다** — 그 문서는 **경로** 순으로 *"이 파일이 무엇인가"* 에 답하고,
> 이 표는 **단계** 순으로 *"입력이 어디로 가나"* 에 답한다. 내용을 여기 옮기면 두 벌이 된다.

#### 단계별 설계 제약

`0` 은 사전 점검이므로 번호 밖이다.

| 단계 | 무엇 | 설계 제약 |
|---|---|---|
| **0** | 사전 점검 | PowerShell 7 을 **명시 요구**(`#requires`) — JSON 병합에 `-AsHashtable`(6.0+)이 필요하다. 5.1 에서 `PSCustomObject` 를 재귀 병합하는 코드는 길고 깨지기 쉬워 **실패를 이른 시점으로 당긴다**(SR-12) |
| **1** | 전역 설정 | `~/.claude/settings.json` 에 **patch 병합**. `~/.claude.json` 은 **직접 쓰지 않는다** — `machineID`·`userID`·`oauthAccount` 가 같은 파일에 있어 오염 위험(SR-20) |
| **2** | 작업공간 설정 | `<workspace>/.claude/settings.local.json` — **작업공간 단위** 값(출력 스타일)이라 전역과 섞지 않는다 |
| **3** | 작업 원칙 | **merge-block 주입**, 대상 **2개 파일**(`CLAUDE.md`·`GEMINI.md`) — SR-09. 최초 실행에만 **사용자 소유 뼈대**(변경이력·부록 A)를 만들고 이후엔 마커 구간만 교체 |
| **4** | Output Style | **왜 `CLAUDE.md` 가 아닌가** — `CLAUDE.md` 는 세션 시작에 **한 번** 주입되지만 output style 은 harness 가 **매 턴** 되돌려준다. 형식 규칙처럼 **매번 지켜야 하는 것**은 재주입되는 자리에 두어야 감쇠하지 않는다 |
| **5** | MCP | 반드시 `claude mcp add` **명령을 경유**한다. `enabled: false` 인 선언은 **건너뛴다** — 장치 종속 값이 필요한 서버는 사용자가 직접 등록(SR-24) |
| 끝 | 잔여 안내 | 슬래시 명령은 CLI 세션 안에서만 동작해 **스크립트가 실행할 수 없다** → 목록으로 알린다(SR-16) |

**옵션**: `-WorkspaceRoot`(필수) · `-DryRun` · `-SkipMcp`(SR-15) · `-Validate`(SR-13).

### 13.3 규약 3층 — 같은 원칙을 왜 세 곳에 두나

**중복이 아니다. 로드 시점과 분량이 다르다.**

| 층 | 무엇 | 언제 읽히나 | 분량 |
|---|---|---|---|
| **전역** `directives/common.md` | 요약 | **모든 세션** | 짧게 — 매 세션 토큰을 쓴다 |
| **작업공간** `profiles/workspace/CLAUDE.template.md` | 전문 | 이 작업공간 세션 | 길어도 된다 |
| **repo** 각 프로젝트 `CLAUDE.md` | 프로젝트 고유 | 그 저장소 작업 | 그 프로젝트 것만 |

**전문을 전역에 두면 모든 세션이 그 비용을 낸다.**
반대로 전역에 아무것도 없으면 작업공간 밖에서 규약이 사라진다.
그래서 **전역은 «있다는 것을 알리는» 요약**이고, 전문은 작업공간 층이 갖는다.

- 배포 방식도 층마다 다르다 — 전역은 **배포**(`merge-block`, 3개 CLI), 작업공간은 **적용**(가변 경로)

### 13.4 마커가 2종인 이유

| 마커 | 관리 대상 | 형식 |
|---|---|---|
| `# >>> ai_agent_skills >>>` | **전역** 규약 (`directives`) | 주석 기호 — 대상 파일이 여러 형식 |
| `<!-- >>> ai_agent_skills profile >>> -->` | **작업공간** 작업 원칙 | HTML 주석 — 마크다운에서 **화면에 보이지 않는다** |

**일부러 다르게 뒀다.** 같으면 두 배포 경로가 **서로의 구간을 자기 것으로 오인해 덮어쓴다.**

### 13.5 치환 순서 제약 — 형식마다 다르다

**§5.3(transform 은 단방향)과 같은 층의 설계 원칙이다.** 코드 주석에만 두면 다음 형식을 추가할 때 다시 밟는다.

| 대상 | 치환 시점 | 왜 |
|---|---|---|
| **YAML** | **파싱한 «뒤»** — 자료구조 순회 | 텍스트 단계에서 Windows 경로를 끼우면 그 값이 **YAML 문법으로 해석된다.** `"C:\Users\..."` 의 `\U` 가 8자리 유니코드 이스케이프로 읽혀 파싱이 깨진다(실제 발생) |
| **JSON** | 텍스트 단계에서 가능 | 치환 함수가 백슬래시를 `\\` 로 이스케이프해 같은 함정을 피한다 |
| **마크다운** | 텍스트 단계 | 문법 해석이 없다 |

**멱등을 지키는 장치 2개** (SR-04):

- **파일 쓰기는 «있는 그대로»** — `Set-Content` 는 값 끝에 개행을 **자동으로 덧붙인다.**
  쓴 직후 다시 읽어 원본과 비교하면 한 글자가 달라 **매번 «변경됨»** 이 되어 멱등이 깨진다(실제 발생).
  JSON 쪽은 파싱→재직렬화 결과끼리 비교하므로 이 문제가 드러나지 않는다.
- **patch 병합은 재귀** — `patch` 가 `base` 를 덮되 `base` 의 다른 키는 보존한다.
  `$` 로 시작하는 키(`$comment`)는 **주석이므로 병합 대상에서 뺀다** — 선언 파일에 설명을 달 수 있게 하는 장치다.

### 13.6 검증 상태

| | 무엇 | 상태 |
|---|---|---|
| V1~V7 | 병합·주입·치환·멱등 | 🟢 통과 |
| **V8** | **음성 검증** — 이식하지 않기로 한 것이 넘어가지 않는가 | **미완 — 새 장치가 필요하다** |
| **V9** | 새 장치에서 규약이 실제로 로드되는가 | **미완 — 새 장치가 필요하다** |

세부는 [workspace_profile_portability](../Works/workspace_profile_portability/walkthrough.md) 가 갖는다.
