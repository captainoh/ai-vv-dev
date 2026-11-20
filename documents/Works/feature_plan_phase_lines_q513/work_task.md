---
type: work_task
updated: 2026-11-20
status: closed
tag: t136178743921
---

# 진척 — Feature 계획서 변경이력의 Phase 줄(Q-513)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 끝 — 완료 790차 · `v8.316` |
| **다음 작업** | 없음 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r618721517033--> |

## 단계

| # | 단계 | 상태 |
|:-:|---|---|
| 1 | 계획서 — Phase 줄의 세 자리 · 크기 · 사고 경위 · 붙잡는 것 · 따르는 저장소 · 안 · 물음 | 끝 (2026-11-20) — 미커밋 · 멈춤 `Q-513 계획` |
| 2 | 사람의 답 받기 · «변경 대상» 고침 | 끝 (2026-11-20) — 사람 «가) 모든 계획서에서 안 씀 (권장)» · 미커밋 |
| 3 | 작업 단계 — SDD 층 · 규격 · ADR · 계약 · 시험 · skill · 안내서 · Phase(장부): `Phase-skills.doc_procedure-277` · `Phase-rule_monitoring.relation_checkers-237` · `Phase-documentation_system.doc_rules-206` | 끝 (2026-11-20) — SDD 층 `6b6627a6`(조정자 승인 · 표면 물음 2 · 지적 0) · 작업 단계 `28661591` · `Guide/system_internals.md` 는 걷음(조정자 «그대로 둔다») |
| 4 | 들이기 단계 — 판 `v8.316` · 마감 · 생성기 · 신선도 찍기 · 커밋 · 장부 `land` · fast-forward · push · `sync_all` | 끝 (2026-11-20) — 완료 790차 |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-11-20 | 조정자 지시 «들이기 단계 시작»(이 저장소 들이기 차례 첫째 · 묶음 A 는 걸음 3).<br>조정자 지시의 요지(사람의 원문이 아니다): `Guide/system_internals.md` 는 그대로 둔다 — 결과 보고 «계획대로 되지 않은 것» · «남은 것» 에 적는다 · `TestRepoAgents` 실패는 작업 폴더 준비 뒤 바깥 사본이 바뀐 시점 차로 본다(추정) — 들인 뒤 원래 폴더에서 다시 돌려 보고 · 판 `v8.316`(이행 없음) · ADR 번호 확인 · 완료 차수는 그때 `main` 의 다음 · `check_all` 을 읽은 다음 호출에서 커밋 · `land` → fast-forward · push · 원래 폴더 `sync_all` 뒤 두 시험 | 들이기 |
| 2026-11-20 | 조정자 승인 «Q-513 SDD 층»(위임 «위임 · Q-513 방식만 사람 (권장)» 범위).<br>조정자 지시의 요지(사람의 원문이 아니다): 이 층(SDD 둘 + 작업 문서)을 커밋하고 규격 · ADR · 계약 · 시험 · skill · 안내서로 · 두 마디 넓힌 것은 받음 | SDD 층 커밋 |
| 2026-11-20 | 사람의 원문(조정자 전달) «가) 모든 계획서에서 안 씀 (권장)» — 물음 «앞으로 Feature 계획서 Phase 줄을 어떻게 할지» 의 답 · 조정자 지시 «작업 단계 시작».<br>조정자 지시의 요지(사람의 원문이 아니다): 장부에 가지를 열었다(물결 1) · 계약 대상은 Phase 색인 · 엔진 코드 그대로 · 판 올림 · 이행표 «이행 없음» · Phase 셋 발급 · ADR 번호는 들일 때 · 계획서를 가로 확정하고 «판 올림 예측» 첫 마디를 «올림» 으로 · 다음 멈춤 `Q-513 SDD 층`(표면 직접 회차 뒤 · 커밋하지 않음) | 계획서 확정 · SDD 층 — 미커밋 |
| 2026-11-20 | 사람의 원문(조정자 전달) «Q-512 부터 Q-516 을 묶음으로 병렬 진행하고자 함.» · 고른 답 «둘 묶음 · Q-512 보류 (권장)» · «위임 · Q-513 방식만 사람 (권장)».<br>조정자 지시의 요지(사람의 원문이 아니다): 묶음 B(Q-513) · 이번 걸음은 계획서 보고까지 · 안 둘 이상(모든 계획서 / 문턱 넘은 것만 / 지금은 하지 않음)과 권고 · 판 올림 · 따르는 저장소 이행을 문장 꼴로 · 공통 계약 · 검사 · `doc-impl` · 따르는 저장소(Feature 계획서 96) 영향을 센다 · 커밋하지 않는다 | 계획서 · 진척 · 결과 보고 골격 — 미커밋 · 멈춤 `Q-513 계획` |

## 작업 단계 검사 (2026-11-20 · `check_all` 한 회차 + 고친 뒤 `check_docs` 한 회차)

