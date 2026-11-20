---
type: work_plan
updated: 2026-11-20
status: closed
tag: t618721517033
---

# Feature 계획서 변경이력의 Phase 줄 — Q-513 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-513](../../Project_Task/completed_781_810/entry_2026-11-20_q513_feature_plan_no_phase_lines.md)<!--r182875816246--> Feature 계획서의 Phase 줄을 계획서 변경이력에 쓰지 않고 Phase 색인에 맡긴다 |
| **왜 지금** | 트리거(«둘째 Feature 계획서가 `검사 D69` 문턱을 넘을 때»)는 아직 오지 않았다 — 사람이 알고 연다(2026-11-20 «Q-512 부터 Q-516 을 묶음으로 병렬 진행하고자 함.») |
| **정한 안** | **가) 모든 Feature 계획서에서 앞으로 Phase 줄을 쓰지 않는다 · 옛 줄은 그대로** — 사람 «가) 모든 계획서에서 안 씀 (권장)»(2026-11-20 · 조정자 전달) · 계약 대상은 Phase 색인 · 판 올림(조정자 판단 · 위임 범위) |
| **변경 대상** | `skills/doc-impl/SKILL.md`(«Phase 를 닫을 때» 절 차례 3 과 그 아래 알림 둘 — 129~160 행 근처) |
| **변경 대상** | `documents/change_contract.common.yaml`(`phase-to-feature-plan` 첫 항목 — 대상을 계획서 · 짝 파일에서 Phase 색인 `{dir}/../feature_task.md` 로 · 둘째 항목 `what` 의 «방금 더한 변경이력 날짜» 한 마디) · `tests/test_change_contract.py`(`PhaseToFeaturePlan` — 링크를 계획서에 쓰던 시험을 색인 쪽으로) |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/040_relation.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(설계 [DD-RM-05]<!--r442485736559--> 의 `from_trigger` · `has` 예 — 예의 대상이 바뀐다 · 엔진 동작은 그대로) |
| **변경 대상** | `documents/Reference/change_contract_internals.md`(같은 예를 옮겨 둔 안내서 — Q-510 이 계획 밖으로 찾은 자리) |
| **고치지 않은 것(작업 단계)** | `documents/Guide/system_internals.md` — 한 줄을 더하자 `검사 D69` 문턱을 214 B 넘었다 · 그 문단은 엔진 사실이라 지금도 참이다 · 걷었다(2026-11-20 · 조정자에게 보고) |
| **변경 대상** | `documents/documentation_system/050_format.md`([체계 §5.1]<!--r682374265893--> 셋째 대상 문단에 «Phase 줄은 쓰지 않는다» 한 줄 — 그 밖의 절은 고치지 않는다) · `documents/documentation_system/Decisions/`(새 ADR 한 편 — 번호는 들일 때 `main` 의 다음 번호) · `documents/documentation_system/Decisions/README.md`(결정 지도 한 행) |
| **변경 대상** | `documents/Implementation/skills/doc_procedure/feature_task/`(새 Phase — skill) · `documents/Implementation/rule_monitoring/relation_checkers/feature_task/`(새 Phase — 계약) · `documents/Implementation/documentation_system/doc_rules/feature_task/`(새 Phase — 규격) · 세 계획서는 **frontmatter 만**(`updated` · `implements`) — 장부 발급: `Phase-skills.doc_procedure-277` · `Phase-rule_monitoring.relation_checkers-237` · `Phase-documentation_system.doc_rules-206` |
| **변경 대상** | `documents/documentation_system/Changelog/` · `documents/documentation_system/migration_table.md` · `.doccheck.json`(판 올림 차례 — 판 번호는 들일 때) |
| **변경 대상** | `documents/Works/feature_plan_phase_lines_q513/work_plan.md` · `work_task.md` · `walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md` · `documents/Project_Task/completed_*`(완료 항목 — 차수는 들일 때) · `documents/documentation_system/CHANGELOG.md`(생성물) · 각 Feature `feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/metrics.md` · `documents/Works/README.md` · `documents/.doc_provenance.json` · `.ledger/root/` |
| **고치지 않는 것** | 옛 Phase 줄 — 이 저장소 · 따르는 저장소의 계획서 변경이력에 이미 있는 줄은 **그때의 사실**이라 지우지 않는다 · [ADR-DS-0032](../../documentation_system/Decisions/ADR-DS-0032_feature_changelog_split.md)<!--r478453053325--> (박제) · `scripts/check_change_contract.py`(엔진 — 목록 · `has` 는 그대로 쓴다) |
| **제공 · 필요** | 제공 — 없음(새 이름 · 새 키 없음) · 필요 — skill `doc-impl` · `doc-edition` · 규격 [체계 §5.1]<!--r682374265893--> · [체계 §4.13.3]<!--r781179298565--> · 생성기 `gen_work_task_index.py` |
| **사슬 항목** | [DD-RM-05] 하나 — 예의 대상만 바뀐다(SDD 층 멈춤). 요구(`SR`)는 고치지 않는다 |
| **판 올림 예측** | 올림 — skill 차례 · 공통 계약 · 규격 문장이 바뀐다 · 따르는 저장소의 이행은 **없음**(옛 줄은 그대로 · 새 Phase 부터 안 쓴다 — 이행표 «이행 없음» 한 줄) |
| **검사 무게** | 보통 — `check_all` · 회귀(계약 시험) · 생성기 `gen_work_task_index.py --check` |
| **재료** | [Q-510 결과 보고](../feature_plan_changelog_q510/walkthrough.md)<!--r198389385008--> «남은 것» · [Q-510 계획서](../feature_plan_changelog_q510/work_plan.md)<!--r940224524584--> 4 절 다안 · [ADR-DS-0032](../../documentation_system/Decisions/ADR-DS-0032_feature_changelog_split.md)<!--r478453053325--> · `Analysis/feature_plan_coverage.md`(2026-08-15 사고) |
| **진척** | [work_task.md](work_task.md)<!--r136178743921--> · 결과는 [walkthrough](walkthrough.md)<!--r123849311354--> |
| **결정** | 위임 — 사람 «Q-512 부터 Q-516 을 묶음으로 병렬 진행하고자 함.» · 고른 답 «둘 묶음 · Q-512 보류 (권장)» · «위임 · Q-513 방식만 사람 (권장)»(2026-11-20 · 조정자 전달) — **«Phase 줄을 어디에 두나» 는 사람이 정한다** · 그 밖은 조정자 AI 세션이 정하고 진척의 «최종 평가 목록» 에 오른다 |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5)

