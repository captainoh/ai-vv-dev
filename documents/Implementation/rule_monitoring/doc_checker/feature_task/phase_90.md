---
type: phase
updated: 2026-08-16
status: closed
tag: t896181039503
---

## Phase 90 — 개명 과도기: 두 이름을 다 받고, 끝나면 회수한다 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` · `gen_work_task_index.py` · `normalize_frontmatter.py` · `hooks/session_close_notice.py` |
| **계기** | 조율형 [`rename_by_document_kind`](../../../../Works/rename_by_document_kind/work_plan.md)<!--r757328101927--> — **Phase A** |
| **성격** | **관용 → 회수** 2회 편집. 저장소 셋이 다른 속도로 옮겨 간다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 왜 관용이 먼저인가

**코드는 하나이고 저장소가 셋이다.** 코드를 새 이름만 받게 고치면
아직 개명 안 한 저장소가 **즉시 깨진다.**

### 1단 — 관용 (두 이름을 다 받는다)

- [x] `check_docs.py` — 이름 상수 **9곳**을 두 이름 다 받게
  - `_is_progress_doc` · `TASK_FILES`/`TASK_DIRS` · `WORK_SET` · `PHASE_DIR`
  - `CLOSING_UNIT` · `검사 W8` 링크 검사 · `TRACE_FILES`/`TRACE_PHASE` · `검사 L2`
- [x] `gen_work_task_index.py` — `PHASE_DIR` · `INDEX`
- [x] `normalize_frontmatter.py` — 2곳
- [x] `hooks/session_close_notice.py` — 1곳
- [x] **관용 시험**을 붉은 것부터 쓴다 — 옛 이름 · 새 이름 **양쪽**이 통과해야 한다
- [x] 세 저장소에서 `check_all` **전부 통과**(검증 V2)

### 3단 — 회수 (새 규격 하나로)

- [x] 개명이 저장소 셋에서 다 끝난 뒤에만 한다 — push-back 까지 끝나고 열었다
- [x] 옛 이름 분기를 걷어냈다 — 🔴 **지우지 않고 `LEGACY_NAMES` 로 «옮겼다»**
- [x] 옛 이름을 넣으면 **`검사 L4` 가 잡는다**(검증 V6 — **마감선**)
- [x] 관용 시험을 **회수 시험으로** 바꿨다 — `TestRenameWithdrawn` · 316건

**왜 «옮기기» 인가** — 이름을 그냥 빼면 `L4` 는 판정하지 않고 **통과**시킨다.
회수한 자리가 «검사 없는 자리» 가 되고, 되살아나는 경로가 실재한다 —
같은 날 `subtree pull` 이 하위 저장소의 `Unit_Task.md` 둘을 **「추가」로** 되돌려 놓았다.

🔴 **일괄 치환이 `LEGACY_NAMES` 의 «키» 까지 바꿨다** — 새 이름 `module_task.md` 가
「폐기」로 판정됐다. **대응표 자기 치환과 같은 구조**이고, 이번엔 시험이 그 자리에서 잡았다.

🟢 **회수가 침묵하던 검사를 깨웠다** — `검사 L2` 가 `implementation_plan.md` 하나만 보고 있어
개명 뒤로 **아무 때도 안 떴다.** 이름을 고치자 1건이 떴다.

### 곁가지 — 신선도의 **자기 참조**를 고쳤다 (2026-08-16)

**개명이 드러냈다.** `source: documents/` 인 문서는 `--update` 를 돌려도 **STALE 이 안 꺼졌다.**

- **원인**: 기준선 `documents/.doc_provenance.json` 을 **그 폴더 안에** 쓴다.
  `_sha256_of_dir` 이 그 파일까지 세므로, **쓰는 순간 방금 만든 기준선이 무효**가 된다.
- **대응**: 폴더 해시에서 검사기 자신의 산출물 둘을 뺀다.
- **실측**: `triangle_game` **4건**이 영영 붉은 채였다. 꺼지지 않는 경보는 곧 무시된다([체계 §7]<!--r276227597986-->).
- [x] 붉은 시험 먼저 — `TestDirSourceIsNotSelfReferential` · 315건 통과

### 다중 루트 (검증 V9)

`triangle_game` 은 문서 루트가 **셋**이다 — `--all-roots` 가 셋 다 도는지 본다.
