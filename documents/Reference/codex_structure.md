---
type: reference
updated: 2026-11-17
status: reviewed
tag: t543143367129
---

# 레퍼런스: Codex(OpenAI CLI)의 Agent / Skill / 설정 / System Prompt 파일 구조와 로드 방식

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-13 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **근거**: 이 장치(`C:\Users\<user>`) 디스크 실측 + 인터넷 자료(하단 출처). 표기: **[실측]** / **[문서]**
- **관련**: `claude_structure.md`, `antigravity_structure.md`, `../SDD/010_SDD_deploy.md`
- **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): ✅ · ❌ — 표 안의 **가부**(그런 파일이 있나) · ★ **주목할 점**

---

## 0. 배경
- Codex CLI = OpenAI의 터미널 코딩 에이전트. 홈 디렉터리 `$CODEX_HOME`(기본 `~/.codex`).
- 1급 개념: **Agent Skills, 커스텀 Subagents, AGENTS.md(지침), config.toml(설정)**. (실측: 시스템 스킬에 `skill-creator`·`skill-installer`·`plugin-creator` 존재)

---

## 1. 전체 디렉터리 맵 (실측)

```
[홈/글로벌]  C:\Users\<user>\.codex\   ($CODEX_HOME)
├── config.toml          # [실측] 메인 설정(model, model_reasoning_effort, projects.trust_level, windows.sandbox ...)
├── skills\              # [실측] 스킬 루트
│   └── .system\         #   선설치 시스템 스킬: imagegen, openai-docs, plugin-creator, skill-creator, skill-installer
│       └── <skill>\SKILL.md (+ agents/openai.yaml, scripts/, references/)
├── agents\              # [문서] 커스텀 서브에이전트(TOML) — 이 장치엔 아직 없음
├── prompts\             # [문서] 커스텀 슬래시 프롬프트(*.md) — 이 장치엔 비어있음
├── AGENTS.md            # [문서] 글로벌 지침(모든 repo 상속) — 이 장치엔 아직 없음
├── auth.json            # 인증(민감)
├── memories\ memories_*.sqlite   # 메모리 저장
├── sessions\ history.jsonl  log\ tmp\  *.sqlite   # 런타임 상태
└── version.json  models_cache.json

[워크스페이스]  <project>\
├── AGENTS.md  (또는 AGENTS.override.md / TEAM_GUIDE.md / .agents.md — config.toml로 fallback 지정)
├── .codex\agents\*.toml          # [문서] 프로젝트 스코프 커스텀 에이전트
└── .agents\skills\<name>\SKILL.md # [문서] 프로젝트 스코프 스킬(.agents 규약, Antigravity와 공통)
```

**[실측] 핵심**
- 메인 설정은 **`~/.codex/config.toml`(TOML)** — Claude(JSON)·Antigravity(JSON)와 문법이 다름.
- 스킬은 `~/.codex/skills/<name>/`에 존재로 인식(`.system`이 선설치됨). `skill-installer`는 **다운로더**일 뿐.
- `agents/`·`prompts/`·`AGENTS.md`는 아직 미생성(개인 자산 없음).

---

## 2. 컴포넌트별 — 위치 · 포맷 · 찾는 법 · 적용 법

### (1) Skill (SKILL.md, 모델 자율 호출)
| | 내용 |
|---|---|
| 위치 | **[문서]** 개인 `~/.agents/skills/<name>/` · 프로젝트 `.agents/skills/`(CWD/상위/repo root 스캔) · **[실측]** `~/.codex/skills/<name>/`(skill-installer 기본 + `.system`) |
| 포맷 | **[문서/실측]** YAML frontmatter **`name`, `description`만**(skill-creator: "다른 필드 넣지 말 것"). **`version` 필드 없음.** UI 메타는 `agents/openai.yaml` |
| 찾는 법 | 위 경로 스캔, **심링크 폴더 지원**. "Codex가 변경을 자동 감지, 안 보이면 재시작" |
| 적용 법 | `description` 매칭 시 자율 발동(model-invoked) |
| 비활성 | `~/.codex/config.toml`에 `[[skills.config]] path=... enabled=false` |

