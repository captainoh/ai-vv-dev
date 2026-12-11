---
type: reference
updated: 2026-12-11
status: reviewed
tag: t423836016114
---

# 레퍼런스: Claude Code의 Agent / Skill / 설정 / System Prompt 파일 구조와 로드 방식

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-08-13 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

> **frontmatter 필드 노후 (2026-10-04)**
> 본문은 **그때의 사실이므로 고치지 않는다**([체계 §6.3]<!--r667619027834--> (b)). 아래 네 자리만 대조했다.
>
> | 본문의 표기 | 지금 | |
> |---|---|---|
> | [§2]<!--r867169029520--> (2) Agent 「포맷(실측)」 — `name`·`description`·`tools` | 셋은 그대로이고 **더 받는다** — `model`·`skills`(미리 주입)·`memory`·`omitClaudeMd`·`disallowedTools`·`maxTurns`·`isolation`·`effort` 등. plugin agent 는 `hooks`·`mcpServers`·`permissionMode` 를 무시한다 | 보충 |
> | [§2]<!--r867169029520--> (2) Agent 「버전 필드 없음」 | **그대로다** | 그대로 |
> | [§2]<!--r867169029520--> (1) Skill 「포맷(실측)」의 선택 필드 | **더 받는다** — `context: fork`·`agent`(subagent 로 실행) · `model` · `effort` · `disable-model-invocation` · `hooks` | 보충 |
> | [§4]<!--r457459932029--> 「Skill = 온디맨드 로드 · 사전 로드 X」 | 주 세션에서는 **그대로다.** subagent 가 `skills:` 에 적은 skill 만 시작할 때 본문이 주입된다 | 예외 하나 |
>
> **Command([§2]<!--r867169029520--> (3))와 디렉터리 맵([§1]<!--r216860693768-->)은 대조하지 않았다** — 이 배너는 그 자리를 판정하지 않는다.
> 근거: [subagent 전환 조사](../Analysis/subagent_conversion_fit.md)<!--r504954306016--> 의 「subagent 가 주는 것 · 못 주는 것」 — 공식 문서 sub-agents · skills (2026-10-04)

- **작성일**: 2026-06-13 / **갱신일**: 2026-10-04(노후 배너만 — 본문은 2026-08-13)
- **작성자**: Claude Code (Opus 5.5)
- **[갱신 2026-08-13]** [claude_structure §1]<!--r216860693768--> 의 「개인 `skills`·`output-styles` 폴더 없음」과
  [claude_structure §1]<!--r216860693768-->·[claude_structure §2]<!--r867169029520--> Settings 절의 「settings.json = theme」 기술을 실측으로 갱신.
  두 폴더는 **생겼고**(스킬 8종 · 출력 스타일 1개),
  settings.json 에 `model`·`permissions` 가 늘었다.
  **계기는 `/doctor` 진단이다** — 설정을 고친 뒤
  hook H3 이 관련 문서를 짚었고, 그 과정에서 드리프트가 드러났다.

- **[갱신 2026-06-22]** [claude_structure §1]<!--r216860693768-->·[claude_structure §2]<!--r867169029520--> (7) 의 "settings.json=theme만 / enabledPlugins None / `/plugin install`=clone" 베이스라인 기술을 현재 상태(ai-agent-skills(현 `ai-vv-dev`) 마켓플레이스 `source: directory` 등록·활성화, 라이브 로딩)로 갱신.
- **근거**: 이 장치(`C:\Users\<user>`) 디스크 실측 + Claude Code 표준 로드 규칙 + 인터넷 공식/문서([claude_structure §4]<!--r457459932029-->·[claude_structure §5]<!--r179262913446-->)
- **관련**: `antigravity_structure.md`, `codex_structure.md`, `../SDD/010_SDD_deploy.md`
- **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): ✅ · ❌ — 표 안의 **가부**(그런 파일이 있나)

> 아래는 실제 디스크로 확인한 사실과, 그에 대한 Claude Code의 표준 로드/적용 규칙이다.

---

## 1. 전체 디렉터리 맵 (실측) [claude_structure §1]<!--t216860693768-->

