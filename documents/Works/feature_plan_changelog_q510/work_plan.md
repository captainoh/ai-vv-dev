---
type: work_plan
updated: 2026-11-20
status: closed
tag: t940224524584
---

# Feature 계획서 변경이력의 자리 — Q-510 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | [Q-510](../../Project_Task/completed_781_810/entry_2026-11-20_q510_feature_changelog_split.md)<!--r181964704596--> `doc_checker` 의 Feature 계획서를 나눌지 · 어떻게 나눌지 정한다 |
| **왜 지금** | 트리거(«그 계획서를 다음에 고칠 때»)는 아직 오지 않았다 — 사람이 알고 연다(2026-11-20 «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.») |
| **정한 안** | **가) 같은 폴더 짝 파일로 «분리만» · i) `D69` 가 운 계획서만** — 사람 «가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)»(2026-11-20 · 조정자 전달) |
| **변경 대상** | `documents/documentation_system/050_format.md`([체계 §5.1]<!--r682374265893--> «변경이력 분리» 예외 — 100 행 «대상» 칸에 셋째 대상 한 마디 · 113 행 «분리만» 표 예에 Feature 계획서 한 마디 · 119 행 «단일 파일에서는 여전히 금지다» 아래 조건 한두 줄(`D69` 가 울 때 · 같은 폴더 · 계획서에 가리킴 한 줄) — 그 밖의 절은 고치지 않는다) |
| **변경 대상** | `documents/documentation_system/Decisions/`(새 ADR 한 편 — [ADR-DS-0007](../../documentation_system/Decisions/ADR-DS-0007_changelog_placement.md)<!--r219697160942--> 이 «뒤집으려면 새 ADR» 이라 적었다 · 번호는 들일 때 `main` 의 다음 번호 — ADR 은 장부 종류에 없다) · `documents/documentation_system/Decisions/README.md`(결정 지도 한 행) |
| **고치지 않은 것** | `scripts/check_docs.py` — 짝 파일 이름을 `CHANGELOG.md` 로 정하자 폴더 규칙(`검사 L1`)이 이미 어느 폴더에서나 받았다(`CHANGELOG_FILE` · 작업 단계 2026-11-20) |
| **변경 대상** | `scripts/check_change_contract.py` · `documents/change_contract.common.yaml`(공통 계약의 `has` 가 계획서 «또는» 짝 변경이력 파일에서 Phase 링크를 찾는다 — 엔진 0.4.0 은 대상 하나만 받는다) |
| **변경 대상** | `skills/doc-impl/SKILL.md`(차례 3 «계획서 변경이력에 그 Phase 링크 한 줄» — 짝 파일이 있으면 그쪽) |
| **변경 대상** | `tests/test_change_contract.py`(`doc_checker` 계획서 경로를 직접 쓴다 — 454 행) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력 구역을 짝 파일로 옮기고 그 자리에 가리킴 한 줄) · `documents/Implementation/rule_monitoring/doc_checker/CHANGELOG.md`(새 파일 — 이름은 다른 계열이 쓰는 `CHANGELOG.md`) |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(새 Phase — 검사기 · 나누기) · `documents/Implementation/rule_monitoring/relation_checkers/feature_task/`(새 Phase — 계약 엔진) · `documents/Implementation/rule_monitoring/relation_checkers/feature_plan.md`(변경이력 한 줄) · `documents/Implementation/documentation_system/doc_rules/feature_task/`(새 Phase — 규격) · `documents/Implementation/documentation_system/doc_rules/feature_plan.md`(**변경이력 맨 위 한 줄뿐** — 새 Phase 링크 · 계약 `has` 몫 · 본문 · frontmatter 의 `implements` 는 안 고친다) · `documents/Implementation/skills/doc_procedure/feature_task/`(새 Phase — skill) · `documents/Implementation/skills/doc_procedure/feature_plan.md`(**변경이력 맨 위 한 줄뿐** — 같은 까닭 · `updated` 날짜만 함께) — Phase 번호는 장부 |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/040_relation.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(계약 엔진 설계 [DD-RM-05]<!--r442485736559--> — `8a15ae09` 로 커밋) |
| **변경 대상** | `documents/Reference/change_contract_internals.md` · `documents/Guide/system_internals.md`(**계획 밖 · 들이기 전 더함** — 계약 엔진의 `from_trigger` · `has` 를 설명하는 안내서에 목록 꼴 한 마디 · 조정자 «Q-510 계획 밖 안내서 — 고침» 2026-11-20) |
| **변경 대상** | `documents/documentation_system/Changelog/` · `documents/documentation_system/migration_table.md` · `.doccheck.json`(판 올림 차례 — 판 번호는 들일 때) |
| **변경 대상** | `documents/Works/feature_plan_changelog_q510/work_plan.md` · `documents/Works/feature_plan_changelog_q510/work_task.md` · `documents/Works/feature_plan_changelog_q510/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md` · `documents/Project_Task/completed_*`(완료 항목 — 차수는 들일 때) · `documents/documentation_system/CHANGELOG.md`(생성물) · 각 Feature `feature_task.md`(Phase 색인 — 생성물) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Traceability.md` · `documents/metrics.md` · `documents/Works/README.md` · `documents/.doc_provenance.json` · `.doc_warnings.json`(`D69` 한 건이 준다) · `.ledger/root/` |
| **제공 · 필요** | 제공 — 새 `type` 값 쓰임 자리(`changelog` 를 `Implementation` 에서 받는다) · 짝 파일 이름 하나(작업 단계 확정) · 필요 — skill `doc-split`(나누지 않는 것 판정) · `doc-impl` · `doc-edition` · 규격 [체계 §5.1]<!--r682374265893--> · [체계 §4.13.2]<!--r263143846134--> · 검사 `D69`([DD-RM-86]<!--r252669589737-->) |
| **사슬 항목** | [DD-RM-05] 하나 — 계약 엔진의 `has` 를 넓힐 때(SDD 층 멈춤). 요구(`SR`)는 고치지 않는다 |
| **판 올림 예측** | 올림 — 규격 문장 · 검사기 · 계약이 바뀐다 · 범위 i 라 따르는 저장소의 이행은 없다(이행표 «문턱을 넘으면 뗀다» 한 줄) |
| **검사 무게** | 보통 — `check_all` · 회귀(계약 · 검사기 시험) · 나눈 계획서는 `split_verify.py` 대신 링크 · `검사 R2` 로 맞댄다 |
| **재료** | [문서 나누기 결과 보고](../doc_split_q495/walkthrough.md)<!--r992408017227--> «남은 것» · [Q-495 계획서](../doc_split_q495/work_plan.md)<!--r147527759488--> 3.2 · 4.2 절(문서 B 분석) · [ADR-DS-0007](../../documentation_system/Decisions/ADR-DS-0007_changelog_placement.md)<!--r219697160942--> |
| **진척** | [work_task.md](work_task.md)<!--r969690755984--> · 결과는 [walkthrough](walkthrough.md)<!--r198389385008--> |
| **결정** | 위임 — 사람 «Q-510, Q-511 을 묶음 또는 병렬로 진행 하고자 함.» · 고른 답 «두 묶음 병렬 (권장)» · «위임 · Q-510 방식만 사람 (권장)»(2026-11-20 · 조정자 전달) — **«변경이력을 어디 두나 · 어떻게 나누나» 는 사람이 정한다** · 그 밖은 조정자 AI 세션이 정하고 진척의 «최종 평가 목록» 에 오른다 |

**최종 업데이트:** 2026-11-20 · **작성자:** Claude (Opus 5.5)

---

## 1. 배경·목적

`검사 D69` 는 고쳐 나가는(갱신형) 문서가 103,000 바이트를 넘으면 울고, 나눌지는 사람이 정한다.
`doc_checker` 의 Feature 계획서가 그 문턱을 넘었다.
그런데 몸집이 본문이 아니라 **누적 변경이력**이라 skill `doc-split` 몫이 아니다 — 그 skill 은 «누적 이력은 나누지 않는다» 로 가르고, 누적 구역을 나누는 법은 [체계 §4.13.2]<!--r263143846134--> 로 보낸다.

그래서 이 일의 물음은 «이 문서를 나누나» 가 아니라 **«Feature 계획서의 변경이력을 어디에 두나»** 다.
규칙을 바꾸면 그 규칙을 따르는 모든 Feature 계획서에 걸린다 — 그 수를 2 절에 센다.

- 자리: `Works/feature_plan_changelog_q510/` — skill `doc-place` 로 판정했다(2026-11-20).
  - 근거: 이 일은 규칙을 정해 적용하면 끝난다(종료) · 고칠 자리가 Feature 넷과 체계로 갈린다(조율형 · [체계 §4.8.8]<!--r135776853986-->) · 병렬 묶음의 계획 단계라 Phase 번호를 아직 받지 않았다.

**2026-11-20 잰 값**(그날의 셈 — 다시 세지 않는다 · 작업 원칙 [WP-21]<!--r476959438020-->):

| 무엇 | 값 |
|---|---|
| 계획서 전체 | 134,399 B |
| 그중 변경이력 구역(`## 변경이력` ~ 용어 요약표 앞) | 94,654 B — **약 70%** |
| 변경이력을 뺀 본문 | 약 39.7 KB — 문턱의 40% 남짓 |
| 변경이력 항목 수 · 기간 | 201 줄 · 2026-08-06 ~ 2026-11-20 — 201 줄 모두 `feature_task/phase_*` 링크를 갖는다 |
| 같은 Feature 의 Phase 색인(`feature_task.md` · 생성물) | 31,703 B — Phase 마다 제목 · 날짜 · 링크 한 행 |

