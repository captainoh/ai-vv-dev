---
type: phase
updated: 2026-11-26
status: closed
tag: t714674252610
---

## Phase 301 ✅ — 작업 문서가 없는 일로 보내기 전에 «작은 지시» 경계를 맞댄다 (2026-11-26)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase 300 · 설계 [DD-SK-04]<!--r425165600321--> — 두 항목(이 Phase 에서 보탬) |
| **조율** | [작은 지시 계획서](../../../../Works/small_instruction_boundary/work_plan.md)<!--r406901510938--> — 짝 Phase 는 규격 쪽 `documentation_system/doc_rules` [Phase 211](../../../documentation_system/doc_rules/feature_task/phase_211.md)<!--r437445000409--> |
| **요구** | 새 요구 없음 — 요구 [SR-179]<!--r245688593470--> 그대로 |
| **변경 대상** | `documents/SDD/030_SDD_skills/055_coordinate.md` · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `skills/doc-work/SKILL.md` · `skills/doc-work/references/worker_side.md` · `skills/doc-coordinate/SKILL.md` |
| **상태** | **닫았다**(2026-11-26) — 설계 `79cdeb26`(사람 «작은 지시 SDD 승인») · skill `3a21da43` · 판은 짝 Phase 211 · [완료 824차](../../../../Project_Task/completed_811_840/entry_2026-11-26_small_instruction_boundary.md)<!--r539817655949--> |

---

### 무엇을 하나 — 고치기 전에 적는다

- 설계 [DD-SK-04]<!--r425165600321--> «작업 문서가 없는 일» 아래 두 항목 — 작은 지시인지는 규격 [작은지시]<!--r330907604190--> 로 가른다(조정자는 지시서 «전» · 작업자는 시작 전) · 받은 쪽이 «아니다» 면 작업 폴더를 열기 전에 멈추고 알린다.
- `doc-work` «언제 부르나» 절 — «한 줄 오타 수정» 을 같은 경계(작은 지시)로 합친다.
- [doc-work §1.1]<!--r750537206792--> — «폴더를 만들지 않는 경우는 하나뿐» 을 «둘이다» 표로.
- `worker_side.md` «작업 문서가 없는 일» 행 — 받으면 먼저 경계로 다시 본다.
- [doc-coordinate §3]<!--r685641054517--> — 작업 문서가 없는 일로 보내기 «전» 에 가른다.
- 경계 문장은 어디에도 옮겨 적지 않는다 — 규격 소절이 정본이다.
- 판: skill · 설계만이라 이 Phase 는 판을 올리지 않는다 — 판은 짝 Phase 211 의 규격 쪽이 올린다.

### 무엇을 바꿨나

- 위 다섯 자리 그대로.
- 설계 두 항목은 규범형(…여야 한다 · 왜 · 어기면) — 표면 검토 «물음 2 · 지적 0».

### 시험

- 코드 · 시험을 고치지 않았다.
- 배포: skill 을 고쳤으므로 들이기 뒤 원래 작업 폴더에서 `install/sync_all.ps1`(Antigravity copy 사본).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 작은 지시 | 작업 폴더 없이 결과 커밋만 남기는 일 — 넷이 모두 맞을 때만 |
| 조율 | 한 일이 여러 Feature 에 걸칠 때 짝 Phase 와 계획서를 서로 잇는 것 |
