---
type: phase
updated: 2026-11-27
status: draft
---

## Phase 174 — 작업 단위를 열고 `doc-work` 를 부르지 않았으면 되짚는다(C′) (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [173](phase_173.md)<!--r500319396374--> · 조율: [doc_work_enforcement 계획서](../../../../Works/doc_work_enforcement/work_plan.md) 3 · 6 절 · 요구 [SR-248]<!--r695011476019--> |
| **요구** | [SR-248]<!--r695011476019-->(2026-11-27 신설 · 사람 승인 «doc-work 강제 요구 승인») |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/034_hook_session.md`(새 hook 의 설계 항목) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Traceability.md`(§4.2 한 행) · 시험 계획(`documents/Integration_Test/Integration_Test.md` — 다음 멈춤) · 코드 · 시험은 설계 승인 뒤(`hooks/session_close_notice.py` · `hooks/harness.py` · hook 문구 사전 · `tests/`) · 안내서 hook 목록(`documents/Guide/system_internals/041_hook_deep_dive.md`) · 이 파일 · `documents/Implementation/rule_monitoring/hooks/feature_plan.md`(변경이력 한 줄) |
| **상태** | 열었다 — 설계 층(멈춤 «doc-work 강제 설계») |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md) 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **판정 범위** — 계획서 6 절(사람 «권고대로»): 세션 전체 · 개수 · 연 단위는 «작업 폴더 · Phase 파일» 로 묶어 센다 · 한 세션에서 계획 문서가 연 Phase 는 따로 세지 않는다 · 호출은 `doc-work` Skill 개수 · 재발화 방지는 자기 표지.
- **`hook H7` 의 같은 결함**(폴더 하나를 문서 여럿으로 센다)은 이 Phase 밖이다 — 대기열 [Q-530]<!--r384428585712-->.
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 hook 설계 항목과 [Traceability §4.2]<!--r770347958625--> 한 행이다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 작업 단위 | 작업 폴더 하나 또는 Phase 파일 하나 |
| 세션 · 개수 판정 | 세션 전체에서 연 단위의 수와 skill 을 부른 수를 견주어 남는 것만 알리는 방식 |
