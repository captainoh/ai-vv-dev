---
type: phase
updated: 2026-08-16
status: closed
tag: t383699410019
---

## Phase 91 — 항목 파일을 검사가 본다 · `D7` 폐기 🟢 (2026-08-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py` — `VALID_TYPE` · `FILENAME_TYPES` · `project_task_files()` · `D7` |
| **계기** | 조율형 [`completed_per_entry`](../../../../Works/completed_per_entry/work_plan.md)<!--r229491535179--> — **Phase B** |
| **성격** | 🔴 **두 단으로 갈린다** — type 등재는 1단, `D7` 폐기는 **3단** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟡 **진행 중** · 🟢 **끝남** — 상태 표시 전용

---

### 1단 — 새 이름을 받는다

- [x] `VALID_TYPE` 에 `completed` · `completed_entry`
- [x] `FILENAME_TYPES` — `entry_*` 는 접두로 판정한다(이름이 고정이 아니다)
- [x] `project_task_files()` 가 **구간 폴더 안까지** 본다
  **`W4` 는 「침묵」 쪽으로 깨진다** — 완료 등재를 못 찾으면 종료된 issue 를 영영 안 짚는다.
  **붉은 시험을 먼저 쓴다.**

### 3단 — `D7` 폐기 (생성기가 선 «뒤»)

- [x] 코드에서 `check_unit_excerpt` 제거
- [x] **네 곳에서 함께** 지운다 — 코드 · 검사 코드 전수 목록 · `04a_checks.md` · skill 표 둘
  **`검사 D3` 이 세 목록의 일치를 센다(count)** — 하나라도 빠지면 그 자리에서 걸린다
- [x] 회귀 시험에서 `D7` 시험을 **생성기 시험으로** 옮긴다

### 왜 순서가 갈리나

`D7` 은 지금 *"완료 항목이 그 `module_task` 에 없다"* 를 **유일하게** 본다.
생성기보다 먼저 지우면 **아무도 안 보는 창**이 열린다(검증 V4 — 판정선).
