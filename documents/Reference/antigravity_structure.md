---
type: reference
updated: 2026-11-17
status: reviewed
tag: t314771297109
---

# 레퍼런스: Antigravity(CLI/IDE)의 Agent / Skill / 설정 / System Prompt 파일 구조와 로드 방식

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 어느 문서가 어디 있나 |
| **성격** | **박제** — 2026-06-13 의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

> ⚠ **지침 파일 적재는 2026-09-15 에 실측으로 다시 쟀다** — 아래 (4)와 3절의 «활성 `GEMINI.md` + 루트 `AGENTS.md` 상시 주입» 은
> 헤드리스 `agy 1.2.3` 에서 재현되지 않았다. 전역 `~/.gemini/GEMINI.md` 만 실렸다 → [실측](../Analysis/antigravity_context_files.md)<!--r183792140129-->
> 대화형에서는 작업공간 `GEMINI.md` 가 실리되 앞 24,000 바이트에서 잘린다 → [대화형 실측](../Analysis/antigravity_interactive_rules.md)<!--r172305371175-->
> **hook 이 그 harness 에서 침묵하는 자리는 2026-11-13 에 코드로 다시 쟀다** — 답변 측정이 세 자리에서 침묵하고 셸 명령 막기가 배포에서 빠진다 → [hook 정합](../Analysis/antigravity_hook_alignment_2026-11-13.md)<!--r508622456950-->

- **작성일**: 2026-06-13
- **작성자**: Claude Code (Opus 4.8)
- **근거**: 이 장치(`C:\Users\<user>`) 디스크 실측 + 인터넷 자료(하단 출처). 표기: **[실측]** = 디스크 확인, **[문서]** = 웹 출처
- **관련**: `claude_structure.md`(Claude 편), `../SDD/010_SDD_deploy.md`
- **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): ✅ · ❌ — 표 안의 **가부**(그런 파일이 있나) · ★ **주목할 점** · ⚠ **주의**

> ⚠️ Antigravity는 Gemini CLI의 후속(2025~2026, Go 기반)으로 **빠르게 변하는 중**이라 경로 규약이 자료마다 엇갈린다. 본 문서는 **디스크 실측을 1차 근거**로 하고, 문서 출처는 보조로 명시한다.

---

## 0. 배경 [문서]
- Antigravity CLI는 **Gemini CLI의 후속**. Go 기반, **비동기 백그라운드 워크플로**, 데스크톱 앱 Antigravity 2.0과 아키텍처 공유.
- Gemini CLI에서 계승: **Agent Skills, Hooks, Subagents, Extensions(=Antigravity plugins)**.
- 프로젝트 지침 규약이 `.gemini/` → **`.agents/` + 루트 `AGENTS.md`**로 이동.

---

## 1. 전체 디렉터리 맵 (실측)

```
[사용자/글로벌]  C:\Users\<user>\.gemini\
├── GEMINI.md                  # [실측] 글로벌 룰·지침 (5243B; 우리 `directives` merge 포함)
├── settings.json              # [실측] Gemini 일반 설정(ide, general, security.auth, ui.theme)
├── settings.json.orig
├── config\
│   ├── mcp_config.json        # [실측] MCP 서버 설정(공유)
│   └── plugins\               # [실측] Extensions(=plugins). 폴더 스캔으로 인식
│       ├── science\ firebase\ android-cli-plugin\ ...
│       └── local-skills\      # [실측] ★우리 배포 — plugin.json + skills/pilot-hello
├── antigravity-cli\           # [실측] ★Antigravity CLI 본체
│   ├── settings.json          #   colorScheme, enableTelemetry, permissions.allow, trustedWorkspaces
│   ├── keybindings.json
│   ├── brain\<uuid>\          #   ★Artifacts: work_plan.md / task.md / walkthrough.md
│   ├── conversations\ knowledge\ builtin\ implicit\(*.pb)
│   ├── cli.log  history.jsonl
│   └── (skills\ → 문서상 CLI 전용 스킬 경로지만 이 장치엔 미생성)
├── antigravity\               # [실측] Antigravity IDE/데스크톱 상태(brain, conversations, knowledge, *.pbtxt)
├── projects.json  state.json  trustedFolders.json  oauth_creds.json(민감)
└── (skills\ → 문서상 '모든 Antigravity 공용' 경로지만 이 장치엔 미생성)

[워크스페이스]  <project>\
├── AGENTS.md                  # [문서] 루트 프로젝트 지침(주); GEMINI.md 도 활성 디렉터리서 적용
└── .agents\skills\<name>\SKILL.md   # [문서] 워크스페이스 스킬(구 .gemini/skills 에서 이전)
```

