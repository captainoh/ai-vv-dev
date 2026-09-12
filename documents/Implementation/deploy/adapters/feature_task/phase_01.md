---
type: phase
updated: 2026-09-12
status: closed
tag: t635848204116
---

## Phase 01 — 자리를 열고 흩어진 이력을 모았다 🟢 (2026-09-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | 이 Feature 신설 — 코드는 **안 고쳤다** |
| **계기** | [`adapters_feature`](../../../../Works/adapters_feature/work_plan.md)<!--r406205385848--> · `Q-32` |
| **상위** | [SDD_deploy](../../../../SDD/010_SDD_deploy.md)<!--r993724034032--> §4(`DD-TM-03`) 이행 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 · **되고 있음**은 🟢

---

## 1. 지난 이력 — 이 폴더가 바뀐 전수

`git log --format='%ad | %h | %s' --date=short -- adapters` 로 뽑았다(2026-09-12 스냅샷).

| 날짜 | 무엇 |
|---|---|
| 2026-09-11 | 생성된 Antigravity `hooks.json` 이 **실제로 로드되게** 고쳤다 |
| 2026-09-11 | `hooks.json` 을 **Antigravity 방언**으로 — 어댑터 신설 |
| 2026-09-11 | `hooks.json` 을 **Codex 방언**으로 — 어댑터 신설 |
| 2026-09-09 | PowerShell 쓰기를 `Write-TextExact` 로 모았다 |
| 2026-07-30 · 07-29 | 문서 구조 이행에 딸려 움직였다 |
| 2026-06-13 | `Ver 0.1` · `Ver 0.2` — 최초 |

## 2. 🔴 자리가 없어 «남의 집에» 얹혔다

| 무엇 | 어디에 기록됐나 | 맞나 |
|---|---|---|
| `agent_md_to_codex_toml/handler.ps1` | `Deploy/asset_sync` **Phase 05** | 🔴 **어긋난다** |
| `claude_hooks_to_antigravity`·`_to_codex` | `rule_monitoring/hooks` **Phase 88·89** | 맞다 |

**앞엣것이 어긋난다** — `asset_sync` 의 「대상」은 `install/install.ps1` ·
`install/sync_all.ps1` **둘**인데 그 Phase 의 「변경 대상」에 `adapters/…` 가 한 자리 섞였다.

🔴 **박제라 고치지 않는다** — 그때의 사실이다. 여기서 **가리키기만** 한다.

**뒤엣것은 어긋나지 않는다** — hook 을 방언으로 옮기는 일이라 그 Feature 의 삶에 속한다.
**전부 끌어오는 것이 아니라 «자리가 필요한 것만»** 가른다.

## 3. 검사가 이것을 못 잡는다

Phase 의 「변경 대상」은 **사람이 쓰는 자유 글**이고, 그것이 그 Feature 의 「대상」과
맞는지 **기계가 묻지 않는다.**

**없는 자리는 조용히 채워진다** — 그 조용함이 `Q-32` 가 한 달 넘게 안 열린 까닭이다.
