---
type: work_task
updated: 2026-11-20
status: closed
tag: t969690755984
---

# 진척 — Feature 계획서 변경이력의 자리(Q-510)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **현재 단계** | 끝 — 완료 787차 · `v8.315` |
| **다음 작업** | 없음 |
| **차단 요소** | 없음 |
| **계획** | [work_plan.md](work_plan.md)<!--r940224524584--> |

## 단계

| # | 단계 | 상태 |
|:-:|---|---|
| 1 | 계획서 — 같은 꼴 세기 · 붙잡는 것 · 안 · 범위 · 물음 | 끝 (2026-11-20) — 미커밋 · 멈춤 `Q-510 계획` |
| 2 | 사람의 답 받기 · «변경 대상» 고침 | 끝 (2026-11-20) — 사람 «가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)» · 변경 대상 고침 · 미커밋 |
| 3 | 작업 단계 — SDD 층 · 규격 · 코드 · skill · 나누기 · Phase(장부): `Phase-rule_monitoring.doc_checker-303` · `Phase-rule_monitoring.relation_checkers-236` · `Phase-documentation_system.doc_rules-205` · `Phase-skills.doc_procedure-275` | 끝 (2026-11-20) — SDD 층 `8a15ae09`(조정자 승인 · 표면 물음 2 · 지적 0) · 규격 · 계약 · skill · 나누기 가지 안 커밋 · 계획 밖 안내서 둘(조정자 판단) |
| 4 | 들이기 단계 — 판 `v8.315` · 마감 · 생성기 · 신선도 찍기 · 커밋 · 장부 `land` · 앞으로 감기 · `sync_all` · push | 끝 (2026-11-20) — 완료 787차 |

## 조정 기록

| 날짜 | 지시(원문 요지) | 결과 |
|---|---|---|
| 2026-11-20 | 조정자 지시 «들이기 단계 시작»(이 저장소 들이기 차례 첫째 · Q-511 은 아직 SDD 층).<br>조정자 지시의 요지(사람의 원문이 아니다): 계획 밖 안내서 둘을 고친다(계획서에 «계획 밖 · 들이기 전 더함») · 용어는 안 더한다 · 판 올림(`v8.315` 예상)은 `doc-edition` 여덟 걸음 · 이행표는 «문턱을 넘으면 뗀다» 한 줄 · ADR 번호는 그때 `main` 의 다음 · `sync_all` 은 원래 폴더에서 · 완료 차수는 그때 `main` 의 다음 · `check_all` 을 읽은 다음 호출에서 커밋 · `land`(가지 작업 폴더) → fast-forward · push | 들이기 |
| 2026-11-20 | 조정자 지시 «작업 단계 시작» · 사람의 원문(조정자 전달) «겹침 허용 · 함께 (권장)» — Q-511 과 겹치는 셋을 어떻게 열지의 답.<br>조정자 지시의 요지(사람의 원문이 아니다): 장부에 가지 -f 를 열었다(겹침을 넘김) · Q-511 은 `050_format.md` 892~896 행 근처를 고쳐 이 묶음의 99~120 행과 안 겹친다 · Phase 넷 발급(아래 단계 3) · Q-511 이 먼저 들어갈 듯 — 합칠 때 두 계획서 변경이력 맨 위 줄은 둘 다 남긴다 · 다음 멈춤 `Q-510 SDD 층`(표면 직접 회차 뒤 · 새 ADR 함께 보여도 됨) | 작업 단계 — SDD 층 |
| 2026-11-20 | 사람의 원문(조정자 전달) «가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)» — 물음 «어디에 두나» · «어디까지» 의 답.<br>조정자 지시의 요지(사람의 원문이 아니다): 계획서를 가 · i 로 확정하고 «변경 대상» 을 고쳐 보고 · «판 올림 예측» 첫 마디를 «올림» 으로 · Q-511 과 겹치는 셋(`doc_rules` · `doc_procedure` 계획서 · `050_format.md`)을 줄 단위로 · ADR 번호는 들일 때 `main` 의 다음 번호 · Phase 넷은 작업 단계 시작 때 장부 | 계획서 확정 · 변경 대상 고침 · 겹침 줄 단위 보고 — 미커밋 |
| 2026-11-20 | 사람의 원문(조정자 전달) «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.» · 고른 답 «두 묶음 병렬 (권장)» · «위임 · Q-510 방식만 사람 (권장)».<br>조정자 지시의 요지(사람의 원문이 아니다): 이번 걸음은 계획서 보고까지 · 같은 꼴을 다른 Feature 에서 세어 적는다 · «변경이력을 어디 두나 · 어떻게 나누나» 의 안 둘 이상 · 권고 · 판 올림과 따르는 저장소 영향을 사람에게 올릴 문장 꼴로 · 커밋하지 않는다 | 계획서 · 진척 · 결과 보고 골격 — 미커밋 · 멈춤 `Q-510 계획` |

