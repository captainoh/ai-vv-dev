---
type: phase
updated: 2026-09-25
status: closed
tag: t171815566577
---

## Phase 212 — 신규 기능 요약 세 곳의 «첫 Phase» 를 규격 원문에 맞췄다 🟢 (2026-09-25)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `skills/doc-work/SKILL.md` §1.2 · `skills/doc-impl/SKILL.md` §1 · `skills/doc-place/SKILL.md` 1-b · §4 |
| **계기** | 규격 [체계 §4.8]<!--r255637057060--> 의 보강 — 조율형 Phase B(`doc_rules` Phase 173) |
| **조율** | [`new_feature_phase_layout`](../../../../Works/new_feature_phase_layout/work_plan.md)<!--r236076792411--> Phase C |
| **성격** | skill 문서다. 규격은 [체계 §4.8]<!--r255637057060--> 이 갖는다 |

> **이 문서가 쓰는 기호**: **끝남**은 🟢

---

### 한 것

| skill | 어디 | 무엇 |
|---|---|---|
| `doc-work` | §1.2 노트 | «첫 Phase» → «앞 Phase» · «층마다 나눠도 된다» 한 마디 |
| `doc-impl` | §1 | «첫 Phase» → «앞 Phase» · Phase 를 나누는 법은 체계 §4.8 이 갖는다는 한 줄 |
| `doc-place` | 1-b 노트 · §4 표 | «첫 Phase» → «앞 Phase» |

### 규칙은 옮겨 적지 않았다

요약이 단수로 남으면 규격이 닫은 모호가 **요약을 통해 다시 들어온다** — 그래서 표현은 고쳤다.
그러나 두 줄(층마다 · 실측의 자리)을 skill 에 옮기면 **사본이 생겨 갈라진다**(SSOT) — 그래서 가리키기만 했다.
`doc-impl` 만 한 줄을 더한 것은 그 skill 이 **Phase 를 짜는 자리**라서다.

### 요약 = 원문 대조 (V2)

```bash
grep -rnE "첫 Phase" documents/documentation_system skills --include=*.md
```

**결과 0줄**(2026-09-25). 저장소 전체로 넓히면 남는 줄은 박제 · 완료 이력 · 옛 문장을 인용한 계획서뿐이다 — 그때의 사실이라 고치지 않는다.

### 변경이력

- **2026-09-25** — 작성.
