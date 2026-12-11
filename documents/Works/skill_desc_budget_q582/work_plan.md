---
type: work_plan
updated: 2026-12-11
status: closed
tag: t634580022741
---

# skill 설명이 Claude Code 의 skill 목록 예산에 잘리지 않게 줄인다 `Q-582` — 계획

> **닫았다(2026-12-11)** — 사람의 원문 «Q-590 계획 승인 · Q-582 계획 승인 — 모두 권고대로 · Q-582 겹침 허용» · «Q-590 SDD 승인 · 영어 낱말 · 계획 밖 둘 추가 · Q-582 SyRS 승인 · 원천 표 대상 추가» · «Q-582 SDD 승인 · 계획 밖 하나 추가» · «Q-590 계획서 둘 추가 승인 · Q-582 계획 밖 feature_plan 추가 · doc-verify §3 행 승인» · «Q-590 판 올림 (가)»(→ 마는 v8.342) · 결과는 [결과 보고](walkthrough.md)<!--r593554450447--> 가 갖는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-582` — 착수 때(2026-12-11) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `b34e64eb9` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 닫았다(2026-12-11 · 들이기 단계 · 조정자 «들이기 단계 시작») — 닻은 완료 881차 파일이 이었다 |
| **승인** | 2026-12-11 · 사람의 원문 «Q-590 계획 승인 · Q-582 계획 승인 — 모두 권고대로 · Q-582 겹침 허용»(조정자 전달) — 10 절 물음 1 ~ 4 모두 권고대로 · 계획서 덧붙임 `839090b8b`(안내서 둘) 포함 |
| **변경 대상** | 계획 단계 — `documents/Works/skill_desc_budget_q582/work_plan.md` · `documents/Works/skill_desc_budget_q582/work_task.md` · `documents/Works/skill_desc_budget_q582/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 지움).<br>작업 단계(권고안 기준) — 요구 `documents/SyRS/000_SyRS_ai_agent_skills/011_compliance_watch/010_watch_alarms.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(원천 표 한 행 — 사람 «원천 표 대상 추가») · `documents/SyRS/CHANGELOG.md` · `documents/Traceability.md`(이행 선언 행) · 설계 `documents/SDD/030_SDD_skills/010_scope.md` · `documents/SDD/030_SDD_skills/CHANGELOG.md` · `documents/SDD/020_SDD_rule_monitoring.md`(진입점 `implements` 에 `SR-265` 한 개 — 사람 «계획 밖 하나 추가») · `documents/SDD/020_SDD_rule_monitoring/020_overview.md` · `documents/SDD/020_SDD_rule_monitoring/050_thresholds.md` · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` · 코드 `scripts/check_docs.py` · `scripts/messages/ko.json` · `scripts/messages/en.json` · 시험 `tests/test_check_d62_d64.py` · skill 21개의 `skills/<이름>/SKILL.md`(frontmatter `description` — `skills/doc-verify/SKILL.md` 는 `description` 과 §3<!--r210846598718--> `D73` 행 · 사람 «doc-verify §3 행 승인» · 빼는 문장의 자리가 본문에 없을 때만 본문이나 `references/`) — 고친 것 20 개(`pilot-hello` 는 대조군이라 그대로): `skills/change-contract/SKILL.md` · `skills/doc-adopt/SKILL.md` · `skills/doc-coordinate/SKILL.md` · `skills/doc-edition/SKILL.md` · `skills/doc-impl/SKILL.md` · `skills/doc-language/SKILL.md` · `skills/doc-migrate/SKILL.md` · `skills/doc-ocd/SKILL.md` · `skills/doc-place/SKILL.md` · `skills/doc-sdd/SKILL.md` · `skills/doc-seed/SKILL.md` · `skills/doc-split/SKILL.md` · `skills/doc-syrs/SKILL.md` · `skills/doc-trace/SKILL.md` · `skills/doc-verify/SKILL.md` · `skills/doc-work/SKILL.md` · `skills/pandoc-slide-optimizer/SKILL.md` · `skills/subtree-absorb/SKILL.md` · `skills/wiki-compile/SKILL.md` · `skills/wiki-consult/SKILL.md` · 안내 `documents/Guide/workflow.md`(5.1 절 한 줄) · `documents/Guide/system_internals.md`(코드 표 `D` 행의 범위) · `documents/Guide/invocation_map.md`(`OC-0001` 행 — `검사 D71` 이 실린 자리) · 참고 `documents/Reference/claude_structure.md`(skill 행 한 줄) · 규격 `documents/documentation_system/051_checks.md` · 판 `documents/documentation_system/CHANGELOG.md` · `documents/documentation_system/Changelog/`(그 판의 파일 하나) · `documents/documentation_system/migration_table.md` · `.doccheck.json` · Phase `documents/Implementation/rule_monitoring/doc_checker/feature_task/phase_331.md` · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(`implements` 에 `DD-RM-104` · 변경이력 한 줄 — 사람 «Q-582 계획 밖 feature_plan 추가») · `documents/Implementation/skills/doc_procedure/feature_task/phase_320.md` · 그 진입점 `documents/Implementation/rule_monitoring/doc_checker/feature_task.md` · `documents/Implementation/skills/doc_procedure/feature_task.md` · `documents/.doc_provenance.json`(쌍마다 판정 뒤 하나씩).<br>공유 파일(생성물 · 기준선 · Tag 사전 · 대기열 · 완료 이력)은 들이기 단계에서만 |
| **사슬 층** | 요구(`SyRS`) → 설계(`SDD`) 두 층 · 운용(`OCD`)과 시험 계획은 고치지 않는다(5 절) — 층마다 멈춤 «Q-582 <층> 멈춤» |
| **사슬 항목** | 고치는 것 — 설계 [스킬구성]<!--r375666842708--> 표의 `description` 행 · 신설 — 요구 `SR-265` · 설계 항목 `DD-RM-104`(새 검사 — 코드는 작업 단계에서 그때 비어 있는 것을 확인해 쓴다 · 계획 때 가칭 `D73`) — 장부 발급 2026-12-11 |
| **제공 · 필요** | 제공 — `검사 D73`(가칭 · skill 설명이 상한을 넘었다) · 설정 열쇠 `skill_desc_chars`(가칭) · 알림 이름 `D73.skill_desc_over_limit`(가칭) · 필요 — `check_docs.SKILL_BODY` · `check_docs.Thresholds` · `check_docs.check_skill_size` 의 꼴(이미 있다 — `검사 D64`) |
| **필요한 번호** | 장부 발급(2026-12-11 · 조정자 «작업 단계 시작» · 물결 2 · 겹침 허용) — 요구 `SR-265` · 설계 항목 `DD-RM-104` · Phase `Phase-rule_monitoring.doc_checker-331` · `Phase-skills.doc_procedure-320` · 검사 코드는 장부 밖이라 작업 단계에서 빈 번호를 확인한다 |
| **판 올림 예측** | 올림 한 판 — 새 검사 코드 · 설정 열쇠가 체계 §5.6 표(`051_checks.md`)에 든다 · 확신도: 권고안(물음 2 «검사로 지킨다»)을 고를 때의 추정이다 — 검사를 두지 않으면 안 올린다(9 절) · 닫기 판정은 `v8.342`(사람의 원문 «Q-590 판 올림 (가)»(→ 마는 v8.342) · [결과 보고](walkthrough.md)<!--r593554450447--> 1.5) |
| **검사 무게** | 무거움 — 검사기 · 알림 문장 두 언어 · 시험 · 사슬 두 층 · 규격 · 판 올림 · skill 21개의 frontmatter · `check_all` 13단계(회귀 시험)가 돈다 |
| **겹침** | 묶음 라(`Q-590`) — 그 계획서 «변경 대상» 과 겹치는 파일은 `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md`(L0 · 위에 쌓기) · `documents/.doc_provenance.json`(쌍마다) · 들이기 단계의 공유 파일뿐이다(2026-12-11 · 그 가지 `879def114` 의 계획서를 읽고 대조) · 코드 · 시험 · skill 은 겹치지 않는다 · 덧붙임(2026-12-11 · 조정자 알림 — 라의 사람 승인 «Q-590 계획 밖 둘 추가 승인»): `documents/Guide/system_internals.md` — 라는 변경이력 한 줄 · 마는 검사 코드 표의 D 범위(같은 파일 다른 자리 · 라가 먼저 들어가니 들이기 때 합침) |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261211-5` · 가지 `aas-worker-20261211-5` · 바탕 `b34e64eb9` · 착수 때 원래 작업 폴더 `main`(`944c6b3fe` · 묶음 라의 착수)을 합쳤다 · 착수 커밋 `5eee07536` · 합침 `563c9a1d2` · 병렬 가지(둘째 물결 · 묶음 라 `Q-590` 과 함께 열림 · 착수 차례 둘째) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r935391190076--> · 결과는 [walkthrough](walkthrough.md)<!--r593554450447--> |
| **작성** | 2026-12-11 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261211_5 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-582` — 무엇을 바라나

