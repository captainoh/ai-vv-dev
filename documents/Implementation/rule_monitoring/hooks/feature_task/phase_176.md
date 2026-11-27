---
type: phase
updated: 2026-11-27
status: closed
tag: t758047247780
---

## Phase 176 ✅ — `hook H7` 이 폴더로 묶어 센다 (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [175](phase_175.md)<!--r674336327635--> · 조율: [h7_loader_ratchet_bundle 계획서](../../../../Works/h7_loader_ratchet_bundle/work_plan.md)<!--r594209913936--> 3 · 5.1 · 6 절 · 설계 hook [H7이행되짚기]<!--r499634772542--> |
| **지킬 요구** | [SR-41]<!--r659844952337--> — 요구는 그대로다(계획서 4 절) |
| **변경 대상** | `hooks/session_close_notice.py`(`unfollowed_placement`) · `tests/test_hook_h7.py` · `documents/Guide/system_internals/041_hook_deep_dive.md`(H7 흐름도) · 이 파일 · 설계 · 시험 계획은 `4162c1e7` 에서 들어갔다(사람 «묶음 설계 승인») |
| **상태** | **닫았다**(2026-11-27) — 완료 830차 · 판 그대로 · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127-4` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/h7_loader_ratchet_bundle/work_task.md)<!--r355767952940--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **대기 열쇠를 «새 문서 경로» 에서 «그 문서의 부모 폴더» 로 바꾼다** — 이미 대기에 든 폴더의 하위 폴더는 넣지 않는다(대기열 Q-530 · 설계 «되짚는 단위는 «폴더» 다» · 사람 «넷 모두 권고대로» 의 물음 1).
- 판정은 그대로 — «세션 전체» · 호출 «개수» · 자기 출력 표지를 만나면 비운다.
- 묶는 결은 `hook H13` 의 `_unit_of` 와 같다 — 저쪽은 작업 폴더, 이쪽은 첫 문서가 놓인 폴더.

### 무엇을 바꿨나

- `hooks/session_close_notice.py` — `unfollowed_placement` 의 대기를 «폴더 → 처음 알린 문서» 로 · `_placement_unit`(문서 경로 → 놓인 폴더) · `_add_placement_unit`(이미 든 폴더의 하위 폴더는 넣지 않고, 윗폴더가 나중에 오면 하위 폴더를 거둔다).
  되짚는 문구는 그대로 문서 경로로 말한다 — 낸 값이 그 폴더를 처음 알린 문서라 문구 사전을 고치지 않았다.
- `documents/Guide/system_internals/041_hook_deep_dive.md` — H7 흐름도 한 줄(경로 → 그 경로가 놓인 폴더).

### 시험

- `tests/test_hook_h7.py` 에 셋 — 한 폴더 문서 셋 + 호출 하나 → 침묵 · 폴더 둘 + 호출 하나 → 하나 되짚음(나중 폴더의 첫 문서) · `<F>/feature_task/` 가 먼저 와도 `<F>/` 가 거둬 단위 하나(호출 없음 → 하나 · 호출 하나 → 침묵).
- 재현: 고치기 «전» 파일(`HEAD`)에서 셋 다 실패 · 나머지 30 통과 → 고친 뒤 33 통과(2026-11-27).
- 되풀이 안 함(자기 출력 표지)은 기존 시험 `test_own_output_clears` · `test_notice_after_own_output_fires_again` 이 그대로 받는다.

## 변경이력

- **2026-11-27** — 닫았다 — 완료 830차 · 사람 «들이기 진행»(Claude Opus 5.5).

- **2026-11-27** — 코드 · 시험(Claude Opus 5.5).

- **2026-11-27** — 열었다 — 평소 번호(`--next` · 병렬 아님) · 설계 승인 뒤(Claude Opus 5.5).
