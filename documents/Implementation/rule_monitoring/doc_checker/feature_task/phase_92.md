---
type: phase
updated: 2026-08-16
status: closed
tag: t131876219407
---

## Phase 92 — `gen_module_task.py` 신설 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/gen_module_task.py`(신설) · `check_all.py` 단계 추가 |
| **계기** | 조율형 [`completed_per_entry`](../../../../Works/completed_per_entry/work_plan.md)<!--r229491535179--> — **Phase C** |
| **성격** | 사람이 옮겨 적던 것을 **생성물**로 바꾼다 — `검사 D7` 을 대체한다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 왜 copy 가 아니라 생성기인가

| | 단순 copy | **생성기** |
|---|---|---|
| 링크 보수 | 안 된다 — top 을 가리켜 깨진다 | 그 저장소 기준으로 다시 쓴다 |
| 배너 | 손으로 | 붙인다 |
| **어긋남 탐지** | **없다** | `--check` 가 `check_all` 에 든다 |
| 사라진 항목 | 남는다 | 지운다 |

**copy 로는 «안 옮긴 것»을 못 잡는다** — 그 자리를 지금 `D7` 이 맡고 있고,
copy 로 바꾸면 그 검사가 무엇을 볼지 모호해진다.

### 할 것

- [x] `Project_Task/**/entry_*.md` 를 읽고 frontmatter `modules:` 로 가른다
- [x] `<module>/documents/module_task/entry_<slug>.md` 로 쓴다
- [x] **링크 강등** — 그 저장소 밖을 가리키면 평문으로 낮춘다(경로는 남긴다)
- [x] 배너 한 줄 — *"상위 제품의 기록이다 · 생성물이다"*
- [x] 진입점 `module_task.md` 의 색인 표를 갈아 끼운다
- [x] `--check` — 어긋나면 exit 1
- [x] `check_all.py` 에 단계 추가 · `doc-work` §2.7 · `doc-verify` §1 **둘 다**
  **`검사 D4`** 가 그 두 목록의 일치를 센다(count)
- [x] 회귀 시험 — 붉은 것부터

### 링크 강등이 어려운 부분이다

**저장소 루트 기준 해석**이 필요하다. 2026-08-16 개명에서 만든 보수기가
그 조각을 이미 갖고 있다(경위 → [개명 보고](../../../../Works/rename_by_document_kind/walkthrough.md)<!--r185468830616--> §3).
