---
type: completed_entry
updated: 2026-09-06
status: reviewed
tag: t875159653758
---

# 개명을 마치고 「개명 전까지」 표기를 없앴다 (2026-09-06 · 446차)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [421~450차](../completed_421_450.md)<!--r504423574835--> — 색인은 그 문서가 갖는다 |
| **경위** | [Phase 156](../../Implementation/documentation_system/doc_rules/feature_task/phase_156.md)<!--r323613562377--> |
| **성격** | **박제** — 2026-09-06 의 사실이다 |

---

## 무엇을 했나

체계 `v8.186` — 체계 조각 **14** · 설계 **6** · 폴더 **2** 를 세 자리 `×10` 로 옮기고
참조 **836 파일**과 코드·시험을 갱신했다. 최종 **오류 0**.

| 전 | 후 |
|---|---|
| `00_notation` ~ `99_appendix_a` | `000_notation` ~ `990_appendix_a` |
| `03a_chain`·`04a_checks` | `031_chain`·`041_checks` — **사이값** |
| `SDD/SDD_Top.md` | `SDD/000_SDD_ai_agent_skills.md` |
| `sub/SDD_<Unit>.md` | `010`~`050_SDD_*.md` |

## 왜

*「실물 개명 전까지는 옛 이름이 남는다」* 에 **시점이 없었다.**
그 문장이 있는 한 잘못된 본보기가 살고, `v8.181`~`v8.185` 의 규격이
**자기 저장소에서 지켜지지 않는 상태**가 이어진다.

## 남긴 것

`020_SDD_rule_monitoring/` 조각 14 — 번호가 절 번호와 어긋나 예정 `Q-212` 가 갖는다.