- 결과: 변경이력 한 줄은 거의 «Phase 하나를 열었다 + 요지 + 경위 링크» 다. Phase 색인(생성물)이 이미 Phase 마다 제목 · 날짜 · 링크를 갖는다.
- 결과: 본문은 [doc_checker 계획서 §9] 가 «여기서 끝났다» 로 닫아 더 자라지 않는다 — 자라는 것은 변경이력뿐이다.
- 확신도: 바이트는 `wc -c` 로, 항목 수는 `^- **20` 줄 수로 셌다. 구역 경계는 제목 줄로 자른 어림이다.

## 2. 같은 꼴이 어디 더 있나 — 규칙을 바꾸면 걸리는 곳

### 2.1 이 저장소 — Feature 계획서 19 개

크기 위 셋(2026-11-20 · 스냅샷):

| 계획서 | 전체 | 변경이력 | 변경이력 몫 |
|---|--:|--:|--:|
| `rule_monitoring/doc_checker` | 134,399 B | 94,704 B | 70% |
| `skills/doc_procedure` | 70,662 B | 59,142 B | 84% |
| `documentation_system/doc_rules` | 57,924 B | 54,218 B | 94% |

- 나머지 16 개는 40,031 B 이하다.
- 자라는 빠르기(git 이력 · 그날 마지막 커밋의 크기):

