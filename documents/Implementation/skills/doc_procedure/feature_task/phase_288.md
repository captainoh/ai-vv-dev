---
type: phase
updated: 2026-11-25
status: closed
tag: t786179933971
---

## Phase 288 ✅ — skill 이 착수 들이기를 안다 — 조정자 차례 · 작업자 몫 (2026-11-25)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-05]<!--r682768128807--> 의 착수 들이기 |
| **조율** | [Q-528 계획서](../../../../Works/parallel_bundle_progress_row/work_plan.md)<!--r852508766722--> — 짝 Phase 는 규격 쪽 `documentation_system/doc_rules` Phase 210 |
| **요구** | [SR-240]<!--r517239630283--> |
| **변경 대상** | `skills/doc-coordinate/SKILL.md`(한 저장소에 작업자 여럿 — 띄운 뒤 착수 차례 한 줄) · `skills/doc-work/references/worker_side.md`(«병렬 가지에서 일한다» 행 — 착수 들이기 몫) · `skills/doc-work/SKILL.md`([doc-work §1.6]<!--r960668980829--> — 함께 연 묶음의 «진행 중» 한 줄 자리) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(`updated`) · `documents/Guide/landing_and_fast_forward.md`(한 줄 — 사람 «올림 · 안내서 더함» 2026-11-25) |
| **상태** | **닫았다**(2026-11-25) — 배포(`sync_all`)는 들이기 단계 |

---

### 무엇을 하나 — 고치기 전에 적는다

- `doc-coordinate` — 작업자 AI 세션을 띄운 뒤 첫 차례로 «착수 차례» 를 넘긴다 · 다른 묶음이 들이기 단계에 있으면 기다리게 한다 · 지시서 «멈출 자리» 에 착수 들이기 한 걸음.
- `worker_side.md` — 작업자 몫: 계획서를 쓰기 전 첫 커밋으로 «진행 중» 한 줄 · 작업 문서 셋의 첫 꼴 · 이어받는 «예정» 칸 지움 → 착수 차례를 받은 뒤 fast-forward · push · 착수 줄은 들이기 단계에서 기준 가지를 합친 뒤에만 지운다.
- `doc-work §1.6` — «진행 중 한 줄» 문장에 «함께 연 묶음은 착수 들이기로» 한 구절 · 세부는 `worker_side.md` 와 설계가 갖는다.
- 분량 — `doc-work/SKILL.md` 는 큰 skill 이다 · 한 구절만 더하고 세부는 곁 문서로 둔다(skill 분량 알림 — 요구 [SR-202]<!--r483518776005--> — 을 부르지 않게).
- 배포(`sync_all`)는 들이기 단계에서 돌린다(생성기 «뒤» · `check_all` «앞»).

### 한 것(2026-11-25)

- `doc-coordinate` — 작업자 여럿 문단에 «착수 차례» 한 줄(한 번에 하나 · 들이기 중이면 기다림 · 무엇만은 설계).
- `worker_side.md` — 새 행 «병렬 가지에서 계획 단계를 연다» · 변경이력 · `updated`.
- [doc-work §1.6]<!--r960668980829--> — «진행 중» 한 줄 문장에 «함께 연 묶음은 착수 들이기로» 한 구절과 곁 문서 링크.
- 안내서 `landing_and_fast_forward.md` 1절에 «착수 들이기도 들이기와 같은 fast-forward 길이다» 한 줄 · 변경이력 · `updated` — 다른 문장은 건드리지 않았다.
- 검사: 배포 사본 대조 시험(`TestDeployMatrix`)은 들이기 단계의 `sync_all` 전까지 실패한다 — skill 을 고친 뒤 배포를 미뤘기 때문이다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 차례 | 조정자 AI 세션이 한 묶음에게 착수 들이기를 해도 된다고 넘기는 차례 — 들이기 단계와 같은 «한 번에 하나» |
