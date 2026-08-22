---
type: completed_entry
updated: 2026-08-17
status: reviewed
---

# 183차 — `implements`·`verifies` 를 머리글 표로 옮기지 않기로 했다 (2026-08-17)

| 항목 | 내용 |
|------|------|
| **구간** | [181~210차](../completed_181_210.md) |
| **경위** | [[체계 §4.2.5]<!--r619387331328-->](../../documentation_system/04_format.md) · [[ADR-DS-0013](../../documentation_system/Decisions/ADR-DS-0013_header_table_not_frontmatter.md)<!--r222376063645-->](../../documentation_system/Decisions/ADR-DS-0013_header_table_not_frontmatter.md) |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

예정 60(사용자 판단 대기)을 **「옮기지 않는다」**로 닫았다 — 사용자 결정.
동기였던 Obsidian 그래프는 **노드가 «파일»** 이라 항목 ID 를 옮겨도 간선이 생기지 않고,
문서 단위 간선은 머리글 `상위` 가 이미 만든다. `graph.json` 도 그 작업공간에 없었다(실측).
[ADR-DS-0013](../../documentation_system/Decisions/ADR-DS-0013_header_table_not_frontmatter.md)<!--r222376063645-->(머리글 표를 frontmatter 로 합치지 않는다)과 **같은 축·같은 결론**이라
새 ADR 을 만들지 않고 [체계 §4.2.5]<!--r619387331328--> 에 한 문단으로 적었다.
