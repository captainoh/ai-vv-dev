---
type: phase
updated: 2026-11-23
status: closed
tag: t288102977509
---

## Phase 209 ✅ — seed 도 문서 언어를 읽는다 (2026-11-23 · 체계 v8.321)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `documents/documentation_system/042_non_chain.md`(본문 언어 표의 `doc_language` «누가 읽나» · 절차 줄) · `documents/documentation_system/980_glossary.md`(«본문 언어» 행) · 판 올림 걸음의 파일 |
| **계기** | 조율형 [3-2 계획서](../../../../Works/multilingual_seed_language/work_plan.md)<!--r738344412240--> · 설계 [DD-DS-30](../../../../SDD/040_SDD_documentation_system/031_seed.md)<!--r700056190012--> |
| **성격** | 규격이 코드를 따라간다 — 같은 묶음의 `seed_tool` Phase 15 가 seed 에 문서 언어를 읽게 했다 |
| **상태** | **닫았다**(2026-11-23) — 판 `v8.321` · 이행 없음 · [완료 804차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_seed_doc_language.md)<!--r529163668866--> |

---

### 무엇을 바꿨나

- **본문 언어 표** — `doc_language` 를 읽는 쪽의 «seed 는 읽지 않는다» 를 걷고 «seed(구조 낱말을 그 언어 표의 낱말로 심을 때 — 본문은 한국어 작성예시 그대로)» 를 더했다 · 생성기는 «받거나 쓸» 낱말을 고른다.
- **절차 줄** — seed 가 구조 낱말은 그 언어로, 본문은 한국어로 심은 «뒤» 에 본문을 옮긴다 · 표에 없는 언어면 한국어로 심고 한 줄 알린다.
- **용어집 «본문 언어»** — 같은 내용.

### 판

- 올렸다 — `v8.321` · 변경로그 한 건 · 설정 열쇠 · 본문 표기(본문 언어 절차 줄 · 용어집 행) — 따르는 저장소에서 seed · 생성기 · 장부의 결과가 달라진다(`doc_language` 가 `ko` 가 아닌 루트만).
- 이행은 «없음» — 한국어 루트는 결과가 바이트 그대로이고, 이미 심은 문서는 그대로 읽힌다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 본문 언어 | 문서 본문을 쓰는 언어 — `.doccheck.json` 의 `doc_language` |