### (2) Subagent (커스텀 에이전트) — ★Codex의 1급 개념
| | 내용 |
|---|---|
| 위치 | **[문서]** 개인 `~/.codex/agents/<name>.toml` · 프로젝트 `.codex/agents/<name>.toml` |
| 포맷 | **[문서]** **TOML, 1파일=1에이전트.** 필수: `name`, `description`, `developer_instructions`. 선택: `model`, `model_reasoning_effort`, `sandbox_mode`, `mcp_servers`, `skills.config`, `nickname_candidates` (+ config.toml 키 상속) |
| 찾는 법/적용 | TOML을 spawned 세션의 설정 레이어로 로드. 이름이 빌트인(`explorer` 등)과 겹치면 커스텀 우선 |

### (3) Settings
| | 내용 |
|---|---|
| 위치 | **[실측]** `~/.codex/config.toml`(TOML) |
| 내용(실측) | `model`, `model_reasoning_effort`, `[projects.'<path>'].trust_level`, `[windows].sandbox`, `[tui...]` 등 |

### (4) Memory / 지침 (= System Prompt에 가장 가까운 사용자 제어)
| | 내용 |
|---|---|
| 글로벌 | **[문서]** `~/.codex/AGENTS.md`(모든 repo 상속) |
| 프로젝트 | **[문서]** 루트 `AGENTS.md`. fallback 파일명(`AGENTS.override.md`/`AGENTS.md`/`TEAM_GUIDE.md`/`.agents.md`)을 config.toml로 지정, 디렉터리 순서대로 탐색 |

### (5) System Prompt
| 계층 | 파일? | 설명 |
|---|---|---|
| 코어 | ❌ | OpenAI 내장(편집 불가) |
| 사용자 제어 | ✅ | **AGENTS.md**(글로벌+프로젝트)가 사실상 시스템 지침. 별도 "시스템 프롬프트 교체" 파일은 미확인 |

### (6) Custom Prompts
| | 내용 |
|---|---|
| 위치 | **[문서]** `~/.codex/prompts/*.md` → `/이름`으로 호출(Claude command 유사). **[실측]** 현재 비어있음 |

### (7) Plugins
| | 내용 |
|---|---|
| 생성 | **[실측]** 시스템 스킬 `plugin-creator`가 `.codex-plugin/plugin.json` 스캐폴딩 + 개인 마켓플레이스 엔트리 지원 |

### (8) Hooks — **[실측 2026-09-11 · `0.154.0`]**

**이 항목은 종전에 «없었다».** 그 결손이 *「Codex 는 hook 이 없다」* 로 읽혀 이식 판단이 한 번 틀어졌다.

| | 내용 |
|---|---|
| 자리 | `~/.codex/hooks.json` · `<repo>/.codex/hooks.json` · `config.toml` 의 `[hooks]` |
| 최상위 | **`description` + `hooks` 만 받는다** — 다른 열쇠는 파싱 오류다 |
| 이벤트 | `SessionStart`·`PostToolUse`·`Stop`·`SessionEnd`·`PreToolUse`·`UserPromptSubmit`·`PermissionRequest`·`PreCompact`·`PostCompact`·`SubagentStart`·`SubagentStop`·`Interrupt` |
| stdin | `session_id`·`turn_id`·`transcript_path`·`cwd`·`hook_event_name`·`model`·`permission_mode`(+`source`·`stop_hook_active`·`last_assistant_message`) |
| 되먹임 | **stdout 에 유효 JSON** — `Stop` 은 **필수**다. 안 내면 「invalid stop hook JSON output」 |
| 호출 | **직접 spawn** — 인용이 든 명령은 실패했다. `cmd.exe /c` 로 감싸면 선다 |
| 시간 상한 | 핸들러의 `timeout` · **초** · 없으면 600초(`SessionEnd`·`Interrupt` 는 1초 · 3초까지) · 그 밖의 상한은 적혀 있지 않다 — **[문서 2026-11-17]** 공식 hook 문서 · 회차로 재지 않았다. 우리 변환기는 원본 값을 그대로 옮긴다(`Q-454`) |
| 신뢰 | **새·바뀐 선언은 TUI 에서 사람이 한 번 승인**한다. 해시는 «선언» 만 덮는다 |
| plugin 번들 | 🔴 **회수됐다** — `codex features list` 가 `plugin_hooks = removed` 라 한다 |
| 편집 기록 | 전사에 `custom_tool_call` · `name = apply_patch` 로 남는다(`function_call` 이 **아니다**) |

**공식 문서는 아직 plugin 번들과 PLUGIN_ROOT 환경변수를 적는다** — **실물이 이긴다.**
경위와 여섯 회차 실측: [`codex_hook_port`](../Works/codex_hook_port/work_task.md)<!--r312617203084-->

---

