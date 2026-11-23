---
type: phase
updated: 2026-11-23
status: closed
tag: t318783254888
---

## Phase 238 ✅ — 변경 계약 공통 규칙이 문서 언어를 따른다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 설계 [DD-RM-05](../../../../SDD/020_SDD_rule_monitoring/040_relation.md)<!--r902514521578--> «공통 규칙의 언어» |
| **지킬 요구** | 새로 세우지 않는다 — 설계 `DD-RM-05` 의 «공통 규칙의 언어» 문단(3-3 SDD 층에서 «미정» 을 닫았다) |
| **조율** | [3-3 계획서](../../../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245--> — Q-509 구현 묶음 3-3 |
| **변경 대상** | `scripts/check_change_contract.py` · `documents/change_contract.common.yaml` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_change_contract.py` |
| **상태** | **닫았다**(2026-11-23) — [완료 805차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> |

---

### 무엇을 바꿨나

- **알림 이름** — 공통 규칙의 화면 글 23(`title` 11 · `then.what` 12)을 규칙 id 로 지은 사전 이름(`contract.rule.<id>.title` · `.then<n>`)으로 낸다 · 한국어는 규칙 파일 글 그대로 · 고유 규칙과 사전에 없는 이름은 파일의 글.
- **머리글 맞춤** — `design-header-to-syrs` 의 `content` 를 자리표시 `| **{@label.parent}** |` · `| **{@label.entry_point}** |` 로 — 검사기가 그 루트가 받는 낱말(문서 언어 · 한국어)로 펼친다.
- **본문 구절** — `doc-claims-bug` 의 `content` 를 언어마다 목록(`ko` · `en`)으로 — 문서 언어 목록과 한국어 목록을 함께 맞추고, 한국어가 아닌 목록은 대소문자를 가리지 않는다.

### 시험

- `tests/test_change_contract.py` 의 `CommonRuleLanguage` — 영어 머리글로 설계 신설 · 영어 본문 구절(영어 문서) · 한국어 문서는 영어 구절로 안 걸림 · 알림 글은 공통 규칙만 사전에서.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 본문 구절 맞춤 | 규칙이 문서 본문의 말(«현재 버그» 등)로 걸리는 것 |
