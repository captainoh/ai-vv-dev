---
type: feature_plan
updated: 2026-11-23
status: draft
tag: t174149657386
implements: [DD-TM-03, DD-TM-14]
source:
  - documents/SDD/010_SDD_deploy.md
  - adapters/
  - manifest.yaml
---

# 자산 변환 어댑터 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [`../../../SDD/010_SDD_deploy.md`](../../../SDD/010_SDD_deploy.md)<!--r993724034032--> — 그 위는 설계가 가리킨다([체계 §5.9]<!--r333758366061--> 상향 단일) |
| **진척** | [feature_task.md](feature_task.md)<!--r825890082287--> |
| **대상** | `adapters/<handler>/` — **포맷이 다른 자산**을 옮길 때 쓰는 변환 핸들러 |
| **대기열** | `Q-32` — 닫혔다(2026-11-17 · [완료 739차](../../../Project_Task/completed_721_750/entry_2026-11-17_q32_rare_folders_closed.md)<!--r379384462100--> — 남은 넷은 열지 않는다 · 사람 «Q-32를 닫아줘.») |
| **작성자** | Claude (Opus 5) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): **가장 자주 틀리는 곳**은 볼드로 · **되고 있음**은 🟢

---

## 1. 무엇을 맡나

**포맷이 다른 자산을 옮길 때 그 변환을 맡는다.**
`manifest.yaml` 의 `transform` rule 이 `handler:` 로 이 폴더를 가리킨다.

**설계는 [DD-TM-03](../../../SDD/010_SDD_deploy/030_deployer.md)<!--r471504244070-->(`DD-TM-03`)가 갖는다** —
*「포맷이 다르다 → `adapters/<handler>` + `transform` rule 1개 · **스키마는 바뀌지 않는다**」*.
그것이 타입형 manifest 의 **검증 기준**이다.

## 2. 🔴 무엇을 맡지 «않나»

| 무엇 | 어디가 갖나 |
|---|---|
| hook 을 다른 CLI **방언**으로 옮기는 어댑터 | [`rule_monitoring/hooks`](../../rule_monitoring/hooks/feature_plan.md)<!--r281039382772--> — **hook 의 삶**에 속한다 |
| `install.ps1`·`sync_all.ps1` 자체 | [`asset_sync`](../asset_sync/feature_plan.md)<!--r709545326309--> |
| 규칙 «문구»(`directives/`) | 그 규칙을 가진 Feature — **내용이지 부품이 아니다** |

**전부 여기로 끌어오지 않는다.** 어댑터는 **쓰는 쪽의 삶**에 속할 수 있다 —
가르는 축은 *「그 변환 자체에 설계·이력이 있나」* 다.

## 3. 왜 이제 열었나

`Q-32` 가 *「그 계열을 실제로 고칠 일이 생기면 그때 연다」* 로 미뤄 두었다.
**2026-08-09 이후 `adapters/` 가 4회 바뀌어 조건이 찼다.**

**자리가 없으면 변경이 사라지는 것이 아니라 «남의 집에 얹힌다»** —
경위는 [Phase 01](feature_task/phase_01.md)<!--r635848204116--> 이 갖는다.

## 변경이력

- **2026-11-23 (Q-523)** — [Phase 03](feature_task/phase_03.md)<!--r345444154460--> 을 열고 닫았다(완료 809차) — 어댑터 셋의 첫 줄 `#requires -Version 7.0`(요구 SR-12) · 계획은 [Q-523 계획서](../../../Works/powershell51_parse_failure/work_plan.md)<!--r677443126089-->.

- **2026-09-12** — [Phase 01](feature_task/phase_01.md)<!--r635848204116--> — 자리를 열고 지난 이력을 모았다(`Q-32`).

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 어댑터(adapter) | 포맷이 다른 자산을 **변환하는 핸들러** |
| `transform` rule | `manifest.yaml` 에서 **변환을 걸어 두는** 한 줄 |
| 방언(dialect) | 같은 것을 CLI 마다 **다른 꼴**로 적는 것 |
