---
type: phase
updated: 2026-11-23
status: closed
tag: t693115955529
---

## Phase 241 ✅ — 표면 검토 기록의 실패 · 건너뜀 행에 까닭 이름을 남긴다 (2026-11-23)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 설계 [DD-RM-93](../../../../SDD/020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232-->(실패 까닭은 언어와 무관한 이름으로도) |
| **지킬 요구** | [SR-223](../../../../SyRS/000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 같은 까닭은 언어와 상관없이 같은 이름으로 식별된다 |
| **조율** | [3-3 계획서](../../../../Works/multilingual_notices_records/work_plan.md)<!--r617364178245--> — Q-509 구현 묶음 3-3 |
| **변경 대상** | `scripts/check_surface.py` · `hooks/surface_check_notice.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_surface_log_recheck.py` |
| **상태** | **닫았다**(2026-11-23) — [완료 805차](../../../../Project_Task/completed_781_810/entry_2026-11-23_q509_notices_records_language.md)<!--r753184697201--> |

---

### 무엇을 바꿨나

- **새 열쇠 `reason`** — 실패 · 건너뜀 행에 알림 사전 이름 꼴의 까닭 이름(검사기 `check_surface.fail.*` 7 · hook `H10.fail.*` 3). 행의 글은 그 이름을 표시 언어로 꺼낸 문장이다 · 검토자 출력 · 상태 쓰기 까닭은 글 그대로.
- **건너뜀 판정** — `reason` 이 «다른 검토 중» 이름이면 건너뜀 · 열쇠가 없는 옛 행은 지금까지의 글로도 찾는다(옛 행은 고치지 않는다).
- **예산 안내** — 글의 첫머리가 아니라 이름으로 가른다(글은 표시 언어다).
- 내부 등급 값 셋은 그대로다(설계 `DD-RM-93`).
- **`implements`** 에 `DD-RM-93` — `검사 D25`(`DD-RM-93`)가 풀린다.

### 시험

- `tests/test_surface_log_recheck.py` 의 `ReasonName`(`IT-47` 넓힘) — 표시 한국어 · 영어의 건너뜀 행이 같은 이름 · 이름으로 다시 읽고 옛 행은 글로도 · 실패 행에도 이름.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 까닭 이름 | 표면 검토가 돌지 못한 까닭의 언어와 무관한 이름 — 알림 사전 이름 꼴 |