| 계획서 | 2026-09-20 | 2026-10-20 | 2026-11-20 |
|---|--:|--:|--:|
| `doc_checker` | 102,719 B | 112,534 B | 134,399 B |
| `doc_procedure` | 39,779 B | 45,962 B | 70,662 B |
| `doc_rules` | 40,652 B | 48,141 B | 57,924 B |

- 결과: `doc_procedure` 는 지난 달 빠르기(약 25 KB/달)면 **두 달 안팎**에 문턱을 넘는다. `doc_rules` 는 그보다 늦다.
- 확신도: 빠르기는 석 점으로 그은 어림이라 추정이다 — 묶음 작업이 몰린 달은 빨라진다.

### 2.2 따르는 저장소 — 읽기만 했다

| 저장소 | Feature 계획서 | 가장 큰 것 |
|---|--:|--:|
| `md_to_video` | 38 | 62,475 B |
| `triangle_game` | 55 | 57,289 B |
| `cloudflare_proj` | 2 | 39,268 B |
| `firebase_proj` | 1 | (작다) |

- 결과: 따르는 저장소에 문턱을 넘은 계획서는 **없다**.
- 결과: 규칙을 «처음부터 모든 계획서에» 걸면 이 저장소 19 개 + 따르는 쪽 96 개가 이행 대상이 된다. «문턱을 넘을 때» 로 걸면 지금 이행 대상은 이 저장소 1 개다.
- 확신도: `<workspace>` 바로 아래 저장소를 `find` 로 셌다. 작업공간 밖의 따르는 저장소는 세지 않았다.

