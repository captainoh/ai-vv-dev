---
type: analysis
updated: 2026-09-11
status: reviewed
tag: t468533849519
---

# 세 harness 의 hook 기전 — 공식 문서 사전조사 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | Claude·Codex·Antigravity 의 hook 이 **무엇을 주고 무엇이 다른가** |
| **왜** | 감시 요구([SR-31]<!--r987475076542--> 계열)가 Claude 하나에만 붙어 있어 **다른 둘에서 미충족인지조차 보이지 않는다** |
| **성격** | **박제** — 2026-09-11 의 공식 문서 기준이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |
| **한계** | 🔴 **문서 조사뿐이다 — 실측이 없다.** 무엇을 재야 하는지는 §5 가 갖는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 적는다

---

## 1. 무엇을 뒤집었나

이 조사 **전에** 이 저장소가 갖고 있던 사실은 둘 다 틀렸다.

| 종전 기록 | 실제 |
|---|---|
| `Reference/codex_structure.md` 에 **hook 항목 자체가 없다** | **있다.** 우리 구조와 거의 같다 |
| `Reference/antigravity_structure.md` — *「경로는 자료마다 불명확」* | **경로가 확정됐다.** 대신 **이벤트가 모자란다** |

**두 Reference 문서는 이 조사보다 낡았다** — 손댈 때 이 문서를 근거로 고친다([체계 §6.4]<!--r612884306329-->).

## 2. 세 harness 비교

| 축 | Claude | Codex | Antigravity |
|---|---|---|---|
| 선언 자리 | plugin `hooks/hooks.json` | `~/.codex/hooks.json` · `config.toml [hooks]` · **plugin `hooks/hooks.json`** | `.agents/hooks.json` · `~/.gemini/config/hooks.json` |
| 세션 시작 | `SessionStart`(startup·resume·clear) | `SessionStart` | **없다** |
| 세션 끝 | `SessionEnd` | `SessionEnd` | **없다** — `Stop` 뿐 |
| 도구 뒤 | `PostToolUse` | `PostToolUse` | `PostToolUse` |
| 턴 끝 | `Stop` | `Stop` | `Stop` |
| stdin 표기 | snake_case | **같다** | **camelCase — 다르다** |
| 도구 이름 | `tool_name` · `tool_input` | 같다 | `toolCall.name` · `toolCall.args` |
| 전사 경로 | `transcript_path` | `transcript_path`(nullable) | `transcriptPath` |
| 되먹임 | `exit 2` + stderr | `exit 2` + stderr · `additionalContext` | JSON `injectSteps` |
| plugin 루트 | `${CLAUDE_PLUGIN_ROOT}` | **`PLUGIN_ROOT` 환경변수** | 문서에 없다 |

## 3. Codex — 포팅 비용이 작다

- **우리가 쓰는 이벤트 넷을 전부 갖는다** — `SessionStart`·`PostToolUse`·`Stop`·`SessionEnd`.
  그 밖에 `UserPromptSubmit`·`PermissionRequest`·`PreCompact`·`SubagentStart/Stop`·`Interrupt` 가 더 있다.
- **plugin 이 hook 을 번들할 수 있고** 그 hook 은 `PLUGIN_ROOT`·`PLUGIN_DATA` 를 환경변수로 받는다.
  🔴 **[ADR-0036](../Decisions/0036_link_spec_repo_into_workspace.md)<!--r506130074308--> 이 보류한 안 B 의 자리다** — `${CLAUDE_PLUGIN_ROOT}` 의 **짝이 Codex 에는 있다**.
- **feature flag** — 지금은 `[features] hooks = true` 가 **기본 켜짐**이고 옛 `codex_hooks` 는 폐기된 별칭이다.
- **Windows** — 2026-04 에 껐다가 그 뒤 native Windows 로 돌아온 것으로 보이고, 공식 문서에 **`commandWindows`** 필드가 있다.
  🔴 **문서와 이슈가 시점마다 갈린다 — 이 기계에서 재야 확정된다.**