**[실측] 핵심**
- `~/.gemini`가 Gemini CLI 레거시 + Antigravity 공용 루트. **CLI 본체는 `antigravity-cli/`**, IDE는 `antigravity/`.
- **Artifacts(`brain/<uuid>/work_plan·task·walkthrough.md`)** 가 Antigravity의 시그니처 산출물 — `documents/`의 register_antigravity_skill·slide_compilation 등이 동일 형식이었음.
- 우리 배포한 `config/plugins/local-skills/`(plugin.json + skills/pilot-hello)가 정상 안착됨 → **plugin(Extension) 경로는 유효**.
- 문서가 지목한 `~/.agents/skills`, `~/.gemini/skills`, `~/.gemini/antigravity-cli/skills`는 **이 장치엔 아직 없음**(개인 스킬 미생성).

---

## 2. 컴포넌트별 — 위치 · 포맷 · 찾는 법 · 적용 법

### (1) Skill (SKILL.md, 모델 자율 호출)
| | 내용 |
|---|---|
| 포맷 | **[실측]** YAML frontmatter `name`, `description` + 본문 (Claude와 동일 표준; 단 Antigravity는 추가 키 미사용) |
| 위치(자료별, 스코프) | **[문서]** (1) 공용: `~/.gemini/skills/<name>/SKILL.md` (Dazbo: 가장 보편) · (2) CLI 전용: `~/.gemini/antigravity-cli/skills/` · (3) 워크스페이스: `.agents/skills/<name>/` · (4) Extension 내부: `~/.gemini/config/plugins/<plugin>/skills/<name>/` **[실측: 우리 local-skills가 여기]** |
| 찾는 법 | 위 경로 스캔. **(주의)** 문서끼리 경로가 엇갈리고, 공식 문서가 지목한 `~/.gemini/antigravity/skills/`는 **실제로는 미인식**으로 보고됨(Dazbo) |
| 적용 법 | `description` 매칭 시 자율 발동(Claude의 skill과 동일 model-invoked 모델) |

### (2) Subagent
| | 내용 |
|---|---|
| 위치 | **[문서]** 레거시 Gemini CLI는 정적 `agents/` 디렉터리를 썼으나, **Antigravity에서는 서브에이전트를 동적으로 오케스트레이션 → 정적 디렉터리 사실상 폐기(obsolete)** |
| 적용 | 사용자가 파일로 정의하기보다 **에이전트가 런타임에 동적 생성/위임**. (Claude의 `agents/*.md` 같은 1:1 파일 모델과 다름 — 우리 설계가 "Antigravity는 개별 에이전트 개념 없음"으로 본 것과 일치) |

### (3) Settings
| | 내용 |
|---|---|
| 위치 | **[실측]** (1) Gemini 일반: `~/.gemini/settings.json` · (2) CLI 전용: `~/.gemini/antigravity-cli/settings.json` |
| 내용 | **[실측]** CLI settings: `colorScheme`, `enableTelemetry`, `permissions.allow`(예 `command(git diff)`), `trustedWorkspaces`. 일반 settings: `ide`, `general`(preferredEditor 등), `security.auth.selectedType`, `ui.theme` |