---

## 1. 배경·목적

- Q-510(`v8.315`)이 «문턱을 넘은 Feature 계획서는 변경이력을 같은 폴더 `CHANGELOG.md` 로 옮긴다» 를 세웠다([체계 §5.1]<!--r682374265893--> 셋째 대상).
  - 그 계획서 4 절 다안(«Phase 줄을 걷고 Phase 색인에 맡긴다»)은 가안 위에 얹을 수 있어 그때 묻지 않고 남겼다.
- 이 항목은 그 위에 «Phase 를 닫을 때 계획서 변경이력에 Phase 링크 한 줄을 쓰지 않는다» 를 얹을지 정한다.
- 목적: 계획서가 자라는 **원인**을 끊는다 — 가안은 자란 뒤 옮기는 것이고, 이 안은 덜 자라게 한다.

## 2. Phase 줄은 지금 무엇을 하나

### 2.1 세 자리가 같은 Phase 를 적는다

| 자리 | 무엇을 갖나 | 누가 쓰나 |
|---|---|---|
| Phase 파일 `feature_task/phase_NN.md` | 제목 · 날짜 · 대기열 · 조율 문서 링크 · 무엇을 했나 · 작성자 | 사람 · AI |
| Phase 색인 `feature_task.md` | Phase 마다 한 행 — 제목 · 날짜 · 상태 · 링크 | **생성기**(`gen_work_task_index.py`) |
| 계획서 변경이력의 Phase 줄 | 날짜 · 대기열 · 링크 · 한 문장 요약 · 경위 링크 · 작성자 | 사람 · AI(`doc-impl` 차례 3) |

