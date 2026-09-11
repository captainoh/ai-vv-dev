---
type: phase
updated: 2026-09-11
status: closed
tag: t248189421857
---

## Phase 84 — harness 어댑터의 첫 조각 🟢 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `hooks/harness.py`(신설) · `tests/test_harness_adapter.py`(신설) |
| **계기** | 조율형 [`codex_hook_port`](../../../../Works/codex_hook_port/work_plan.md)<!--r201212741867--> Phase 2 |
| **상위** | `SDD` §18.2·§18.3·§18.4(`DD-RM-41`·`DD-RM-42`·`DD-RM-43`) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

---

### 무엇을 만들었나

`hooks/harness.py` — 셋만 맡는 얇은 층이다. **판정 로직은 들어오지 않는다.**

| 함수 | 무엇 |
|---|---|
| `which()` | 환경 → payload 전사 «자리» 순으로 harness 를 가른다 |
| `feedback()` | 되먹임을 그 harness 꼴로 내고 **종료코드를 돌려준다** |
| `silent()` | 할 말이 없을 때 — **Codex 에서는 그래도 `{}` 를 낸다** |
| `edits()` | 편집 경로와 **판정 상태**(`ok`·`unsupported`)를 함께 |

### 왜 «필드 이름» 으로 harness 를 안 가르나

**Codex 의 payload 필드가 Claude 와 거의 같다**(2026-09-11 실측).
`session_id`·`transcript_path`·`cwd`·`hook_event_name` 이 그대로다.
**그래서 이름이 아니라 «자리» 를 본다** — 전사 경로에 `.codex` 가 있나.

### 🔴 가장 중요한 시험 한 줄

```python
def test_codex_는_말하지_않을_때도_유효_json(capsys):
    H.silent(harness=H.CODEX)
    assert json.loads(capsys.readouterr().out) == {}
```

**Claude 의 「아무것도 안 하면 조용하다」가 Codex 에서는 «실패» 다.**
`{}` 를 안 내면 「invalid stop hook JSON output」이 된다(실측).
**이 한 줄이 이 모듈의 존재 이유다.**

### 계획대로 되지 않은 것

**전사 갈래를 못 채웠다** — Codex 전사에 **편집 도구가 하나도 없다**(`shell_command` 302 · `exec_command` 20).
편집이 셸 명령 «안» 에 섞여, 표본 없이 짐작하면 **틀린 환기**를 낸다.

🔴 **그래서 «상태» 를 함께 내게 설계했다** — 「없다」와 「못 읽었다」가 둘 다 빈 목록이면 조용히 틀린다.
경위와 채울 조건은 `SDD` §18.4.1 이 갖는다.

### 아직 «배선» 은 안 했다

기존 hook 들은 **그대로 둔다.** 이 층은 **자리만 섰고** 호출부 교체는 다음 Phase 다 —
돌고 있는 Claude 감시를 건드리지 않고 층을 먼저 세운 것이다.

**시험 1,495건 전부 통과**(2026-09-11).