## 3. "찾기 → 적용" 흐름 요약
```
[로드]
 settings : ~/.codex/config.toml
 지침     : ~/.codex/AGENTS.md(글로벌) + 프로젝트 AGENTS.md(또는 fallback)  (상시)
 skills   : ~/.agents/skills | .agents/skills | ~/.codex/skills  (스캔, 심링크 OK, 재시작 반영)
 agents   : ~/.codex/agents/*.toml | .codex/agents/*.toml  (TOML)
 prompts  : ~/.codex/prompts/*.md → /이름
[적용]
 AGENTS.md → 상시 · Skill → 자율 발동 · Subagent → TOML 정의로 spawn · Prompt → /이름(user)
```

---

## 4. Claude / Antigravity 와의 핵심 차이
| 축 | Claude | Antigravity | **Codex** |
|---|---|---|---|
| 홈 | `~/.claude` | `~/.gemini` | `~/.codex` |
| 설정 문법 | JSON | JSON | **TOML** |
| Skill 포맷 | SKILL.md(+version,allowed-tools 가능) | SKILL.md | SKILL.md(**name/description만**) |
| Skill 경로 | `~/.claude/skills` 등 | 다중 | `~/.agents/skills`·`.agents/skills`·`~/.codex/skills` |
| Subagent | `agents/*.md`(정적) | 동적(정적 폐기) | **`~/.codex/agents/*.toml`(정적, 1급)** |
| 지침/메모리 | CLAUDE.md | GEMINI.md+AGENTS.md | **AGENTS.md** |
| Command/Prompt | `commands/*.md` | — | `prompts/*.md` |

> **공통 규약 발견**: `.agents/skills`(워크스페이스)·`~/.agents/skills`(개인)는 **Antigravity·Codex가 공유**하는 떠오르는 표준. 단일 경로로 두 CLI를 동시 커버할 잠재력.

---

## 5. 우리 `ai_agent_skills` 프로젝트에의 시사점
> **[실구동 검증 반영 2026-06-14]** 아래 3·4번이 검증으로 확정/정정됨(상세: [시험결과 2026-06-14 §0](../Integration_Test/results/2026-06-14.md)<!--r254561284371-->).
1. **[중요] Codex 에이전트 변환 정정**: Claude agent(md) → Codex **`~/.codex/agents/<name>.toml`**(name/description/developer_instructions). 기존 "agents→codex skill(yaml)" 매핑은 오류 → TOML 핸들러로 교체.
2. **Codex 스킬 junction 유효**: 공식 문서가 **심링크 지원**을 명시 → 우리 per-item junction 방식 정당.
3. **frontmatter version** — **[정정]**: 실구동서 Codex가 `version` 키를 **수용**(거부 없음) 확인 → **strip 불필요**, `skill_fm: passthrough` 유지. (엄격 거부가 나중에 확인되면 그때만 copy+strip fallback)
4. **`.agents/skills` 공통 경로** — **[기각]**: 실로드 검증 결과 **Codex만 스캔, Antigravity는 미스캔** → 단일 경로 통합 불가. 현 개별 경로(Codex junction + Antigravity copy@local-skills) 유지.

---

## 6. 출처 (인터넷)
- OpenAI Developers — *Agent Skills (Codex)*: https://developers.openai.com/codex/skills
- OpenAI Developers — *Subagents (Codex)*: https://developers.openai.com/codex/subagents
- OpenAI Developers — *Custom instructions with AGENTS.md*: https://developers.openai.com/codex/guides/agents-md
- OpenAI Developers — *Configuration Reference*: https://developers.openai.com/codex/config-reference
- OpenAI Developers — *Features – Codex CLI*: https://developers.openai.com/codex/cli/features
- Shipyard — *Codex CLI Cheatsheet*: https://shipyard.build/blog/codex-cli-cheat-sheet/
- feiskyer/codex-settings (GitHub): https://github.com/feiskyer/codex-settings

## 변경이력

- **2026-11-17** — «(8) Hooks» 표에 «시간 상한» 행 — 공식 hook 문서로 칸 · 단위 · 기본값 · 상한을 읽었다(Claude Opus 5.5). 경위: [rule_monitoring/hooks Phase 169](../Implementation/rule_monitoring/hooks/feature_task/phase_169.md)<!--r385540793385-->.

- **2026-10-27** — 본문의 개인 경로를 자리표(`<user>` · `<workspace>`)로 바꿨다 — 공개본 정리와 같은 꼴이라 공개본에서 내용이 그대로다(사용자 결정 «살아 있는 문서만»). 경위: [public_export Phase 3](../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