- 결과: Phase 줄이 갖는 것은 전부 Phase 파일에 있고, 링크와 날짜는 생성물 색인에도 있다 — 세 벌 가운데 손으로 쓰는 둘째 벌이다.
- 확신도: Phase 파일 한 편(`doc_procedure` Phase 276)과 그 Phase 줄을 맞대 보았다 — 전수는 대지 않았다.

### 2.2 크기 — Phase 줄이 변경이력에서 차지하는 몫 (2026-11-20 · 스냅샷)

| 계획서(또는 짝 파일) | 변경이력 | Phase 줄 | 몫 |
|---|--:|--:|--:|
| `doc_checker` `CHANGELOG.md` | 96,005 B | 41,508 B 이상 | 43% 이상 |
| `skills/doc_procedure` | 59,890 B | 32,107 B 이상 | 54% 이상 |
| `documentation_system/doc_rules` | 54,615 B | 23,003 B 이상 | 42% 이상 |

- 결과: 앞으로 Phase 줄을 안 쓰면 큰 계획서 둘의 변경이력이 자라는 빠르기가 **절반 안팎** 준다.
- 확신도: 여러 줄에 걸친 항목은 첫 줄만 세었다 — 그래서 «이상» 이다. 실제 몫은 더 크다.
- `doc_procedure` 계획서는 지금 71,910 B 다 — 문턱(103,000 B)까지 31 KB 남짓.

### 2.3 이 장치를 세운 까닭 — 2026-08-15 사고

- `Analysis/feature_plan_coverage.md`(박제): `doc_checker` 의 Phase 17 개 중 계획서가 아는 것이 7 개였고, 다섯은 «어디에도» 없었다.
- 그날 공통 계약 `phase-to-feature-plan` 이 섰다 — «Phase 를 더하면 그 계획서를 보라».
- 2026-09-26(엔진 `0.4.0`)에 «고쳤나» 대신 «가리키나»(`has: feature_task/{name}`)로 좁혔다 — frontmatter 만 고친 커밋 셋이 접혀 Phase 4 건이 계획서에 안 실렸다.
- **그 뒤 바뀐 것**: Phase 색인이 생성물이 되어 Phase 파일을 전수로 한 행씩 싣는다([체계 §4.13.3]<!--r781179298565-->) — «어디에도 없다» 는 이제 생기지 않는다.
- 결과: 사고가 겨냥한 것 가운데 «목록에 없다» 는 색인이 받는다. «계획서 첫 절 «지금 상태» 가 그 결과를 담나» 는 Phase 줄도 재지 않았다 — 이 안으로 잃는 것이 아니다.
- 확신도: 사고 기록과 계약 `note` 를 열어 확인했다. 색인이 전수로 싣는지는 생성기 실행 결과(`doc_checker` `feature_task.md`)로 보았다.

## 3. 무엇이 Phase 줄을 붙잡나 — 바꾸면 함께 바뀌는 곳

| 붙잡는 것 | 찾은 것 |
|---|---|
| skill | `doc-impl` «Phase 를 닫을 때» 절 차례 3 «계획서 변경이력에 그 Phase «링크» 한 줄» · 그 아래 알림 «3 은 «링크» 여야 한다» · «4 가 «변경이력 한 줄» 로 끝나지 않는다» |
| 변경 계약 | 공통 계약 `phase-to-feature-plan` 첫 항목(`from_trigger` 계획서 · 짝 파일 + `has`) · 둘째 항목 `what` 의 «변경이력 날짜» |
| 엔진 | `has` · 목록 `from_trigger` 를 쓰는 계약은 **이 항목 하나뿐**이다(이 작업공간 계약 파일 7 개 `grep`) |
| 설계 | [DD-RM-05]<!--r442485736559--> 의 키 표가 이 항목을 예로 든다 |
| 안내서 | `Reference/change_contract_internals.md` 예 · `Guide/system_internals.md` 703 행 |
| 시험 | `tests/test_change_contract.py` `PhaseToFeaturePlan` — 계획서에 링크를 쓰면 접히는지 잰다 |
| 규격 | [체계 §5.1]<!--r682374265893--> 셋째 대상 «그 뒤 새 줄은 `CHANGELOG.md` 맨 위에 쓴다» — Phase 줄을 직접 말하지 않는다 · 체계 본문에 Phase 줄 규칙은 없다(`grep`) |

