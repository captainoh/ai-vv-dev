---
type: phase
updated: 2026-11-04
status: closed
tag: t772474991138
---

## Phase 270 — `check_all` 17 · 18 단계 · 이 저장소의 첫 `metrics.md` ✅ (2026-11-04)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 생성기를 세운 [Phase 269](phase_269.md)<!--r476869953201--> |
| **이행** | 설계 [DD-DS-33]<!--r441646677868--> · [DD-DS-34]<!--r852962784319--> 의 «`check_all` 의 생성물 대조가 `--check` 로 부른다» |
| **경위** | 조율형 [`sdd_normative_restructure`](../../../../Works/sdd_normative_restructure/work_plan.md)<!--r599674560721--> Phase D — 계획서 4.3절 4 를 C 에서 D 로 옮겼다 |
| **변경 대상** | `scripts/check_all.py`(`CHECKS` 두 행 · 머리 설명) · 새 생성물 `documents/metrics.md` · `Guide/system_internals.md` 단계 표 · `Guide/invocation_map.md` 단계 목록 · 문서 지도 한 행 |
| **상태** | **닫았다**(2026-11-04) — 판 올리지 않음 · 사슬 문서 변경 없음 |

> **이 문서가 쓰는 기호**: **끝남**은 ✅

---

### 무엇을 했나

| 단계 | 스크립트 | 건너뛰는 때 |
|---|---|---|
| **17) 지도 색인** | `gen_code_map_index.py --check` | 씨앗 `Analysis/code_map/README.md` 가 없다 — 이 저장소는 아직 지도가 없어 건너뛴다(2026-11-04) |
| **18) «미정» 목록** | `gen_undecided.py --check` | `metrics.md` 를 자기 metrics 생성기가 쓴다 · 그 루트에 `SDD` 가 없다 |

- **번호는 «끝» 을 받았다** — 15 · 16 과 같은 근거로 4 곁에서 돌지만 번호를 당기지 않는다(그 번호를 인용한 문서가 어긋난다).
- **같은 커밋에 skill 의 단계 목록 둘을 고쳤다**([doc_procedure Phase 236](../../../skills/doc_procedure/feature_task/phase_236.md)<!--r987560775214-->) — 따로 넣으면 `검사 D4` 가 운다.
- **이 저장소의 첫 `metrics.md`** — `gen_undecided.py` 가 «미정 0건 (기준일 2026-11-04)» 으로 지었다. 이 저장소에는 자기 metrics 생성기가 없어 공용 생성기가 쓴다.

### 판

올리지 않았다 — 조율형 Phase E 에서 한 번 올린다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 생성물 대조 | 기계가 만든 파일을 다시 지어 지금 것과 같은지 보는 검사 단계 |
| 씨앗 | 생성기가 돌 자리를 사람이 먼저 만들어 둔 파일 — 없으면 생성기가 건너뛴다 |
