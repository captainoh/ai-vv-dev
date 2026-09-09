---
type: work_plan
updated: 2026-09-02
status: closed
tag: t842253062457
---

# `Q-195` 판정 — §1 상태 칸이 진척서와 갈린 것

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | [Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> 가 요구한 검사를 **만들지 않기로** 판정하고, 그것이 지목한 **한 건을 실제로 마감**한다 |
| **상위** | 없다 — 예정 항목의 판정과 문서 마감이라 이행할 요구·설계가 없다 |
| **진척** | [work_task.md](work_task.md)<!--r565476757123--> · 결과는 [walkthrough](walkthrough.md)<!--r789877787728--> |
| **대기열** | `Project_Task` §2 의 [Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> — 🟢 **412차로 닫았다**(닻 승계) |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남** · ⬜ **아직**

---

## 1. [Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> 가 요구한 것

> **§1 진행 중의 상태 칸이 진척서와 갈린 것을 잡는다** — `src_dirs_per_repo` 행이
> 「1단」인데 진척서는 6단 전부 마감이다.
> 🔴 **한 건으로 검사를 만들지 않는다** — 먼저 저장소 전량에서 몇 건인지 센다.

**그 조건이 이 작업의 1단이다.** 세지 않고 만들면 안 된다고 항목 자신이 정했다.

## 2. 실측 — 2026-09-02

**세는 규칙 (1)**: 작업공간 5개 저장소의 `documents/Project_Task.md` 에서
`## 1.` 과 `## 2.` 사이의 표 데이터 행을 센다(헤더·구분선 제외).

| 저장소 | §1 진행 중 행 |
|---|---:|
| `ai_agent_skills` | **1** — [Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> 가 지목한 그 행 |
| `triangle_game` · `md_to_video` · `supabase2` · `firebase_proj` | 0 |

**세는 규칙 (2)**: 축을 바꿔 «진척서 내부의 자기모순»(머리글 「현재 단계」가 마감류 낱말인데
`status != closed`)으로 재면 대상이 172건으로 는다. 걸린 것은 4건이다.

| 문서 | 「현재 단계」 | 판정 |
|---|---|---|
| `Works/src_dirs_per_repo/work_task.md` | 마감 | 🔴 **정탐** |
| `documentation_system/templates.md` | Phase 2 완료 → Phase 3 대기 | 오탐 — 진행 중이다 |
| `Works/unit_scaffold_and_derive/work_task.md` | Phase 1~5 완료 | 오탐 — `status` 가 리스트다 |
| `triangle_game` `play_console_recommendations` | Android 완료 · iOS … | 오탐 — 부분 완료다 |

**정탐 1 · 오탐 3.** 판정은 [ADR-0031](../../Decisions/0031_no_stage_column_check.md)<!--r384581174369--> 이 갖는다.

## 3. 🔴 그 한 건의 뿌리는 «상태 칸» 이 아니었다

[Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> 는 *「상태 칸이 낡았다」* 로 적었는데, 진척서를 열어 보니
**마감 절차가 중간에 멈춰 있었다.**

| 6단이 적은 것 | 실제 |
|---|---|
| `[x] walkthrough` | 🔴 `status: skeleton` · 내용 빈 골격 |
| `[x] Project_Task` | 🔴 완료 등재 **없다**(`grep -rln src_dirs_per_repo documents/Project_Task/` 0건) |
| `[ ] md_to_video 의 Q-9` | 🟢 **이미 닫혔다** — 저쪽 32차(2026-09-01) · 닻 승계까지 마쳤다 |

**상태 칸이 낡은 것은 증상이고, 마감이 안 끝난 것이 원인이다.**

## 4. 할 일

| # | 무엇 | 상태 |
|:-:|---|---|
| 1 | 실측(§2) | 🟢 |
| 2 | `src_dirs_per_repo` 를 실제로 마감 | 🟢 |
| 3 | 그 작업을 `Project_Task` §1 → §3 으로 | 🟢 |
| 4 | [ADR-0031](../../Decisions/0031_no_stage_column_check.md)<!--r384581174369--> 작성 | 🟢 |
| 5 | [Q-195](../../Project_Task/completed_391_420/entry_2026-09-02_stage_drift_verdict.md)<!--r435750587392--> 를 §2 에서 지우고 완료 등재 — 닻 승계 | 🟢 |
| 6 | `check_all` | 🟢 |

**진척은 [work_task.md](work_task.md)<!--r565476757123--> 가 갖는다.**

## 5. 하지 않을 것

| 안 하는 것 | 왜 |
|---|---|
| 새 검사(`검사 D37` 류) 신설 | 정탐 1 · 오탐 3 — [ADR-0031](../../Decisions/0031_no_stage_column_check.md)<!--r384581174369--> |
| 오탐 3건의 「현재 단계」 표기 통일 | 「Phase 2 완료 → Phase 3 대기」는 **정확한 서술**이다 |
| `src_dirs_per_repo` 의 0~5단 재검증 | 그때의 사실이다. 마감 절차만 잇는다 |

---

## 변경이력

- **2026-09-02** — 종료. 결과는 [walkthrough](walkthrough.md)<!--r789877787728--> 가 갖는다.

- **2026-09-02** — 착수. 실측 2축 · 뿌리 판정(§3).

---

## 📖 용어 요약표 (작업 원칙 [WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|---|---|
| 모집단 | 검사가 잡아야 할 대상 전체. 작으면 검사를 만들 근거가 안 된다 |
| 정탐 · 오탐 | 실제 결함을 옳게 잡은 것 · 정상인 것을 잘못 잡은 것 |
| 마감 절차 | 진척서를 닫고 보고서를 쓰고 완료로 옮기는 일련의 단계 |
| 닻 승계 | 예정 항목의 Tag 번호를 완료 항목에 그대로 옮기는 것 |
