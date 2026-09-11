---
type: work_plan
updated: 2026-09-11
status: closed
tag: t127865929220
---

# 감시 hook 을 Antigravity 로 넓힌다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [SR-112]<!--r619101777141--> · `SDD` §18 의 [DD-RM-41]<!--r674983987327-->~[DD-RM-46]<!--r182485228233--> — **이행 작업**이다 |
| **대기열** | `Q-245` — 사용자 지시(2026-09-11) |
| **진척** | [work_task.md](work_task.md)<!--r872630238862--> · 결과는 [walkthrough](walkthrough.md)<!--r880407384922--> |
| **성격** | 종료된다 — hook 실물은 `rule_monitoring/hooks` Feature 가 맡는다([체계 §4.8.8]<!--r135776853986-->) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 가장 자주 틀리는 곳은 볼드로 적는다

---

## 1. 배경·목적

[SR-112]<!--r619101777141--> 는 *「감시는 채택한 harness 전부에서 돈다」* 를 말한다.
2026-09-11 에 Claude·Codex 둘이 섰고 **Antigravity 만 남았다**.

**설계는 이미 그 harness 를 받도록 서 있다** — `SDD` §18.2 가 어댑터를 셋으로 갈랐고,
그중 「입력」과 「출력」만 갈래를 더하면 된다. 판정 로직은 건드릴 것이 없다.

**막힌 것은 설계가 아니라 실측이다** — `Reference` 의 Antigravity hook 표는
**공식 문서 기준**이고 실물로 잰 적이 없다.

## 2. 범위

| 포함 | 제외 |
|------|------|
| hook 지원 여부의 **실측** | 새 감시 기능 |
| 입력·출력 어댑터 갈래 | 판정 로직 |
| 선언 변환 handler · 배포 규칙 | Gemini CLI — 별 제품이고 이벤트가 다르다 |
| `SDD`·`Reference`·`SyRS §4` 반영 | Claude·Codex 쪽 동작 변경 |

## 3. 착수 전에 잰 것 (2026-09-11)

`Q-245` 의 「먼저 할 것」이 *실측이 없다* 여서 계획 전에 넷을 확인했다.

