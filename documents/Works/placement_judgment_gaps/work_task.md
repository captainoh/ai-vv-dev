---
type: work_task
updated: 2026-09-22
status: draft
tag: t705910005633
---

# 진척 — 「자리 판정」 규칙이 신규 기능을 다루게 한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase D 끝 — 판은 올리지 않는다 → **Phase E(되짚기)** 차례 |
| **다음 작업** | 같은 사례를 새 규격으로 다시 판정한다 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r174387340903--> · 결과는 [walkthrough](walkthrough.md)<!--r917113965683--> |

> **이 문서가 쓰는 기호**: 🟢 **끝남** · 🟡 **하는 중** · ⬜ **아직**

---

## Phase A — 실증 대조 🟢 (2026-09-22)

- [x] 흔들린 판정 다섯의 오류를 규격 문장에 대 봤다 → [계획서 §3](work_plan.md)
- [x] 규격 결함 넷 · 모순 하나 · 적용자 실패 하나로 갈랐다 — 적용자 실패는 고치지 않는다

## Phase B — 규격 본문 🟢 (2026-09-22)

- [x] (1) 신규 기능은 «계속 산다» 쪽 — 첫 Phase 가 사슬을 세운다(§4.8)
- [x] (3) 「자리」 정의 — 사슬 문서와 `Analysis/` 는 자리가 아니다(§4.8.8)
- [x] (4) 「없음」 → 「해당 없음」 · 성질표 경고(§4.8.1)
- [x] (5) 만들지 않은 선례를 병기(§4.8.8)
- [x] 사람 검토 — 통과(문장 그대로)
- [x] (후속) 용어 정본 `980_glossary` 에 「자리」·「조율형」 — Phase C 중에 계약 `rule-file-to-glossary` 가 잡았다.
  「조율형」은 `v8.43` 에 규격이 생길 때부터 비어 있었다

경위: [doc_rules Phase 171](../../Implementation/documentation_system/doc_rules/feature_task/phase_171.md)<!--r656164380939-->

## Phase C — skill 문구 🟢 (2026-09-22)

- [x] (2) `doc-work` §1.2 · `doc-impl` §1 — «기능/비기능» 을 «문서니까 `Works`» 로
- [x] 세 skill 에 신규 기능 한 줄 · 자리 정의 한 줄 — 사용자 지시로 `doc-place` 를 더했다
- [x] `doc-place` §4 「자주 틀리는 곳」에 이번 사례 한 행
- [x] 요약이 **규격 원문에 있는 말만** 쓰는지 대조(V2)

경위: [doc_procedure Phase 211](../../Implementation/skills/doc_procedure/feature_task/phase_211.md)<!--r301753978724-->

## Phase D — 판 판정 🟢 (2026-09-22)

- [x] 배포 — 사용자가 `install/sync_all.ps1` 을 돌렸다. 회귀 `test_copy_deployments_match_the_repo` 통과
- [x] **판을 올리지 않는다** — 네 갈래가 전부 아니오다 → [계획서 §9](work_plan.md)

## Phase E — 되짚기 ⬜

- [ ] 같은 사례를 새 규격으로 다시 판정해 한 번에 갈리는지 본다

## Phase F — 마감 ⬜

- [ ] `walkthrough` · `Project_Task` 이동 · `check_all`

## 변경이력

- **2026-09-22 (3차)** — Phase D 를 닫았다. 판을 올리지 않는다.

- **2026-09-22 (2차)** — B 검토 통과 · C 를 끝냈다. 사용자 지시로 `doc-place` 를 C 에 더했다.

- **2026-09-22** — 최초 작성. Phase A 를 끝내고 B 를 적용했다.
