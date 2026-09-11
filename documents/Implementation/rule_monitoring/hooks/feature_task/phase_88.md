---
type: phase
updated: 2026-09-11
status: closed
tag: t639090863733
---

## Phase 88 — 변환 handler 를 만들고 Codex 에 심는다 🟢 (2026-09-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `adapters/claude_hooks_to_codex/`(신설) · `manifest.yaml` · `hooks/harness.py` · `hooks/doc_check_notice.py` |
| **계기** | 조율형 [`codex_hook_port`](../../../../Works/codex_hook_port/work_plan.md)<!--r201212741867--> Phase 3 |
| **상위** | `SDD` §18.5.2·§18.5.3(`DD-RM-44`) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

---

### 선언은 «공통으로 못 쓴다»

두 harness 는 읽는 자리가 다르고 같은 내용을 넣을 수도 없다 — 네 축이 갈린다.
그래서 **하나의 원본 → harness 마다 생성물**로 간다. `agents/*.md` → `*.toml` 과 같은 꼴이다.

### 변환이 옮기는 것 넷

| 축 | SoT | 산출물 |
|---|---|---|
| 최상위 | `$comment` + `hooks` | **`description` + `hooks`** — `$comment` 는 파싱 오류다 |
| `matcher` | `Write\|Edit\|MultiEdit\|NotebookEdit` | **`apply_patch`** — 뜻으로 옮긴다 |
| 명령 | `python "${CLAUDE_PLUGIN_ROOT}/…"` | `cmd.exe /c` + 절대경로 · `commandWindows` |
| `${CLAUDE_PROJECT_DIR}` 인자 | `--root`·`--log` | **뺀다** — payload 의 `cwd` 가 대신한다 |

**심었다** — `~/.codex/hooks.json`(2,358 바이트 · 이벤트 넷) · `description` 에 `DO-NOT-EDIT`.

### 🔴 심고 나서 구멍 하나를 더 찾았다

`doc_check_notice` 의 `WATCHED_TOOLS` 가 **Claude 도구 이름 넷**이었다.
Codex 에는 그런 도구가 없어 **`PostToolUse` 가 조용히 침묵**했을 것이다.

**`matcher` 만 옮기는 것으로는 부족했다** — 스크립트 «안» 에도 같은 이름이 박혀 있었다.

`harness.tool_paths()` 를 세워 둘을 다 받게 했다.

| harness | 도구 | 경로가 어디 |
|---|---|---|
| Claude | `Write` 계열 | `tool_input.file_path` — 하나 |
| Codex | `apply_patch` | `tool_input.input` 의 patch 텍스트 — **여럿일 수 있다** |

**여럿이면 첫 것만 쓴다** — 그 아래가 «한 파일» 검사라서다. 나머지는 다음 편집에서 걸린다.

### 함정 하나 — PowerShell 의 `-replace`

경로를 박을 때 `-replace` 를 썼더니 **역슬래시가 정규식으로 해석돼 경로가 깨졌다**
(`<data>\\0\.main_workspace`). `.Replace()` 로 바꿔 고쳤다.
**치환값에 경로가 들어가면 `-replace` 를 쓰지 않는다.**

시험 **24건**(전체 **1,503건 통과**).