**대기열 행의 요지**(행 전문은 커밋 `b34e64eb9` 의 `documents/Project_Task.md`):

- skill 설명이 Claude Code 의 skill 목록 예산에 잘리지 않게 줄인다.
- Mac 의 Claude Code 가 «49 skills, 34473 chars > 30000 budget» 을 냈다.
- 이 저장소 skill 21개의 `name` + `description` 은 13,336자였다(2026-12-10 스냅샷) — 나머지는 그 장치의 다른 plugin · 기본 skill 이라 장치마다 결과가 다르다.
- 트리거: 다음에 skill 설명을 고칠 때 · 또는 잘림이 skill 인식을 떨어뜨린 사례가 나올 때.
- 출처: [Mac 회차 지적 계획서](../mac_round_20261210_fixes/work_plan.md)<!--r522437342963--> 4 절 `S1`.

**사람의 원문**(2026-12-11 · 조정자 AI 세션 창 · 조정자 전달): «aas의 Q-582를 병렬로 진행이 가능한가?» → (조정자 판정) → «Q-582 열기».

**조정 쪽 판단**(사람의 원문이 아니다): `Q-582` 는 둘째 물결 — 묶음 라 `Q-590` 과 파일이 거의 겹치지 않아 병렬로 연다 · 위임 없음 · 사슬 층은 이 계획서에서 판정해 권고한다.