- `SessionEnd`·`Interrupt` 는 **1~3초 제한**이 있다.

## 4. Antigravity — 구조가 다르다

- **세션 경계 이벤트가 없다.** 이벤트는 `PreToolUse`·`PostToolUse`·`PreInvocation`·`PostInvocation`·`Stop` 다섯이다.
  🔴 **[SR-37]<!--r955597073367-->(세션 시작 절차)·[SR-38]<!--r901241810152-->(종료 시 handoff 판정)이 걸 자리가 없다.**
- **되먹임 방식이 다르다** — `exit 2`/stderr 가 아니라 **`injectSteps`** 로 대화에 끼워 넣는다.
  종류가 셋(`toolCall`·`userMessage`·`ephemeralMessage`)이라 우리 「알림형 / 되먹임형」 구분과 **대응이 어긋난다**.
- **stdin 이 camelCase 라 필드 이름이 하나도 안 겹친다** — `conversationId`·`workspacePaths`·`transcriptPath`·`modelName`.
- 🔴 **Gemini CLI 문서를 근거로 삼으면 틀린다** — 그쪽은 `SessionStart`(`startup|resume|clear`)까지 Claude 와 같은데
  **Antigravity 는 그것을 안 물려받았다**. 두 문서가 서로 다른 제품을 적고 있다.

## 5. 실측으로만 알 수 있는 것 — 넷

| # | 무엇 | 왜 문서로 안 되나 |
|:-:|---|---|
| 1 | 이 기계의 Codex 에서 hook 이 **도는가** | 문서와 이슈가 시점마다 갈린다 |
| 2 | Codex plugin 번들 hook 인식 · `PLUGIN_ROOT` 값 | 우리 배포 구조가 그것에 걸린다 |
| 3 | **전사 파일 실물** 둘의 레코드 모양 | 🔴 **세 문서 어디에도 명세가 없다** — 경로만 준다 |
| 4 | Antigravity `Stop` 으로 세션 경계를 근사할 수 있나 | 안 되면 그 CLI 에서 `boundary` 로 닫는다 |

**3번이 가장 깊다** — 우리 판정 함수(`edited_paths()`·`unfollowed_placement()`)가
Claude 전사 `.jsonl` 의 `type`·`message.content[].type == "tool_use"` 를 **직접 판다.**
이벤트 껍데기는 싸게 맞춰도 **그 안은 실물을 열기 전에 설계할 수 없다.**

## 6. 출처

| 무엇 | 어디 |
|---|---|
| Codex hooks | `https://developers.openai.com/codex/hooks` |
| Antigravity hooks | `https://antigravity.google/docs/hooks/` |
| Gemini CLI hooks reference | `https://geminicli.com/docs/hooks/reference/` |
| Codex Windows 이슈 | `https://github.com/openai/codex/issues/17478` |
| Gemini CLI → Antigravity 전환 | `https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/` |

**URL 을 링크로 걸지 않는다** — 밖 링크는 `검사 E3` 의 대상이 아니지만, 끊겨도 아무도 모른다.
그때의 조사임을 밝히는 것이 값이라 **날짜와 함께 평문으로** 둔다.

## 변경이력

- **2026-09-11** — 최초 작성. 공식 문서 조사로 Reference 문서 둘의 기록을 뒤집었다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| harness | AI 를 실행하는 껍데기 프로그램. Claude Code·Codex·Antigravity 가 각각 하나 |
| hook | 정해진 시점에 harness 가 **자동으로 부르는** 스크립트 |
| 전사(transcript) | 대화 기록 파일. 무엇을 편집했는지 되짚는 근거 |
| 되먹임형 | 출력이 **모델에게 닿는** hook |
| `injectSteps` | Antigravity 가 대화에 내용을 **끼워 넣는** 방식 |
| plugin 루트 변수 | 번들된 hook 이 **자기 설치 자리**를 아는 환경변수 |