- 계획 점검 물음 둘(Q-510 교훈 — «명령» 만이 아니라 «바꾸는 설정 키의 꼴» 에도 던진다):
  - 바꾸는 계약 항목을 예로 옮겨 둔 안내서 — 위 둘이다. 작업 단계에서 `grep phase-to-feature-plan` 으로 다시 센다.
  - 바꾸는 함수를 바꿔 끼우는 시험 — 엔진 함수는 안 바꾼다. 계약 시험 하나다.
- 확신도: 일곱 자리는 파일을 열어 확인했다.

### 3.1 계약을 어떻게 바꾸나 — 걷지 않고 대상을 색인으로 옮긴다

| 꼴 | 무엇 | 값 |
|---|---|---|
| **대상을 Phase 색인으로(권고)** | `from_trigger: "{dir}/../feature_task.md"` · `has: "feature_task/{name}"` — 색인을 다시 지었나를 Phase 를 쓰는 그 자리에서 묻는다 | 엔진 · `has` 가 계속 쓰인다 · 색인 행은 생성기가 쓰므로 사람 손이 안 든다 |
| 첫 항목을 걷는다 | 둘째 항목(frontmatter «고쳤나») 만 남긴다 | `has` · 목록 `from_trigger` 를 쓰는 계약이 0 이 된다 — Q-510 이 막 넓힌 엔진 기능이 죽은 칸이 된다 |

- 근거: `gen_work_task_index.py --check` 는 `check_all` 에서야 돈다. 계약은 hook 에서 바로 운다 — 색인을 잊으면 그 턴에 안다.
- 확신도: 색인 행이 `feature_task/phase_NN.md` 글자를 갖는 것은 `doc_checker` 색인에서 보았다. hook 이 생성물 대상을 `has` 로 읽을 때 걸리는 것이 없는지는 작업 단계 시험에서 확정한다(추정).

## 4. 따르는 저장소 — 읽기만 했다

| 저장소 | Feature 계획서 | Phase 링크를 가진 계획서 |
|---|--:|--:|
| `md_to_video` | 38 | 12 |
| `triangle_game` | 55 | 36 |
| `cloudflare_proj` | 2 | 2 |
| `firebase_proj` | 1 | 1 |

- 결과: 따르는 쪽 96 개 가운데 51 개가 Phase 줄을 쓰고 있다. 공통 계약을 함께 쓰므로 계약이 바뀌면 그쪽 hook 도 바뀐다.
- 결과: 옛 줄을 지우지 않으므로 **고칠 것이 없다** — 새 Phase 부터 안 쓰면 된다. 계약은 색인을 보므로 생성기를 돌리는 저장소라면 그대로 접힌다.
- 확신도: `<workspace>` 바로 아래 저장소를 `find` · `grep` 으로 셌다. 작업공간 밖은 세지 않았다. 따르는 쪽이 모두 색인 생성기를 돌리는지는 확인하지 않았다(추정 — 판 이행으로 같은 생성기를 받는다).

## 5. 안 — Phase 줄을 어디에 두나