## 3. 무엇이 이 계획서를 붙잡나 — 규칙을 바꾸면 함께 바뀌는 곳

Q-495 계획서 3.2 절이 넷을 찾았다. 이번에 열어 다시 확인하고 둘을 더했다.

| 붙잡는 것 | 찾은 것 |
|---|---|
| 규격 | [체계 §5.1]<!--r682374265893--> «변경이력 분리는 단일 파일에서는 여전히 금지다» — 예외는 «폴더가 된 문서» 와 «누적 구역이 커진 문서»([체계 §4.13.2]<!--r263143846134--> · `Project_Task` 를 위해 넓힌 것) |
| 결정 기록 | [ADR-DS-0007](../../documentation_system/Decisions/ADR-DS-0007_changelog_placement.md)<!--r219697160942--> 머리글 «뒤집으려면 새 ADR 을 쓴다» · 근거 «근접성이 색인보다 낫다» (이번에 더함) |
| 폴더 규칙 | `check_docs.py` 의 `FOLDER_TYPES["Implementation"]` 에 `changelog` 가 **없다** — 옆 파일로 떼면 `검사 L1` 이 운다 · `FILENAME_TYPES` 에도 짝 이름이 없다 |
| 변경 계약 | 공통 계약의 `from_trigger: "{dir}/../feature_plan.md"` + `has: "feature_task/{name}"` — 변경이력을 떼면 옛 Phase 를 고칠 때마다 이 항목이 운다. **엔진 0.4.0 은 `has` 대상을 하나만 받는다**(이번에 더함 — 그래서 엔진 · 설계 [DD-RM-05] 가 걸린다) |
| skill | `doc-impl` 차례 3 «계획서 변경이력에 그 Phase «링크» 한 줄» |
| 시험 | `tests/test_change_contract.py` 가 `doc_checker` 계획서 경로를 직접 쓴다 |

- 계획 점검 물음 둘:
  - 바꾸는 진입점 · 명령을 설명하는 안내서 — 새 명령이 없다. `Guide/` 에 Feature 계획서 변경이력 자리를 적은 문장은 작업 단계에서 `grep` 으로 다시 본다.
  - 바꾸는 함수를 바꿔 끼우는(mock) 시험 — 계약 엔진의 `has` 처리 함수를 바꾸면 `tests/test_change_contract.py` 가 그 자리다.
- 확신도: 여섯 자리는 코드 · 규격 문장을 열어 확인했다. 그 밖에 없는지는 작업 단계에서 `grep "변경이력"` 으로 다시 센다.

## 4. 안 — 변경이력을 어디 두나

| 안 | 무엇 | 좋은 점 | 값 |
|---|---|---|---|
| **가) 짝 파일로 «분리만»(권고)** | 계획서 옆 같은 폴더에 변경이력 파일 하나(`type: changelog` · 누적)를 두고 구역을 통째로 옮긴다. 계획서에는 그 파일을 가리키는 한 줄 | 같은 폴더라 **`feature_task/phase_NN.md` 상대 링크가 그대로 산다** · 짝 파일은 누적이라 `D69` 가 침묵한다 · 규격에 이미 «분리만» 꼴이 있다(`SyRS` 변경이력) | 규격 예외를 하나 넓힌다 · 새 ADR · 검사기 · 계약 엔진 · skill 이 함께 바뀐다 · 판 올림 |
| 나) 구간 박제 | 계획서에는 최근 변경이력만 두고 옛 줄을 `changelog_<시작>_<끝>.md` 구간 파일로 굳힌다(`Project_Task` 완료 구역 꼴) | 최근 줄이 계획서에 남아 근접성을 덜 잃는다 | 구간 경계 규칙 · 색인이 새로 든다 · 계약은 구간 파일 여럿을 봐야 한다 — 가안보다 무겁다 |
| 다) Phase 줄을 걷고 Phase 색인에 맡긴다 | 앞으로 Phase 를 연 줄은 계획서 변경이력에 쓰지 않는다(생성물 Phase 색인이 그 몫) · 옛 201 줄은 가안처럼 짝 파일로 | 자라는 원인을 끊는다 — 계획서 변경이력은 계획서 자신을 고친 것만 남는다 | `doc-impl` 차례 3 과 계약 `has` 를 **걷는다** — 2026-08-15 «계획서가 Phase 를 모른다» 사고로 세운 장치라 그 판단을 뒤집는다 |
| 라) 지금은 그대로 | 나누지 않고 `D69` 를 경고 기준선에 둔다 | 규칙을 안 바꾼다 · 판을 안 올린다 | `D69` 가 계속 운다 · 계획서가 달마다 10 ~ 20 KB 자란다 · `doc_procedure` 가 곧 같은 자리에 온다 |

