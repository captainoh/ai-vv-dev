---
type: phase
updated: 2026-11-20
status: closed
tag: t498667420045
---

## Phase 276 — skill description 에 영어 «When to use» 를 더한다 `Q-509` 묶음 1 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase 275 · 조율 [묶음 계획서](../../../../Works/multilingual_pre_public/work_plan.md)<!--r348510132018--> |
| **대기열** | `Q-509 의 일부` |
| **설계** | 없음 — description 문장만 바꾼다 · 앞선 병기는 [Phase 223](phase_223.md)<!--r937692599598--> |
| **변경 대상** | `skills/*/SKILL.md` 21개의 `description`(본문은 그대로) |
| **상태** | 닫았다(2026-11-20) — 완료 789차 · 판 그대로(`v8.315`) · 배포(`sync_all`)는 원래 작업 폴더에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_pre_public/work_plan.md)<!--r348510132018--> «결정» 표와 [진척](../../../../Works/multilingual_pre_public/work_task.md)<!--r113676979125--> 이 갖는다.

### 1. 무엇을 하나

- 각 skill `description` 의 앞 영어 문장 바로 뒤에 영어 «When to use» 한 문장(≤ 120자)을 더한다 — 핵심 쓰임과 트리거 낱말을 앞에 둔다.
- 한국어 문장(«사용 시점 —» 포함)은 그대로 둔다. 영어 «When to use» 가 이미 있는 skill 은 고치지 않는다.
- 상한: `description` 1,024자 — 근거는 조율 계획서 §5 «상한 확인».

### 2. 결과

- **고친 것 17개** — `change-contract` · `doc-adopt` · `doc-coordinate` · `doc-edition` · `doc-impl` · `doc-language` · `doc-migrate` · `doc-ocd` · `doc-place` · `doc-sdd` · `doc-seed` · `doc-split` · `doc-syrs` · `doc-trace` · `doc-verify` · `doc-work` · `subtree-absorb`.
  첫 영어 문장 바로 뒤에 «Use when …» · «Use after …» · «Use right after …» 한 문장(모두 120자 이하)을 넣었다.
- **그대로 둔 것 넷** — `pandoc-slide-optimizer` · `pilot-hello` 는 이미 «Use when» · «Use only» 를 갖고, `wiki-compile` · `wiki-consult` 는 영어 description 이 쓰임을 이미 적는다.
- **길이** — 가장 긴 것이 994자(`doc-coordinate`) · 989자(`doc-edition`)로 1,024자 안이다. 바이트로는 1,907 B(`doc-edition`)까지 — 단위를 밝힌 공식 문서가 없어 글자로 판정했다(조율 계획서 §5).
- **신선도** — description 만 바뀌어 근거로 삼는 문서(이 계획서 · `SDD_skills` · `Guide/invocation_map` 등)의 본문은 고칠 것이 없다고 판정하고 찍었다.

### 변경이력

- **2026-11-20 (2차)** — 닫았다(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
