---
type: phase
updated: 2026-09-26
status: closed
tag: t884075303778
---

## Phase 161 — Codex hook 선언의 명령 꼴을 플랫폼으로 가른다 (2026-09-18 변경 · 2026-09-26 기록)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `adapters/claude_hooks_to_codex/handler.ps1` 의 `Convert-Command` · 선언을 짓는 자리 · 그 폴더 `README.md` |
| **계기** | 커밋 `ac85e60d`(2026-09-18, 사용자) «update install for iOS» — macOS 장치에 적용 |
| **상위** | [DD-RM-44]<!--r836101048345--> 이행 — 설계는 `SDD_RM` §18.5 · §18.5.2 가 갖는다 |
| **짝 Phase** | [`deploy/asset_sync` Phase 07](../../../deploy/asset_sync/feature_task/phase_07.md)<!--r276698982779--> — 같은 커밋의 배포기 몫 |
| **기록 경위** | **뒤늦은 기록이다** — 변경 때 Phase 를 안 세웠다. STALE 쓸이 2회차([`stale_sweep_2026-09_r2`](../../../../Works/stale_sweep_2026-09_r2/work_plan.md)<!--r898439999085-->)가 근거 `adapters/` 의 diff 에서 찾았다 |

---

### 무엇이 바뀌었나 (2026-09-18 · `ac85e60d`)

- [x] `Convert-Command` 가 `cmd.exe /c` 를 **붙이지 않는다** — 절대경로를 박은 명령만 돌려준다.
- [x] 선언의 `command` 에는 그 **POSIX 꼴**을, `commandWindows` 에만 **`cmd.exe /c` 로 감싼 꼴**을 넣는다. Codex 가 플랫폼에 맞는 칸을 고른다.
- [x] 까닭 — 종전에는 두 칸이 다 `cmd.exe /c` 라 **macOS·Linux 에서 `cmd.exe` 를 못 찾아 hook 이 «조용히» 전부 죽었다**(그날 실측).

### 이 Phase 에서 함께 고친 것 (2026-09-26)

| 어디 | 무엇 |
|---|---|
| `SDD_RM` §18.5 「호출 꼴」 · §18.5.2 「명령」 행 | 옛 꼴(둘 다 `cmd.exe /c`)을 적고 있었다 — 플랫폼별로 고쳤다 |
| `handler.ps1` 머리 주석 「네 축」의 3) | 코드는 바뀌었는데 머리 주석이 옛 꼴로 남아 있었다 |
| `manifest.yaml` 의 `hooks-as-codex-json` 주석 | 같은 옛 꼴 |

**박제는 고치지 않았다** — [Phase 88](phase_88.md)<!--r639090863733--> 의 표와 `Works/codex_hook_port` 는 그때의 사실이다.

### 검증

- 이 기록 시점(2026-09-26)에는 **Windows 에서 코드 읽기와 구문 검사로만** 확인했다 — macOS 실행 결과는 그날 사용자 실측(커밋 주석)이 갖는다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**
