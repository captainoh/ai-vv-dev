---
type: phase
updated: 2026-12-15
status: closed
tag: t443016959126
---

## Phase 334 — 흡수한 module 루트에서 품은 상위의 «진행 중» 표도 본다 · `검사 W16` (2026-12-15)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [333](phase_333.md)<!--r341298890662--> · 경위: 조율형 — [`Q-613` 계획서](../../../../Works/subtree_root_checks_q613/work_plan.md)<!--r542761361716--> · 짝: `hooks` [Phase 178](../../hooks/feature_task/phase_178.md)<!--r257505798693--> |
| **대기열** | `Q-613` |
| **이행** | 감시 설계 [DD-RM-106]<!--r830442507092-->(흡수 상태에서만 — 품은 상위가 정본 · 자리로 맞댄다 · git 경계) — 요구 [SR-272]<!--r170968611060--> |
| **변경 대상** | `scripts/check_docs.py`(`check_unregistered_units` 에 상위 표 한 줄) · 새 공용 모듈 `scripts/enclosing_root.py` · `tests/test_check_docs_w16.py` · 새 시험 `tests/test_enclosing_root.py` · 계획서 `implements` |
| **상태** | 닫았다(2026-12-15 · 작업 단계 마침) — 판 걸음 · 들이기는 [진척](../../../../Works/subtree_root_checks_q613/work_task.md)<!--r581670325999--> 이 잇는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261215-5` |

### 조정 기록

조정 기록은 [진척](../../../../Works/subtree_root_checks_q613/work_task.md)<!--r581670325999--> 이 갖는다.

### 1. 무엇을 했나

- **공용 모듈 `enclosing_root.py`** — `hook H11` 과 한 벌이다. 표준 라이브러리만 쓰고 git 을 부르지 않는다.
  - `enclosing_task_root` — 판정 루트를 품은 상위(같은 git 작업 트리 안 · `documents/Project_Task.md` 를 가진 가장 바깥 조상).
    루트 자신에 `.git` 이 있거나 · `.git` 을 못 찾거나 · `fixtures` 아래면 없다.
  - 자리 맞대기 도구 — `in_absorbed_module` · `strip_module_links` · `resolves_to` · `norm`(실경로 · Windows · macOS 대소문자 접기).
- **`check_unregistered_units`** — 품은 상위가 있으면 그 «진행 중» 표가 가리키는 파일도 «등록됨» 에 더한다.
  맞대기는 이미 자리(링크를 풀어 실경로)라 같은 이름 폴더가 섞이지 않는다 · 흡수가 없으면 더하는 것이 없다.
- **진입점 없는 module 의 단위는 묻지 않는다**(설계 «미정») — 이 Phase 는 그 갈래를 바꾸지 않았다.

### 2. 시험

| 시험 | 무엇 |
|---|---|
| `test_check_docs_w16.py` «흡수한 module» | 맨 위 표 · module 표로 침묵 · 둘 다 없으면 운다 · 같은 이름 두 방향 · `#절` · 절대경로 · 루트 자신의 `.git`(맨 위는 떼어 낸 작업 폴더 — `.git` 파일 꼴) |
| `test_enclosing_root.py` | 상위 찾기(`.git` 폴더 · 파일 · 못 찾음 · git 밖 바깥 폴더 · 겹겹이 흡수 · fixtures) · module 판정 · 링크 빼기(`#절` · 절대경로 · 지름길이 실경로를 묻지 않음) · 경로 꼴(상대 · 대소문자 · symlink) |
| 회귀 | 기존 `검사 W16` 시험을 고치지 않고 그대로 통과 |

## 변경이력

- **2026-12-15** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-rule_monitoring.doc_checker-334` · 조정자 전달). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수한 module | subtree 로 들여 제 `documents/` 를 가진 하위 폴더 |
| 품은 상위 | 그 module 을 품은 바깥 저장소의 문서 루트 — 흡수 상태에서는 그쪽 기록이 정본이다 |
| 자리 맞대기 | 링크를 실제 파일 자리로 풀어 견주는 것 — 이름이 같아도 다른 폴더면 다르다 |
