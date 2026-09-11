---
type: sdd
updated: 2026-09-11
status: draft
tag: t522656490288
source: [hooks/hooks.json, hooks/session_close_notice.py, hooks/doc_check_notice.py]
---

# §18 — 감시를 여러 harness 로 넓힌다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [감시 층 설계](../020_SDD_rule_monitoring.md)<!--r141733652089--> — 어느 절이 어디 있는지는 그쪽이 갖는다 |
| **상위** | [`SyRS`](../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> [SR-112]<!--r619101777141--> |
| **ID 접두** | **`RM`** — 이 설계의 항목은 `DD-RM-NN` |
| **용어** | [용어 요약표](980_glossary.md)<!--r161695956710--> 가 정본이다 |
| **변경이력** | [`CHANGELOG.md`](CHANGELOG.md)<!--r720285140289--> — 이 파일은 갖지 않는다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 적는다

---

## 18.1 무엇이 같고 무엇이 다른가

**실측으로 얻은 표다**(2026-09-11 · [경위](../../Works/codex_hook_port/work_task.md)<!--r312617203084-->).
**Antigravity 칸은 공식 문서 기준이고 2026-09-11 까지 실측이 없다.**

| 축 | Claude | Codex | Antigravity |
|---|---|---|---|
| 선언 | plugin `hooks/hooks.json` | `~/.codex/hooks.json` — **plugin 번들은 회수됐다**(`0.154.0`) | `.agents/hooks.json` |
| 이벤트 이름 | `SessionStart`·`PostToolUse`·`Stop`·`SessionEnd` | **같다** | `PostToolUse`·`Stop` **만** 겹친다 |
| 호출 | 명령 문자열 | **직접 spawn — `cmd` 래핑이 필요하다** | 문서에 없다 |
| 되먹임 | **`exit 2` + stderr** | **stdout 에 유효 JSON** | JSON `injectSteps` |
| payload | snake_case | **거의 같다** + 넷 더 | camelCase — **겹치지 않는다** |
| 전사 | `{type, message}` | `{timestamp, ordinal, type, payload}` | 명세 없음 |

**가장 깊은 차이는 «되먹임» 이다** — 이벤트 이름이 아니다.
우리 `H3`·`H7` 이 **Claude 의 `exit 2` 관용에 기대어** 쓰였기 때문이다.

## 18.2 어댑터는 «셋» 으로 가른다 (DD-RM-41) [DD-RM-41]<!--t674983987327-->

**한 덩어리로 만들지 않는다.** 축이 셋이고 **변하는 속도가 다르다.**

| 층 | 무엇을 맡나 | 무엇에 매이나 |
|---|---|---|
| **선언** | 이벤트 이름과 명령 문자열 | harness 의 hook 규격 |
| **입력** | payload 를 한 모양으로 | harness 의 필드 이름 |
| **출력** | 되먹임을 그 harness 의 꼴로 | harness 의 되먹임 계약 |

**판정 로직은 이 셋 «밖» 에 남는다** — `scripts/` 는 2026-09-11 기준 이미 중립이다([체계 §1.2]<!--r786734686802--> 의 껍데기/알맹이와 같은 선).
**hook 껍데기는 얇게 유지한다.**

## 18.3 되먹임 사상 (DD-RM-42) [DD-RM-42]<!--t684526218737-->

| harness | 「모델에게 말한다」 | 「조용히 지나간다」 |
|---|---|---|
| Claude | `exit 2` + **stderr** | `exit 0` |
| **Codex** | stdout 에 **JSON** — 최소 `{}` | 같은 JSON. **`Stop` 은 JSON 이 «필수»** |
| Antigravity | `injectSteps` 에 `userMessage`·`ephemeralMessage` | `{}` |

**Codex 는 «말하지 않을 때도» JSON 을 내야 한다** — `{}` 를 안 내면
「invalid stop hook JSON output」으로 **실패한다**(실측).
**Claude 의 「아무것도 안 하면 조용하다」가 여기서는 성립하지 않는다.**

**그래서 출력층은 «둘» 을 구별해야 한다** — *「할 말이 없다」* 와 *「출력이 없다」* 는 다르다.

## 18.4 전사 어댑터 (DD-RM-43) [DD-RM-43]<!--t505484942006-->

**이 절의 대조는 전부 2026-09-11 실측이다** — 아래 표도 그 뒤 서술도 그날의 사실이다.

**payload 는 대부분 재사용되지만 «전사 포맷» 은 그렇지 않다.**

| 무엇 | Claude | Codex |
|---|---|---|
| 어시스턴트 턴 | `type: assistant` | `type: response_item` |
| 도구 호출 | `message.content[].type == "tool_use"` | `payload.type == "function_call"` |
| 도구 이름 | `Write`·`Edit`·`MultiEdit` | `exec_command` 등 |
| 인자 | `input` — 객체 | `arguments` — **JSON 문자열** |

**편집 판정 축이 다르다** — Claude 는 «편집 도구» 로 가르는데 **Codex 는 셸 명령에 편집이 섞인다.**
`edited_paths()` 는 **harness 별 갈래**를 갖고, 그 위에 기존 판정을 그대로 얹는다.

### 18.4.1 Codex 의 편집은 «셸» 이 아니라 `apply_patch` 다 (2026-09-11 표본)

**처음에는 못 채웠다** — 그때 가진 전사가 전부 읽기 전용 실행이라 편집 표본이 **0** 이었다.
도구 이름을 전수로 세니 `shell_command` 302 · `exec_command` 20 뿐이었다.

**쓰기 권한을 준 한 턴으로 표본을 만들어 풀었다.** 편집은 **다른 레코드**에 있었다.

```text
response_item · payload.type = "custom_tool_call" · name = "apply_patch"
  input = *** Begin Patch
          *** Update File: note.md
          *** Add File: hello.txt
          *** End Patch
```

| 무엇 | 값 |
|---|---|
| 레코드 | `custom_tool_call` — `function_call` 이 **아니다** |
| 이름 | `apply_patch` |
| 대상 | `input` 의 **`*** <Update\|Add\|Delete> File: <경로>`** 줄 |
| 경로 꼴 | **cwd 기준 상대경로** |
| 턴 경계 | `payload.type == "message"` · `role == "user"` |

**그래서 `exec_command` 는 안 본다** — 셸 인자에서 경로를 짐작하면 정밀도가 낮고,
틀린 판정은 *「관련 문서를 검토하라」* 를 **엉뚱한 자리에** 내보낸다.
**편집은 `apply_patch` 로 남으므로 짐작할 필요가 없다.**

**«상태» 를 함께 내는 설계는 그대로 둔다** — 갈래를 채웠어도
**아직 모르는 harness** 가 있고, 그때 「없다」와 「못 읽었다」는 여전히 갈려야 한다.


## 18.5 선언 배포와 «승인» (DD-RM-44) [DD-RM-44]<!--t836101048345-->

**`manifest.yaml` 에 hook 규칙을 연다** — 2026-09-11 기준 hook 규칙이 **아예 없다**.

| 무엇 | 규격 |
|---|---|
| 자리 | Codex 는 `~/.codex/hooks.json` — **plugin 번들은 회수됐다**(`0.154.0`) |
| 경로 | 배포기가 **절대경로를 박는다** — `${CLAUDE_PLUGIN_ROOT}` 의 짝이 없다 |
| 호출 꼴 | **`cmd.exe /c`** 로 감싼다. 경로에 공백이 있으면 `.bat` 로 |
| 승인 | 🔴 **`hooks.json` «내용» 이 바뀔 때마다 사람이 한 번 승인**한다 |

**승인 전까지 감시는 «조용히» 꺼져 있다** — 화면 밖에서는 안 보인다.
**[SR-45]<!--r779814695026-->(검토가 돌지 못한 편집은 그 사실이 남는다)와 같은 위험이다.**
**배포기는 갱신한 뒤 「승인이 필요하다」를 사람에게 알려야 한다.**

**스크립트 교체는 재승인이 필요 없다** — 해시가 선언만 덮는다(2026-09-11 실측).

## 18.6 쓰기 자리 (DD-RM-45) [DD-RM-45]<!--t291712787125-->

**hook 은 workspace «밖» 에도 쓴다** (2026-09-11 실측 · 이 절을 그날 정정했다).

| 언제 | 어디에 썼나 | 결과 |
|---|---|---|
| 14:09:51 `SessionStart` | `%TEMP%` — cwd(`ai_agent_skills`) **밖** | 🟢 **써졌다** |
| 같은 회차 | cwd 안 | 🟢 써졌다 |

**종전에 이 절은 «workspace 안만 쓸 수 있다» 고 적었다. 틀렸다.**
근거로 삼은 `sandbox_policy = WorkspaceWrite` 는 **모델 턴의 것**이었고,
**hook 이 그 샌드박스 안에서 도는지는 확인된 적이 없었다.** 실측이 그 반대를 보였다.

**그래서 `check_answer.py --log` 의 자리를 바꿀 «필요가 없다»** —
작업공간(git 밖)에 두는 종전 결정이 Codex 에서도 선다.

> **그 자리를 고른 근거는 그대로다** — 저장소 «안» 에 두면 AI 가 언제든 읽어
> *「모델에 닿지 않는다」* 가 헐거워지고 커밋 소음도 생긴다.

**남는 물음 하나 — 한 파일에 harness 가 섞인다.**
자리를 달리하는 대신 **레코드에 harness 를 적는다** — 조회할 자리가 하나로 남는다.
**자리를 나누면 사람이 «어디를 보나» 를 매번 물어야 한다.**

**못 쓰는 자리가 있는지는 2026-09-11 까지 모른다** — 잰 것은 `%TEMP%` 하나다.
**작업공간 경로로 배포하기 «전» 에 그 자리에서 한 번 재 본다.**


## 18.7 차례 — 무게가 큰 것부터 (DD-RM-46) [DD-RM-46]<!--t182485228233-->

| 차례 | 이벤트 | 왜 |
|:-:|---|---|
| 1 | **`PostToolUse`** | 문서 검사·신설 환기. **세 harness 에 다 있다** |
| 2 | **`Stop`** | 문서 검토·순서·이행 환기. **세 harness 에 다 있다** |
| 3 | `SessionStart` | 값어치가 낮다(2026-09-11 사용자 판정) |
| 4 | `SessionEnd` | **거의 안 쓰인다.** Antigravity 에는 **없다** |

**핵심 둘이 세 harness 에 다 있다** — 그래서 Antigravity 도 «구조가 달라 어렵다» 가 아니라
**«표기가 달라 어댑터가 필요하다»** 다.

## 18.8 여기서 정하지 않는 것

- **Antigravity 의 실측** — 2026-09-11 까지 없다. 이 표의 그 칸은 **공식 문서 기준**이다(`Q-245`).
- **어느 harness 를 채택하나** — 정본은 `manifest.yaml` 의 `clis:` 다.
- **`H5`(답변 검사기)를 옮기나** — §18.6 의 물음이 풀린 뒤에 정한다.

---

## 변경이력

**이 절의 이력은 [`CHANGELOG.md`](CHANGELOG.md)<!--r720285140289--> 가 갖는다** — `§18` 로 검색한다.
여기 다시 적으면 두 벌이 되어 갈라진다(작업 원칙 [WP-21]<!--r476959438020-->).

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| harness | AI 를 실행하는 껍데기 프로그램 |
| 어댑터 | harness 마다 다른 것을 **한 모양으로** 바꿔 주는 층 |
| 되먹임(feedback) | hook 의 출력이 **모델에게 닿는** 길 |
| 전사(transcript) | 대화 기록 파일. 무엇을 편집했는지 되짚는 근거 |
| 조용한 꺼짐 | 승인 전이라 감시가 **안 도는데 그 사실이 안 보이는** 상태 |
