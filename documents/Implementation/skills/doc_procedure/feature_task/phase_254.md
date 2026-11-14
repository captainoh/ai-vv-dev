---
type: phase
updated: 2026-11-14
status: closed
tag: t617859748803
---

## Phase 254 — 조정 절차가 번호 장부를 안다 — 지시서 번호 칸 · 장부 스크립트 줄 · 교대 점검 · 작업자 쪽 들이기 · 작업 원칙 한 줄 (2026-11-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [253](phase_253.md)<!--r841606963457--> · 묶음 [`W20` 계획서](../../../../Works/number_ledger_w20/work_plan.md)<!--r273612796532--> 8 절 실행 차례 E |
| **대기열** | `Q-437` — 대기열을 거치지 않고 묶음 `W20` 이 열고 닫았다 |
| **이행** | skill 설계 [DD-SK-03]<!--r486446433449--> «번호» 칸 · [DD-SK-05]<!--r682768128807--> 번호 규범 · [DD-SK-08]<!--r908112173309--> 교대 |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` · `skills/doc-coordinate/references/handover.md` · `skills/doc-work/references/worker_side.md` · `profiles/workspace/CLAUDE.template.md`(작업 원칙 `WP-33`) |
| **상태** | 닫았다(2026-11-14) — 완료 713차 · 판 `v8.299` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261113-7` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/number_ledger_w20/work_task.md)<!--r864471882194--> 이 갖는다.

### 1. 무엇을 했나

새 AI 세션 무리가 사람이 일러 주지 않아도 장부 절차를 알아차리게 하는 «알리기» 의 skill · 원칙 몫이다(묶음 계획서 L14). 막기는 Phase [doc_checker 285](../../../rule_monitoring/doc_checker/feature_task/phase_285.md)<!--r836713512156--> 가 갖는다.

- `doc-coordinate` — 지시서 표에 «번호» 칸 · [doc-coordinate §4]<!--r464488048096--> 의 «들이기 단계는 하나» 단락 끝에 장부 스크립트 줄(`claim` · `open-branch` · `reserve` · `candidates` · 첫 병렬 시범까지 하나로 한정).
- `handover.md` — 첫 확인 항목에 «번호 장부»(`list`) · 첫 턴 뒤 점검표에 «첫 발급 전 `claim --takeover`».
- `worker_side.md` — «병렬 가지에서 일한다» 행: 번호를 손으로 고르지 않는다 · 장부의 커밋 전 발급은 남의 변경이 아니다 · 들이기 때 `land` → «Ledger» 커밋 → `check_all` 20단계.
- 작업 원칙 `WP-33` — «조정자는 어느 저장소에도 쓰지 않는다» 아래에 예외 한 줄(번호 장부).

## 변경이력

- **2026-11-14 (닫음)** — 닫았다 — 묶음 `W20` 마감 · 판 `v8.299` · 완료 713차.
- **2026-11-14** — 열었다.
