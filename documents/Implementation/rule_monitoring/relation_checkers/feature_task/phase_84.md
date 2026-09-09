---
type: phase
updated: 2026-08-15
status: closed
tag: t771811440173
---

## Phase 84 — 변경 계약 `when.files` 다중 루트 ✅ (2026-08-15)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **되는 항목** | 코드↔문서 정합성 보수 — 조율표 **Phase 3** |

**경위**: 조율형 [`Works/doc_code_consistency_sweep`](../../../../Works/doc_code_consistency_sweep/work_plan.md)<!--r836940419171--> Phase 3

- [x] 🟢 `*/documents/.doc_provenance.json` 을 나란히 더했다

**`**/` 하나로는 안 된다** — `fnmatch` 에서 그 패턴은 top(`documents/…`)을 못 잡는다.
**두 패턴을 나란히 둔다.** 실측으로 확인했다 — top·sub 둘 다 `True`.

신선도가 `--all-roots --update` 로 sub 기준선을 만들 수 있게 된 뒤(`v8.55` 작업)
**그 파일만 고친 커밋에서 계약이 침묵할** 자리였다.
