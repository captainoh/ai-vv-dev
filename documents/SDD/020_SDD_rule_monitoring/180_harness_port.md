---
type: sdd
updated: 2026-09-26
status: draft
tag: t522656490288
source:
  - hooks/hooks.json
  - hooks/session_close_notice.py
  - hooks/doc_check_notice.py
  - hooks/agy_notice_drain.py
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

## 18.1 무엇이 같고 무엇이 다른가 [SDD_RM §18.1]<!--t401307888084-->

**실측으로 얻은 표다**(2026-09-11 · [경위](../../Works/codex_hook_port/work_task.md)<!--r312617203084-->).
**세 칸이 다 실측이다** — Antigravity 칸도 2026-09-11 에 `agy 1.2.1` 로 쟀다(`Q-245`).

| 축 | Claude | Codex | Antigravity |
|---|---|---|---|
| 선언 | plugin `hooks/hooks.json` | `~/.codex/hooks.json` — **plugin 번들은 회수됐다**(`0.154.0`) | `~/.gemini/config/hooks.json` · 작업공간 `.agents/hooks.json` |
| 이벤트 이름 | `SessionStart`·`PostToolUse`·`Stop`·`SessionEnd` | **같다** | `PostToolUse`·`Stop` **만** 겹친다 — 그 밖에 `PreToolUse`·`PreInvocation`·`PostInvocation` |
| 호출 | 명령 문자열 | **직접 spawn — `cmd` 래핑이 필요하다** | harness 가 `cmd /c` 로 **감싸 준다**. 🔴 **인용하면 조용히 실패한다** |
| 되먹임 | **`exit 2` + stderr** | **stdout 에 유효 JSON** | **이벤트마다 다르다** — [DD-RM-42]<!--r684526218737--> |
| payload | snake_case | **거의 같다** + 넷 더 | camelCase — **겹치지 않는다** |
| 전사 | `{type, message}` | `{timestamp, ordinal, type, payload}` | `{step_index, type, source, tool_calls}` — 🔴 **snake_case 다**(payload 와 반대) |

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
| **Antigravity** | **자리마다 다르다** — 아래 [DD-RM-47]<!--r798789102530--> | `{}` |

**Codex 는 «말하지 않을 때도» JSON 을 내야 한다** — `{}` 를 안 내면
「invalid stop hook JSON output」으로 **실패한다**(실측).
**Claude 의 「아무것도 안 하면 조용하다」가 여기서는 성립하지 않는다.**

**그래서 출력층은 «둘» 을 구별해야 한다** — *「할 말이 없다」* 와 *「출력이 없다」* 는 다르다.

### 18.3.1 Antigravity 는 «말할 수 있는 자리» 가 정해져 있다 (DD-RM-47) [DD-RM-47]<!--t798789102530-->

**이벤트마다 출력 계약이 다르고, 어기면 조용히 깨진다.** 전부 2026-09-11 실측이다.

| 이벤트 | 출력 | 어기면 |
|---|---|---|
| `PostToolUse` | **`{}` 만** | 🔴 **그 도구 호출이 실패한다** — 모델이 파일을 못 읽는다 |
| `PreInvocation`·`PostInvocation` | `injectSteps` | — |
| `Stop` | `decision: "continue"` + `reason` | 다른 값이면 그냥 멈춘다 |

**그래서 `hook H2` 는 «미룬다»** — 편집 직후에 말할 수 없으므로 그 자리에서는 모아 두고
**같은 invocation 의 `PostInvocation`** 이 꺼내 말한다(`harness.defer` → `agy_notice_drain`).
**사람이 보기에 시점은 그대로다** — 그 둘은 같은 invocation 안에서 잇따라 돈다.

**재발화 방어는 `executionNum` 이다** — `stop_hook_active` 의 짝이다.
`decision: "continue"` 로 되돌린 뒤의 `Stop` 은 `1` 로 온다(0 → 1 실측).

### 18.3.2 «조용한 실패» 셋 — 이 harness 가 가장 위험한 자리 [조용한실패셋]<!--t560182962547-->

**셋 다 오류를 내지 않는다.** 로그도 남지 않는다 — 그래서 실물로 재기 전에는 안 보인다.

| 무엇 | 무슨 일이 나나 |
|---|---|
| 최상위에 **hook 이름이 아닌 키**(설명용 문자열 따위) | **파일 전체가 파싱에 실패**해 «남의 hook 까지» 전부 죽는다 |
| 명령 경로를 **따옴표로 감쌈** | 그 hook 만 발화하지 않는다 |
| `matcher` 에 **다른 harness 의 도구 이름** | 아무것도 안 걸린다 |

**첫째가 가장 넓다** — 우리 산출물 하나가 그 사용자의 **모든** hook 을 끈다.
그래서 DO-NOT-EDIT 표시를 **비활성 hook 의 «이름»** 으로 둔다(값이 유효한 hook 명세다).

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