| 잰 것 | 결과 |
|---|---|
| CLI 실물 | `agy.exe` **1.2.1** — `AppData\Local\agy\bin\` |
| 헤드리스 | `agy -p "…"` 있음 · `--output-format json` 도 있음 |
| hooks 표면 | **`agy --help` 에 hooks 서브명령이 없다** |
| 선언 자리 | `~/.gemini/config/hooks.json` 없음 · 작업공간 `.agents/` 없음 |

**이 넷이 단계의 모양을 바꿨다.** Codex 때는 `/hooks` 화면이 지원을 먼저 증명해 주었는데
여기는 그 증명이 없다. 그래서 0단계가 *「어떻게 도나」* 가 아니라 **「도나」** 를 먼저 묻는다.

## 4. 설계 판단 (착수 시점)

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 요구를 **신설하지 않는다** | 그 harness 용 요구를 만든다 | [SR-112]<!--r619101777141--> 가 이미 *「전부」* 를 말한다 — 신설은 넓히기다([체계 §4.3.1]<!--r153137256415-->) |
| 「못 한다」를 `SyRS §4` 에 | `boundary` 에 적는다 | 안 하기로 정한 것이 아니다(`OCD` §2 의 배정) |
| 실측을 **먼저** | 어댑터부터 짠다 | Codex 이식에서 뒤집힌 판정이 넷이었고 원인이 같았다 |

## 5. Phase

| # | 무엇 | 관문 |
|:-:|---|---|
| 0 | probe 로 **도나**·이벤트·payload·되먹임·전사를 잰다 | 로그에 실물이 찍힌다 |
| 1 | `hooks/harness.py` 에 갈래를 더한다 | 회귀 시험 통과 |
| 2 | 선언 변환 handler · `manifest.yaml` 규칙 | 생성물이 유효 JSON |
| 3 | 배포하고 실물로 확인 | 환기가 화면에 나타난다 |
| 4 | `SDD`·`Reference`·`SyRS §4`·`Guide` 반영 | `check_all` 통과 |

**0단계가 「안 돈다」로 나오면 1~3 을 접는다** — 그 판정도 산출물이다.
`SyRS §4` 에 「못 한다」를 남기고 4단계만 밟는다.

## 6. 영향 범위 (연관 코드)

| 대상 | 영향 | 조치 |
|------|------|------|
| `hooks/harness.py` | 갈래 추가 | Claude·Codex 동작 무영향을 시험으로 잠근다 |
| `manifest.yaml` | 규칙 1건 | **root 가 어긋난다** — 아래 |
| `adapters/` | handler 신설 | Codex 쪽과 같은 꼴 |

**`manifest.yaml` 의 `gemini.root` 는 `~/.gemini/config/plugins/local-skills` 인데
hook 선언 자리는 `~/.gemini/config/` 다** — root 를 나누거나 규칙에 상대 경로를 허용해야 한다.
2단계의 설계 판단 한 건이다.

## 7. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 기존 harness 무영향 | 회귀 시험 전량 통과 |
| V2 | 발화 | 문서를 고치고 턴을 닫으면 환기가 화면에 나타난다 |
| V3 | 되먹임 | 그 말이 모델에 닿는다 |

## 8. 되돌리기

전량 신설이므로 `~/.gemini` 쪽 생성물 삭제와 `harness.py` 갈래 제거로 원복한다.

## 9. Phase 0 실측 결과 (2026-09-11)

**hook 은 돈다.** 다섯 이벤트가 전부 발화했고 되먹임도 모델에 닿았다.
근거는 `agy 1.2.1` 바이너리가 품은 문서와 네 번의 probe 실행이다.

### 9.1 착수 전 판단이 하나 뒤집혔다

`agy --help` 에 hooks 명령이 없어 **지원이 의심스럽다**고 적었는데 **틀렸다.**
바이너리 안에 `/hooks` 명령도 hook 문서도 들어 있다 — **help 화면의 부재는 근거가 아니었다.**
Codex 때와 같은 형태의 오판이라 여기 남긴다.

### 9.2 선언 꼴 — 최상위 키가 «이벤트» 가 아니라 «hook 이름» 이다

이것 때문에 첫 시도가 **조용히 아무것도 안 했다**. 이름을 한 단 두는 것이 Claude·Codex 와 다르다.

```json
{
  "ai-agent-skills": {
    "PostToolUse": [ { "matcher": "*", "hooks": [ { "type": "command", "command": "...", "timeout": 20 } ] } ],
    "Stop":        [ { "type": "command", "command": "..." } ]
  }
}
```

| 축 | 값 |
|---|---|
| 도구 이벤트 | `PreToolUse`·`PostToolUse` — **`matcher` + `hooks` 묶음** |
| 나머지 셋 | `PreInvocation`·`PostInvocation`·`Stop` — **평면**(핸들러를 바로 나열) |
| 끄기 | hook 이름 밑에 `"enabled": false` |
| 합침 | 같은 이벤트의 여러 이름이 **차례로** 돈다 |

### 9.3 호출 — Codex 와 달리 harness 가 `cmd /c` 를 해 준다

| 축 | 값 |
|---|---|
| 실행 | Windows 는 `cmd /c`, Unix 는 `sh -c` — **우리가 감쌀 필요가 없다** |
| cwd | **`hooks.json` 이 있는 폴더**다 — 작업 폴더가 아니다 |
| `~` | 홈으로 펴 준다 |
| timeout | 기본 30초 |

### 9.4 payload — camelCase · 전사는 snake_case

**둘의 표기가 서로 다르다.** 한 어댑터 안에서 갈라야 한다.

| 무엇 | 값 |
|---|---|
| 공통 | `conversationId` · `workspacePaths` · `transcriptPath` · `modelName` · `artifactDirectoryPath` |
| 도구 | `toolCall.name` · `toolCall.args` · `stepIdx` — **args 키는 PascalCase**(`TargetFile`·`AbsolutePath`) |
| `Stop` | `terminationReason`(실측값 `NO_TOOL_CALL`) · `fullyIdle` · `executionNum` |
| 환경변수 | `ANTIGRAVITY_CONVERSATION_ID` — **harness 판정에 쓸 수 있다** |

**`workspacePaths` 가 비는 때가 있다** — `--add-dir` 없이 돌린 턴에서 `[]` 였다.
`cwd` 는 hooks.json 자리라 못 쓴다. **저장소 뿌리를 여기서만 얻으면 샌다.**

### 9.5 되먹임 — 이벤트마다 계약이 다르다

| 이벤트 | 출력 |
|---|---|
| `PreToolUse` | `decision`: `allow`·`deny`·`ask`·`force_ask` · `overwrite` 로 인자 바꾸기 |
| `PostToolUse` | 빈 객체 `{}` |
| `PreInvocation` | `injectSteps` — `ephemeralMessage`·`userMessage`·`toolCall` |
| `PostInvocation` | `injectSteps` + `terminationBehavior`(`force_continue`·`terminate`) |
| `Stop` | `decision: "continue"` 면 **멈춤을 막고** 루프를 다시 돈다 · `reason` 이 메시지로 들어간다 |

**`ephemeralMessage` 가 실제로 닿았다** — 표지를 심었더니 답 첫 줄에 그대로 나왔고
전사에도 `EPHEMERAL_MESSAGE` 로 남았다.

**`decision: allow` 가 headless 의 관문을 열지는 «못했다»** — `command` 권한은 그대로 거부됐다.

### 9.6 전사 — snake_case · 편집은 `tool_calls` 에 있다

- 자리: `~/.gemini/antigravity-cli/brain/<uuid>/.system_generated/logs/transcript_full.jsonl`
- 줄 키: `step_index` · `source` · `type` · `status` · `created_at` · `content` · `thinking` · `tool_calls`
- 편집: `tool_calls[].name` = `replace_file_content`, 경로는 `args.TargetFile`
- 사용자 턴 경계: `type: USER_INPUT` · `source: USER_EXPLICIT`

**편집 계열 도구 이름**(바이너리 실측): `replace_file_content` · `write_to_file` ·
`create_file` · `edit_notebook` · `delete_file`.

### 9.7 세션 경계 — 여전히 없다. 그러나 근사할 자리가 생겼다

`SessionStart`·`SessionEnd` 는 없다. 다만 **`PreInvocation` 의 `invocationNum == 0`** 이
그 대화의 첫 호출을 가리키므로 [SR-37]<!--r955597073367--> 을 **근사할 수 있다**(미검증 추정).
[SR-38]<!--r901241810152--> 은 여전히 걸 자리가 없다 — `Stop` 은 턴마다 돌지 세션 끝에 돌지 않는다.

### 9.8 남긴 증거

- 로그: `%TEMP%gy_hook_probe.log` (28줄)
- probe: 세션 scratchpad 의 `agy_probe/probe.py`
- **선언은 걷어냈다** — 자동 허가와 표지 주입이 남으면 실제 세션을 오염시킨다

## 변경이력

- **2026-09-11 (2차)** — 전 Phase 완료. 계획대로 되지 않은 것은 [walkthrough §4](walkthrough.md)<!--r880407384922--> 가 갖는다.

- **2026-09-11** — §9 신설. Phase 0 실측을 박았다.

- **2026-09-11** — 최초 작성. `Q-245` 착수.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| probe | 기전을 실물로 재기 위해 최소한으로 만든 시험 장치 |
| 헤드리스 | 대화 화면 없이 지시 하나만 주고 답을 받는 실행 방식 |
| 어댑터 | harness 마다 다른 표기를 한 모양으로 흡수하는 층 |
| 미작성 | 「안 하기로 정한 것」이 아니라 **「못 하는 것」** 을 남기는 `SyRS` 의 구역 |