**적용 범위**(가 · 나 · 다안에 붙는 둘째 물음):

| 범위 | 무엇 | 값 |
|---|---|---|
| **i) 문턱을 넘을 때(권고)** | `D69` 가 운 계획서만 뗀다 — 지금은 `doc_checker` 하나 | 계약 엔진이 «계획서 또는 짝 파일» 둘을 봐야 한다 · 따르는 저장소 이행 **0 건** |
| ii) 처음부터 모든 계획서 | [체계 §4.13.2]<!--r263143846134--> 처럼 «커지면» 이 아니라 «처음부터» | 계약은 짝 파일 하나만 보면 된다 · 이행 대상이 이 저장소 19 개 + 따르는 쪽 96 개 |

- 권고: **가안 · 범위 i**.
  - 근거: [체계 §4.13.2]<!--r263143846134--> 가 «처음부터» 를 고른 까닭은 «문턱을 넘는 날 링크를 전부 `../` 로 올려야» 해서였다. 짝 파일은 **같은 폴더**라 그 비용이 없다 — 그 근거가 여기서는 서지 않는다.
  - 근거: [ADR-DS-0007](../../documentation_system/Decisions/ADR-DS-0007_changelog_placement.md)<!--r219697160942--> 이 지킨 «근접성» 은 Feature 계획서에서 이미 Phase 색인(생성물)이 받고 있다 — 변경이력 줄 대부분이 그 색인 행과 같은 Phase 를 가리킨다.
  - 근거: 범위 i 면 따르는 저장소는 이행할 것이 없다 — 판은 올리되 이행표 칸은 «문턱을 넘으면 뗀다» 한 줄이다.
  - 확신도: 엔진에 «또는» 을 넣는 값은 코드를 열기 전이라 추정이다 — 작으면 `_from_trigger` 둘레 몇 줄, 크면 계약 꼴 자체를 넓힌다. 작업 단계 SDD 층에서 확정한다.
- 다안은 가안 위에 얹을 수 있다 — 따로 물으면 판단이 둘로 갈려 이번에는 묻지 않고 «남은 것» 후보로 둔다.

## 5. 차례 — 권고(가 · i)일 때

| # | 걸음 | 멈춤 |
|:-:|---|---|
| 1 | 사람의 답 받기(6 절 물음 1 · 2 — 조정자 AI 세션이 올린다) · «변경 대상» 을 답대로 고쳐 다시 보냄 | `Q-510 계획` |
| 2 | SDD 층 — 계약 엔진 설계 [DD-RM-05] 의 `has` 문장(«또는 짝 파일») · 커밋하지 않고 보고 | `Q-510 SDD 층` |
| 3 | 규격 · ADR — [체계 §5.1]<!--r682374265893--> 예외 셋째 대상 · 새 ADR(번호는 장부) | 체계는 사슬 밖 — 조정자 판단 |
| 4 | 코드 — `FOLDER_TYPES` · `FILENAME_TYPES` · 계약 엔진 · 공통 계약 · 시험 | — |
| 5 | skill — `doc-impl` 차례 3 | — |
| 6 | 나누기 — `doc_checker` 계획서 변경이력을 짝 파일로 옮긴다(문장 그대로) · 링크 · `검사 R2` 로 맞댐 | — |
| 7 | 들이기 단계(«들이기 단계 시작» 뒤) — `main` 합침 · 회귀 · Phase 번호(장부) · 판 올림 · 마감 · 커밋 · 앞으로 감기 · push | — |