### (4) Memory / Rules (= System Prompt에 가장 가까운 사용자 제어)
| | 내용 |
|---|---|
| 글로벌 | **[실측/문서]** `~/.gemini/GEMINI.md` — 자동 consult·enforce |
| 디렉터리/프로젝트 | **[문서]** 활성 디렉터리의 `GEMINI.md` + **루트 `AGENTS.md`**(신 규약, 주 프로젝트 지침) |
| 주의 | **[문서]** Antigravity Global Rules와 Gemini CLI Global Context가 **둘 다 `~/.gemini/GEMINI.md`에 써서 충돌**하는 이슈 보고됨(GitHub #16058) → 우리 merge-block 마커 방식이 이 충돌 완화에 유리 |

### (5) System Prompt
| 계층 | 파일? | 설명 |
|---|---|---|
| 코어 | ❌ | 내장(`antigravity-cli/builtin`, `implicit/*.pb` = 내부 protobuf, 편집 불가) |
| 사용자 제어 | ✅ | **GEMINI.md + AGENTS.md 룰**이 사실상 시스템 지침 역할. Claude의 output-styles 같은 "시스템 프롬프트 교체" 파일은 미확인 |

### (6) Extensions / Plugins
| | 내용 |
|---|---|
| 위치 | **[실측]** `~/.gemini/config/plugins/<plugin>/` (+`plugin.json`, `skills/` 등) |
| 인식 | **[실측]** 중앙 레지스트리 없이 **폴더+plugin.json 스캔**(science 등) → 우리 `local-skills/plugin.json` 배치로 등록 |
| 버전 추적 | **[실측]** `plugin.json.version`(업스트림) ↔ **`installed_version.json`**(설치본)을 **분리 추적**해 업데이트를 감지한다. 개별 스킬 `SKILL.md` 는 `name`/`description` 만(버전 미사용) |

### (7) MCP
| | 내용 |
|---|---|
| 위치 | **[실측/문서]** `~/.gemini/config/mcp_config.json`(공유). CLI 별도 mcp 폴더 언급도 있음(`antigravity-cli/mcp`) |

### (8) Hooks
| | 내용 |
|---|---|
| 자리 | **[실측]** `~/.gemini/config/hooks.json`(전역) · `.agents/hooks.json`(작업공간) |
| 이벤트 | **[실측]** 다섯이 **전부 발화**했다 — `Pre/PostToolUse`·`Pre/PostInvocation`·`Stop` |
| 🔴 없는 것 | **`SessionStart`·`SessionEnd`** — 세션 «경계» 이벤트가 없다 |
| stdin | **[실측] camelCase** — `conversationId`·`workspacePaths`·`transcriptPath`·`modelName`·`toolCall.name`/`.args`. ★ **`args` 의 «키» 는 PascalCase 다**(`TargetFile`) · **[실측 2026-11-17 · `agy 1.5.10`]** `Stop` 에 **`cwd` 가 있다**(`1.2.1` 에는 없었다) — 그 밖에 `hookEventName`·`terminationReason`·`fullyIdle` (`Q-457`) |
| 되먹임 | **[실측] 이벤트마다 다르다** — `PostToolUse` 는 `{}` 만(말하면 도구가 깨진다) · `Pre/PostInvocation` 은 `injectSteps` · `Stop` 은 `decision: continue` + `reason` |
| Gemini CLI 와 | 🔴 **다르다.** 그쪽은 `SessionStart`(`startup\|resume\|clear`)까지 Claude 와 같다 — **그 문서를 근거로 삼으면 틀린다** |
| 선언 꼴 | **[실측]** 최상위 키가 **hook 이름**이다. 도구 이벤트만 `matcher` 묶음, 나머지는 평면 |
| 시간 상한 | 핸들러의 `timeout` · **초(정수)** · 없으면 30초 · 상한은 적혀 있지 않다 — **[문서 2026-11-17]** 공식 hook 문서. 문서는 그 칸을 `matcher` 묶음 안 핸들러에만 적지만 **[실측 2026-11-17 · `agy 1.5.10` · Windows · Mac] 평면 `Stop` 핸들러에서도 듣는다** — 120 은 70초 hook 을 끝까지 기다렸고 10 은 10초 남짓에 끊었다. 끊긴 뒤 python 은 Windows 에서 남아 끝까지 돌고(로그는 `exit status 1`) Mac 에서 함께 끝난다(`signal: killed`) (`Q-457`). 우리 변환기는 원본 값을 옮기고 없으면 60 을 둔다(`Q-454`) |
| 전사 | **[실측]** `brain/<uuid>/.system_generated/logs/transcript_full.jsonl` — **snake_case** |
| 편집 도구 | **[실측]** `replace_file_content`·`write_to_file`·`create_file` 계열 |
| ⚠ 함정 | 경로를 **따옴표로 감싸면 조용히 실패** · 최상위에 딴 키를 두면 **파일 전체가 죽는다** |
| 실측 | **2026-09-11 · `agy 1.2.1`** — 경위는 `Works/antigravity_hook_port/` · **2026-11-17 · `agy 1.5.10`**(시간 상한 · `cwd`) — 경위는 `Works/antigravity_hook_timeout_q457/` |

### (9) Artifacts (Antigravity 고유)
| | 내용 |
|---|---|
| 위치 | **[실측]** `~/.gemini/antigravity-cli/brain/<uuid>/{work_plan,task,walkthrough}.md` (+ `.metadata.json`) |
| 의미 | 비동기 워크플로의 계획·작업목록·결과 산출물. Claude엔 대응 개념 없음 |

---

## 3. "찾기 → 적용" 흐름 요약
```
[로드]
 settings : ~/.gemini/settings.json + antigravity-cli/settings.json
 rules    : ~/.gemini/GEMINI.md(글로벌) + 활성 GEMINI.md + 루트 AGENTS.md  (상시 주입)
 skills   : ~/.gemini/skills | antigravity-cli/skills | .agents/skills | plugins/<p>/skills  (스캔)
 plugins  : ~/.gemini/config/plugins/<p>/ 폴더 스캔(plugin.json)
 mcp      : ~/.gemini/config/mcp_config.json
[적용]
 GEMINI.md/AGENTS.md → 상시 지침 · Skill → 자율 발동 · Subagent → 런타임 동적 위임
 Artifacts → 워크플로 진행 중 brain/ 에 생성
```

---

## 4. Claude와의 핵심 차이
| 축 | Claude Code | Antigravity |
|---|---|---|
| 루트 | `~/.claude/` | `~/.gemini/`(+`antigravity-cli/`, `antigravity/`) |
| Skill | `~/.claude/skills` 등, SKILL.md | **다중 경로**(skills/·antigravity-cli/skills/·.agents/skills/·plugins/), SKILL.md(동일 표준) |
| Subagent | `agents/*.md` 정적 파일 | **동적 오케스트레이션**(정적 파일 폐기) |
| 메모리/룰 | `CLAUDE.md` | `GEMINI.md` + `AGENTS.md` |
| 시스템 프롬프트 커스터마이즈 | output-styles | GEMINI.md/AGENTS.md 룰(전용 교체 파일 미확인) |
| 고유 | (없음) | **Artifacts(brain/)**, 비동기 워크플로 |
| 플러그인 등록 | known_marketplaces.json + enable | 폴더+plugin.json 스캔 |

---

## 5. 우리 `ai_agent_skills` 프로젝트에의 시사점
> **[실구동 검증 반영 2026-06-14]** (상세: [시험결과 2026-06-14 §0](../Integration_Test/results/2026-06-14.md)<!--r254561284371-->)
> - **gemini 스킬은 `copy`(실폴더)로 배포해야 함**: Antigravity(Go) 스캐너가 **symlink/junction 디렉터리를 미추적** → junction이면 미인식. manifest `skills-gemini` 규칙을 `mode: copy`로 확정(즉시 반영 불가 → `install.ps1` 재배포 필요).
> - **`~/.agents/skills` 통합 기각**: `pilot-agent` 격리 검증서 **Antigravity 미스캔**(Codex만 스캔) → 단일 경로 통합 불가. `plugins/local-skills` 경로 유지.
1. **gemini 스킬 배포 경로**: `plugins/local-skills/skills/`(Extension 방식, 실로드 PASS) 확정. ~~`~/.gemini/skills` 공용 대안·`.agents/skills` 통합~~ → 위 검증으로 정리(local-skills 유지).
2. **Subagent**: Antigravity는 정적 에이전트 파일을 안 쓰므로, 우리 `agents/` 자산은 **Antigravity 대상에서 제외**가 맞음(설계와 일치).
3. **AGENTS.md**: Antigravity의 신 프로젝트 지침 규약 → 우리 memory merge 타깃에 **워크스페이스 `AGENTS.md`** 추가 고려(현재 codex만 AGENTS.md, 그러나 Antigravity도 사용).
4. **GEMINI.md 충돌(#16058)**: 우리 **merge-block 마커** 방식이 Gemini CLI/Antigravity 공존 충돌을 줄이는 데 유리.

---

## 6. 출처 (인터넷)
- Google Developers Blog — *Transitioning Gemini CLI to Antigravity CLI*: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- Dazbo (Darren Lester), Medium — *Configuring MCP Servers and Skills for Antigravity CLI and IDE*: https://medium.com/google-cloud/configuring-mcp-servers-and-skills-for-antigravity-cli-and-ide-a938c7eebb78
- Giovanni Galloro, Medium — *Migrating to Antigravity CLI*: https://medium.com/google-cloud/migrating-to-antigravity-cli-a841c6964f37
- Karl Weinmeister, Medium — *Skills Made Easy with Google Antigravity and Gemini CLI*: https://medium.com/google-cloud/skills-made-easy-with-google-antigravity-and-gemini-cli-5435139b0af8
- DEV Community — *Antigravity CLI: A Hands-On Guide*: https://dev.to/arindam_1729/antigravity-cli-a-hands-on-guide-to-googles-terminal-coding-agent-5bc7
- GitHub Issue #16058 — *GEMINI.md write conflict*: https://github.com/google-gemini/gemini-cli/issues/16058
- antigravity-awesome-skills — *gemini-cli-skills.md*: https://github.com/sickn33/antigravity-awesome-skills
- Google Antigravity 공식 문서: https://antigravity.google/docs/gcli-migration

## 변경이력

- **2026-11-17 (2차)** — «(8) Hooks» 표 «stdin» · «시간 상한» · «실측» 세 행 — 평면 `Stop` 에서도 `timeout` 이 듣고 `agy 1.5.10` payload 에 `cwd` 가 있음을 실측으로 적었다(Claude Opus 5.5). 경위: [Q-457 계획서](../Works/antigravity_hook_timeout_q457/work_plan.md)<!--r883892634305-->.

- **2026-11-17** — «(8) Hooks» 표에 «시간 상한» 행 — 공식 hook 문서로 칸 · 단위 · 기본값 · 상한을 읽었다(Claude Opus 5.5). 경위: [rule_monitoring/hooks Phase 169](../Implementation/rule_monitoring/hooks/feature_task/phase_169.md)<!--r385540793385-->.

- **2026-10-27** — 본문의 개인 경로를 자리표(`<user>` · `<workspace>`)로 바꿨다 — 공개본 정리와 같은 꼴이라 공개본에서 내용이 그대로다(사용자 결정 «살아 있는 문서만»). 경위: [public_export Phase 3](../Implementation/deploy/public_export/feature_task/phase_03.md)<!--r779866275977-->

- **2026-09-15** — 머리글 아래에 지침 파일 적재 실측을 가리키는 배너를 달았다. 본문은 박제라 고치지 않았다.

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
