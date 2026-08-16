---
type: changelog_entry
updated: 2026-07-29
status: reviewed
---

# 2026-07-29 · v7.6 — 도구형에 System_Design/ 을 조건부로 열었다

| 항목 | 내용 |
|------|------|
| **대상** | `체계 §1.1` · `체계 §7` |
| **색인** | [체계 변경이력](../CHANGELOG.md) |
| **성격** | **박제** — 그때의 사실이다. 고치지 않는다(`[21]`) |

---

**도구형에 `System_Design/` 을 조건부로 열었다**(체계 §1.1).
  `ai_agent_skills` 마이그레이션 실사에서 **체계와 현실이 어긋나는 지점이 하나 나왔다** —
  `typed_manifest_design.md` 는 rev.17 까지 개정된 **살아 있는 아키텍처 정본**인데,
  도구형 프로파일이 `System_Design/` 을 제외해 **놓을 자리가 없었다.**
  `Reference/`(조회용)·`Guide/`(절차서) 둘 다 성격이 어긋나고, 어긋난 자리의 문서는 다음 사람이 찾지 못한다.
  **무조건 허용이 아니라 조건 둘을 달았다** — (1) **실재할 때만**(빈 폴더 금지) (2) **단층**(`SDD_Top`/`sub` 로 나누지 않는다).
  2번의 근거: 2단 구조는 **Unit 개념에서 나온 것**인데 도구형에는 Unit 이 없다.
  **`Implementation/` 은 계속 제외한다** — 그 자리는 `Works/<issue>/` 가 이미 맡고 있어 둘 다 두면 갈라진다.
  판단 근거: 도구형은 *"제품이 아니라서"* MRS 가 없는 것이지 *"구조가 없어서"* 가 아니다.
  적용 사례: `ai_agent_skills/documents/Works/doc_system_migration/work_plan.md` 체계 §7 결정 2.