| 안 | 무엇 | 좋은 점 | 값 |
|---|---|---|---|
| **가) 모든 Feature 계획서에서 앞으로 쓰지 않는다(권고)** | `doc-impl` 차례 3 을 «Phase 색인을 다시 짓는다» 로 바꾼다 · 계획서 변경이력은 계획서 자신을 고친 것만 남는다 · 옛 줄은 그대로 | 자라는 원인을 끊는다 — 큰 계획서 둘의 변경이력이 절반 안팎 덜 자란다 · 손으로 쓰는 둘째 벌이 사라진다 · 문턱에 닿는 날이 멀어진다 | 판 올림 · 새 ADR(2026-08-15 · 09-26 장치를 바꾼다) · SDD 층 멈춤(예 한 줄) · 계약 · 시험 · skill · 안내서 둘 |
| 나) 짝 파일로 옮긴 계획서만 쓰지 않는다 | 문턱을 넘어 `CHANGELOG.md` 를 둔 Feature 만 — 지금은 `doc_checker` 하나 | 바뀌는 계획서가 하나뿐이다 | **얻는 것이 거의 없다** — 짝 파일은 누적이라 `D69` 가 이미 침묵한다 · 줄이 갈 곳만 다르고 두 규칙이 갈린다 · 계약이 «짝 파일이 있으면» 을 갈라야 해 엔진에 조건이 든다 |
| 다) 지금은 하지 않는다 | 규칙을 안 바꾼다 · 문턱을 넘으면 Q-510 규칙대로 짝 파일로 옮긴다 | 판을 안 올린다 · 장치를 그대로 둔다 | 계획서는 계속 같은 빠르기로 자란다 · 트리거(둘째 계획서가 문턱을 넘음)가 와도 Q-510 규칙이 이미 받으므로 **이 항목을 다시 열 계기가 없다** — 사실상 닫는 것과 같다 |

- 권고: **가안**.
  - 근거: 2 절 — Phase 줄의 내용은 Phase 파일과 생성물 색인에 이미 있고, 그 장치가 겨냥한 «목록에 없다» 는 색인이 받는다.
  - 근거: 나안은 `D69` 가 이미 침묵하는 자리에만 걸려 풀 문제가 없다. 다안은 트리거가 와도 할 일이 Q-510 규칙으로 끝나 이 항목이 다시 열리지 않는다.
  - 근거: 따르는 저장소는 이행할 것이 없다 — 판은 올리되 이행표 칸은 «새 Phase 부터 안 쓴다 · 옛 줄은 그대로» 한 줄이다.
  - 확신도: 잃는 것이 «계획서만 열어도 최근 Phase 가 보인다» 는 근접성이다 — 진입점 `feature_task.md` 가 그 자리를 받는다고 본다. 사람이 계획서 변경이력을 Phase 목록으로 읽어 왔다면 그 값은 내가 재지 못했다(추정).
- 다안을 고르면 대기열 Q-513 을 «하지 않음» 으로 닫자고 권한다 — 트리거가 와도 할 일이 없다.

## 6. 차례 — 권고(가안)일 때

| # | 걸음 | 멈춤 |
|:-:|---|---|
| 1 | 사람의 답 받기(7 절 물음 1 — 조정자 AI 세션이 올린다) · «변경 대상» 을 답대로 고쳐 다시 보냄 | `Q-513 계획` |
| 2 | SDD 층 — [DD-RM-05] 키 표의 예를 Phase 색인 대상으로 · 커밋하지 않고 보고 | `Q-513 SDD 층` |
| 3 | 규격 · ADR — [체계 §5.1]<!--r682374265893--> 한 줄 · 새 ADR(번호는 들일 때) | 체계는 사슬 밖 — 조정자 판단 |
| 4 | 계약 · 시험 — `phase-to-feature-plan` 첫 항목 대상 · 둘째 항목 `what` · `PhaseToFeaturePlan` | — |
| 5 | skill · 안내서 — `doc-impl` 차례 3 과 알림 둘 · 안내서 둘 | — |
| 6 | 들이기 단계(«들이기 단계 시작» 뒤) — `main` 합침 · 회귀 · Phase 번호(장부) · 판 올림 · 마감 · 커밋 · fast-forward · push · `sync_all`(원래 작업 폴더) | — |