**목적이 살아 있나 — 살아 있다.**
대기열 트리거 «잘림이 skill 인식을 떨어뜨린 사례» 에 가까운 관측이 둘 있다(2 절).
방안이 그 사이에 섰는지도 봤다 — 설명 길이를 재는 검사 · 규칙은 저장소 어디에도 없다(`scripts` · `install` · `tests` 를 찾아봄 · `install/install.ps1` 은 `description` 이 «있는지» 만 본다).

## 2. 재 본 것 — 2026-12-11 스냅샷

**이 절의 수치는 2026-12-11 스냅샷이다 — 갱신하지 않는다**(작업 원칙 [WP-21]<!--r476959438020-->).
재는 스크립트는 저장소 밖(세션 스크래치)에 두었다 · 바탕 `b34e64eb9`.

### 2.1 이 저장소 skill 21개

- `name` + `description` 합계 13,336자 — 대기열 행의 2026-12-10 값과 같다(그 사이 설명 변경 없음).
- 설명 하나는 191 ~ 1,014자 · 한국어 글자가 설명 전체의 약 29% 다.
- 설명의 꼴은 거의 같다 — 영어 두 문장(무엇 + `Use when …`)이 앞에 오고 한국어 문단(규칙 경고 · 판정 · `사용 시점 —` 목록)이 뒤에 온다.
  - 영어 앞부분만의 합계는 6,363자다.
- 상한을 두었을 때의 «최대» 합계(넘는 것을 상한까지 줄였다고 셈):

| skill 당 상한 | 합계 상한 | 넘는 skill |
|---:|---:|---:|
| 300자 | 6,417자 | 20개 |
| 400자 | 8,337자 | 19개 |
| 500자 | 10,055자 | 14개 |

