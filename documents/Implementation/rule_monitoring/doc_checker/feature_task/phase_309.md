---
type: phase
updated: 2026-11-27
status: draft
---

## Phase 309 — 이번 변경에서 연 작업이 «진행 중» 에 없으면 알린다(B′) (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [308](phase_308.md)<!--r124703896795--> · 조율: [doc_work_enforcement 계획서](../../../../Works/doc_work_enforcement/work_plan.md) 3 · 5 절 · 요구 [SR-247]<!--r139490310639--> |
| **요구** | [SR-247]<!--r139490310639-->(2026-11-27 신설 · 사람 승인 «doc-work 강제 요구 승인») |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/020_overview.md`(새 검사의 설계 항목) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/Traceability.md`(§4.2 한 행) · 코드 · 시험은 설계 승인 뒤(`scripts/check_docs.py` · 검사 문구 사전 · `tests/`) · 이 파일 · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 한 줄) |
| **상태** | 열었다 — 설계 층(멈춤 «doc-work 강제 설계») |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md) 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **판정 범위** — 계획서 5.1 절(사람 «권고대로» · 기준점은 조정자 검토로 바로잡음): «이번 변경» = 미커밋 + `merge-base(기준 가지, HEAD)` 뒤의 커밋 · 기준 가지 = 원래 작업 폴더가 꺼낸 가지(설계 [DD-RM-79]<!--r220421373998--> 와 같은 정의) · 못 찾으면 미커밋만 보고 정보 한 줄.
- **대상** — 닫히는 단위(`work_task.md` · `feature_task/phase_NN.md`) 가운데 열린 것 · `work_plan.md` 만 고친 폴더도 본다 · 링크 풀이는 `W11` 과 같다.
- **헛 발화 대책 · 시험에 심을 경우** — 계획서 5.2 절.
- **코드는 설계 승인 뒤** — 이 Phase 의 설계 층 몫은 검사 설계 항목과 [Traceability §4.2]<!--r770347958625--> 한 행이다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 기준 가지 | 원래 작업 폴더가 꺼내 둔 가지(`main` 등) |
| 닫히는 단위 | «진행 중» 에 거는 링크의 대상 — 진척 파일이나 Phase 파일 |
