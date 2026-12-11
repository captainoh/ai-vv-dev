---
type: work_plan
updated: 2026-12-11
status: closed
tag: t277826535632
---

# skill 길로 들인 project 에 경고 기준선이 서지 않아 `hook H8` 이 늘 조용하다 `Q-589` — 계획

> **닫았다(2026-12-11)** — 계획 승인 «Q-591 · Q-578 · Q-589 계획 승인 — 모두 권고대로.» · «Q-589 OCD 승인» · «Q-589 SyRS 승인 · 원천 표 대상 추가» · «Q-589 SDD 승인 · 설계 진입 파일 대상 추가»(사람의 원문 · 조정자 전달) · 결과는 [walkthrough](walkthrough.md)<!--r409990269112--> · 완료 878차 · 판 `v8.340`.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-589` — 착수 때(2026-12-11) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 닫을 때(2026-12-11) [878차 완료 항목](../../Project_Task/completed_871_900/entry_2026-12-11_q589_seed_warning_baseline.md)<!--r922293467148--> 이 그 닻을 이었다 · 등록 때의 행 전문은 커밋 `cc1b57c7b` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 닫았다(2026-12-11) — 착수 `1276551b8` · 계획 `eb2950ebe` · 운용 `ded3c9709` · 요구 `32516de32` · 설계 `a8993d74f` · 코드 `b50dc6bdb` · 판 `6d540b7ab` · 들이기 |
| **승인** | 2026-12-11 · 사람의 원문 «Q-591 · Q-578 · Q-589 계획 승인 — 모두 권고대로.»(조정자 전달) — 물음 1 (a)+(d) · 2 요구 신설 둘 · 3 `OC-0013` 한 단계 · 4 판 한 판 올림 |
| **변경 대상** | 계획 단계 — `documents/Works/seed_warning_baseline_q589/work_plan.md` · `documents/Works/seed_warning_baseline_q589/work_task.md` · `documents/Works/seed_warning_baseline_q589/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 지움).<br>작업 단계(권고안 기준 · 고칠 안만) — 운용 `documents/OCD/000_OCD_ai_agent_skills/060_adopt_publish.md` · `documents/OCD/CHANGELOG.md` · 요구 `documents/SyRS/000_SyRS_ai_agent_skills/015_chain_seed.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 표 한 행 · 2026-12-11 대상 추가) · `documents/SyRS/CHANGELOG.md` · `documents/Traceability.md`(이행 선언 행) · 설계 `documents/SDD/020_SDD_rule_monitoring.md`(`implements:` 하나 · 2026-12-11 대상 추가) · `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · `documents/SDD/030_SDD_skills.md`(`implements:` 하나 · 2026-12-11 대상 추가) · `documents/SDD/030_SDD_skills/050_procedures.md` · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `documents/SDD/040_SDD_documentation_system/031_seed.md` · `documents/SDD/040_SDD_documentation_system/CHANGELOG.md` · 코드 `scripts/check_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · 시험 `tests/test_check_docs.py` · skill `skills/doc-seed/SKILL.md`(본문만) · 규격 `documents/documentation_system/051_checks.md` · 판 `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/migration_table.md` · `.doccheck.json` · Phase `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_329.md` · `documents/Implementation/skills/doc_procedure/feature_task/phase_319.md` 와 그 진입점 `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/Implementation/skills/doc_procedure/feature_task.md`(색인 — 생성기) · Feature 계획서 `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md` · `documents/Implementation/skills/doc_procedure/feature_plan.md`(변경이력 한 줄씩 · 2026-12-11 들이기 때 대상 추가).<br>판 올림(들이기) — `documents/documentation_system/Changelog/change_log_2026-12-11_v8.340_seed_warning_baseline.md` · `.doccheck.json` · `documents/documentation_system/CHANGELOG.md`(색인 — 생성기) · `documents/documentation_system/migration_table.md`(칸 하나 — 생성기가 줄을 세운다) · `scripts/check_docs.py`(`CODE_SINCE` 한 행).<br>공유 파일(생성물 · 기준선 · Tag 사전 · 대기열 · 완료 이력)은 들이기 단계에서만 |
| **사슬 층** | 운용(`OCD`) → 요구(`SyRS`) → 설계(`SDD`) 세 층 · 시험 계획은 고치지 않는다(4 절) — 층마다 멈춤 «Q-589 <층> 멈춤» |
| **사슬 항목** | 고치는 것 `OC-0013` · `DD-RM-26` · `DD-DS-13` · 설계 절 [심기절차]<!--r230790445721--> · 신설 요구 둘 `SR-263`(요구 A) · `SR-264`(요구 B) — 장부 발급 2026-12-11 |
| **제공 · 필요** | 제공 — `검사 D35` 의 다섯째 자리(`documents/.doc_warnings.json` 이 있나) · 알림 이름 `D35.why_warning_baseline`(가칭) · `doc-seed` 5 절의 기준선 걸음 · 필요 — `check_docs.REQUIRED_CONFIGS` · `check_docs.count_warnings` · `check_docs.BASELINE_NAME` · `check_all.d35_gaps`(이미 있다) |
| **필요한 번호** | 장부 발급(2026-12-11 · 조정자 «작업 단계 시작») — 요구 A `SR-263` · 요구 B `SR-264` · Phase `Phase-rule_monitoring.doc_checker-329` · `Phase-skills.doc_procedure-319` · 운용은 새 번호 없음(`OC-0013` 에 한 단계) |
| **판 올림 예측** | 올림 한 판 — `검사 D35` 가 재는 자리가 늘어 체계 §5.6 표(`051_checks.md`)가 바뀐다 · 확신도: 권고안을 고를 때의 추정이다(8 절) |
| **검사 무게** | 무거움 — 검사기 · 알림 문장 두 언어 · 시험 · 사슬 세 층 · 규격 · 판 올림 · `check_all` 13단계(회귀 시험)가 돈다 |
| **겹침** | 묶음 가(`scripts/number_ledger.py` · `doc-work` 착수 절차) · 나(표면 검토 `C2`)와 코드가 겹치지 않는다(추정 — 두 묶음의 계획서가 아직 «변경 대상» 을 채우기 전이다) · `skills/doc-seed/SKILL.md` 는 대기열 `Q-582`(skill 설명 줄이기)도 건드린다 — 이 묶음은 `description` 줄을 고치지 않고 본문만 고친다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261211-3` · 가지 `aas-worker-20261211-3` · 바탕 `f63abc104` · 착수 때 원래 작업 폴더 `main`(`cc1b57c7b` · 묶음 가 · 나의 착수)을 합쳤다 · 착수 커밋 `1276551b8` · 병렬 가지(`Q-591` · `Q-578` 묶음과 함께 연다 · 착수 차례 셋째 · 들이기 순서 셋째) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r467094488451--> · 결과는 [walkthrough](walkthrough.md)<!--r409990269112--> |
| **작성** | 2026-12-11 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261211_3 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-589` — 무엇을 바라나

**대기열 행의 요지**(등록 2026-12-10 · 행 전문은 커밋 `cc1b57c7b` 의 `documents/Project_Task.md`):

- skill 길(`doc-adopt` → `doc-seed`)로 들인 project 에도 경고 기준선이 서게 해, `hook H8` 이 처음부터 회귀를 재게 한다.
- 두 skill 에는 `check_docs.py --update-baseline` 걸음이 없고(안내 [새 작업공간에 들이기](../../Guide/adopt_in_new_workspace.md)<!--r915970382932--> 4-4 절에만 있다), `hook H8` 은 기준선이 없으면 빈 목록을 낸다(«없다» 와 «0건» 은 다르다 — 설계된 동작).
- 지금 깨지는 것: skill 길로 들인 project 의 `hook H8` 이 늘 조용하다(통과로 보인다).
- 고칠 자리 후보(판정은 열 때): `doc-seed` 마감 차례에 걸음 · `scripts/seed_docs.py` 가 심은 직후 기준선 · `hook H8` 이 «기준선 없음» 을 한 번 알림.
- 열 때 `doc-syrs` 로 요구를 먼저 본다 — «채택한 project 에서 `hook H8` 이 처음부터 잰다» 는 새 보장이 될 수 있다.
- 출처: Mac 재측정(2026-12-10)의 `hook H8` 빈 통과를 [공개 내보내기 안내 보완 계획서](../public_export_guide_q585_q587/work_plan.md)<!--r793551600409--> 4.3 절이 회차 밖으로 넓혀 판정했다.
- 등록 경위: 조정자(위임) «묶음 다 계획 승인(위임)» — 사람의 위임 원문은 [완료 876차](../../Project_Task/completed_871_900/entry_2026-12-10_q579_en_seed_residue.md)<!--r330793819567--> 의 «사람의 원문» 줄이 갖는다.

**사람의 원문**(2026-12-11 · 조정자 AI 세션 창 · 조정자 전달): «Q-578 에서 Q-591을 묶음으로 병렬진행할 후보들을 분석해줘.» → «가·나·다 열기».

**조정 쪽 판단**(사람의 원문이 아니다): 첫 물결 가 `Q-591` · 나 `Q-578` · 다 `Q-589` · 들이기 순서 가 → 나 → 다 · 사람은 묶음 셋을 여는 것만 답했고 위임에는 답하지 않았다 — 위임 없음 · 고칠 자리는 이 계획서에서 후보를 비교해 권고와 함께 올리고 사람이 «Q-589 계획 승인» 에서 고른다.

**방안 칸을 먼저 봤다**(`doc-work §1.6`) — 등록(2026-12-10) 뒤 이 자리의 재료를 만든 작업은 없다.
`검사 D35` 와 `check_all` 요약의 «갖춰야 할 것이 없다» 줄은 등록 «전» 부터 있었는데, 대기열 행의 후보 셋에 들지 않았다 — 2 절이 이것을 넷째 후보로 더한다.

## 2. 재현 — 무엇이 조용한가

**스크래치 폴더에 도구형 project 를 심어 쟀다**(2026-12-11 · 이 가지 `1276551b8` 의 도구).
`doc-seed` 5 절의 2)~5) 걸음(심기 · Tag · 생성물 셋)을 그 차례로 돌렸다.

| 무엇을 봤나 | 결과 |
|---|---|
| `documents/.doc_warnings.json` | **없다** — seed 도구도, 2)~5) 의 어느 걸음도 쓰지 않는다 |
| `hook H8` 의 판정 함수(`queue_regressions`) | 빈 목록 |
| `hook H9` 의 판정 함수(`repo_regressions`) | 빈 목록 — **`H9` 도 같은 빈틈이다**(대기열 행은 `H8` 만 적었다) |
| `check_docs.py`(요약 없이) | 끝 줄에 «[기준선] 없다 — 지금 상태를 굳히려면 --update-baseline» 이 뜬다 |
| `check_all.py --quiet`(`doc-seed` 5 절 8) 의 명령) | 위 줄이 **안 보인다** — 단계 본문을 숨긴다 · 끝의 일반 안내 «기준선 갱신은 문서를 실제로 고친 뒤에만» 만 남는다 |
| 그 자리에서 기준선을 찍어 본 값 | `D1` 4 · `D35` 2 · `W3` 1 — `D35` 둘 중 하나는 6) 걸음(규격버전 적기)에서 사라진다 |

**원인 셋이 겹쳐 있다.**

- `hook H8` · `H9` 는 기준선이 없으면 판정하지 않는다 — 설계된 동작이다(`SDD_RM §3.9` · `§3.10` «없다와 0건은 다르다»).
  - 확신도: 코드(`hooks/session_close_notice.py` 의 두 함수)와 설계 문장에서 확인했다.
- 기준선을 찍는 걸음이 skill 길에 없다 — `doc-seed` 5 절 1)~8) · `doc-adopt` · `doc-migrate` 어디에도 `--update-baseline` 이 없고 안내 4-4 절에만 있다.
  - 확신도: 세 `SKILL.md` 를 검색해 확인했다.
- «없다» 는 알림이 `--quiet` 요약에서 가려진다 — `check_all` 은 `검사 D35`(갖춰야 할 것이 빠졌다)만 요약 끝 한 줄로 드러낸다.
  - 확신도: 스크래치 실행에서 확인했다.

**seed 도구가 기준선을 찍지 않는 것은 설계의 결정이다** — `SDD` 031 의 1층 표가 «기준선 둘 — 뺐다 — «읽은 뒤에 찍는다» 가 규칙이다» 로 적는다(`DD-DS-13`).

## 3. 고칠 자리 — 후보 넷 비교

| 후보 | 무엇을 하나 | 판정 |
|---|---|---|
| (a) `doc-seed` 5 절에 걸음 | 8) 검사 결과를 «읽은 뒤» 9) 로 `check_docs.py --update-baseline` | **권고** — 원인을 막는다 · «읽은 뒤에 찍는다» 를 지킨다 |
| (b) `seed_docs.py` 가 심은 직후 | 도구가 기준선 파일을 쓴다 | **버림** — 설계 결정(`DD-DS-13` «뺐다»)과 부딪힌다 · 뒤이은 3)~6) 걸음이 수를 바꿔 곧바로 «늘었다/줄었다» 가 난다 |
| (c) `hook H8` · `H9` 가 «기준선 없음» 을 한 번 알림 | 세션에 한 번(`_said_before` 수법) | 다른 안 — 길과 무관하게 덮지만 문턱이 «`Project_Task` 를 고친 세션» · «`.md` 를 고친 턴» 이라 그 밖에서는 여전히 조용하다 |
| (d) `검사 D35` 가 기준선이 없음을 짚는다 | «갖춰야 할 것» 다섯째 자리 | **권고** — 이미 있는 알림 길(`check_all` 요약 끝 줄 · `doc-seed` 8) 이 읽으라 한 그 줄)을 쓴다 · `doc-migrate` · 손 채택 길도 덮는다 |

### 3.1 권고 — (a) + (d)

- (a) 가 skill 길의 원인을 막고, (d) 가 그 걸음을 빠뜨린 project(다른 길 · 옛 채택)를 드러낸다.
  - 근거: (a) 만이면 걸음을 건너뛴 project 는 지금처럼 조용하다 · (d) 만이면 알리기는 하나 들인 그 자리에서 판정이 서지 않는다.
- (d) 를 (c) 보다 앞세운다.
  - 근거: (c) 는 hook 상태(세션에 한 번) · 두 언어 알림 넷 · hook 시험 둘이 늘고, 문턱 밖에서는 여전히 조용하다 · (d) 는 자리 표 한 행과 알림 하나다.
  - 확신도: 비용 비교는 코드를 읽은 추정이다.
- (a) 는 «읽은 뒤에 찍는다» 를 깨지 않는다.
  - 근거: 심은 문서는 도구가 쓴 것이라 고칠 것이 없고, 8) 의 결과를 읽는 것이 그 «읽기» 다 · 걸음 문장에 «8) 을 읽은 뒤» 를 적는다.

### 3.2 (d) 의 세부 — 함정 둘

- **기준선을 쓰는 순간 그 `D35` 를 세면 안 된다** — 세면 기준선에 «없다» 한 건이 굳고 다음 실행에서 «줄었다» 가 뜬다.
  - 대응: `count_warnings` 가 장치 설정(`DEVICE_CONFIGS`)을 빼는 것과 같은 자리에서 이 자리도 뺀다.
- **문서를 옮기는 중(`doc-migrate`)인 project 에서 «지금 굳혀라» 로 읽히면 «거짓 신선» 을 부른다** — 안내 5 절은 «고치기 전에 굳히지 않는다» 고 적는다.
  - 대응: 알림 문장에 «첫 결과를 읽고 고친 뒤 굳힌다» 를 적는다 · 확신도: 문장으로 막는 것이라 완전하지 않다(추정).

### 3.3 바꾸지 않는 것

- `hook H8` · `H9` 의 «없으면 판정하지 않는다» — 그대로 둔다(설계 문장도 그대로).
- `seed_docs.py` — 기준선을 쓰지 않는다(`DD-DS-13` 그대로).
- `skills/doc-seed/SKILL.md` 의 `description` 줄 — 대기열 `Q-582` 몫이다.
- 안내 [새 작업공간에 들이기](../../Guide/adopt_in_new_workspace.md)<!--r915970382932--> 4-4 절 — 이미 기준선 걸음을 갖는다.

## 4. 사슬 층 판정

`doc-work §1.3` 판정 — 이 작업이 끝나면 시스템이 «하는 일» 이 달라진다(들인 project 에서 경고 회귀 판정이 선다 · 기준선이 없으면 알린다).

| 층 | 고치나 | 무엇 |
|---|---|---|
| `OCD` | 고친다 | `OC-0013`(빈 project 에 seed 를 심는다) 흐름에 «첫 검사 결과를 읽고 경고 기준선을 굳힌다» 한 단계와 «어긋날 때» 한 줄 — 새 시나리오는 없다 |
| `SyRS` | 신설 둘 | 아래 4.1 |
| `SDD` | 고친다 | `DD-RM-26`(`검사 D35` 의 자리 표 · 세지 않는 자리) · [심기절차]<!--r230790445721-->(skill 실행 순서) · `DD-DS-13`(1층 표 «기준선 둘 — 뺐다» 행에 «skill 차례가 8) 뒤에 굳힌다» 를 잇는다) |
| 시험 계획(`Integration_Test`) | 고치지 않는다 | 되풀이 접점이 바뀌지 않는다 — 검사기 단위 시험으로 받는다 |

### 4.1 요구 — 넓히지 않고 신설 둘(`doc-syrs §4.4`)

`doc-syrs §1` 네 갈래로 갈랐다 — 둘 다 «사용자에게 약속한 것» 이고 수단이 아니다.

| 가칭 | 요구 문장(초안) | 검증(초안) | 상위 |
|---|---|---|---|
| 요구 A | 문서 체계를 들인 project 는 들인 그 자리에서부터 경고가 «늘었는지» 판정된다 | `doc-seed` 5 절의 차례대로 심은 project 에서 경고 하나를 늘리면 `check_docs.py` 가 «늘었다» 를 낸다 | `OC-0013` |
| 요구 B | 경고 기준선이 없는 project 는 그 사실이 드러나, 판정이 멎은 것이 통과와 구별된다 | 기준선 파일을 지우고 `check_all --quiet` 를 돌리면 요약 끝 «갖춰야 할 것» 줄에 그 자리가 뜬다 · 있으면 침묵한다 | `OC-0015`(요구 `SR-76` 과 같은 줄) |

- 요구 `SR-32` 를 넓히지 않는다.
  - 근거: `SR-32` 검증의 «경고가 늘었는지 알 수 있다» 는 기준선이 «있는» 저장소의 약속이다 · «들인 그 자리에서» 와 «없으면 드러난다» 는 새 대상이다.
- 요구 `SR-76` 을 넓히지 않는다.
  - 근거: `SR-76` 의 검증 칸이 «셋 각각» 을 적는다 · 기준선을 넣으면 검증 칸을 넓히게 된다.
  - 확신도: «넓힘이냐 신설이냐» 는 사람이 정할 판정이다(9 절 물음 2).
- 자리: 요구 파일 `015_chain_seed.md`(seed · 채택 계열) — 요구 `SR-76` 이 같은 파일에 있다.

## 5. 무엇을 바꾸나 — 작업 단계(권고안)

| # | 파일 | 무엇 |
|:-:|---|---|
| 1 | `skills/doc-seed/SKILL.md` | 4 절 «갖춰야 할 것» 목록에 기준선 · 5 절에 9) 걸음(8) 을 읽은 뒤 `check_docs.py --update-baseline`) · 함정 줄 하나 — `description` 은 그대로 |
| 2 | `scripts/check_docs.py` | `REQUIRED_CONFIGS` 에 `documents/.doc_warnings.json` · `count_warnings` 가 그 `D35` 를 세지 않는다 |
| 3 | `scripts/messages/ko.json` · `en.json` | 새 알림 이름 하나(왜 · 어떻게 — «읽고 고친 뒤 굳힌다») |
| 4 | `tests/test_check_docs.py` | 없으면 짚는다 · 있으면 침묵 · 기준선을 쓸 때 그 `D35` 를 세지 않는다 |
| 5 | `documents/documentation_system/051_checks.md` | `D35` 행에 다섯째 자리 |
| 6 | 판 올림 | 변경로그 · 이행표 한 행(«기준선이 없는 따르는 저장소는 `D35` 가 운다 — 읽고 굳힌다») · `.doccheck.json` |
| 7 | 사슬 세 층 | 4 절 |

**이 저장소 자신은 기준선을 갖는다**(`documents/.doc_warnings.json` · `skills/.doc_warnings.json` 이 git 에 있다) — 새 `D35` 가 여기서 울지 않는다(추정 · 작업 단계에서 잰다).

## 6. 차례

1. 계획 승인 → 번호(요구 둘 · Phase 둘)를 조정자에게 받는다.
2. `OCD` → 멈춤 «Q-589 OCD 멈춤».
3. `SyRS` → 멈춤 «Q-589 SyRS 멈춤».
4. `SDD` → 멈춤 «Q-589 SDD 멈춤».
5. 코드 · 시험 · skill · 규격 · 판 올림 → Phase 둘 → 회귀(`check_all` 13단계).
6. 들이기(순서 셋째 · 가 · 나 뒤) — 기준 가지 합침 · 장부 `land` · 생성물 · 닫기.

## 7. 검증

- 2 절의 스크래치 재현을 다시 돌려 «9) 뒤 기준선이 있다 · 경고 하나를 늘리면 «늘었다»» 를 본다.
- 기준선을 지운 스크래치에서 `check_all --quiet` 요약 끝에 자리가 뜨는지 본다.
- 이 저장소의 `check_all` 이 새 `D35` 없이 통과하는지 본다.

## 8. 판 판정 예측

- 권고안(d 포함)이면 올림 한 판 — `검사 D35` 가 재는 범위가 바뀌어 체계 §5.6 표가 바뀐다.
  - 확신도: 추정이다 · 같은 물결의 묶음 가 · 나가 판을 올리면 들이기 순서대로 다음 판을 쓴다.
- (a) 만 고르면 올리지 않는다 — skill 본문만 바뀐다(추정).

## 9. 사람에게 물을 것 — «Q-589 계획 승인»

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 고칠 자리 | **(a) + (d)** — skill 걸음 + `검사 D35` 다섯째 자리 | (a) + (c) hook 알림 · (a) 만 · (a) + (c) + (d) |
| 2 | 요구 | **신설 둘**(4.1 의 A · B) | A 만 신설하고 B 는 `SR-76` 검증 칸을 넓힌다 · 사슬 없이 `SR-32` 의 결함으로 다룬다(그때 `SDD` 만) |
| 3 | 운용 | **`OC-0013` 에 한 단계** | 고치지 않는다(요구 A 의 상위만 건다) |
| 4 | 판 | **올림 한 판**(물음 1 이 d 를 고를 때) | 올리지 않고 이행표 행만 — 따르는 저장소가 `D35` 를 처음 볼 때 까닭을 찾을 곳이 없어 권하지 않는다 |

## 변경이력

- **2026-12-11 (7차)** — 닫았다 — 1 절 제목의 `Q-589` 닻을 878차 완료 항목이 이었다 · 머리 배너 · «대기열» · «이 걸음» 행 · «변경 대상» 에 Feature 계획서 둘(Claude Opus 5.5).

- **2026-12-11 (6차)** — 머리글 «변경 대상» 에 설계 진입 파일 둘(`020_SDD_rule_monitoring.md` · `030_SDD_skills.md` — `implements:` 하나씩)을 더했다 — 사람의 원문 «Q-589 SDD 승인 · 설계 진입 파일 대상 추가»(조정자 전달 · Claude Opus 5.5).

- **2026-12-11 (5차)** — 머리글 «변경 대상» 에 요구 원천 표 `070_sources.md` 를 더했다 — 사람의 원문 «Q-589 SyRS 승인 · 원천 표 대상 추가»(조정자 전달 · Claude Opus 5.5).

- **2026-12-11 (4차)** — 작업 단계 시작 — 장부 번호(요구 둘 · Phase 둘)와 Phase 경로를 머리글 «변경 대상» · «사슬 항목» · «필요한 번호» 에 적었다(Claude Opus 5.5).

- **2026-12-11 (3차)** — 계획 승인을 머리 배너 · 승인 행에 적었다(Claude Opus 5.5).

- **2026-12-11 (2차)** — 계획 본문 — 재현 · 후보 넷 비교 · 사슬 층 판정 · 물을 것 넷(Claude Opus 5.5).

- **2026-12-11** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 경고 기준선 | `documents/.doc_warnings.json` — 경고 수를 굳혀 두고 «늘었나» 만 잡는 생성물 |
| skill 길 | `doc-adopt` → `doc-seed` 차례로 project 에 문서 체계를 들이는 길 |
| `hook H8` | 세션 끝에 `Project_Task` 검사 경고가 기준선보다 늘었는지 알리는 hook |
| `hook H9` | 턴 끝에 저장소 단위 검사(`R3`)가 기준선보다 늘었는지 알리는 hook |
| `검사 D35` | 장치가 돌기 위해 저장소가 갖춰야 할 것이 빠졌는지 재는 검사 |
| 거짓 신선 | 문서를 읽고 고치지 않았는데 기준선만 찍어 «최신» 으로 보이게 된 상태 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
