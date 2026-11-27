---
type: phase
updated: 2026-11-27
status: closed
tag: t160057060077
---

## Phase 174 ✅ — 작업 단위를 열고 `doc-work` 를 부르지 않았으면 되짚는다(C′) (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [173](phase_173.md)<!--r500319396374--> · 조율: [doc_work_enforcement 계획서](../../../../Works/doc_work_enforcement/work_plan.md)<!--r735948563192--> 3 · 6 절 · 요구 [SR-248]<!--r695011476019--> |
| **요구** | [SR-248]<!--r695011476019-->(2026-11-27 신설 · 사람 승인 «doc-work 강제 요구 승인») |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/034_hook_session.md`(새 hook 의 설계 항목) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Traceability.md`(§4.2 한 행) · 시험 계획(`documents/Integration_Test/Integration_Test.md` — 다음 멈춤) · 코드 · 시험은 설계 승인 뒤(`hooks/session_close_notice.py` · `hooks/harness.py` · hook 문구 사전 · `tests/`) · 안내서 hook 목록(`documents/Guide/system_internals/041_hook_deep_dive.md`) · 이 파일 · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄) |
| **상태** | **닫았다**(2026-11-27) — 완료 827차 · 판 `v8.329` · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md)<!--r891466086791--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **판정 범위** — 계획서 6 절(사람 «권고대로»): 세션 전체 · 개수 · 연 단위는 «작업 폴더 · Phase 파일» 로 묶어 센다 · 한 세션에서 계획 문서가 연 Phase 는 따로 세지 않는다 · 호출은 `doc-work` Skill 개수 · 재발화 방지는 자기 표지.
- **`hook H7` 의 같은 결함**(폴더 하나를 문서 여럿으로 센다)은 이 Phase 밖이다 — 대기열 [Q-530](../../../../Project_Task/completed_811_840/entry_2026-11-27_h7_loader_ratchet_bundle.md)<!--r384428585712-->.
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 hook 설계 항목과 [Traceability §4.2]<!--r770347958625--> 한 행이다.


### 무엇을 바꿨나

- `hooks/session_close_notice.py` — `unfollowed_work_start`(`H13`) · `mode_stop` 에서 `H7` 바로 뒤 · 단위 열쇠 `_unit_of`(작업 폴더는 폴더째 · Phase 는 파일) · 호출 판정 `_called_work_skill` · 이 세션에서 연 작업 폴더의 계획서가 적은 Phase 는 뺀다.
- `hooks/harness.py` — 자기 출력 표지 `MARK_H13`.
- `scripts/messages/ko.json` · `en.json` — `H13.not_followed` · `H13.scope` · `H13.result_free` · `H13.and_more`.
- `hooks/hooks.json` 은 고치지 않았다 — `H13` 은 이미 걸린 `session_close_notice.py --mode stop` 안에서 돈다.
- 안내서 `documents/Guide/system_internals/041_hook_deep_dive.md` — `mode_stop` 그림과 범위 표에 `H13`.

### 시험

- `tests/test_hook_h13.py` — 안 부르면 되짚음 · 부르면 침묵 · 순서 무관 · 단위가 호출보다 많으면 나중 것 · 문서 셋을 한꺼번에 쓴 폴더가 단위 하나 · 다른 skill 은 안 셈 · 이름을 적은 것은 호출이 아님 · 작업 단위 아닌 문서 무시 · 계획서가 적은 Phase 는 안 셈 · `Stop` 에서 문서만 고친 세션에서도 돌고 한 번 말한 뒤 되풀이 안 함.
- 이 세션의 실제 기록에 돌려 봄(2026-11-27) — 연 단위 여덟 · 호출 다섯 · 계획서가 적은 Phase 넷을 빼면 넷이라 침묵.

### 마감(2026-11-27)

- 사람의 원문 «들이기 진행»(조정자 물음 «sync_all(전역 지침 배포)을 포함해 들이기를 진행할까요?» 에 대한 답).
- 사슬 층 셋(요구 · 설계 · 시험 계획)은 층마다 사람 승인 뒤 커밋했다 — 조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md)<!--r891466086791--> 이 갖는다.
- 판 `v8.329` · 이행표 칸 «이행 없음» · 생성기는 들이기 커밋에서 돌았다.

> **이 문서가 쓰는 기호**: ✅ **닫힌 Phase**

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 작업 단위 | 작업 폴더 하나 또는 Phase 파일 하나 |
| 세션 · 개수 판정 | 세션 전체에서 연 단위의 수와 skill 을 부른 수를 견주어 남는 것만 알리는 방식 |