### 2.2 잘림을 직접 봤다 — 길이 순이 아니라 «덜 부른 순» 이다

- 이 작업자 AI 세션(Windows · 2026-12-11)에 실린 skill 목록 끝에 «This list is shortened to save room: a description that ends in … is cut there» 가 붙었다 — 조정자 AI 세션의 관측(같은 날)과 같다.
- 우리 skill 21개 중 7개가 첫 52 ~ 59자에서 «…» 로 잘렸다 — `doc-seed` · `doc-language` · `wiki-compile` · `wiki-consult` · `subtree-absorb` · `pandoc-slide-optimizer` · `pilot-hello`.
  - 예: `doc-seed` 는 «Plant the minimum documentation_system into a project that…» 만 보였다 — «문서가 없는 project · 사람이 유형을 고른 뒤» 가 안 보인다.
- 길이 순이 아니다 — 1,014자 `doc-coordinate` 는 전체가 실렸고 191자 `pilot-hello` 는 잘렸다.
- 공식 문서(`code.claude.com/docs/en/skills.md` «Skill descriptions are cut short» · 2026-12-11 조회)가 이를 설명한다.
  - 목록 예산은 모델 문맥 창의 1% 다 · 설정 `skillListingBudgetFraction` · 환경 변수 SLASH_COMMAND_TOOL_CHAR_BUDGET(Claude Code 의 것)로 바꾼다.
  - 넘치면 «가장 덜 부른 skill 부터» 설명을 줄인다 · 이름은 늘 남는다.
  - skill 하나는 `description` + `when_to_use` 합쳐 1,536자에서 자른다 — 우리 최장 1,014자라 걸리지 않는다.
  - 확신도: 줄인 뒤 남는 길이(관측 52 ~ 59자)는 문서에 없다 · 30,000 이라는 수치도 문서에 없다 — 장치 · 모델마다 다를 것으로 읽는다.

**함의 둘.**

- 합계를 줄이면 잘림이 줄거나 사라진다 — 다만 예산은 장치의 다른 plugin 에 달려 있어 **우리 몫만으로 막을 수 없다**.
- 그래서 **잘려도 남는 첫 ~50자에 «무엇을 · 언제» 가 들어야 한다** — 이것은 합계와 상관없이 늘 효과가 있다.
  - 근거: 드물게 부르는 skill 일수록 잘리는데, 드물게 부르는 skill 이야말로 그 순간에 떠올라야 한다([SR-36]<!--r819939602229--> «그 순간에 떠오르지 않는다»).

## 3. 방안 — 셋을 견준다

| 안 | 무엇 | 얻는 것 | 잃는 것 |
|---|---|---|---|
| **(a) 권고** | 설명 꼴을 정하고(4 절) skill 당 400자 상한 · 넘으면 검사가 알린다 | 합계 13,336 → 8,337 이하 · 첫머리 규칙 · 다음 skill 에도 지켜진다 | 사슬 두 층 · 판 한 판 |
| (b) | 꼴과 상한을 설계 문장으로만 정하고 검사는 두지 않는다 | 사슬 한 층(`SDD`) · 판 안 올림 | 다음에 쓰는 설명이 다시 길어져도 아무도 모른다 |
| (c) | (a) 에서 한국어를 빼고 영어만 300자 | 합계 6,417 이하 | 한국어 요청과 맞출 낱말이 사라진다(확신도: 영향의 크기는 추정 — 모델은 언어를 건너 맞추는 편이다) |

**(a) 를 권고하는 까닭.**

- (b) 는 [SR-202]<!--r483518776005--> 가 이미 겪은 실패를 되풀이한다 — 그 요구의 «왜» 가 «재는 장치가 없어 상한을 정한 다음 날 세 파일이 이미 넘어 있었다» 다.
- (c) 는 공개 꾸러미(`ai-vv-dev`)의 en 사용자에게는 낫지만, 이 저장소의 사용자는 한국어로 요청한다 — 한국어 한 줄을 남기는 쪽이 덜 잃는다.
  - 확신도: 추정이다 — 한국어 줄이 실제로 부르는 비율을 올리는지는 잰 적이 없다.

