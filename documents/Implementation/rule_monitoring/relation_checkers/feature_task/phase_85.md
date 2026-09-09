---
type: phase
updated: 2026-08-16
status: closed
tag: t705568368626
---

## Phase 85 — 변경 계약이 새 파일 이름을 가리키게 한다 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `contracts/` 안에서 옛 파일 이름을 가리키는 계약 |
| **계기** | 조율형 [`rename_by_document_kind`](../../../../Works/rename_by_document_kind/work_plan.md)<!--r757328101927--> — **Phase B** |
| **성격** | 계약은 **경로 문자열**로 짝을 맺으므로 개명이 곧 계약 파손이다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 1단 — 관용

- [ ] 옛 이름을 가리키는 계약을 **찾는다**(`grep -rn 'Work_Task\|implementation_plan' contracts/`)
- [ ] 두 이름을 다 받게 넓힌다 — 계약이 **한쪽만 맞아도 통과**하면 안 된다
- [ ] `check_change_contract.py --root .` 가 **세 저장소에서** 통과

### 3단 — 회수

- [x] 옛 이름을 계약에서 지웠다 — 트리거 넷 · `then.path` 둘
- [x] 🔴 **`then.path` 도 고쳐야 했다** — 「사람 판단」으로 남으니 안 고쳐도 된다고 봤는데,
  코드는 `_matches` 를 **먼저** 보므로 글로브가 걸리면 자동으로 닫힌다.
  안 고치면 **영영 안 접힌다.** `fnmatch` 에 「또는」이 없어 `**/*_plan.md` 로 덮었다.
  회귀 시험 `test_plan_edited_together_clears` 가 그것을 잡았다.