### 18.4.1 Codex 의 편집은 «셸» 이 아니라 `apply_patch` 다 (2026-09-11 표본) [SDD_RM §18.4.1]<!--t309114811332-->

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
| **`${CLAUDE_PROJECT_DIR}`** | 🔴 **박을 수 없다** — 배포 시점에 어느 저장소에서 돌지 모른다 |
| 호출 꼴 | **`commandWindows` 만 `cmd.exe /c`** 로 감싼다. 경로에 공백이 있으면 `.bat` 로. **`command` 는 감싸지 않은 POSIX 꼴**이다(2026-09-18) |
| 승인 | 🔴 **`hooks.json` «내용» 이 바뀔 때마다 사람이 한 번 승인**한다 |

**승인 전까지 감시는 «조용히» 꺼져 있다** — 화면 밖에서는 안 보인다.
**[SR-45]<!--r779814695026-->(검토가 돌지 못한 편집은 그 사실이 남는다)와 같은 위험이다.**
**배포기는 갱신한 뒤 「승인이 필요하다」를 사람에게 알려야 한다.**

**스크립트 교체는 재승인이 필요 없다** — 해시가 선언만 덮는다(2026-09-11 실측).

### 18.5.1 harness 변수에 «기대지 않는다» (2026-09-11)

`${CLAUDE_PROJECT_DIR}` 은 **Codex 에 짝이 없고 배포 시점에 값도 모른다** —
한 Codex 설치가 여러 저장소를 넘나든다.

**그래서 변수를 찾지 않고 «받는다»** — payload 가 `cwd` 를 준다(2026-09-11 실측 · 두 harness 모두).

| 무엇 | 종전 | 이 절이 정하는 것 |
|---|---|---|
| `--root` | `${CLAUDE_PROJECT_DIR}` | **안 주면 payload 의 `cwd`** |
| `--log` | `${CLAUDE_PROJECT_DIR}/../…` | **안 주면 `cwd` 의 부모** |

**Claude 쪽도 나아진다** — 종전 주석이 *「hook 의 cwd 는 보장되지 않는다」* 를 걱정했는데,
**payload 의 `cwd` 는 harness 가 «말해 주는» 값**이라 그 걱정이 사라진다.

**남는 변수는 `${CLAUDE_PLUGIN_ROOT}` 하나뿐이고, 그것은 배포기가 박는다.**

### 18.5.2 선언은 «공통으로 못 쓴다» — 하나의 원본, harness 마다 생성물 (2026-09-11) [SDD_RM §18.5.2]<!--t109758860175-->

두 harness 가 **읽는 자리가 다르고**, 같은 내용을 넣을 수도 없다.

| 축 | Claude | Codex | 같이 쓰나 |
|---|---|---|:--:|
| 자리 | plugin 번들(저장소 안) | `~/.codex/hooks.json`(전역) | ❌ |
| 최상위 | `$comment` + `hooks` | **`description` + `hooks` 만** | ❌ |
| `matcher` | `Write\|Edit\|MultiEdit` | 도구가 **`shell_command`·`apply_patch`** | ❌ |
| 명령 | `python "${CLAUDE_PLUGIN_ROOT}/…"` | 절대경로 — `command` 는 그대로 · `commandWindows` 만 `cmd.exe /c` | ❌ |

**명령 꼴이 플랫폼으로 갈린다**(2026-09-18) — 종전에는 `command` 도 `cmd.exe /c` 로 감싸
**macOS·Linux 에서 hook 이 «조용히» 전부 죽었다**(`cmd.exe` 를 못 찾는다). Codex 가 플랫폼에 맞는 칸을 고른다.

**최상위는 실측이다** — Codex 가 *「unknown field … expected `description` or `hooks`」* 로 거부했다.
**우리 파일의 `$comment` 는 그대로 넣으면 파싱 오류다.**

**`matcher` 가 특히 «조용히» 틀린다** — `Write|Edit|MultiEdit` 는 Codex 에 그런 도구가 없어
**아무것도 안 걸리고 오류도 안 난다.** 영영 침묵한다. 그래서 변환이 **뜻으로** 옮긴다 —
「편집 직후」는 Codex 에서 **`apply_patch`** 다.

**그러므로 꼴은 이렇다.**

```text
hooks/hooks.json  (SoT · Claude 가 그대로 읽는다)
      └─ 변환 handler ─▶  ~/.codex/hooks.json  (생성물 · DO-NOT-EDIT)
```

**선례가 이미 있다** — `agents/*.md` → `~/.codex/agents/*.toml`.
`manifest.yaml` 이 `mode: transform` · `direction: one-way` · `warn_header` 로 그 계약을 박아 둔다.

### 18.5.3 Codex 의 선언은 «전역» 이다 (2026-09-11)

`~/.codex/hooks.json` 은 **그 기계의 모든 저장소**에 걸린다.
우리 감시는 **문서 체계를 채택한 저장소**에서만 뜻이 있다.

| 길 | 무엇 | 대가 |
|---|---|---|
| **전역 + 스스로 침묵**(택함) | `documents/` 가 없으면 hook 이 조용히 넘어간다 | 그 방어가 **`v8.208` 시점에 이미 서 있다**([SR-97]<!--r469274701523--> 계열) |
| 저장소마다 심기 | `<repo>/.codex/hooks.json` | 저장소마다 심어야 하고 **커밋 소음** |

