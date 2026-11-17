# `claude_hooks_to_codex` — hook 선언 변환기

**`hooks/hooks.json`(SoT) → `~/.codex/hooks.json`(생성물).**

설계: `SDD` §18.5.2 — `documents/SDD/020_SDD_rule_monitoring/180_harness_port.md`

## 왜 변환인가

두 harness 는 **읽는 자리가 다르고 같은 내용을 넣을 수도 없다.** 네 축에서 갈린다 —
자리 · 최상위 열쇠 · `matcher` 의 도구 이름 · 명령 꼴.

**선례는 `agents/*.md` → `~/.codex/agents/*.toml` 이다.** 계약도 같다 —
결정적 변환 · 생성만 · `DO-NOT-EDIT` 표시 · 역방향 금지.

## 무엇을 바꾸나

| 축 | SoT(Claude) | 산출물(Codex) |
|---|---|---|
| 최상위 | `$comment` + `hooks` | **`description` + `hooks`** — `$comment` 는 파싱 오류다 |
| `matcher` | `Write\|Edit\|MultiEdit\|NotebookEdit` | **`apply_patch`** — 「편집 직후」를 뜻으로 옮긴다 |
| 명령 | `python "${CLAUDE_PLUGIN_ROOT}/…"` | **절대경로** — `command` 는 그대로, `commandWindows` 만 `cmd.exe /c` 로 감싼다 |
| `${CLAUDE_PROJECT_DIR}` 인자 | `--root`·`--log` 에 쓰인다 | **뺀다** — payload 의 `cwd` 가 대신한다(§18.5.1) |
| 시간 상한 `timeout` | 그 hook 줄에 있으면 초 | **그 값 그대로 옮긴다** — 없으면 칸을 만들지 않는다(Codex 기본 600초 · §18.5.2) |

## 🔴 손으로 고치지 않는다

산출물은 다음 배포에 덮인다. 고칠 곳은 **`hooks/hooks.json`** 이다.