## 4. 권고 (a) 의 세부 — 설명의 꼴

| 차례 | 무엇 | 어떻게 |
|:-:|---|---|
| 1 | 영어 첫 문장 — 무엇을 하나 | **첫 ~50자 안에 동사 + 대상 + 가르는 낱말**(잘려도 남는 몫) |
| 2 | 영어 둘째 문장 — `Use when …` | 사용 시점 |
| 3 | 한국어 한 줄 — `사용 시점 —` | 한국어 요청과 맞출 낱말만 · 경고(`🔴`) · 근거 · 경위 · 이웃 skill 과 가르는 말은 본문 «언제 부르나» 로 |
| 4 | 길이 | `description` 400자 이하(`when_to_use` 는 쓰지 않는다 — 다른 CLI 가 모르고 Claude Code 는 같은 예산에 센다) |

**함정 둘.**

- **빼는 문장의 자리** — 대부분 본문에 이미 있다(작업 단계에서 skill 마다 대조한다).
  없을 때만 본문에 옮기는데, `doc-sdd` 본문은 51,498바이트로 `검사 D64` 상한(51,500)에 2바이트 남았다 — 그 skill 은 본문 대신 `references/` 로 옮기거나 이미 있는 문장에 기댄다.
- **잘리는 길이를 상한으로 착각하지 않는다** — 첫 ~50자 규칙은 관측값이라 검사로 재지 않는다(문서에 없는 값을 기계가 지키게 하면 Claude Code 가 바꿀 때 거짓 경보가 된다).
  사람이 쓰는 꼴로 설계 문장에 두고, 기계는 «400자» 만 잰다.

**바꾸지 않는 것.**

- skill 이름 · 본문 절차 · 배포 방식.
- 다른 plugin 과 기본 skill — 우리 몫이 아니다(`skillOverrides` 같은 사용자 설정도 장치 주인의 것이라 안내하지 않는다 · 물음 4).

## 5. 사슬 층 판정

**판정 한 줄 — 이 작업이 끝나면 시스템이 «하는 일» 이 달라지나**([doc-work §1.3]<!--r194771593753-->) — 달라진다(권고 (a)).
검사기가 새로 알리고, skill 설명이 지켜야 할 규범이 생긴다.

- **운용(`OCD`) — 열지 않는다.**
  - 근거: 사람 · AI 가 skill 을 부르는 흐름은 그대로다 · 새 요구는 [SR-36]<!--r819939602229--> 이 이미 잇는 [OC-0001]<!--r530278252764--> 에 걸린다.
  - 확신도: 판정이다 — 다만 `030_cli_setup.md` 의 «어긋날 때» 에 «설명이 예산에 잘려 안 보인다» 한 줄을 더하는 안도 있다(물음 3).
- **요구(`SyRS`) — 신설 하나**(`doc-syrs` — 넓히지 않고 신설).
  - 뜻(가안): skill 설명이 정한 상한을 넘으면 기계가 알린다 · 편집 순간과 일괄 검사가 같은 답을 낸다 · skill 이 없는 저장소에서는 침묵한다.
  - [SR-202]<!--r483518776005-->(본문 분량)를 넓히지 않는 까닭: 재는 대상(본문 대 목록에 실리는 설명)과 «왜» 가 다르다.
- **설계(`SDD`) — 두 자리.**
  - 스킬 설계 [스킬구성]<!--r375666842708--> 표의 `description` 행 — 4 절의 꼴(첫머리 «무엇을 · 언제» · 한국어 한 줄 · 400자)을 규범 문장으로.
  - 감시 설계 — 새 설계 항목 하나(`검사 D73` 가칭 · `검사 D64` 의 [DD-RM-75]<!--r499009739818--> 와 같은 꼴 · 같은 자리 `020_overview.md`) · 문턱 표(`050_thresholds.md`)에 열쇠 한 행.
- **시험 계획 — 고치지 않는다.**
  - 근거: `검사 D64` 도 단위 시험(`tests/test_check_d62_d64.py`)으로만 재고 시험 계획 항목이 없다 · 이 검사도 같은 결이다.