## 6. 물음

| # | 누가 | 물음 | 권고 | 다른 답 |
|:-:|---|---|---|---|
| 1 | **사람** | Feature 계획서의 변경이력을 어디에 두나 | **가) 같은 폴더 짝 파일로 «분리만»** | 나) 구간 박제 · 다) Phase 줄을 걷고 Phase 색인에 맡김 · 라) 지금은 그대로(`D69` 를 기준선에) |
| 2 | **사람** | 어디까지 거나 | **i) `D69` 가 운 계획서만(지금은 `doc_checker` 하나)** | ii) 처음부터 모든 Feature 계획서(이 저장소 19 · 따르는 쪽 96) |
| 3 | 사람(물음 1 · 2 에 따름) | 판을 올리나 · 따르는 저장소는 무엇을 하나 | 가 · 나 · 다안이면 **올림** — 범위 i 면 따르는 쪽 이행 없음(이행표 «문턱을 넘으면 뗀다») · 범위 ii 면 96 개 이행 | 라안이면 안 올림(이 계획서 «판 올림 예측» 에 그 판단을 남긴다) |
| 4 | 조정자 | 번호 — 새 ADR 하나 · Phase 넷(`doc_checker` · `relation_checkers` · `doc_rules` · `doc_procedure`) | 장부로 발급(작업 단계 시작 때) | — |

**사람에게 올릴 문장(조정자 AI 세션용 초안)**:

> Q-510 — `doc_checker` 의 Feature 계획서(134 KB)는 70% 가 변경이력입니다. Feature 계획서 변경이력의 자리를 정해 주십시오.
> (1) 어디에 두나 — 가) 같은 폴더 짝 파일로 옮김(권장) · 나) 옛 줄만 구간 파일로 굳힘 · 다) 앞으로 Phase 줄을 안 씀 · 라) 지금은 그대로
> (2) 어디까지 — i) 문턱을 넘은 계획서만 · 지금은 하나(권장) · ii) 모든 Feature 계획서 처음부터(115 개)
> 가 · 나 · 다는 판을 올립니다 — i 면 따르는 저장소는 할 일이 없습니다.
> 답 예시: «Q-510 계획 — 가) · i)»

## 7. 결과

- 사람이 가 · i 를 골랐고(«가) 같은 폴더 짝 파일 (권장)» · «i) 문턱 넘은 것만 (권장)»), 그대로 들였다 — 완료 787차 · `v8.315`.
- 계획과 달라진 것과 남은 것은 [결과 보고](walkthrough.md)<!--r198389385008--> 가 갖는다.

## 변경이력

- **2026-11-20** — 마감 — 결과 절 · `status: closed`(Claude Opus 5.5).

- **2026-11-20** — 착수 — 계획서(Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 누적 변경이력 | 새 줄만 더하고 옛 줄은 고치지 않는 «이 문서가 어떻게 바뀌었나» 구역 |
| 분리만 | 변경이력을 옆 파일 하나로만 떼는 꼴 — 로그 여럿으로 쪼개지 않는다 |
| 짝 파일 | 계획서와 같은 폴더에 두는 변경이력 파일 |
| 구간 박제 | 옛 줄을 번호 구간 파일로 옮겨 굳히는 꼴 — `Project_Task` 완료 구역이 그렇다 |
| Phase 색인 | `feature_task.md` — 생성기가 Phase 파일마다 한 행을 쓰는 목록 |
| 문턱 | `검사 D69` 가 우는 바이트(103,000) |
| 근접성 | 필요한 기록이 같은 파일에 함께 와야 읽힌다는 원칙 |
| 판 올림 | 규격이 바뀌어 규격버전 번호를 올리는 일 |
