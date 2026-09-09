---
type: completed_entry
updated: 2026-09-06
status: reviewed
tag: t192596863415
---

# 낱말 `SDD_Top` 과 파일명을 갈랐다 (2026-09-06 · 445차)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [421~450차](../completed_421_450.md)<!--r504423574835--> — 색인은 그 문서가 갖는다 |
| **경위** | [Phase 155](../../Implementation/documentation_system/doc_rules/feature_task/phase_155.md)<!--r957637705562--> |
| **성격** | **박제** — 2026-09-06 의 사실이다 |

---

## 무엇을 했나

체계 `v8.185` — `SDD_Top`·`SDD_sub` 는 **종류**를 가리킬 때 쓰고,
**파일**을 가리키면 `000_SDD_<project>.md`·`NNN_SDD_<unit>.md` 로 적는다.

**가르는 한 줄** — *「그 자리에 `.md` 를 붙일 수 있나」*.

## 왜

**`SDD_Top.md` 는 종류에 확장자를 붙인 꼴**이라 둘 중 어느 것도 아니다.
그 표기가 낱말과 이름을 묶어 **개명을 막고 있었다** —
444차가 `type` 값을 걷고도 이름이 그대로였던 이유가 여기 있다.

곁들여 `doc-sdd` 의 `type` 표에서 `sub/` 를 뺐다.
