---
type: phase
updated: 2026-09-17
status: closed
tag: t853542710252
---

## Phase 225 — 계획서를 고쳤을 때 «Phase 를 세웠나» 를 묻는다 (2026-09-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `documents/change_contract.common.yaml` — 규칙 `feature-plan-to-phase` 신설(공통 10 → **11**) |
| **계기** | 두 저장소의 결정 — `md_to_video` ADR 0015 · `triangle_game` ADR-0006 |
| **상위** | 없다 — 계약 **규칙**이다. 엔진은 그대로다 |

---

## 무엇이 없었나

공통 계약에는 `phase-to-feature-plan`(Phase 를 더했다 → 계획서가 아는가)만 있었다.
**반대 방향이 없었다** — 계획서를 고쳐도 *「그 Feature 의 Phase 를 세웠나」* 를 묻는 것이 없다.

**실측(2026-09-17)** — Phase 파일이 «하나도 없는» Feature:

| 저장소 | 값 |
|---|---|
| `md_to_video` | 28/35 |
| `triangle_game` | 21/30 |
| **이 저장소** | **0/18** |

**규격 저장소만 그 관행을 지키고 있었다.** 따르는 두 저장소에서 진척이 조용히 비어 있었다.

## 무엇을 넣었나

| 칸 | 값 |
|---|---|
| `when.files` | `documents/Implementation/**/feature_plan.md` |
| `then.path` | `documents/Implementation/**/feature_task/phase_*.md` |
| `note` | 두 ADR 링크 · 세 저장소 실측 · **소급하지 않는 근거** |

**소급하지 않는 성질이 장치에 이미 있다** — 계약은 미커밋 변경만 보므로
지난 49건(28+21)에는 침묵하고 **다음 변경에만** 발화한다. 두 저장소의 결정이 그것이다.

## 어떻게 여기로 왔나 — 졸업

2026-09-17 에 `md_to_video` **로컬 규칙**으로 먼저 두었고, 그 ADR 이
*「`triangle_game` 이 같은 결정을 하면 공통으로 올린다」* 를 졸업 트리거로 적었다.
**같은 날 그 조건이 찼다.** 로컬 규칙은 걷고 그 자리에 승격 주석만 남겼다
(`doc-claims-bug` 가 2026-07-31 에 간 길과 같다).

## 확인

`md_to_video` 에서 계획서 하나에 빈 줄을 더하니 **공통 규칙이 그 자리에서 발화**했고,
되돌리자 조용해졌다(잔여 0).