## 6. 무엇을 바꾸나 — 작업 단계(권고안)

| 층 | 바꾸는 것 |
|---|---|
| 요구 | 신설 요구 하나 · `SyRS` 변경이력 · `Traceability.md` 이행 선언 행 |
| 설계 | `SDD_skills §1.1` 표 `description` 행 · 새 설계 항목 하나 · 문턱 열쇠 한 행 · 두 설계의 변경이력 |
| 코드 | `check_docs.py` — `검사 D64` 옆에 검사 함수 하나(frontmatter 의 `description` 글자 수) · 문턱 열쇠 · 판 표 한 행 · 알림 문장 두 언어 |
| 시험 | 넘으면 뜬다 · 상한 아래 침묵 · `skills/` 없는 저장소 침묵 · 편집 순간(`run_one`)과 일괄(`run`)이 같다 · 문턱을 `.doccheck.json` 으로 바꾼다 |
| skill | 21개 `description` 을 4 절 꼴로 · 빼는 문장의 자리 대조 |
| 안내 · 참고 | `Guide/workflow.md` 5.1 절의 «name·description 기재» 줄에 설계 링크 · `Guide/system_internals.md` 코드 표의 `D` 범위 · `Guide/invocation_map.md` 의 `OC-0001` 행에 새 검사 · `Reference/claude_structure.md` 의 «`name`+`description` 만 항상 로드» 줄에 예산 · 줄임 한 줄 |
| 규격 · 판 | `051_checks.md` 한 행 · 판 올림 여덟 걸음(`doc-edition`) |

## 7. 차례

1. 요구 층 → 멈춤 «Q-582 SyRS 멈춤».
2. 설계 층 → 멈춤 «Q-582 SDD 멈춤».
3. 코드 · 시험 — 검사를 먼저 세우고, 지금 skill 21개에서 몇 개가 뜨는지 잰다.
4. skill 21개 설명을 고친다 — 검사가 0 이 될 때까지 · 첫 ~50자를 사람이 읽을 표로 walkthrough 에 남긴다.
5. 안내 · 참고 · 규격 · 판.
6. 닫기 · 들이기 — 조정자의 들이기 차례를 받아(묶음 라와 한 번에 하나).

## 8. 검증

- 새 검사의 단위 시험과 `check_all` 이 통과한다 · 경고 기준선이 늘지 않는다(skill 21개가 모두 상한 아래).
- 2 절 스크립트로 다시 재 합계가 8,337자 이하임을 walkthrough 에 스냅샷으로 남긴다.
- 새 세션(이 장치)의 skill 목록에서 잘리는 우리 skill 의 첫머리가 «무엇을 · 언제» 를 담는지 읽어 본다 — 잘림 자체가 사라지는지는 장치의 다른 plugin 에 달려 판정 기준으로 삼지 않는다.
  - 확신도: 배포(`sync_all`) 뒤 새 세션에서만 볼 수 있다 — 들이기 단계에서 한다.

## 9. 판 판정 예측

- (a) — **올림 한 판**: 새 검사 코드와 설정 열쇠가 규격 표에 든다(`검사 D64` 가 `v8.294` 를 올린 것과 같다).
  이행표 행은 «`skills/` 가 없으면 해당 없음 · 있으면 넘은 설명을 줄이거나 문턱을 바꾼다» 꼴.
- (b) — 안 올림: 설계 문장만 바뀐다.
- 확신도: 추정이다 — 닫기에서 `doc-edition` 으로 다시 판정한다.

## 10. 사람에게 물을 것 — «Q-582 계획 승인»

