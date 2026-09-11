---
type: phase
updated: 2026-09-11
status: closed
tag: t127463061733
---

## Phase 86 — Codex 전사 갈래를 «표본으로» 채운다 🟢 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/harness.py` · `tests/test_harness_adapter.py` · `SDD` §18.4.1 |
| **계기** | 조율형 [`codex_hook_port`](../../../../Works/codex_hook_port/work_plan.md)<!--r201212741867--> Phase 2 |
| **상위** | `SDD` §18.4(`DD-RM-43`) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

---

### 막힌 것을 «표본» 으로 풀었다

Phase 84 에서 이 갈래를 **못 채웠다** — 가진 전사가 전부 읽기 전용이라 편집 표본이 0이었다.

**쓰기 권한을 준 한 턴을 scratchpad 에서 돌려 표본을 만들었다.**
파일 하나를 고치고 하나를 새로 만들게 했다.

### 편집은 «다른 레코드» 에 있었다

```text
response_item · payload.type = "custom_tool_call" · name = "apply_patch"
  input = *** Begin Patch / *** Update File: note.md / *** Add File: hello.txt / *** End Patch
```

🔴 **`function_call` 이 아니다.** Phase 84 에서 `function_call` 만 세어 «편집 도구가 없다» 로 본 것이
그 때문이다. **전수로 셌는데도 못 봤다** — 세는 축이 하나였다.

**교훈** — *「없다」* 를 말하기 전에 **다른 축으로도 한 번 센다.**

### 무엇을 구현했나

| 무엇 | 어떻게 |
|---|---|
| 대상 | `input` 의 `*** <Update\|Add\|Delete> File: <경로>` |
| 턴 경계 | `message` · `role == "user"` 에서 비운다 — Claude 갈래와 같은 뜻 |
| 셸 | **안 본다** — 짐작하면 엉뚱한 환기를 낸다 |

**실물 전사로 확인했다** — `['note.md', 'hello.txt']` · 상태 `ok`.

### 낡은 시험 하나를 걷었다

`test_codex_는_아직_못_읽는다고_알린다` 는 **그때의 한계를 박은 것**이라 지웠다.
**«모르는 harness» 갈래는 남겼다** — 그 구별은 여전히 필요하다.

시험 **17건**(전체 **1,500건 통과**).
