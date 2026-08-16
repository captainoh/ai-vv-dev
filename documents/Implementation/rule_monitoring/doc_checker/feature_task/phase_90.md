---
type: log
updated: 2026-08-16
status: draft
---

## Phase 90 — 개명 과도기: 두 이름을 다 받고, 끝나면 회수한다 🟡 (2026-08-16~)

| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` · `gen_work_task_index.py` · `normalize_frontmatter.py` · `hooks/session_close_notice.py` |
| **계기** | 조율형 [`rename_by_document_kind`](../../../../Works/rename_by_document_kind/work_plan.md) — **Phase A** |
| **성격** | **관용 → 회수** 2회 편집. 저장소 셋이 다른 속도로 옮겨 간다 |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 왜 관용이 먼저인가

**코드는 하나이고 저장소가 셋이다.** 코드를 새 이름만 받게 고치면
아직 개명 안 한 저장소가 **즉시 깨진다.**

### 1단 — 관용 (두 이름을 다 받는다)

- [ ] `check_docs.py` — 이름 상수 **9곳**을 두 이름 다 받게
  - `_is_progress_doc` · `TASK_FILES`/`TASK_DIRS` · `WORK_SET` · `PHASE_DIR`
  - `CLOSING_UNIT` · `검사 W8` 링크 검사 · `TRACE_FILES`/`TRACE_PHASE` · `검사 L2`
- [ ] `gen_work_task_index.py` — `PHASE_DIR` · `INDEX`
- [ ] `normalize_frontmatter.py` — 2곳
- [ ] `hooks/session_close_notice.py` — 1곳
- [ ] **관용 시험**을 붉은 것부터 쓴다 — 옛 이름 · 새 이름 **양쪽**이 통과해야 한다
- [ ] 세 저장소에서 `check_all` **전부 통과**(검증 V2)

### 3단 — 회수 (새 규격 하나로)

- [ ] 개명이 저장소 셋에서 다 끝난 뒤에만 한다
- [ ] 옛 이름 분기를 걷어낸다
- [ ] 옛 이름을 넣으면 **`검사 L4` 가 잡는지** 확인(검증 V6 — **마감선**)
- [ ] 관용 시험을 **회수 시험으로** 바꾼다

### 곁가지 — 신선도의 **자기 참조**를 고쳤다 (2026-08-16)

**개명이 드러냈다.** `source: documents/` 인 문서는 `--update` 를 돌려도 **STALE 이 안 꺼졌다.**

- **원인**: 기준선 `documents/.doc_provenance.json` 을 **그 폴더 안에** 쓴다.
  `_sha256_of_dir` 이 그 파일까지 세므로, **쓰는 순간 방금 만든 기준선이 무효**가 된다.
- **대응**: 폴더 해시에서 검사기 자신의 산출물 둘을 뺀다.
- **실측**: `triangle_game` **4건**이 영영 붉은 채였다. 꺼지지 않는 경보는 곧 무시된다(체계 §6).
- [x] 붉은 시험 먼저 — `TestDirSourceIsNotSelfReferential` · 315건 통과

### 다중 루트 (검증 V9)

`triangle_game` 은 문서 루트가 **셋**이다 — `--all-roots` 가 셋 다 도는지 본다.