```
[사용자 레벨]  C:\Users\<user>\.claude\
├── settings.json            # 사용자 설정 (theme · model · permissions.defaultMode
│                            #   + extraKnownMarketplaces.ai-vv-dev[source:directory] — [갱신 08-13])
├── CLAUDE.md                # 사용자 전역 메모리 (1003B)
├── .credentials.json        # 인증 토큰 (민감)
├── plugins\
│   ├── known_marketplaces.json     # 등록된 마켓플레이스 목록
│   └── marketplaces\claude-plugins-official\   # clone된 마켓플레이스
│       ├── .claude-plugin\marketplace.json
│       └── plugins\<plugin>\
│           ├── .claude-plugin\plugin.json   # 패키지 메타(name/description[/version])
│           ├── agents\*.md                  # 서브에이전트
│           ├── skills\<name>\SKILL.md       # 스킬
│           └── commands\*.md                # 슬래시 커맨드
├── projects\ sessions\ history.jsonl ...    # 실행 상태(설정 아님)
├── skills\<name>\SKILL.md   # 개인 스킬 8종 (hyperframes 계열 7 + media-use) — [갱신 08-13]
├── output-styles\*.md       # 개인 출력 스타일 1개 (readable-explanatory) — [갱신 08-13]
└── (agents\ commands\ → 현재 없음: 그쪽 자산은 플러그인 경유)

[상위 전역]   C:\Users\<user>\.claude.json
└── projects, oauthAccount, enabledPlugins 등 런타임/계정 설정 (※ ai-vv-dev 활성화는 프로젝트 `.claude/settings.json`의 enabledPlugins=true — [갱신 06-22])

[프로젝트 레벨]  <project>\
├── CLAUDE.md                       # 프로젝트 메모리
└── .claude\settings.local.json     # 프로젝트 개인 설정(git 미공유)
```

