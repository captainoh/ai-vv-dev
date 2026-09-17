---
type: changelog_entry
updated: 2026-09-17
status: reviewed
tag: t122309587985
---

# 2026-09-17 · v8.227 — 계획서를 고쳤을 때 «Phase 를 세웠나» 를 묻는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `documents/change_contract.common.yaml` — 규칙 `feature-plan-to-phase` 신설 |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그 판의 사실이다 |
| **경위** | [relation_checkers Phase 225](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_225.md)<!--r853542710252--> |

---

## 1. 왜 올리나

**네 갈래 중 「검사가 새로 울 수 있다」다**([판올림판정]<!--r822839541044-->).

공통 계약에 규칙이 하나 늘었으므로, **따르는 저장소가 `feature_plan` 을 고치면
전에 없던 환기가 뜬다.** 오류가 아니고 경보이지만 **새로 우는 것**은 맞다.

## 2. 무엇이 바뀌었나

| 무엇 | 값 |
|---|---|
| 규칙 | `feature-plan-to-phase` — 계획서를 고치면 그 Feature 의 `feature_task/phase_*.md` 를 묻는다 |
| 방향 | 기존 `phase-to-feature-plan` 과 **반대**다. 둘이 있어야 한쪽만 자라는 것을 막는다 |
| 소급 | **없다** — 계약은 미커밋 변경만 본다. 지난 것에는 침묵한다 |

**실측(2026-09-17)** — Phase 파일이 없는 Feature: `md_to_video` 28/35 · `triangle_game` 21/30 · 이 저장소 **0/18**.

**두 저장소가 같은 결정을 해 로컬 규칙이 졸업했다** —
`md_to_video/documents/Decisions/0015_phase_from_next_change.md` ·
`triangle_game/documents/Decisions/0006_phase_from_next_change.md`.

## 3. 따르는 쪽이 할 일

**이행 없음이다** — 지금 있는 문서를 고칠 일이 없다.

다만 **다음에 `feature_plan` 을 고칠 때** 그 환기를 받는다. 그때 할 일은 둘 중 하나다.

1. 그 변경이 **일**이면 `feature_task/phase_NN.md` 를 세운다(체계 §4.13.3).
2. 오타·링크 보수·규격 이행이면 **무시한다** — 경보이지 차단이 아니다.

**소급해 Phase 를 세우지 않는다** — 두 저장소가 그렇게 결정했고, 그 근거는 위 두 ADR 이 갖는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 변경 계약 | 바뀐 파일에 맞춰 「함께 고칠 곳」을 알리는 장치. **미커밋 변경만** 본다 |
| Phase | Feature 안에서 **닫히는 단위**. Feature 자체는 끝나지 않는다 |
| 졸업 | 한 저장소의 로컬 규칙을 **공통 규칙**으로 올리는 것 |
| 이행 없음 | 판단했고 **할 일이 없다**. 빈 칸(미판단)과 다르다 |