**Claude 의 plugin 도 전역이다** — 같은 방어를 쓰므로 새 장치를 만들지 않는다.

### 18.5.4 동시에 쓸 때 (2026-09-11)

| 무엇 | 어떻게 되나 |
|---|---|
| 두 harness 의 hook | **각자 제 자리에서 각자 돈다** — 충돌하지 않는다 |
| 답변 로그 | **한 파일에 섞인다** — `harness` 필드가 가른다([SDD_RM §18.6.1]<!--r239110941611-->) |
| 판정 로직 | `scripts/` 하나를 공유한다 — 중복이 없다 |

## 18.6 쓰기 자리 (DD-RM-45) [DD-RM-45]<!--t291712787125-->

**hook 은 workspace «밖» 에도 쓴다** (2026-09-11 실측 · 이 절을 그날 두 번 고쳤다).

| 잰 자리 | cwd 와의 관계 | 결과 |
|---|---|---|
| `%TEMP%` | 아주 다른 뿌리 | 🟢 써졌다 |
| cwd 안 | 같다 | 🟢 써졌다 |
| **작업공간**(cwd 의 부모 · git 밖) | 한 단 위 | 🟢 **써졌다** — `SessionStart`·`Stop` 둘 다 |

**종전에 이 절은 «workspace 안만 쓸 수 있다» 고 적었다. 틀렸다.**
근거로 삼은 `sandbox_policy = WorkspaceWrite` 는 **모델 턴의 것**이었고,
**hook 이 그 샌드박스 안에서 도는지는 확인된 적이 없었다.**

**그래서 `check_answer.py --log` 의 자리를 바꾸지 «않는다»** —
작업공간(git 밖)에 두는 종전 결정이 Codex 에서도 선다.

> **그 자리를 고른 근거는 그대로다** — 저장소 «안» 에 두면 AI 가 언제든 읽어
> *「모델에 닿지 않는다」* 가 헐거워지고 커밋 소음도 생긴다.

### 18.6.1 섞이는 것은 «필드» 로 가른다 (B′) [SDD_RM §18.6.1]<!--t239110941611-->

한 파일에 harness 가 섞인다. **자리를 나누는 대신 레코드에 `harness` 를 적는다.**

| 축 | 자리를 나눈다 | **필드로 가른다(택함)** |
|---|---|---|
| 조회할 곳 | **둘** — 사람이 매번 묻는다 | **하나** |
| 회전 | 파일마다 돌아 총량이 두 배 | 하나 |
| 배포 | `--log` 인자가 harness 마다 갈린다 | **같다** |
| 섞이지 않나 | 파일이 갈린다 | **거르면 갈린다** |

**나눠서 얻는 유일한 이득을 필드가 더 싸게 준다.**

**모르면 `unknown` 을 적는다** — 빈 값으로 두면 「안 적혔다」와 「모른다」가 같아진다.


## 18.7 차례 — 무게가 큰 것부터 (DD-RM-46) [DD-RM-46]<!--t182485228233-->

| 차례 | 이벤트 | 왜 |
|:-:|---|---|
| 1 | **`PostToolUse`** | 문서 검사·신설 환기. **세 harness 에 다 있다** |
| 2 | **`Stop`** | 문서 검토·순서·이행 환기. **세 harness 에 다 있다** |
| 3 | `SessionStart` | 값어치가 낮다(2026-09-11 사용자 판정). Antigravity 에서는 `PreInvocation` 첫 호출로 **근사했다** |
| 4 | `SessionEnd` | **거의 안 쓰인다.** Antigravity 에는 **없다** — `SyRS §4.1` 이 그 사실을 갖는다 |

**핵심 둘이 세 harness 에 다 있다** — 그래서 Antigravity 도 «구조가 달라 어렵다» 가 아니라
**«표기가 달라 어댑터가 필요하다»** 였다. **2026-09-11 에 실제로 그렇게 얹혔다.**

## 18.8 여기서 정하지 않는 것

- **어느 harness 를 채택하나** — 정본은 `manifest.yaml` 의 `clis:` 다.
- **`H5`(답변 검사기)를 옮기나** — [DD-RM-45]<!--r291712787125--> 의 물음이 풀린 뒤에 정한다.

---

## 변경이력

- **2026-09-11 (2차)** — Antigravity 를 **실측으로 채웠다**(`Q-245`).
  §18.3.1(`DD-RM-47` — 말할 수 있는 자리)와 §18.3.2(조용한 실패 셋)를 신설하고,
  §18.1 의 그 칸을 「공식 문서 기준」에서 **실측**으로 올렸다.
  🔴 **가장 비싼 발견은 「최상위 키 하나가 그 사용자의 모든 hook 을 끈다」** 는 것이다.
  경위: [`antigravity_hook_port`](../../Works/antigravity_hook_port/work_task.md)<!--r872630238862-->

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