**확인된 핵심 사실**
- **[갱신 2026-08-13]** 개인(user) 자산이 **갈렸다.**
  `skills\`(8종: hyperframes 계열 7 + media-use)와
  `output-styles\`(1개: readable-explanatory)는 **생겼다.**
  `agents\`·`commands\` 는 여전히 없어 그쪽은 플러그인 경유로만 존재한다.
  **출력 스타일은 이 문서가 「없다」고 적은 뒤에 생겼다** —
  `install/bootstrap_profile.ps1` 4단계가 배치한다.
  (베이스라인 2026-06-13/22 기술은 「넷 다 없음」이었다.)
- **[갱신 2026-06-22]** 이 문서 작성 시점(베이스라인)엔 `claude-plugins-official`만 등록·`enabledPlugins` None이었으나, 현재는 **`ai-agent-skills`(현 `ai-vv-dev`) 마켓플레이스(`source: directory`)가 등록·활성화**됨(`~/.claude/settings.json`의 `extraKnownMarketplaces` + 프로젝트 `.claude/settings.json`의 `enabledPlugins`). directory 소스라 repo 폴더를 **라이브 직독**하므로 편집/신규는 `/reload-plugins`(또는 새 세션)로 반영, 재설치 불필요([버전관리전략]<!--r442098046017--> · SDD rev.17).

---

## 2. 컴포넌트별 — 위치 · 포맷 · 찾는 법 · 적용 법 [claude_structure §2]<!--t867169029520-->

### (1) Skill (모델이 자율 호출)
| | 내용 |
|---|---|
| 위치 | 개인 `~/.claude/skills/<name>/SKILL.md` · 프로젝트 `.claude/skills/...` · 플러그인 `<plugin>/skills/<name>/SKILL.md` |
| 포맷(실측) | YAML frontmatter `name`, `description` (+선택 `version`, `allowed-tools`, `user-invocable`) + 마크다운 본문, 선택 `scripts/`·`references/` |
| 찾는 법 | 시작 시 위 경로 스캔. **frontmatter의 `name`+`description`만 항상 컨텍스트 로드**(본문 미로드) · 그 목록은 예산(문맥의 1% · `skillListingBudgetFraction`)이 넘치면 덜 불린 skill 부터 설명을 앞부분만 남기고 자른다(이름은 남는다 · 2026-12-11 공식 문서) — 우리 쪽 상한은 `검사 D73` |
| 적용 법 | Claude가 작업 맥락이 `description`과 맞으면 **자율적으로** 스킬을 열어 본문/스크립트 사용 (model-invoked) |

### (2) Agent / 서브에이전트 (Claude가 생성)
| | 내용 |
|---|---|
| 위치 | 개인 `~/.claude/agents/<name>.md` · 프로젝트 `.claude/agents/` · 플러그인 `<plugin>/agents/*.md` |
| 포맷(실측) | frontmatter `name`, `description`, `tools` + 본문(= 그 에이전트의 시스템 프롬프트/페르소나). **버전 필드 없음** |
| 찾는 법 | 경로 스캔 → 에이전트 레지스트리 등록 |
| 적용 법 | 메인 Claude가 위임 시 `description` 매칭으로 **별도 컨텍스트 spawn**, 본문을 시스템 프롬프트로 사용 |

### (3) Command (사용자가 호출)
| | 내용 |
|---|---|
| 위치 | 개인 `~/.claude/commands/<name>.md` · 프로젝트 `.claude/commands/` · 플러그인 `<plugin>/commands/*.md` |
| 포맷 | frontmatter(선택: `description`, `argument-hint`, `allowed-tools`) + 프롬프트 본문(`$ARGUMENTS`, `$1` 치환) |
| 찾는 법/적용 | 사용자가 `/<name>`(플러그인은 `/plugin:name`) 입력 시 본문을 프롬프트로 전개·실행 (user-invoked) |

### (4) Settings (동작 설정)
| | 내용 |
|---|---|
| 위치(우선순위 ↑→↓) | 1) 엔터프라이즈 정책 → 2) CLI 플래그 → 3) 프로젝트 `.claude/settings.local.json` → 4) 프로젝트 `.claude/settings.json` → 5) 사용자 `~/.claude/settings.json` |
| 내용(실측 키 — 2026-08-13) | user: `theme`·`model`·`permissions.defaultMode`·`extraKnownMarketplaces` / 프로젝트: `enabledPlugins` / local: `permissions.allow`·`outputStyle`. 그 밖에 `hooks`·`env`·`statusLine` 등이 가능 |
| 적용 | 병합되며 상위 우선순위가 덮어씀. **시스템 프롬프트는 여기 없음** |

### (5) CLAUDE.md (메모리 = 컨텍스트 주입)
| | 내용 |
|---|---|
| 계층(누적) | 엔터프라이즈 → 사용자 `~/.claude/CLAUDE.md` → 프로젝트 `./CLAUDE.md` → 하위 디렉터리 CLAUDE.md |
| 적용 | 세션 시작 시 **항상 컨텍스트 선두에 주입**. `@경로`로 import 가능 |

### (6) System Prompt
| 계층 | 파일? | 설명 |
|---|---|---|
| 코어 시스템 프롬프트 | ❌ 파일 아님 | Claude Code 내장(편집 불가) |
| Output Style | `~/.claude/output-styles/<name>.md` | `/output-style` 선택 시 **코어 시스템 프롬프트 일부 교체/수정** |
| Memory(CLAUDE.md) | ✅ (5) | 시스템 프롬프트는 아니나 동급 상시 주입 |
| `--append-system-prompt` | 플래그/SDK | 실행 시 시스템 프롬프트에 덧붙임 |

### (7) Plugin — (1)·(2)·(3) + hooks/MCP의 배포 단위
| | 내용 |
|---|---|
| 구조(실측) | `<plugin>/.claude-plugin/plugin.json` + 형제 `agents/` `skills/` `commands/`(+ `hooks/`, `.mcp.json`) |
| 마켓 등록 | `~/.claude/plugins/known_marketplaces.json`(실측: github `anthropics/claude-plugins-official`) |
| 버전 핀 | `marketplace.json`의 `source`에 git `ref`+`sha` |
| 찾는 법/적용 | `/plugin marketplace add` → 등록(원격 `github`/`url`=clone-스냅샷, **로컬 `directory`=라이브 직독**), `/plugin install` → 활성화 시 그 plugin의 skills/agents/commands 일괄 등록. directory 소스는 이후 편집/신규가 `/reload-plugins`로 반영(재설치 불필요 — [갱신 2026-06-22]) |

---

## 3. "찾기 → 적용" 흐름 요약

```
[시작 시 스캔]
 settings  : 엔터프라이즈 > CLI > 프로젝트(local>shared) > 사용자  (병합, 상위 우선)
 memory    : 엔터프라이즈 + 사용자 CLAUDE.md + 프로젝트 CLAUDE.md  (누적, 항상 주입)
 skills    : 개인/프로젝트/활성플러그인의 SKILL.md → name+description만 로드
 agents    : 개인/프로젝트/활성플러그인의 agents/*.md → 레지스트리 등록
 commands  : 개인/프로젝트/활성플러그인의 commands/*.md → /이름 으로 노출
 output-style: 선택 스타일이 코어 시스템 프롬프트를 수정

[적용 시점]
 CLAUDE.md → 상시(모든 턴 선두) · Skill → 자율 발동(model) · Agent → 위임 spawn(Claude)
 Command → /이름(user) · Settings → 권한·훅·모델·env 상시
```

**우선순위 원칙**: 같은 종류가 여러 레벨에 있으면 일반적으로 **프로젝트 > 사용자 > 플러그인** 순(settings는 enterprise/CLI가 그 위).

---

## 4. 인터넷 자료 보강 (공식 문서 + 커뮤니티) [claude_structure §4]<!--t457459932029-->
- **Agent Skills 오픈 표준**: Claude 스킬은 *여러 AI 툴에 공통*인 Agent Skills 개방 표준을 따름 → Codex·Antigravity와 SKILL.md 호환의 근거.
- **Skill = 온디맨드 로드**: 스킬은 호출 시점에만 본문이 로드되며(사전 로드 X), frontmatter로 "사용자/Claude 중 누가 호출하는지" 제어. **이제 구 Command가 Skill에 통합**됨.
- **Subagent**: `.claude/agents/`(프로젝트) 또는 `~/.claude/agents/`(개인)의 **마크다운(frontmatter+시스템 지침)**. 메인 세션 컨텍스트를 보호하는 격리 워커.
- **에이전트 메모리**: 서브에이전트는 `.claude/agent-memory/`에 대화 간 지식을 누적(신규 개념).
- **7개 기능 범주**: CLAUDE.md / Skills(구 Commands 포함) / Subagents / **Agent Teams** / Plugins / Hooks / MCP Servers.
- 공식 문서: code.claude.com/docs.

> 디스크 실측([claude_structure §1]<!--r216860693768-->~3)과 모순 없음. 보강점: (1) Skill에 Command 통합, (2) Agent Teams 범주, (3) `.claude/agent-memory/` 누적 메모리, (4) Agent Skills가 *크로스 CLI 개방 표준*이라는 점(우리 통합 설계의 핵심 근거).

## 5. 출처 (인터넷) [claude_structure §5]<!--t179262913446-->
- Claude Code Docs — *Extend Claude with skills*: https://code.claude.com/docs/en/skills
- Claude API Docs — *Subagents in the SDK*: https://platform.claude.com/docs/en/agent-sdk/subagents
- alexop.dev — *Claude Code Customization: CLAUDE.md, Slash Commands, Skills, Subagents*: https://alexop.dev/posts/claude-code-customization-guide-claudemd-skills-subagents/
- boringbot — *Skills, Subagents, Hooks, Plugins, Harnesses*: https://boringbot.substack.com/p/claude-code-skills-subagents-hooks
- Level Up Coding — *A Mental Model for Claude Code: Skills, Subagents, Plugins*: https://levelup.gitconnected.com/a-mental-model-for-claude-code-skills-subagents-and-plugins-3dea9924bf05

## 변경이력

- **2026-12-11** — «찾는 법» 행에 skill 목록 예산과 설명이 잘리는 차례(2026-12-11 공식 문서)를 더했다. 경위: 대기열 `Q-582`(Claude Opus 5.5).

- **2026-10-27 (2차)** — plugin 이름을 `ai-vv-dev` 로 바꿨다(public_release 결정 11 — 공개 저장소 이름에 맞춘다). 날짜 붙은 옛 기록 줄은 «(현 …)» 로 덧붙였다.

- **2026-10-27** — 본문의 개인 경로를 자리표(`<user>` · `<workspace>`)로 바꿨다 — 공개본 정리와 같은 꼴이라 공개본에서 내용이 그대로다(사용자 결정 «살아 있는 문서만»). 경위: [public_export Phase 3](../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-10-04** — 머리에 **frontmatter 필드 노후 배너**를 붙였다(585차 · subagent 전환 조사). 본문은 고치지 않았다.
  머리의 작성자를 최종 수정자(Claude Code Opus 5.5)로 바꿨다 — 원 작성자는 **Claude Code (Opus 5)** 다.

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
