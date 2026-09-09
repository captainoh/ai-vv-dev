---
type: phase
updated: 2026-08-15
status: closed
tag: t385379900770
---

## Phase 88 — `project_task_files()` docstring · `SDD` 02 서술 ✅ (2026-08-15)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **되는 항목** | 코드↔문서 정합성 보수 — 조율표 **Phase 1** |

**경위**: 조율형 [`Works/doc_code_consistency_sweep`](../../../../Works/doc_code_consistency_sweep/work_plan.md)<!--r836940419171--> Phase 1

- [x] 🟢 docstring 이 `TASK_FILES`·`TASK_DIRS` 를 말하게 했다
- [x] 🟢 `SDD` 02 의 같은 서술 · **옵션 이름이 둘이라는 대비** 한 문단

### 코드 «안» 의 문서는 어느 검사도 안 본다

신선도는 문서의 `source:` 를 보지 **코드 주석을 안 보고**, 변경 계약은
「파일 조합」을 보지 **그 안의 문장을 안 본다.**

이 저장소의 규율이 *"근거를 docstring 에 적는다"* 인데,
**적기로 한 것은 낡을 수 있다** — `v8.52` 에서 함수 본문만 고치고 설명을 두고 갔다.
