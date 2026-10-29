---
type: glossary
updated: 2026-10-29
status: reviewed
tag: t181968203246
---

# 용어집 — `ai_agent_skills`

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **범위** | **이 프로젝트 고유 용어**만. 문서 체계 일반 용어는 [체계 용어표](documentation_system/README.md)<!--r788597774391-->가 정본이다 — **여기 다시 정의하지 않는다** |
| **후보** | 수확기를 만들면 `glossary_candidates.md`(갱신형)에 쌓고, **사람이 골라** 이 파일로 옮긴다 |
| **진입점** | [문서 지도](README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **누적** — **항목을 지우지 않는다.** 생성기가 이 파일을 쓰지 않는다([체계 §4.12.1]<!--r989667223799-->) |

---

## 1. 배포 구조

| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| **SoT** (Source of Truth) | **자산의 원본.** 산출물을 직접 고치지 않고 **항상 여기서 재생성**한다.<br>**체계 용어 `SSOT` 와 다르다** — `SoT` 는 **파일**(무엇이 원본인가), `SSOT` 는 **서술**(같은 말을 두 곳에 적지 마라).<br>이 저장소는 둘을 **다른 뜻으로 쓴다**(2026-07-30 분리) | [Guide/workflow](Guide/workflow.md)<!--r812776368279--> |
| **manifest** | 무엇을 어디로 어떤 방식으로 배포할지 적어 둔 선언 파일(`manifest.yaml`) | [설계](SDD/010_SDD_deploy.md)<!--r993724034032--> |
| **타입형 manifest** | 배포 규칙마다 **mode 를 타입으로** 갖는 구조. 평면 경로표를 기각하고 택했다 | [설계](SDD/010_SDD_deploy.md)<!--r993724034032--> |
| **rule** | manifest 의 배포 단위 하나(`skills-codex`·`memory` 등) | [SR-02](SyRS/000_SyRS_ai_agent_skills/010_deploy.md)<!--r606710443839--> |
| **memory 자산** | manifest 자산 하나. `memory/common.md` + CLI별 partial 을 **merge-block 으로 배포**해 `~/.claude/CLAUDE.md` 등의 마커 구간이 된다. **사람이 쓰는 지침**이다.<br>아래 **자동 메모리**와 **다른 것** · 🟢 **`directives` 로 개명 이행 완료**(2026-07-30) — 아래 행이 현행 이름이다 | [ADR-0002](Decisions/0002_memory_asset_rename.md)<!--r783790280724--> |
| **directives 자산** | 🟢 **현행 이름** — 위 «memory 자산» 의 개명 결과(2026-07-30 이행). 실체·배포 방식은 **그대로**이고 이름만 바뀌었다.<br>개명 근거: 그 폴더는 기억이 아니라 **자동 로드 지침**을 담는다 | [ADR-0002](Decisions/0002_memory_asset_rename.md)<!--r783790280724--> |
| **mode** | 배포 방식 — `junction`·`copy`·`copy-file`·`merge-block`·`transform`·`none` | [IT 계획](Integration_Test/Integration_Test.md)<!--r233517272191--> |
| **junction** | Windows 폴더 링크. 원본을 고치면 **즉시 반영**된다(Codex 방식). macOS·Linux 에서는 **symbolic link** 가 같은 자리를 맡는다 — `manifest.yaml` 의 방식 이름은 그대로 `junction` 이다(2026-09-18) | [Reference](Reference/codex_structure.md)<!--r543143367129--> |
| **copy 배포** | 파일을 복사해 두는 방식. 원본을 고쳐도 **재배포해야** 반영된다(Antigravity 방식) | [Reference](Reference/antigravity_structure.md)<!--r314771297109--> |
| **merge-block** | 남의 설정 파일에 **우리 구간만** 마커로 감싸 끼워 넣는 방식 | [SR-03](SyRS/000_SyRS_ai_agent_skills/010_deploy.md)<!--r252337437180--> |
| **마커** | merge-block 의 `boundary` 표시. `# >>> ai_agent_skills >>>` / `# <<< ai_agent_skills <<<` | [분석](Analysis/shared_asset_isolation.md)<!--r226905524817--> |
| **transform** | 원본을 다른 형식으로 바꿔 배포하는 방식(`agents/*.md` → Codex `*.toml`) | [설계](SDD/010_SDD_deploy.md)<!--r993724034032--> |
| **subagent**(커스텀 에이전트) | 주 세션이 따로 띄우는 보조 에이전트. Codex 는 `~/.codex/agents/<이름>.toml` **한 파일이 하나**를 정의하고, 필수 필드는 `name`·`description`·`developer_instructions` 다 | [ADR-0005](Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
| **spawn** | 그 보조 에이전트를 **실제로 띄워** 일을 시키는 것. **목록에 보이는 것과 다른 확인**이다 — 배포는 파일로, 인식은 호출로 본다([호출로확인](Guide/verify.md)<!--r648752998348-->) | [진척](Works/codex_subagent_visibility/work_task.md)<!--r355465088519--> |
| **`skills:` 미리 주입**(preload) | Claude subagent 정의의 `skills:` 에 적은 skill 의 **본문 전체**를 그 agent 가 뜰 때 넣어 주는 것. Skill 도구로 «부르는» 것과 다르다 — 정본을 그대로 주므로 규칙 사본이 생기지 않는다. **Codex 변환기는 이 필드를 옮기지 않는다** | [분석](Analysis/subagent_conversion_fit.md)<!--r504954306016--> |
| **`omitClaudeMd`** | Claude subagent 가 CLAUDE.md 지침을 읽지 않게 하는 정의 필드. 작업공간 규약(계획서부터 쓴다)이 검토자에게 번지는 길을 끊는다 | [분석](Analysis/subagent_conversion_fit.md)<!--r504954306016--> |
| **문맥 격리** | subagent 가 읽은 내용이 주 세션의 문맥(토큰)을 차지하지 않는 것. **많이 읽고 짧게 답하는 일에서만** 값을 한다 | [분석](Analysis/subagent_conversion_fit.md)<!--r504954306016--> |
| **`doc-auditor`** | 뜻을 읽어야 아는 위반(박제 덮어쓰기 · 링크의 의미 · SSOT 중복)을 감사하려던 subagent 안. 해당 위반이 실측 0건이라 **2026-07-31 에 취소**됐다 | [ADR-0007](Decisions/0007_rule_monitoring_kickoff.md)<!--r878035809022--> |
| **DO-NOT-EDIT 헤더** | 기계가 만든 산출물 맨 위에 붙이는 「직접 고치지 말라」 표시. `transform` 산출물은 전부 갖는다 | [ADR-0005](Decisions/0005_codex_agent_toml.md)<!--r855065486632--> |
| **granularity** | 배포 단위의 잘기. `per-item` 이면 폴더 추가만으로 배포된다 | [Reference](Reference/change_contract_internals.md)<!--r259437139087--> |
| **stale 배포물** | 원본에서 사라졌는데 배포처에 남아 있는 것. `-Prune` 이 정리한다 | [walkthrough](Works/stale_cleanup/walkthrough.md)<!--r568284025858--> |
| **댕글링 junction** | 원본이 사라져 **끊어진 링크**만 남은 상태 | [IT-05](Integration_Test/Integration_Test.md)<!--r233517272191--> |
| **배포 대조** | copy 배포본이 저장소와 **같은 내용인가**를 해시로 재는 시험([IT-32]<!--r837026628020-->). `check_all` 13단계에서 돈다 — 「있는가」만 보면 낡은 사본이 통과한다 | [IT 계획](Integration_Test/Integration_Test.md)<!--r233517272191--> |
| **생성기 차례** | 닻·색인·링크를 만드는 생성기 여덟 단계를 돌리는 정해진 순서. 셋이 `skills/` 를 다시 쓰므로 **배포는 그 «뒤» · `check_all` «앞»** 이다 | [doc-work §1.7](../skills/doc-work/SKILL.md)<!--r155400701074--> |
| **공개본** | 작업 저장소에서 개인 정보와 «안 냄» 등급을 뺀 사본 — 공개 저장소 `ai-vv-dev`. 작업 저장소는 건드리지 않고 사본만 고친다 | [Guide/public_export](Guide/public_export.md)<!--r172115493465--> |
| **대응표**(commit-map) | 이력을 다시 쓸 때 나온 «옛 SHA → 새 SHA» 표(`commit_map.tsv`). 문서 속 커밋 번호를 공개본에서 푸는 열쇠다 | [Guide/support_and_limits](Guide/support_and_limits.md)<!--r925536952542--> |
| **`history-map`** | 공개본에서 대응표 한 파일만 담은 가지 — `main` 과 이력이 따로다 | [Guide/support_and_limits](Guide/support_and_limits.md)<!--r925536952542--> |

## 2. 다중 CLI 운용

| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| **버전 스큐(skew)** | 편집 후 CLI 마다 갱신 시점이 달라 **서로 다른 판을 실행**하는 상태 | [분석](Analysis/multi_cli_concurrent_conflict.md)<!--r740233435815--> |
| **라이브 로딩** | 원본 디렉토리를 그대로 읽는 방식. Claude 는 `/reload-plugins` 만으로 반영된다 | [Reference](Reference/claude_structure.md)<!--r423836016114--> |
| **2단 로딩** | **색인을 먼저** 읽고 필요할 때만 본문을 여는 방식. 세션 시작 시 `MEMORY.md` 와 skill 목록이 이 방식으로 들어온다 | [Reference](Reference/claude_session_context.md)<!--r940307286501--> |
| **자동 메모리** | Claude Code 가 **스스로 쓰고 읽는** 파일 기억(`~/.claude/projects/…/memory/`). **AI 가 쓰고 git 밖**이며 **Claude 전용**이다.<br>위 **memory 자산**과 **다른 것** | [Reference](Reference/claude_memory_system.md)<!--r827585985672--> |
| **feature flag** | CLI 안의 기능 스위치. Codex 는 `codex features list` 가 이름·성숙도·on/off 를 보여 주고, 회수된 기능도 그 목록에 남는다 | [Reference](Reference/codex_structure.md)<!--r543143367129--> |
| **교차오염** | 한 사람의 개인 설정이 다른 사람에게 전파되는 것. **마커 격리로 차단**된다 | [분석](Analysis/shared_asset_isolation.md)<!--r226905524817--> |
| **공유 블록** | 마커 **안** 구간. 의도적으로 모두가 공유한다 | [분석](Analysis/shared_asset_isolation.md)<!--r226905524817--> |
| **commit 위생** | 공유 블록에 개인·장치·비밀 값이 섞이지 않게 **diff 를 보고 커밋**하는 규율 | [분석](Analysis/shared_asset_isolation.md)<!--r226905524817--> |
| **루트 표지**(root marker) | Codex 가 «여기가 프로젝트 꼭대기» 라고 정하는 표시 파일(`project_root_markers`, 기본값 `.git`). 여럿이면 **가장 가까운 것**이 이기고, 그 꼭대기부터 현재 폴더까지의 `AGENTS.md` 를 **합쳐서** 32,768 바이트로 자른다 | [Codex 루트 표지와 상한](Analysis/codex_agents_md_discovery.md)<!--r270762799194--> |

## 3. 프로필·이식

| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| **프로필(profile)** | 새 장치에 **규약·설정·MCP 를 재현**하기 위한 자산 묶음(`profiles/`) | [walkthrough](Works/workspace_profile_portability/walkthrough.md)<!--r720299963524--> |
| **적용기 vs 배포기** | `bootstrap_profile.ps1` 은 **적용**(병합·명령 실행), `install.ps1` 은 **배치**(파일 놓기).<br>**구조의 정본은 [설계 §13](SDD/010_SDD_deploy.md)<!--r993724034032--> §13** 이다 | [SR-08](SyRS/000_SyRS_ai_agent_skills/010_deploy.md)<!--r780487409877--> |
| **플레이스홀더** | 장치마다 다른 값을 비워 두는 표시(`${REPO_ROOT}`·`${WORKSPACE_ROOT}`).<br>**출처를 정정했다** — SR-24[SR-24]<!--r817421952459--> 는 MCP «경계» 이고, 플레이스홀더 요구는 **SR-14**[SR-14]<!--r561515173240--> 다(2026-07-30) | [SR-14](SyRS/000_SyRS_ai_agent_skills/020_quality.md)<!--r561515173240--> |
| **규약 3층** | 작업 원칙이 **전역**(요약·모든 세션) · **작업공간**(전문) · **repo**(프로젝트 고유) 로 나뉘어 로드되는 구조.<br>중복이 아니다 — **로드 시점과 분량이 다르다** | [설계 §13.3](SDD/010_SDD_deploy.md)<!--r993724034032--> §13.3 |
| **간접층** | 값이 최종 소비자에게 닿기 전에 거치는 중간 파일·변환.<br>**읽는 주체가 없으면 오류가 조용히 통과한다** — 치환 안 된 플레이스홀더가 그렇게 살아남았다 | [SR-14](SyRS/000_SyRS_ai_agent_skills/020_quality.md)<!--r561515173240--> |
| **이식성(portability)** | 다른 장치·프로젝트로 옮겨도 **경로를 고치지 않고** 동작하는 성질 | [분석](Analysis/skill_path_portability.md)<!--r582158215024--> |

## 4. 변경 계약

| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| **변경 계약** | *"여기를 고치면 저기도 고쳐야 한다"* 를 적어 둔 규칙 파일 | [ADR-0001](Decisions/0001_change_contract_design.md)<!--r664921806324--> |
| **파생(derive)** | 원본 하나에서 자동 생성. 손으로 복사하지 않으므로 **어긋날 수 없다** | [ADR-0001](Decisions/0001_change_contract_design.md)<!--r664921806324--> |
| **가드(guard)** | 빠뜨리면 **테스트가 실패해** 진행이 막히는 장치 | [ADR-0001](Decisions/0001_change_contract_design.md)<!--r664921806324--> |
| **가드 승격 대기열** | 아직 자동화 못 한 항목을 모아 차례로 가드로 바꾸는 목록 | [ADR-0001](Decisions/0001_change_contract_design.md)<!--r664921806324--> |
| **hunk 헤더** | `git diff` 의 `@@ … @@` 줄. 변경을 **감싸는 함수 이름**이 들어 있다 | [Reference](Reference/change_contract_internals.md)<!--r259437139087--> |
| **노이즈** | 경고가 너무 많아 **아무도 안 보게 된** 상태. 경보는 일정 수를 넘으면 죽는다 | [ADR-0001](Decisions/0001_change_contract_design.md)<!--r664921806324--> |
| **직접 커밋** | AI 세션을 거치지 않고 사람이 바로 한 커밋. 변경 계약·hook 이 **돌 기회가 없어** 기록 누락이 그대로 들어온다 — 잡는 자리는 STALE 쓸이 회차다 | [STALE 쓸이 2회차](Works/stale_sweep_2026-09_r2/walkthrough.md)<!--r926333776728--> |
| **접힌다**(fold) | 변경 계약의 물음이 «이미 함께 고쳤다» 로 판정되어 조용해지는 것. 파일을 «건드렸나» 로 접는 것이 기본이라, 엉뚱한 칸만 고쳐도 접힐 수 있다 — `then.has` 는 «그 글자가 지금 있나» 로 접는다(엔진 `0.4.0`) | [계약 내부](Reference/change_contract_internals.md)<!--r259437139087--> |
| **보충 항목** | 지난 기록을 소급할 때 **오늘 날짜로 한 항목**에 모으고, 그 안의 각 줄은 자기 날짜를 다는 변경이력 꼴. 과거 날짜 자리에 끼워 넣으면 «그때 적은 것» 처럼 읽혀서다 | [phase_plan_link](Works/phase_plan_link/work_plan.md)<!--r751056622628--> |
| **내 것**(STALE) | 이번 변경이 근거 파일을 바꿔서 생긴 STALE 쌍 — 문서가 누구 것이든 그 변경이 판정한다. 신선도 보고가 **◆** 로 가른다. «몫 아님» 도 읽고 내린 판정이라 찍는다 | [stale_ownership](Works/stale_ownership/work_plan.md)<!--r144463480978--> |

## 5. 이 프로젝트의 판단 어휘

| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| **`boundary`(범위 밖)** | *"이것은 하지 않는다"* 는 진술. 없으면 범위가 계속 넓어진다 | [SyRS §3 경계](SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133--> |
| **접점(interface)** | 두 부분이 맞물리는 자리. **문자열·경로로 맞물리면 컴파일러가 못 잡는다** | [IT 계획](Integration_Test/Integration_Test.md)<!--r233517272191--> |
| **되풀이되는 시험** | 배포·변경마다 다시 도는 시험 → `Integration_Test/` | [IT 계획](Integration_Test/Integration_Test.md)<!--r233517272191--> |
| **관행 추출** | 규칙을 발명하지 않고 **기존 이력에서 실제 쓰이는 방식을 뽑아내는** 접근 | 작업 원칙 [WP-3.11]<!--r251911173712--> |
| **별명층(alias layer)** | 한 뜻에 **이름을 둘 이상** 허용하는 층. 갈래가 열려 있어 같은 뜻이 두 이름으로 쓰인다 | [422차](Project_Task/completed_421_450/entry_2026-09-03_tag_skip_retraction.md)<!--r809939585985--> |
| **전면 부재** | 비교 대상이 **양쪽 다 없는** 상태. 「비대칭」과 다르다 — 한쪽만 없는 것이 아니라 **잴 기준 자체가 없다** | [424차](Project_Task/completed_421_450/entry_2026-09-03_handoff_baseline_transfer.md)<!--r528201162936--> |
| **번갈아 뒤집기**(flip-flop) | 두 도구가 **같은 줄의 주인을 서로 자기라고 여겨** 번갈아 다른 값으로 고쳐 쓰는 상태. 차례가 맞으면 조용해 드러나지 않는다 — 이행표 생성기와 `--sync-refs` 가 설계 링크 별명으로 그랬다 | [Phase 217](Implementation/skills/doc_procedure/feature_task/phase_217.md)<!--r540804540669--> |
| **검사망 밖** | 검사기가 훑지 않는 자리 — 낡아도 아무도 알려주지 않는다. 저장소 루트 `README` 가 그렇다 — 그래서 사실을 두지 않고 링크만 둔다 | [체계 §4.12.2]<!--r242670707620--> |
| **사슬 문서** | `MRS` · `OCD` · `SyRS` · `SDD` · `Integration_Test`(계획 · 결과) — 요구에서 시험까지 사슬에서 정본 역할을 하는 문서. Implementation 은 사슬에 걸리지만 작업 문서다(2026-10-28 · 체계 `v8.264`) | 체계 [용어 요약표](documentation_system/980_glossary.md)<!--r702221710856--> |
| **검토 대상 사슬 문서** | 사슬 문서에서 시험 결과를 뺀 것. 바꾸면 그 층에서 멈추고 사람 검토 뒤 커밋한다 · 비밀 등급에 두지 않는다 | 작업 원칙 [WP-3.11]<!--r251911173712--> |
| **표면 검토 대상** | `MRS` · `OCD` · `SyRS` · `SDD` — 밖의 검토자가 문장을 읽는 문서. 시험 문서는 들지 않는다 | [SR-43]<!--r150995637068--> |
| **표면 검토** | 밖의 검토자가 문서의 «문장» 만 읽고 규칙 위반을 줄 번호와 함께 짚는 장치. 문서를 고친 그 작업 안에서 돈다 | [DD-RM-17]<!--r286005509756--> |
| **공통 물음** | 표면 검토 물음 중 층 skill 셋에 같은 문장으로 있는 것 — `C1` 하위층 혼입 · `C2` 현재 서술에 «언제» 빠짐. `MRS` 는 이것만 받는다 | [DD-RM-17]<!--r286005509756--> |
| **물음 지문** | 한 층에 던지는 물음 묶음을 줄인 값. 규칙(`SKILL.md`)이 바뀌어 지문이 달라지면 그 층 문서를 처음부터 다시 묻는다 | [DD-RM-17]<!--r286005509756--> |
| **신선도 기준선** | 문서와 그 근거 파일 한 쌍을 «읽고 판정했다» 고 찍어 둔 기록(`.doc_provenance.json`). 읽지 않고 찍으면 «거짓 신선» 이다 | [체계 §5.4]<!--r877926471159--> |
| **인접(adjacent)** | 표기가 **공백 없이 바로 붙어** 있는 것. 기계 지시의 적용 범위를 가르는 판정 축이다 | [429차](Project_Task/completed_421_450/entry_2026-09-03_tag_directive_scope_impl.md)<!--r810606046004--> |
| **짝 폴더** | 진입 파일과 **같은 이름의 옆 폴더** — 나뉜 문서의 기본 꼴이다. 진입 파일 경로가 살아 링크 · `source:` 가 그대로 이어진다 | [꼴고르기]<!--r360079279269--> |
| **나뉜 파일** | 한 문서를 나눈 뒤 짝 폴더에 든 파일들. 문서는 여전히 하나다 | [OC-0040]<!--r463676947236--> |
| **1차 · 2차 확인** | 나눈 뒤 AI 가 스스로 맞대는 것과, 그 **«뒤»** 에 도구가 다시 확인하는 것. 도구가 조용해지기 전에는 사람에게 넘기지 않는다 | [DD-SK-01]<!--r359949656133--> |
| **근거 이음** | 나누기 전 그 문서를 `source:` 로 건 문서가 나뉜 파일 **전부** 를 근거로 갖는가 | [DD-RM-64]<!--r206470931883--> |
| **빈 답** | 검사가 오류 없이 «찾은 것 없음» 으로 끝나 깨진 것이 안 보이는 상태 — 나눈 문서를 경로로 읽던 검사가 그렇게 된다 | [doc_split_skill 결과 보고](Works/doc_split_skill/walkthrough.md)<!--r528790070224--> |
| **거짓 차이** | 문서는 같은데 비교하는 환경(줄끝 · 링크 깊이) 때문에 생긴 차이 | [doc_split_skill 결과 보고](Works/doc_split_skill/walkthrough.md)<!--r528790070224--> |
| **분모 축소** | 파일이 작아져, 내용은 같은데 비율 경고(볼드 밀도 · 긴 줄)가 새로 뜨는 현상 | [SDD 둘 나누기](Works/sdd_ds_tt_split/walkthrough.md)<!--r671011575267--> |

---

## 변경이력

- **2026-10-29 (2차)** — §5 에 **짝 폴더** · **나뉜 파일** · **1차 · 2차 확인** · **근거 이음** · **빈 답** · **거짓 차이** · **분모 축소** 를 더했다(`doc-split` 작업 답변 요약표 · 작업 원칙 WP-25) — [629차](Project_Task/completed_601_630/entry_2026-10-29_doc_split_skill.md)<!--r103476324234-->

- **2026-10-29** — §5 에 **표면 검토** · **공통 물음** · **물음 지문** 을 더했다(`Q-327` 실행계획 답변 요약표 · 작업 원칙 WP-25). `Q-327` 은 «시험 계획은 표면 검토를 받지 않는다» 로 닫혔다 — [628차](Project_Task/completed_601_630/entry_2026-10-29_test_plan_no_surface.md)<!--r314527505087-->

- **2026-10-28** — §5 의 **사슬 문서** 를 `MRS` · `OCD` · `SyRS` · `SDD` · `Integration_Test` 로 고쳤고 **검토 대상 사슬 문서** · **표면 검토 대상** 을 더했다 — 정의의 정본은 체계 용어 요약표(`v8.264`)다. 경위: [chain_doc_scope 계획서](Works/chain_doc_scope/work_plan.md)<!--r500859983802-->

- **2026-10-27** — §1 에 **공개본** · **대응표** · **`history-map`**, §5 에 **검사망 밖** · **사슬 문서** · **신선도 기준선** 을 더했다(public_export Phase 5 답변 요약표 · 작업 원칙 WP-25).

- **2026-09-26 (6차)** — §2 에 **루트 표지**(root marker)를 더했다(profile_bootstrap Phase 13).

- **2026-09-26 (5차)** — §5 에 **번갈아 뒤집기**(flip-flop)를 더했다(doc_procedure Phase 217).

- **2026-10-04** — §1 에 **`skills:` 미리 주입** · **`omitClaudeMd`** · **문맥 격리** · **`doc-auditor`** 넷을 더했다(585차 · subagent 전환 조사).

- **2026-09-26 (4차)** — §1 에 **배포 대조** · **생성기 차례** 둘을 더했다(doc_procedure Phase 216).

- **2026-09-26 (3차)** — §4 에 **내 것**(STALE)을 더했다.

- **2026-09-26 (2차)** — §4 에 **접힌다** · **보충 항목** 둘을 더했다(`Q-280`).

- **2026-09-26** — §4 에 **직접 커밋**을 더했다 · §1 **junction** 에 macOS·Linux 의 symbolic link 를 적었다(STALE 쓸이 2회차).

- **2026-09-16** — `subagent`·`spawn`·`DO-NOT-EDIT 헤더`·`feature flag` 넷을 더했다(`Q-12` 착수).
  **정의를 지어내지 않았다** — 공식 문서와 이 저장소의 실측이 이미 말한 것만 옮겼다.

- **2026-07-30 (3차)** — 개명 이행으로 §1 에 **`directives 자산`** 을 추가했다.
  **옛 «memory 자산» 항목은 지우지 않았다** — 이 문서는 **누적형**이라 기존 항목이 불변이다([체계 §6.2]<!--r311804512308-->).
  대신 새 항목에 *"위 «memory 자산» 의 개명 결과"* 를 명시해 둘을 잇는다.
  옛 이름으로 찾는 사람이 여전히 있으므로 **두 항목이 함께 있는 것이 맞다.**

- **2026-07-30 (2차)** — `memory` 용어를 **두 항목으로 갈라 등재**했다.
  §1 에 **memory 자산**(사람이 쓰는 지침 · manifest 자산), §2 에 **자동 메모리**(AI 가 쓰는 파일 기억).
  서로를 *"다른 것"* 으로 교차 표시했다 — 한쪽만 보면 다시 혼동한다.
  근거: [ADR-0002](Decisions/0002_memory_asset_rename.md)<!--r783790280724-->. 개명(`directives`)이 결정됐으나 **이행 전**이라
  현재 이름으로 등재하고 개명 예정을 함께 적었다.

- **2026-07-30 (2차)** — §3 에 **규약 3층**·**간접층** 2건을 등재하고 **출처 3건을 정정**했다(`profile_layer_upstream`).
  **「플레이스홀더」의 출처가 틀린 요구를 가리키고 있었다** — [SR-24]<!--r817421952459-->(MCP 장치 종속 값 **경계**)로 적혀 있었으나
  그것은 *"하지 않는 것"* 이고 플레이스홀더는 *"해야 하는 것"* 이다. 같은 날 신설한 **SR-14**[SR-14]<!--r561515173240--> 로 옮겼다.
  「적용기 vs 배포기」의 출처도 **박제 문서(walkthrough) → 갱신형 정본(`SyRS`·설계 §13)** 으로 올렸다 —
  박제를 출처로 두면 구조가 바뀌어도 그 링크는 **그때의 사실에 머문다.**
  「memory 자산」의 *"개명이 결정됐다"* 는 **이행이 끝났으므로** *"이행 완료"* 로 고쳤다([WP-21]<!--r476959438020-->).

- **2026-07-30** — §2 에 **2단 로딩** 1건을 등재했다.
  같은 세션에 나온 **정정 배너·짝 문서·구역(zone)·수명주기 유도**는 **여기 넣지 않았다** —
  머리글 표의 범위 규칙대로 **체계 일반 용어는 체계 문서 용어표가 정본**이다(SSOT).
  2단 로딩만 받은 이유는 그것이 **Claude Code 라는 외부 도구의 동작**이어서
  §2「다중 CLI 운용」의 «라이브 로딩» 과 같은 부류이기 때문이다.

- **2026-07-29** — 최초 작성. 문서 체계 v7.9 마이그레이션에서 신설했다.
  **정의를 지어내지 않았다** — 각 문서에서 이미 설명된 것만 옮기고, 출처를 「처음 등장」에 링크했다.
  체계 일반 용어(SSOT·박제·드리프트 등)는 **여기 두지 않는다** — 체계 문서가 정본이다(SSOT).

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

> 이 문서 자체가 용어집이므로 별도 요약표를 두지 않는다.
> 문서 체계 일반 용어는 [체계 용어표](documentation_system/README.md)<!--r788597774391-->가 정본이다.