| # | 물음 | 권고 | 다른 안 |
|:-:|---|---|---|
| 1 | 설명의 꼴과 상한 | 영어 두 문장 + 한국어 `사용 시점` 한 줄 · 400자 | 영어만 300자(3 절 (c)) · 500자 |
| 2 | 길이를 검사로 지키나 | 지킨다 — 새 검사 · 판 한 판 | 설계 문장만(3 절 (b) · 판 안 올림) |
| 3 | 사슬 층 | 요구 신설 하나 → 설계 두 자리 · 운용 · 시험 계획은 열지 않는다 | 운용 `030_cli_setup.md` 에 «어긋날 때» 한 줄을 더한다 |
| 4 | 범위 | 이 저장소 skill 21개 모두(`wiki-*` · `pilot-hello` 포함 — 면제는 본문 규격이지 설명이 아니다) · 사용자 설정(`skillOverrides` · 예산 설정)은 안내하지 않는다 | 사용자 설정을 `Guide/` 에 한 줄 안내한다 |

## 변경이력

- **2026-12-11 (닫기)** — 닫았다 — `Q-582` 닻을 완료 881차 파일 닻으로 넘기고 1 절 제목에서 걷었다 · 판 예측 칸에 닫기 판정(Claude Opus 5.5).

- **2026-12-11 (작업 단계 · 2차)** — «변경 대상» 의 skill 칸에 고친 20 개 경로를 적었다 — 장부 «계획 밖» 이 자리표시(`<이름>`)를 경로로 못 읽었다 · 고친 파일은 승인된 범위 그대로다(Claude Opus 5.5).

- **2026-12-11 (작업 단계)** — «변경 대상» 에 `doc_checker/feature_plan.md` 를 더하고 `doc-verify` 칸을 «`description` + §3 `D73` 행» 으로 고쳤다 — 사람의 원문 «Q-582 계획 밖 feature_plan 추가 · doc-verify §3 행 승인»(Claude Opus 5.5).

- **2026-12-11 (설계 층)** — «변경 대상» 에 감시 설계 진입점 `020_SDD_rule_monitoring.md`(`implements` 에 `SR-265`)를 더했다 — 사람의 원문 «Q-582 SDD 승인 · 계획 밖 하나 추가» · «겹침» 칸에 `Guide/system_internals.md` 덧붙임(조정자 알림 — 묶음 라의 사람 승인 «Q-590 계획 밖 둘 추가 승인»)(Claude Opus 5.5).

- **2026-12-11 (요구 층)** — «변경 대상» 에 원천 표 `070_sources.md` 를 더했다 — 사람의 원문 «Q-582 SyRS 승인 · 원천 표 대상 추가»(Claude Opus 5.5).

- **2026-12-11 (작업 단계 시작)** — 계획 승인(머리글 «승인» 행) · 장부 번호(요구 · 설계 항목 · Phase 둘)와 Phase 경로를 머리글 «변경 대상» · «사슬 항목» · «필요한 번호» 에 적었다(Claude Opus 5.5).

- **2026-12-11 (계획 · 2차)** — `doc-work §1.5` 계획 점검: 새 검사를 적는 안내서 둘(`system_internals.md` · `invocation_map.md`)을 «변경 대상» 에 더했다 · 바꿔 끼우는 시험은 이미 든 `tests/test_check_d62_d64.py` 하나 · 대기열 닻 `Q-582` 를 가리키는 곳 0건이라 닫기가 건드릴 파일은 더하지 않았다(Claude Opus 5.5).

- **2026-12-11 (계획)** — 2 절 재 본 것(합계 · 상한별 합계 · 이 세션 목록에서 7개 잘림 · 공식 문서의 «덜 부른 순») · 3 절 세 안 비교 · 4 절 설명의 꼴 · 5 절 사슬 층(요구 신설 하나 · 설계 두 자리) · 6 ~ 9 절 · 10 절 물음 넷 · 머리글 표 채움(Claude Opus 5.5).

- **2026-12-11** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| skill 목록 예산 | Claude Code 가 skill 이름과 설명을 모델에 싣는 데 쓰는 글자 수 상한 — 넘치면 설명을 줄인다 |
| 덜 부른 순 | 목록이 넘칠 때 Claude Code 가 설명을 줄이는 차례 — 가장 드물게 부른 skill 부터 |
| 첫머리 | 설명이 잘려도 남는 앞 ~50자 — 무엇을 · 언제를 여기에 둔다 |
| 문턱 | 검사가 알리기 시작하는 값 — `.doccheck.json` 에서 바꾼다 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