## 작업 단계 검사 (2026-11-20 · `check_all` 한 회차)

- **회귀**: 1 실패 · 2992 통과 · 2 건너뜀 · 1 기대된 실패.
  실패는 `TestDeployMatrix.test_copy_deployments_match_the_repo` 하나다 — `skills/doc-impl/SKILL.md` 의 copy 배포본(Antigravity)이 가지와 다르다.
  가지에서 배포하면 아직 안 들어간 내용이 전역에 깔리므로, `install/sync_all.ps1` 은 들일 때 `main` 에서 돌린다.
- **서식**: 새 지적 없음 — `W5` +1 · `W6` +2 는 fbfb8354 부터 있던 것 · `D69` 4 → 1(남은 하나는 `042_non_chain.md`).
- **생성물**: `Tag.md` 둘 · `Works/README.md` · `metrics.md` 가 어긋난다 — 들일 때 공유 파일로 다시 짓는다. Phase 색인도 들일 때 다시 짓는다(Q-511 과 겹치는 생성물).
- **신선도 — 이번 변경이 근거를 바꾼 문서의 판정**(찍기는 들일 때 — `.doc_provenance.json` 이 공유 파일이다):

| 문서 | 판정 |
|---|---|
| `Reference/change_contract_internals.md` | **고칠 것 있음** — 209 행 예가 `from_trigger` 한 줄이라 지금 공통 계약(목록)과 다르다 · 계획 밖 → 조정자에게 물음 |
| `Guide/system_internals.md` | **고칠 것 있음(작다)** — 700 행 `has` 설명에 목록 꼴 한 마디 · 계획 밖 → 물음 |
| `SDD/020_SDD_rule_monitoring/040_relation.md` | 이번에 고쳤다 — 몫 다함 |
| `Implementation/rule_monitoring/relation_checkers/feature_plan.md` | 변경이력 한 줄을 더했다 · §1 «엔진 0.4.0» 은 판 번호를 안 올려 그대로 참 — 몫 다함 |
| `Implementation/skills/doc_procedure/feature_plan.md` | 변경이력 한 줄을 더했다 — 몫 다함 |
| `Integration_Test/Integration_Test.md` | 몫 아님 — `IT-18` 이 «대상을 트리거에서 끌어낸다» 를 이미 재고 새 시험은 그 안이다 · 시험 계획(사슬)이라 손대지 않는다 |
| `SDD/020_SDD_rule_monitoring/031_hook_doc.md` · `090_tests.md` | 몫 아님 — `from_trigger` · `has` · 이 시험을 적지 않는다 |
| `SDD/030_SDD_skills.md` · `030_SDD_skills/010_scope.md` · `050_procedures.md` · `055_coordinate.md` | 몫 아님 — `doc-impl` 차례 3 을 적지 않는다(010 은 skill 이름만) |
| `SDD/040_SDD_documentation_system/030_traceability.md` · `documentation_system/templates.md` | 몫 아님 — 체계 §5.1 예외를 적지 않는다(자기 `CHANGELOG.md` 가리킴만) |
| `Implementation/rule_monitoring/regression_tests/feature_plan.md` · `spec_layer/feature_plan.md` | 몫 아님 — 근거가 SDD 짝 폴더 전체이고 바뀐 것은 DD-RM-05 한 불릿이다 |
| `metrics.md` | 생성물 — 들일 때 `gen_undecided.py` 로 다시 짓는다 |

## 최종 평가 목록

| # | 무엇 | 누가 정했나 |
|:-:|---|---|
| 3 | Q-510 계획 밖 안내서 둘 · 용어 안 더함 — 조정자 판단 2026-11-20 | 조정자 «Q-510 계획 밖 안내서 — 고침» · «Q-510 용어 — 안 더함» · `rule-file-to-glossary` 판정 받음 |
| 2 | Q-510 SDD 층 — DD-RM-05 from_trigger 목록 — 조정자 승인 2026-11-20 | 조정자 «멈춤 «Q-510 SDD 층» 승인(위임 범위 · 조정자 승인)» · 위임 원문 «위임 · Q-510 방식만 사람 (권장)» |
| 1 | Q-510 계획 — 가 · i (사람) · 겹침 허용 (사람) — 2026-11-20 | 사람 «가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)» · «겹침 허용 · 함께 (권장)» |

## 변경이력

- **2026-11-20** — 마감 — 완료 787차 · `v8.315`(Claude Opus 5.5).

- **2026-11-20** — 착수(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 멈춤 | 사람이나 조정자 AI 세션의 답을 받을 때까지 다음 걸음으로 가지 않는 자리 |
| 최종 평가 목록 | 위임으로 조정자 AI 세션이 정한 것을 사람이 마지막에 한 번에 보는 목록 |
