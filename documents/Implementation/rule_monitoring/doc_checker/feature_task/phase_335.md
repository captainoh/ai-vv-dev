---
type: phase
updated: 2026-12-16
status: closed
tag: t690904517522
---

## Phase 335 — `검사 W4` 를 «자리» 로 · 진입점 없는 흡수 module 의 단위를 `검사 W16` 이 맨 위에서 묻는다 (2026-12-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [334](phase_334.md)<!--r443016959126--> · 경위: [묶음 가 계획서](../../../../Works/absorbed_w4_w16_q616/work_plan.md)<!--r639811992960--> |
| **대기열** | `Q-616` · `Q-617` |
| **이행** | 감시 설계 [DD-RM-14]<!--r566646774720-->(`검사 W4` 를 자리로 · `검사 W16` 진입점 없는 module) · [DD-RM-106]<!--r830442507092-->(판정 루트의 진입점) — 요구 [SR-32]<!--r561898453301--> · [SR-272]<!--r170968611060--> |
| **변경 대상** | `scripts/check_docs.py`(`check_closed_issues` · `_open_issues` · 새 `_works_folder` · `_place_key` · `check_unregistered_units` · 새 `_module_unit_without_task`) · `scripts/enclosing_root.py`(새 `absorbed_module_root`) · `tests/test_check_docs.py` · `tests/test_check_docs_w16.py` · `tests/test_enclosing_root.py` |
| **상태** | 닫았다(2026-12-16 · 구현 · 회귀 마침) — 시험 계획 층 · 판 걸음 · 들이기는 [진척](../../../../Works/absorbed_w4_w16_q616/work_task.md)<!--r922515862622--> 이 잇는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261216-4` |

### 조정 기록

조정 기록은 [진척](../../../../Works/absorbed_w4_w16_q616/work_task.md)<!--r922515862622--> 이 갖는다.

### 1. 무엇을 했나

- **`검사 W4` 가 완료 링크를 «자리» 로 거둔다** — 모든 저장소에서 같다.
  - 링크를 적힌 파일 기준으로 잇고 `..` 를 접는다(공용 `join_link`) · URL 은 버리고 `#` 뒤는 뗀다.
  - 거두는 것은 이 루트의 `Works/<이름>/` 와, 자기 진입점(`project_task_files`)이 없는 흡수 module 의 `Works/<이름>/` 이다(`_works_folder`).
    진입점이 있는 module 안이면 거두지 않는다 — 그 module 루트가 판정한다.
  - `Works/` 바로 아래 마디가 파일이면 거두지 않는다 · 꼬리 `/` 없는 폴더 링크도 거둔다.
  - 견주는 두 쪽(풀린 자리 · 작업 폴더)은 접지 않는다(`_place_key` — 받은 루트의 글자 그대로) · 대소문자를 접는 것은 «module 안인가» 판정(공용 함수)뿐이다.
- **빼는 것도 자리로** — `_open_issues` 가 이 루트의 «진행 중» 표와, 품은 상위가 있으면 그 상위의 «진행 중» 표가 가리키는 작업 폴더를 돌려준다(조정 쪽 판단 5(a)).
- **`검사 W16`** — 변경 파일이 자기 `Project_Task.md` 가 없는 흡수 module 안이면 맨 위 루트가 그 단위를 묻는다(`_module_unit_without_task`).
  `module_task.md` 만 가진 module 도 맨 위가 묻는다 — «진행 중» 표가 없다.
- **공용 모듈** — `absorbed_module_root` 를 더하고 `in_absorbed_module` 은 그것으로 답한다.
- 따르는 저장소 넷(scratchpad 사본)과 aas 에서 `검사 W4` · `W16` 지적 수가 고치기 전과 같았다(2026-12-16 실측 — 계획서의 예상과 같다).

### 2. 시험

| 시험 | 무엇 |
|---|---|
| `test_check_docs.py` «W4 자리» | module 의 같은 이름 폴더를 맨 위로 읽지 않음(사례 F) · 진입점 없는 module 은 맨 위가 판정(사례 E) · 진입점 있는 module 은 module 루트만 · 다른 저장소 · URL 링크를 거두지 않음 · 꼬리 `/` 없는 폴더 링크 · `Works/README.md` · 품은 상위의 진행 행이 빼고 빼지 않으면 운다(5(a) · 돌연변이) · module 루트는 상위 완료 구역을 거두지 않음(5(b)) |
| `test_check_docs_w16.py` «진입점 없는 module» | 맨 위가 등록 없는 module 단위를 짚음 · 맨 위 표로 침묵 · `module_task.md` 만 있어도 맨 위가 물음 · 자기 `Project_Task.md` 가 있으면 module 루트만 |
| `test_enclosing_root.py` | `absorbed_module_root` 가 받은 루트의 글자를 지킴 · 루트 문서 폴더는 module 이 아님 |
| 회귀 | 기존 `검사 W4` · `W16` 시험을 고치지 않고 그대로 통과 |

## 변경이력

- **2026-12-16** — 열었다 · 고쳤다 · 닫았다(구현 · 회귀 마침) — 번호는 장부(`Phase-rule_monitoring.doc_checker-335` · 조정자 전달). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 자리로 거두기 | 링크를 실제 폴더 자리로 풀어 그 폴더를 판정하는 것 — 이름이 같아도 다른 폴더면 다르다 |
| 진입점 | 그 검사가 읽는 task 파일 — `검사 W16` 은 `Project_Task.md`, `검사 W4` 는 `Project_Task.md` · `module_task.md` 와 그 아카이브 |
| 품은 상위 | 흡수한 module 을 품은 바깥 저장소의 문서 루트 |
