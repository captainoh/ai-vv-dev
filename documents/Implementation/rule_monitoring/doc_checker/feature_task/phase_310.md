---
type: phase
updated: 2026-11-27
status: closed
tag: t355911802815
---

## Phase 310 ✅ — 공용 생성기 파일이 짝 모듈을 제 폴더에서 스스로 찾는다 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [309](phase_309.md)<!--r958683181916--> · 조율: [h7_loader_ratchet_bundle 계획서](../../../../Works/h7_loader_ratchet_bundle/work_plan.md)<!--r594209913936--> 3 · 5.2 · 6 절 · 설계 [DD-DS-29]<!--r149924754519--> |
| **지킬 요구** | [SR-130]<!--r676400006624--> · [SR-84]<!--r447547107633--> — 요구는 그대로다(계획서 4 절) |
| **변경 대상** | `scripts/gen_common.py`(짝 모듈 불러오기) · `tests/test_gen_common_path_load.py`(새 파일 · 격리 재현 시험) · 이 파일 · 설계는 `4162c1e7` 에서 들어갔다(사람 «묶음 설계 승인») |
| **상태** | **닫았다**(2026-11-27) — 완료 830차 · 판 그대로 · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-4` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/h7_loader_ratchet_bundle/work_task.md)<!--r355767952940--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **`gen_common` 이 맨 이름 import(`import struct_words`)를 버리고 제 폴더의 `struct_words.py` 를 파일 경로로 불러 `sys.modules` 에 올린다** — 따르는 저장소의 경로 로더는 규격의 `scripts/` 를 import 경로에 올리지 않는다(대기열 Q-531 · 설계 [DD-DS-29]<!--r149924754519--> «공용 파일은 혼자 서야 한다»).
- 이미 올라 있고 그 파일이 제 짝이면 그것을 쓴다 — 같은 프로세스에서 두 벌이 되지 않게 한다 · `sys.path` 는 건드리지 않는다.
- **재현 먼저** — 새 시험이 고치기 «전» 파일에서 `ModuleNotFoundError` 로 깨지는 것을 본 뒤 고친다.

### 무엇을 바꿨나

- `scripts/gen_common.py` — 맨 이름 import 를 지우고 `_sibling("struct_words")` 로 짝 모듈을 불러온다 — 제 폴더의 파일을 경로로 불러 `sys.modules` 에 올리고, 이미 올라 있는 것이 같은 파일이면 그것을 쓴다 · `sys.path` 는 그대로다.

### 시험

- `tests/test_gen_common_path_load.py`(새 파일) — 격리 python(`-I -X utf8 -c`)을 빈 임시 폴더에서 띄워 따르는 쪽 로더의 세 줄로 부른다 · 등록 있음 · 없음 둘 · 부르는 쪽 경로가 오염되지 않았나 · `undecided_mark` · `collect_undecided` 를 한 번씩.
- 재현: 고치기 «전» 파일(`HEAD`)에서 둘 다 `ModuleNotFoundError: No module named 'struct_words'` 로 실패 → 고친 뒤 둘 다 통과(2026-11-27).
- `gen_common` 을 쓰는 기존 시험(`test_undecided` · `test_gen_completed_index` · `test_generated_inherit` · `test_generated_updated`)이 그대로 통과한다.

## 변경이력

- **2026-11-27** — 닫았다 — 완료 830차 · 사람 «들이기 진행»(Claude Opus 5.5).

- **2026-11-27** — 코드 · 시험(Claude Opus 5.5).

- **2026-11-27** — 열었다 — 평소 번호(`--next` · 병렬 아님) · 설계 승인 뒤(Claude Opus 5.5).
