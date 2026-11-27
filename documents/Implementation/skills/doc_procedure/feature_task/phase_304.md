---
type: phase
updated: 2026-11-27
status: closed
tag: t705023422122
---

## Phase 304 ✅ — 지시서 «범위» 칸에 `doc-work` 줄을 늘 넣는다(A) (2026-11-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [303](phase_303.md)<!--r986969162538--> · 조율: [doc_work_enforcement 계획서](../../../../Works/doc_work_enforcement/work_plan.md)<!--r735948563192--> 3 절 조율표 · 설계 [DD-SK-03]<!--r486446433449-->(이 Phase 에서 고침) |
| **요구** | 새 요구 없음 — 지시서 칸의 요구([SR-174]<!--r677797775813--> 등)는 그대로 · 같은 묶음의 요구 둘([SR-247]<!--r139490310639--> · [SR-248]<!--r695011476019-->)은 검사 · hook Phase 가 받는다 |
| **변경 대상** | `documents/SDD/030_SDD_skills/055_coordinate.md`([DD-SK-03]<!--r486446433449--> 표 «범위» 행 · 표 아래 항목 · [조정skill하나]<!--r810991217424--> 근거 한 줄) · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `skills/doc-coordinate/SKILL.md`(§3 · 함정 표 한 행) · `skills/doc-coordinate/references/handover.md`(«지킬 것» 한 줄) · 이 파일 · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력 한 줄) |
| **상태** | **닫았다**(2026-11-27) — 완료 827차 · 판 `v8.329` · 사람 «들이기 진행» |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261127` |

---

### 조정 기록

조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md)<!--r891466086791--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-11-27)

- **까닭**: 같은 날 한 작업자 AI 세션이 Phase 302 · 303 에서 `doc-work` 시작 절차를 빠뜨렸다 · 설계는 «작업자 AI 세션은 이미 `doc-work` 로 작업을 열고 닫으므로» 로 습관에 기댄다.
- **설계**: [DD-SK-03]<!--r486446433449--> «범위» 칸에 «작업 문서가 있는 일이면 skill `doc-work` 의 시작 · 종료 절차를 밟는다» 를 늘 넣는 줄로 · 범위를 더하는 지시에도.
- **skill**: [doc-coordinate §3]<!--r685641054517--> 이 그 칸을 가리키고(옮겨 적지 않는다) · 함정 표에 한 행 · 교대 지시문 «지킬 것» 에 한 줄.
- **판을 올리지 않는다(이 Phase 몫)** — skill · 설계뿐이다. 묶음 전체의 판은 규격 Phase 가 정한다.


### 무엇을 바꿨나

- 설계 [DD-SK-03]<!--r486446433449--> — 설계 층 커밋 `71a2a38f`(사람 승인 «doc-work 강제 설계 승인»).
- `skills/doc-coordinate/SKILL.md` — §3 «늘 넣는 줄» 목록에 «범위의 `doc-work` 줄» · 지시서 꼴의 «■ 범위» 줄 · 함정 표 25.
- `skills/doc-coordinate/references/handover.md` — 시작 지시문 «지킬 것» 에 한 줄 · 변경이력.

### 마감(2026-11-27)

- 사람의 원문 «들이기 진행»(조정자 물음 «sync_all(전역 지침 배포)을 포함해 들이기를 진행할까요?» 에 대한 답).
- 사슬 층 셋(요구 · 설계 · 시험 계획)은 층마다 사람 승인 뒤 커밋했다 — 조정 기록은 [진척](../../../../Works/doc_work_enforcement/work_task.md)<!--r891466086791--> 이 갖는다.
- 판 `v8.329` · 이행표 칸 «이행 없음» · 생성기는 들이기 커밋에서 돌았다.

> **이 문서가 쓰는 기호**: ✅ **닫힌 Phase**

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 지시서 칸 | 조정자 AI 세션이 작업자 AI 세션에게 보내는 지시의 정해진 칸 |
| 늘 넣는 줄 | 지시서 칸마다 빠짐없이 적는 정해진 문장 |
