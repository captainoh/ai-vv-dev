---
type: phase
updated: 2026-09-11
status: closed
tag: t387912528136
---

## Phase 89 — Antigravity 에 감시를 얹는다 🟢 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/harness.py` · `hooks/agy_notice_drain.py`(신설) · `adapters/claude_hooks_to_antigravity/`(신설) · `manifest.yaml` · hook 껍데기 다섯 |
| **계기** | 조율형 [`antigravity_hook_port`](../../../../Works/antigravity_hook_port/work_plan.md)<!--r127865929220--> |
| **상위** | `SDD` §18.3.1(`DD-RM-47`) · §18.5.2 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

---

### 무엇을 했나

세 번째 harness 를 어댑터에 받았다. **판정 로직은 한 줄도 고치지 않았다** — §18.2 의 설계대로다.

| 층 | 무엇을 더했나 |
|---|---|
| 입력 | camelCase payload · `toolCall.args` 의 PascalCase 키 · snake_case 전사 |
| 출력 | 이벤트마다 다른 계약 — `{}` · `injectSteps` · `decision: continue` |
| 선언 | hook 이름이 최상위인 꼴로 변환 |

### 🔴 되먹임 자리가 «막혀» 설계를 하나 더 세웠다

**`PostToolUse` 에서 말하면 그 도구 호출이 실패한다.** 우리 `hook H2` 가 바로 거기서 발화한다.

그래서 **미룬다** — 그 자리에서는 모아 두고(`harness.defer`)
**같은 invocation 의 `PostInvocation`** 이 꺼내 말한다(`agy_notice_drain`).
두 이벤트가 잇따라 돌므로 **사람이 보기에 시점은 그대로다.**

### 🔴 껍데기 다섯을 «전부» 어댑터에 맞췄다

종전에는 `payload["transcript_path"]` 처럼 **날 것의 키**를 읽는 자리가 흩어져 있었다.
표기가 갈리는 harness 가 들어오면 그 자리마다 갈래가 생긴다 —
`harness.transcript_path()`·`project_root()`·`reentered()` 로 흡수했다.

**`check_answer.py` 도 받았다** — 그 자리는 stdout 에 유효 JSON 만 있어야 해서
사람용 출력을 stderr 로 돌렸다. 모델에 닿지 않는다는 `SDD` §3.2 의 성질은 그대로다.

### 함정 — PowerShell 변수는 대소문자를 안 가린다

```powershell
$GROUPED = @('PreToolUse','PostToolUse')
$grouped = $GROUPED -contains $target      # 🔴 «같은 변수» 다
```

배열이 boolean 으로 덮여 모든 판정이 거짓이 됐다.
결과물은 `matcher` 없는 `PostToolUse` 였는데 **그 harness 는 오류 없이 받고 아무것도 안 건다.**

**나머지 함정 셋과 경위는 [walkthrough §4](../../../../Works/antigravity_hook_port/walkthrough.md)<!--r880407384922--> 가 갖는다.**

시험 **29건** 추가.

## 변경이력

- **2026-09-11** — 최초 작성.