- **회귀**: 2 실패 · 2991 통과 · 2 건너뜀 · 1 기대된 실패. 계약 시험 파일만은 82 통과 · 1 기대된 실패.
  - `TestDeployMatrix.test_copy_deployments_match_the_repo` — `skills/doc-impl/SKILL.md` 의 copy 배포본이 가지와 다르다 · `sync_all` 은 들일 때 원래 작업 폴더에서.
  - `TestRepoAgents.test_repo_agents_blocks_match_workspace` — 작업공간 `CLAUDE.md` 마커 안에 `«들이다»` 행이 없다 · **이 묶음이 고친 파일이 아니다**(템플릿 적용기를 다시 돌릴 일 · 조정자에게 알림).
- **서식**: `R1` +1(`phase_237.md` 의 시험 이름) → 고쳤다 · `D69` `Guide/system_internals.md` 가 한 줄로 문턱을 214 B 넘었다 → 그 편집을 걷었다 · `W5` +1 · `W6` +2 는 `fafbce98` · `6c798028` 이 «이미 있던 것» 으로 적은 수와 같다 · `D62` +3 은 새 Phase 셋이 색인에 없어서다 — 들일 때 생성기로 다시 짓는다.
- **생성물**: Phase 색인 · `Tag.md` 둘 · `Works/README.md` · `metrics.md` — 들일 때 공유 파일로 다시 짓는다.
- **신선도 — 이번 변경이 근거를 바꾼 문서의 판정**(찍기는 들일 때 — `.doc_provenance.json` 이 공유 파일이다):

| 문서 | 판정 |
|---|---|
| `SDD/020_SDD_rule_monitoring/040_relation.md` · `Reference/change_contract_internals.md` | 이번에 고쳤다 — 몫 다함 |
| `Implementation/rule_monitoring/relation_checkers/feature_plan.md` | 몫 아님 — 30 행은 `from_trigger` · `has` 를 일반론으로 말한다 · frontmatter 는 그날 자 · `implements` 에 [DD-RM-05] 가 있다 · 새 규칙대로 Phase 줄을 안 쓴다 |
| `Implementation/skills/doc_procedure/feature_plan.md` | 몫 아님 — `doc-impl` 차례를 옮겨 적지 않는다 · frontmatter 는 그날 자 |
| `Integration_Test/Integration_Test.md` | 몫 아님 — 시험 계획(사슬)이라 손대지 않는다 · 엔진 동작은 그대로다 |
| `SDD/020_SDD_rule_monitoring/090_tests.md` | 몫 아님 — `PhaseToFeaturePlan` 을 적지 않는다 |
| `SDD/030_SDD_skills.md` · `030_SDD_skills/010_scope.md` · `050_procedures.md` · `055_coordinate.md` | 몫 아님 — `doc-impl` «Phase 를 닫을 때» 를 적지 않는다 |
| `SDD/040_SDD_documentation_system/030_traceability.md` · `documentation_system/templates.md` | 몫 아님 — 템플릿의 계획서 예 변경이력에 Phase 줄이 없다 |
| `Implementation/rule_monitoring/regression_tests/feature_plan.md` · `spec_layer/feature_plan.md` | 몫 아님 — 근거가 SDD 짝 폴더 전체이고 바뀐 것은 [DD-RM-05] 한 절이다 |
| `metrics.md` | 생성물 — 들일 때 다시 짓는다 |
| `SDD/020_SDD_rule_monitoring/160_skill_tag_layer.md`(들일 때 · 근거 `.doccheck.json`) | 몫 아님 — 판 번호를 적지 않는다 · 판을 올릴 때마다 근거가 바뀐다 |

## 최종 평가 목록

| 자리 | 누가 정했나 | 무엇 |
|---|---|---|
| `Q-513 들이기` | 조정자 | `Guide/system_internals.md` 그대로 · 판 `v8.316`(이행 없음) · 완료 790차 — 2026-11-20 |
| `Q-513 SDD 층` | 조정자 | DD-RM-05 예 · 판정 문장 · 목록 한 줄 — 조정자 승인 2026-11-20 |
| `Q-513 계획` | 사람 · 조정자 | 가(사람) · 계약 대상 색인 · 판 올림 — 2026-11-20 |

**최종 평가**(2026-11-20 · 사람 원문): «최종 평가 통과» — 위 행 전부의 지위가 정해졌다(조정자 AI 세션이 전함 · 물음 «최종 평가 — Q-513 ~ Q-516» 의 답).

## 변경이력

- **2026-11-20 (최종 평가)** — «최종 평가 목록» 아래에 사람의 답 «최종 평가 통과» 한 줄(Claude Opus 5.5).

- **2026-11-20** — 마감 — 완료 790차 · `v8.316`(Claude Opus 5.5).

- **2026-11-20** — 작업 단계 시작 — 조정 기록 · 단계 2 끝 · Phase 셋(Claude Opus 5.5).

- **2026-11-20** — 착수 — 단계 목록 · 조정 기록(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 멈춤 | 작업자 AI 세션이 보고하고 승인을 기다리는 자리 — 이름으로 부른다 |
| 조정 기록 | 조정자 AI 세션의 지시와 그 결과를 적는 표 |
| 최종 평가 목록 | 사람이 끝에 한 번에 볼 «위임으로 정한 자리» 목록 |
