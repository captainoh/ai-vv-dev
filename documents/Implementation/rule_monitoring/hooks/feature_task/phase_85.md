---
type: phase
updated: 2026-09-11
status: closed
tag: t658374658769
---

## Phase 85 — 되먹임과 전사를 어댑터로 «배선» 한다 🟢 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/session_close_notice.py` · `hooks/harness.py` · `tests/test_harness_adapter.py` |
| **계기** | 조율형 [`codex_hook_port`](../../../../Works/codex_hook_port/work_plan.md)<!--r201212741867--> Phase 2 |
| **상위** | `SDD` §18.3·§18.4(`DD-RM-42`·`DD-RM-43`) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

---

### 무엇을 바꿨나

| 자리 | 종전 | 지금 |
|---|---|---|
| `mode_stop` 의 `say` | `print(..., file=sys.stderr)` — **바로 찍는다** | 줄을 **모은다** |
| 그 반환 | `return 2 if said else 0` | `harness.feedback(...)` · `harness.silent()` |
| `main` 의 전사 읽기 | `edited_paths(...)` 직접 | `harness.edits(...)` — **상태를 함께 받는다** |

**Claude 의 거동은 그대로다** — stderr 로 나가고 `exit 2` 다. **시험 1,496건 전부 통과.**

### 🔴 삼키지 않는다

```python
if state != harness.OK:
    return harness.feedback("[harness] 이 harness 의 전사를 아직 못 읽는다 — 문서 검토 환기가 꺼져 있다.", ...)
```

**「못 읽었다」를 「편집이 없었다」로 삼키면 그 harness 에서 감시가 «조용히» 꺼진다.**
[SR-45]<!--r779814695026-->(검토가 돌지 못한 편집은 그 사실이 남는다)가 막는 자리다.

### 계약 하나를 고쳤다 — `block` 의 축

종전 어댑터는 Codex 에서 `block` 이 참일 때만 말했다. **틀렸다.**
`block` 은 **Claude 의 «종료코드» 축**이고, Codex 는 종료코드로 막지 않는다.

**그래서 Codex 는 «할 말이 있으면» 낸다** — 위의 「꺼져 있다」 알림이 바로 그 자리다.
`block=False` 라고 삼켰다면 **꺼진 것을 알릴 길이 없었다.** 시험으로 박았다.

### 아직 «배포» 는 안 한다

`manifest.yaml` 에 hook 규칙을 **열지 않았다.**
지금 배포하면 Codex 에서 매 턴 「전사를 못 읽는다」가 뜬다 — **알림이지 감시가 아니다.**
**전사 갈래를 채운 뒤에 연다**(`SDD` §18.4.1 의 조건).
