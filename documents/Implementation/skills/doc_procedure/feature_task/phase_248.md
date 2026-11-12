---
type: phase
updated: 2026-11-12
status: draft
tag: t539770264965
---

## Phase 248 — 규격 저장소의 작업자 AI 세션을 떼어 낸 작업 폴더에서 쓰게 한다 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 설계 [DD-SK-05]<!--r682768128807-->(후보 — 설계 층 판단을 조정자 AI 세션에 올렸다) · 앞 Phase [247](phase_247.md)<!--r572032170937--> |
| **조율** | [Q-404 진척](../../../../Works/spec_committed_read/work_task.md)<!--r605974614960--> «차례 2» |
| **변경 대상** | `skills/doc-coordinate/SKILL.md` · `skills/doc-work/references/worker_side.md` |
| **상태** | **멈춤** — skill 문장을 쓰고 미커밋으로 조정자 AI 세션에 보고 |

---

### 무엇을 바꿨나

- [x] [doc-coordinate §4]<!--r464488048096--> — «규격 저장소의 작업자 AI 세션은 떼어 낸 작업 폴더에서 쓴다» 한 항목 · 조정자 AI 세션도 원래 작업 폴더에 쓰는 지시를 내지 않는다 · 설정을 두는 걸음은 미정 — 사람이 정한다
- [x] `doc-coordinate` 함정 13 «대응» — 두 번 맞대기 대신 떼어 낸 작업 폴더 · 원래 폴더에 미커밋이 생기면 그동안은 따르는 쪽 생성기를 안 돌린다
- [x] `worker_side.md` — «규격 저장소의 작업자 AI 세션이다» 행

### 남은 것

- `install/sync_all.ps1` — copy 배포가 뒤처져 `check_all` 13단계(`test_copy_deployments_match_the_repo`)가 깬다 · 차례가 와서 멈췄다
- 설계 `030_SDD_skills.md` 신선도 판정 — 사슬 문서라 조정자 AI 세션에 올렸다

### 판

판 판정은 [Q-404 계획서](../../../../Works/spec_committed_read/work_plan.md)<!--r439236753753--> 7 절 — «안 올림» 쪽이다.

> **이 문서가 쓰는 기호**: 체크 칸 `[x]` 는 **끝남**

## 변경이력

- **2026-11-12** — 열었다(Claude Opus 5.5).
