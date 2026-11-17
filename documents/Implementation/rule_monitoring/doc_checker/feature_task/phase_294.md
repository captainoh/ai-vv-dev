---
type: phase
updated: 2026-11-17
status: closed
tag: t732513074288
---

## Phase 294 — skill 안 `.py` · `.yaml` 만 고친 변경에도 회귀가 돈다 (2026-11-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [293](phase_293.md)<!--r771223283826--> · 경위: 조율형 — [`Q-462` 계획서](../../../../Works/check_all_skill_scripts_q462/work_plan.md)<!--r190747123499--> |
| **대기열** | `Q-462` |
| **이행** | 감시 설계 [DD-RM-21]<!--r933993586605-->(회귀는 시험이 읽는 자리가 바뀔 때만 — `skills/` 의 입력은 skill 폴더 안 `.md` · `.py` · `.yaml`) |
| **변경 대상** | `scripts/check_all.py`(`TEST_DIRS` 의 `skills/` 행 · 그 위 주석) · 시험 `tests/test_check_all.py`(짝 둘) |
| **상태** | 닫았다(2026-11-17) — 완료 744차 · 판 그대로 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261117-7` |

### 조정 기록

조정 기록은 [진척](../../../../Works/check_all_skill_scripts_q462/work_task.md)<!--r124444564185--> 이 갖는다.

### 1. 무엇을 했나

- **`TEST_DIRS["skills/"]`** — `(".md",)` → `(".md", ".py", ".yaml")`.
  skill 안 스크립트 · 틀만 고친 커밋에서 13단계가 «코드 변경이 없다» 로 건너뛰던 빈틈을 막는다.
- **대기열 행보다 넓혔다** — 행의 방안은 `.py` 하나였다.
  배포 해시 시험이 skill 폴더 안 파일을 다 읽으므로 `skills/change-contract/templates/change_contract.yaml` 도 같은 빈틈이었다(조정 쪽 결정 물음 1 (가) · 위임).
- **`skills/.doc_warnings.json` 은 계속 빠진다** — 확장자 `.json` 이라 걸러진다 · 경고 기준선 갱신이 회귀를 부르지 않는다.
- **동작 시험은 더하지 않았다** — `optimize_slides.py` · `hello.py`(조정 쪽 결정 물음 2 (가)).

### 2. 시험

| 시험 | 무엇 |
|---|---|
| `test_skill_안_스크립트를_잡는다` | skill 폴더 안 `scripts/x.py` · `templates/t.yaml` 만 고치면 `code_changed` 가 둘 다 낸다 |
| `test_skills_바로_아래_생성물은_안_잡는다` | 짝 — `skills/.doc_warnings.json` 만 고치면 비어 있다 |

## 변경이력

- **2026-11-17 (2차)** — 닫았다(들이기 단계 · 완료 744차 · 판 그대로)(Claude Opus 5.5).

- **2026-11-17** — 최초 작성(작업 단계 · Claude Opus 5.5).