- 묶음 A(Q-514 · 515 · 516)와 겹칠 파일: 묶음 A 는 `number_ledger.py` · SR-208 · `SDD_skills §5` 를 고친다 — 이 계획의 `doc_procedure` 계획서 frontmatter 와 `030_SDD_skills` 가 겹칠 수 있다. 작업 단계 시작 때 줄 단위로 맞댄다.
- 판을 둘 다 올리면 판 걸음은 한 번에 하나다(조정자 지시).

## 7. 물음

| # | 누가 | 물음 | 권고 | 다른 답 |
|:-:|---|---|---|---|
| 1 | **사람** | Feature 계획서의 Phase 줄을 어떻게 하나 | **가) 모든 Feature 계획서에서 앞으로 쓰지 않는다(옛 줄은 그대로)** | 나) 짝 파일로 옮긴 계획서만 · 다) 지금은 하지 않음(Q-513 을 «하지 않음» 으로 닫음) |
| 2 | 조정자 | 계약을 어떻게 바꾸나 | 대상을 Phase 색인으로(3.1 절) | 첫 항목을 걷는다 |
| 3 | 조정자(물음 1 에 따름) | 판 · 따르는 저장소 | 가 · 나안이면 올림 · 이행 없음(이행표 한 줄) | 다안이면 안 올림(이 계획서 «판 올림 예측» 에 남긴다) |
| 4 | 조정자 | 번호 — 새 ADR 하나 · Phase 셋(`doc_procedure` · `relation_checkers` · `doc_rules`) | 장부로 발급(작업 단계 시작 때) · ADR 은 들일 때 `main` 의 다음 | — |

**사람에게 올릴 문장(조정자 AI 세션용 초안)**:

> Q-513 — Phase 를 닫을 때마다 Feature 계획서 변경이력에 Phase 링크 한 줄을 씁니다. 같은 내용이 Phase 파일과 생성기가 만드는 Phase 색인에 이미 있고, 큰 계획서 변경이력의 절반 안팎이 이 줄입니다.
> 어떻게 할까요 — 가) 모든 Feature 계획서에서 앞으로 안 씀 · 옛 줄은 그대로(권장) · 나) 변경이력을 짝 파일로 옮긴 계획서만(지금 하나 — 얻는 것이 거의 없음) · 다) 지금은 그대로(Q-513 을 «하지 않음» 으로 닫음)
> 가 · 나는 판을 올립니다 — 따르는 저장소는 할 일이 없습니다(새 Phase 부터 안 씀).
> 답 예시: «Q-513 계획 — 가)»

## 8. 결과

- 사람이 가안을 골랐고(«가) 모든 계획서에서 안 씀 (권장)»), 그대로 들였다 — 완료 790차 · `v8.316`.
- 계획과 달라진 것(`Guide/system_internals.md` 를 고치지 않음 등)과 남은 것은 [결과 보고](walkthrough.md)<!--r123849311354--> 가 갖는다.

## 변경이력

- **2026-11-20** — 마감 — 결과 절 · `status: closed`(Claude Opus 5.5).

- **2026-11-20** — 가안 확정 — «정한 안» · «판 올림 예측» · Phase 셋 번호(장부)(Claude Opus 5.5).

- **2026-11-20** — 착수 — 계획서(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| Phase 줄 | Phase 를 닫을 때 Feature 계획서 변경이력에 쓰는 그 Phase 링크 한 줄 |
| Phase 색인 | `feature_task.md` — 생성기가 Phase 파일마다 한 행을 쓰는 목록 |
| 짝 파일 | 계획서와 같은 폴더에 두는 변경이력 파일 `CHANGELOG.md` |
| 문턱 | `검사 D69` 가 우는 바이트(103,000) |
| `has` | 변경 계약의 키 — 대상 파일의 지금 내용에 그 글자가 있으면 접는다 |
| 근접성 | 필요한 기록이 같은 파일에 함께 와야 읽힌다는 원칙 |
| 판 올림 | 규격이 바뀌어 규격버전 번호를 올리는 일 |
