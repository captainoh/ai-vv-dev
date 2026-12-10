---
type: work_plan
updated: 2026-12-10
status: closed
tag: t128764875311
---

# 번호 장부가 분류 안 다음 번호를 낸다 `Q-554` — 계획

> **승인된 계획이다**(2026-12-10) — 4 절 물음 다섯은 모두 (가)로 정해졌다(사람 «둘 다 권고대로» · 조정자 전달). 받은 번호는 «필요한 번호» 행에 있다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-554` — 착수 때(2026-12-10) 예정 행을 지우고 닻을 이 문서 1 절 제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `f9273ea55` 가 갖는다 |
| **이 걸음** | 작업 단계(2026-12-10 · 계획 승인 — 사람 «둘 다 권고대로» · 4 절 물음 다섯 모두 (가)) — 사슬 층마다 멈춤 |
| **변경 대상** | `scripts/number_ledger.py`(`reserve --category` · 분류 안 최대 · 머리 설명의 명령 줄) |
| **변경 대상** | `scripts/messages/ko.json` · `scripts/messages/en.json`(장부 알림 넷 — 6 절) |
| **변경 대상** | `tests/test_number_ledger.py`(새 시험 묶음 — 7 절) |
| **변경 대상** | `skills/doc-coordinate/SKILL.md`([doc-coordinate §4]<!--r464488048096--> 장부 명령 줄에 `--category` — 물음 5) |
| **변경 대상** | `documents/OCD/000_OCD_ai_agent_skills/060_adopt_publish.md`(`OC-0049` «어긋날 때» 한 줄 — 물음 4) · `documents/OCD/CHANGELOG.md` |
| **변경 대상** | `documents/SyRS/000_SyRS_ai_agent_skills/014_anchor_scope.md`(새 요구 — `SR-221` 다음) · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md`(출처 한 행) · `documents/SyRS/CHANGELOG.md` |
| **변경 대상** | `documents/SDD/020_SDD_rule_monitoring/250_number_ledger.md`(§25.2 곁 새 설계 항목) · `documents/SDD/020_SDD_rule_monitoring.md`(§25 행 요지 — 바뀌면) · `documents/SDD/020_SDD_rule_monitoring/CHANGELOG.md` |
| **변경 대상** | `documents/Traceability.md`(생성기로 표 행 · 변경이력 한 줄) |
| **변경 대상** | `documents/Guide/invocation_map.md`(`OC-0049` 진입점 칸에 병렬 가지의 `number_ledger.py reserve --category` · 변경이력 한 줄 — 작업 단계 끝 · 2026-12-10 `OCD` 멈춤 때 더함 · 사람 «OCD 승인 · 대상 추가») |
| **변경 대상** | `documents/Implementation/rule_monitoring/doc_checker/feature_task/`(Phase 하나 — 번호는 장부) · `documents/Implementation/rule_monitoring/doc_checker/feature_plan.md`(변경이력) |
| **변경 대상** | `documents/Works/ledger_category_number_q554/work_plan.md` · `documents/Works/ledger_category_number_q554/work_task.md` · `documents/Works/ledger_category_number_q554/walkthrough.md` |
| **들이기 단계에서 고칠 공유 파일** | `documents/Project_Task.md`(«진행 중» 줄 지움) · `documents/Project_Task/`(완료 항목 — `Q-554` 닻 승계) · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md` · `documents/.doc_provenance.json` · `documents/.doc_warnings.json` · `documents/Implementation/rule_monitoring/doc_checker/feature_task.md`(Phase 색인) · `.ledger/` |
| **제공 · 필요** | 제공 — `number_ledger.py reserve … --category AB`(가칭 아님 · 사람이 «권고대로» 정한 이름) · 장부 함수 `category_max`(가칭 · 아직 없다).<br>필요 — `check_docs.py` 의 `chain_id_scheme` · `_category_table` · `_chain_entry_file` · `CATEGORY_SERIAL_THRESHOLD`(고치지 않고 부른다) · `gen_tags.py` 의 `alias_issued` · `scan` · **`Q-560` 묶음의 `seed_docs.py` 가 분류 번호를 켠 project 에 빈 분류표 절과 `<!--tag:category_table-->` 를 심는 것**(끝에서 끝까지 확인 V5 — 먼저 들어간다) |
| **필요한 번호** | 요구 1(새 `SR`) · 설계 항목 1(새 `DD-RM`) · 시나리오 0 · 시험 항목 0 · Phase 1(Feature `rule_monitoring/doc_checker`) · 대기열 0 — 받음(2026-12-10 · 장부): `SR-262` · `DD-RM-103` · Phase 325 |
| **사슬 항목** | 신설 — 요구 하나 · 설계 항목 하나 · 고침 — 운용 [OC-0049]<!--r617655514470--> «어긋날 때» 한 줄(물음 4) · 그대로 — [SR-209]<!--r810789761507--> · [SR-221]<!--r217810825784--> · [SR-254]<!--r448108787062--> ~ [SR-256]<!--r207278502743--> · [DD-RM-79]<!--r220421373998--> · [DD-RM-99]<!--r502980351306--> |
| **판 올림 예측** | 안 올림 — 규격(`documentation_system`)과 검사기(`check_docs.py`)를 고치지 않는다 · 따르는 저장소에서 새로 울 검사가 없다([판올림판정]<!--r822839541044--> 넷 다 «아니오») |
| **검사 무게** | 보통 — 장부 코드를 고치므로 회귀 시험(13단계)이 돈다 · 표면 검토는 사슬 세 층(`OCD` · `SyRS` · `SDD`)마다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261210-2` · 가지 `aas-worker-20261210-2` · 바탕 `f9273ea55`(원래 작업 폴더 `main` = `origin/main` · `Q-560` 착수 뒤) · 병렬 가지(`Q-560` · `Q-577` 묶음과 함께 연다 · 들이기 순서 둘째) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r465521924992--> · 결과는 [walkthrough](walkthrough.md)<!--r208790474929--> |
| **작성** | 2026-12-10 · Claude Opus 5.5(작업자 AI 세션 aas_worker_20261210_2 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 `Q-554` — 무엇을 바라나

**대기열 행의 요지**(등록 2026-12-03 · 보강 2026-12-04 · 행 전문은 커밋 `f9273ea55` 의 `documents/Project_Task.md`):

- 사슬 ID 분류 번호를 켠 project 에서 번호 장부가 «분류 안 다음 번호» 를 내게 한다.
- `scripts/number_ledger.py` 는 병렬 가지에 번호를 «계열 최댓값 + 1» 로 낸다(`issued_max`).
  [완료 843차](../../Project_Task/completed_841_870/entry_2026-12-03_q553_chain_id_category.md)<!--r599183515440--> 가 `.doccheck.json` 열쇠 `chain_id_scheme: "category2_serial2"` 로 `MRS` · `OC` · `SR` · `IT` 번호를 «큰 분류 2자리 + 세부 2자리» 로 매기게 하면, 켜진 project 의 병렬 가지는 분류(AB)를 주고 그 분류 안 다음 CD 를 받아야 한다.
- 그 일의 계획 승인 때 범위 밖으로 뗐다 — 경위는 [그 일의 계획서 7.2 절](../chain_id_category_q553/work_plan.md)<!--r491671465137-->.
- 트리거: 분류 번호를 켠 project 가 병렬 가지(번호 장부)를 처음 쓰기 전 · 깨지는 것: 켠 project 에서 장부로 `SR` 을 받으면 다른 분류의 다음 번호가 나온다 · 방안 후보: `reserve` 에 큰 분류 인자를 더한다.

**사람의 원문**(2026-12-10 · 조정자 AI 세션 창 · 조정자 전달): «Q-554를 권고대로 진행하는데, 위임은 없음. 또한 Q-560, Q-577를 병렬로 진행할 수 있는지도 분석해줘.» → «결정 넷 권고대로» → «세 작업자 띄워».

**조정 쪽 판단**(사람의 원문이 아니다): 세 묶음을 함께 연다 · 들이기 순서 `Q-560` → `Q-554` → `Q-577` · 위임 없음 — 계획 승인과 사슬 층 승인은 사람이 한다 · 끝에서 끝까지 확인의 시험용 project 는 `Q-560` 묶음의 seed 도구로 심는다.

**사람이 «권고대로» 정한 방안**(조정자 지시서 2026-12-10 · 사람의 원문은 «권고대로» — 아래는 조정자가 적은 권고의 요지다):

- `reserve` 에 `--category AB` 를 더한다 — 켠 project 에서 없거나 진입 파일 분류표(`<!--tag:category_table-->`)에 없는 AB 면 거절한다.
- 그 분류 순번이 90 이상이면 `검사 D70` 과 같은 기준으로 알린다 · 끈 project 는 지금 그대로다.
- 시험은 기존 `tests/test_number_ledger.py` 꼴(임시 git 저장소 + worktree)로 단위 시험 · 끝에서 끝까지 확인은 시험용 project 하나(작업공간 저장소들 밖 임시 폴더 · 원격 없음 · 지우기 전에 조정자에게 묻는다).
- 장부를 쓰는 안내(skill `doc-coordinate` [doc-coordinate §4]<!--r464488048096--> 의 `reserve` 줄)가 바뀌면 변경 대상에 적는다 — `Q-577` 묶음과 겹칠 수 있다.

## 2. 지금 어떻게 되어 있나(2026-12-10 · 코드로 확인)

| 자리 | 지금 | 근거 |
|---|---|---|
| `cmd_reserve` | 다음 번호 = `issued_max`(원래 작업 폴더의 닻 기준 최대)와 `ledger_max`(장부 최대) 중 큰 것 + 1 · 분류 인자가 없다 | `scripts/number_ledger.py` `cmd_reserve` |
| `issued_max` | 계열 전체에서 `^SR-(\d+)$` 꼴로 센다 · 자리수는 Tag 사전의 가장 긴 번호 | 같은 파일 · 설계 [DD-RM-79]<!--r220421373998--> 25.2 |
| 장부가 받는 계열 | `Q` · `SR` · `OC` · `IT` · `DD` · `Phase` — `MRS` 는 받지 않는다 | `KINDS` |
| 분류 번호의 대상 계열 | `MRS` · `OC` · `SR` · `IT`(설계 항목은 밖) | 설계 [DD-RM-97]<!--r908782207240--> |
| 켬 판정 · 분류표 · 문턱 | `chain_id_scheme(root)` · `_category_table(path)`(첫 열 두 자리) · `_chain_entry_file` · `CATEGORY_SERIAL_THRESHOLD = 90`(«이상» 이면 운다) | `scripts/check_docs.py` `D70` 구획 · 설계 [DD-RM-99]<!--r502980351306--> |
| 시험의 바꿔 끼우기(mock) | `issued_max` 를 `lambda o, k, a, f` 네 인자로 바꿔 끼운다 — 세 곳 | `tests/test_number_ledger.py` |

**겹치는 계열** — `SR` · `OC` · `IT` 셋이 장부와 분류 번호에 함께 든다. `MRS` 는 장부가 받지 않아 이 일의 밖이다.

**바꿔 끼우기의 뜻** — `issued_max` 에 인자를 더하면 기존 시험 셋이 깨진다.
그래서 분류 안 최대는 **새 함수**로 세고 `issued_max` 의 꼴은 그대로 둔다(6 절).

## 3. 안 — 권고대로일 때 `reserve` 의 동작

| 경우 | 동작 | 종료 |
|---|---|---|
| 끈 project · `--category` 없음 | 지금 그대로 | 0 |
| 끈 project · `--category` 있음 | 거절 — «분류 번호를 켜지 않은 project» (물음 1) | 2 |
| 켠 project · `SR` · `OC` · `IT` · `--category` 없음 | 거절 — 분류를 달라 · 그 계열 분류표의 분류를 함께 보인다 | 2 |
| 켠 project · AB 가 두 자리 숫자가 아니거나 `00` | 거절 | 2 |
| 켠 project · AB 가 그 계열 분류표에 없음 · 분류표 자체가 없음 | 거절 — 분류표에 한 행을 더하라(뜻은 사람이 정한다) | 3 |
| 켠 project · AB 가 표에 있음 | 다음 번호 = «원래 작업 폴더의 AB 안 최대» 와 «장부의 AB 안 최대» 중 큰 것 + 1 · 네 자리 | 0 |
| 그 순번이 `90` 이상 | 번호를 내고 한 줄 알린다 — 새 분류를 열 때다(`검사 D70` 과 같은 문턱 · 같은 권고) | 0 |
| 그 순번이 `99` 를 넘음 | 거절 — 새 분류를 연다(물음 2) | 3 |
| 켠 project · `Q` · `DD` · `Phase` · `--category` 있음 | 거절 — 분류 번호의 대상이 아니다 | 2 |
| 켠 project · `Q` · `DD` · `Phase` · `--category` 없음 | 지금 그대로 | 0 |

- **켬 판정은 `D70` 과 같은 함수다** — 모르는 값이면 끈 것으로 본다. 왜: 검사와 장부가 «켜졌나» 를 다르게 답하면 장부가 낸 번호를 검사가 운다.
- **분류표는 `D70` 과 같은 자리 · 같은 읽기다** — 그 계열 진입 파일의 표지 아래 첫 열 두 자리. 진입 파일이 여럿이면 물음 3.
- **«AB 안 최대» 도 닻 방식이다** — 설계 [DD-RM-79]<!--r220421373998--> 25.2 와 같은 함수(`alias_issued`)에 접두만 `SR-AB` 로 좁힌다. 왜: 본문의 맨 번호를 세면 밖 저장소를 인용한 번호가 최대로 읽힌다(그 설계의 이유 그대로).
- 확신도: 동작 표는 코드와 설계를 읽고 짠 안이다 — 구현에서 함수 경계가 바뀔 수 있다.

## 4. 계획 물음 — 사람이 정할 것

**다섯 다 권고가 있다.** 권고와 다른 안을 고르면 3 절 표와 6 절 파일이 그만큼 바뀐다.

### 물음 1 — 끈 project 에서 `--category` 를 받으면

- (가) **거절한다** — 권고. 근거: 끈 project 에 분류를 준 것은 켰다고 잘못 믿은 신호다 · 말없이 무시하면 계열 최대 + 1 을 받고도 분류 번호를 받은 줄 안다.
- (나) 무시하고 지금처럼 낸다 — «끈 project 는 지금 그대로» 를 글자대로 읽은 안이다.
- 확신도: (가)도 «`--category` 를 주지 않으면 지금 그대로» 라 사람의 결정과 어긋나지 않는다고 읽었다 — 이 읽기가 맞는지가 물음이다.

### 물음 2 — 순번이 `99` 를 넘으면

- (가) **거절한다** — 권고. 근거: 다음 번호가 다섯 자리가 되어 `D70` «네 자리 아님» 이 운다 · 설계 [DD-RM-99]<!--r502980351306--> 가 «자릿수를 늘리지 않고 새 분류를 연다» 로 정했다.
- (나) 알리고 낸다 — 장부가 `D70` 이 울 번호를 스스로 낸다.

### 물음 3 — 한 계열의 진입 파일이 둘 이상이면

- 상황: `SR` 의 번호 공간은 project 전체 하나인데, 분류표는 진입 파일마다 하나다(설계 [DD-RM-98]<!--r315226277865-->). 지금 이 저장소 · 시험용 project 는 계열마다 진입 파일이 하나다.
- (가) **어느 한 분류표에라도 있으면 받는다** — 권고. 근거: 번호 공간이 하나라 «AB 안 최대» 는 어차피 project 전체로 센다 · 항목을 쓸 문서의 분류표에 없으면 `D70` 이 그 자리에서 운다([SR-257]<!--r859795268584-->).
- (나) 진입 파일이 둘 이상이면 `--entry <파일>` 을 더 받는다 — 인자가 하나 늘고, 지금 그런 project 가 없다.
- (다) 둘 이상이면 거절한다.

### 물음 4 — 운용 시나리오를 고치나(`OCD` 층)

- (가) **[OC-0049]<!--r617655514470--> 에 «어긋날 때» 한 줄을 더한다** — 권고. 내용: 병렬로 연 가지가 장부에서 번호를 받을 때 분류를 주지 못하면 다른 분류의 다음 번호를 받는다 — 같은 분류 안에서 겹침을 찾는 일이 그 항목을 놓친다.
  근거: 새 요구는 그것을 낳은 운용의 «어긋날 때» 를 가리켜야 한다(변경 계약 `requirement-to-scenario`) · 지금 두 시나리오(병렬 [OC-0041]<!--r300445387112--> · 분류 [OC-0049]<!--r617655514470-->) 어디에도 둘이 만나는 자리가 없다.
- (나) 고치지 않고 새 요구가 두 시나리오를 함께 가리킨다 — `OCD` 멈춤이 없어진다.
- 확신도: (가)가 시나리오를 «넓히는» 것인지는 `doc-ocd` 를 열어 다시 판정한다 — 넓힘이면 그 skill 의 규율을 따른다.

### 물음 5 — skill `doc-coordinate` 의 장부 줄을 고치나

- (가) **고친다** — 권고. 그 줄 끝 «번호는 `reserve`» 뒤에 «분류 번호를 켠 project 의 `SR` · `OC` · `IT` 는 `--category AB`» 한 구절.
  근거: 조정자 AI 세션이 읽는 자리는 그 줄이다 · 거절 알림만으로도 알 수는 있으나 한 번 막힌 뒤에 안다.
- (나) 고치지 않는다 — 거절 알림이 인자를 알려 준다.
- **`Q-577` 과 겹칠 수 있다** — `Q-577`(묶음 사이 작업자 맥락) 묶음이 같은 줄 곁을 고치면 들이기 순서(`Q-554` 가 먼저)대로 뒤 묶음이 합친다. 겹침은 장부의 `open-branch` 가 판정한다.

## 5. 사슬 층 판정

| 층 | 여나 | 무엇 | 멈춤 |
|---|---|---|---|
| `MRS` | 없다 — 이 저장소에 실물이 없다 | — | — |
| `OCD` | 물음 4 권고면 연다 | [OC-0049]<!--r617655514470--> «어긋날 때» 한 줄 | «Q-554 OCD 멈춤» |
| `SyRS` | 연다 — 장부가 «분류 안 다음 번호» 를 보장하는 것은 전에 없던 것이다 | 새 요구 하나 · 자리는 `014_anchor_scope.md` 의 [SR-221]<!--r217810825784--> 다음(장부 요구 곁) | «Q-554 SyRS 멈춤» |
| `SDD` | 연다 | `250_number_ledger.md` 에 새 설계 항목 하나 — 25.2 «번호를 세는 법» 곁 | «Q-554 SDD 멈춤» |
| `Implementation` | 연다 | Phase 하나 — Feature `rule_monitoring/doc_checker`(장부 Phase 가 모인 자리) | 없다(사슬 문서가 아니다) |
| 시험 계획 | 열지 않는다 — 장부 요구([SR-209]<!--r810789761507--> · [SR-221]<!--r217810825784-->)도 시험 항목 없이 단위 시험으로 검증해 왔다 · 되풀이되는 접점 시험이 생기지 않는다 | — | — |

- **[SR-209]<!--r810789761507--> · [SR-254]<!--r448108787062--> 를 넓히지 않는다** — 저쪽은 «들이는 번호가 장부에 있나» · «번호 꼴이 맞나» 이고, 이쪽은 «장부가 내는 번호가 그 분류 안 다음인가» 다(`doc-syrs` «넓히지 않고 신설»).
- **새 요구를 `015_chain_seed.md`(분류 번호 요구 곁)에 두는 안도 있다** — 장부 요구 곁을 권고한다. 근거: 이 요구가 없으면 깨지는 것이 장부 쪽 흐름이다.

## 6. 고칠 파일 — 권고대로일 때

| 파일 | 무엇 |
|---|---|
| `scripts/number_ledger.py` | `reserve` 에 `--category` · 켬 판정과 분류표는 `check_docs` 의 함수를 부른다(고치지 않는다) · 분류 안 최대는 새 함수(`category_max` 가칭)로 세고 `issued_max` · `ledger_max` 의 꼴은 그대로 · 머리 설명의 `reserve` 줄 |
| `scripts/messages/ko.json` · `en.json` | 알림 넷 — 분류가 필요하다 · 분류표에 없다 · 끈 project 다(물음 1) · 순번 문턱 / 바닥(물음 2) · 두 언어 같은 이름([SR-224]<!--r564806331812-->) |
| `tests/test_number_ledger.py` | 새 묶음 — 3 절 표의 행마다 하나 · 기존 바꿔 끼우기 셋은 그대로 돈다 |
| `skills/doc-coordinate/SKILL.md` | 물음 5 |
| 사슬 문서 · 변경이력 · `Traceability.md` | 5 절 · 층마다 멈춘 뒤 승인을 받고 커밋 |
| Phase · `feature_plan.md` | 번호는 장부(조정자) · 변경이력 한 줄 |

- **`check_docs.py` 를 고치지 않는다** — `_chain_entry_file` 은 문서 객체의 `path` 만 쓰므로 장부가 경로만 든 객체로 부른다. 근거: 검사기를 고치면 판 올림을 다시 판정해야 하고, 이 일은 검사의 동작을 바꾸지 않는다.
  확신도: 내부 함수(밑줄)를 밖에서 부르는 것이라 구현 때 공개 이름 하나로 빼는 편이 낫다고 보이면 먼저 멈추고 묻는다 — 그때는 `check_docs.py` 가 변경 대상에 든다.
- **계획 점검 물음 둘**([doc-work §1.5]<!--r402430726297-->) — 바꾸는 명령을 설명하는 안내서는 skill `doc-coordinate` 의 [doc-coordinate §4]<!--r464488048096--> 하나다(`Guide/` · `Reference/` 에는 `reserve` 가 없다 · grep 으로 확인). 바꾸는 함수를 바꿔 끼우는 시험은 `issued_max` 셋이다 — 꼴을 그대로 두어 피한다.
- **`Q-560` 과 겹칠 수 있는 파일** — `documents/Traceability.md` · `documents/SyRS/000_SyRS_ai_agent_skills/070_sources.md` · 사슬 변경이력. `Q-560` 이 먼저 들어가므로 이 묶음이 들이기에서 합친다.

## 7. 검증 계획

| # | 항목 | 통과 기준 |
|---|---|---|
| V1 | 끈 저장소 무영향 | 이 저장소(끈 project)에서 `--category` 없는 `reserve` 가 전과 같은 번호를 낸다 · 기존 `tests/test_number_ledger.py` 통과 |
| V2 | 분류 안 다음 번호 | 단위 시험 — 임시 저장소에 열쇠를 켜고 분류표 `01` · `02`, 요구 `SR-0103` · `SR-0201` 을 두면 `--category 01` 이 `SR-0104`, `--category 02` 가 `SR-0202` 를 낸다 · 장부에 `SR-0104` 가 있으면 다음은 `SR-0105` |
| V3 | 거절 | 3 절 표의 거절 행마다 종료 코드와 알림 이름이 맞고 장부에 아무것도 안 쓴다 |
| V4 | 순번 문턱 | `SR-0189` 가 있으면 `SR-0190` 을 내며 한 줄 알린다 · `SR-0199` 가 있으면 거절(물음 2 권고) |
| V5 | 끝에서 끝까지 | `Q-560` 이 들어간 뒤 — 작업공간 저장소들 밖 임시 폴더에 seed 도구로 켠 project 를 심고(원격 없음) 분류표에 행을 더해, 조정자 표지 · 병렬 가지를 세워 `reserve SR --category` 를 부르고 그 번호로 쓴 요구가 `검사 D70` 과 들이기 검사(`check`)를 함께 통과한다 · 지우기 전에 조정자에게 묻는다 |
| V6 | 회귀 | `python -m pytest tests -q` 통과 · `check_all` 이 이 일 전보다 지적이 늘지 않는다 |

## 8. 되돌리기

- 계획 단계 — 이 폴더 셋과 `Project_Task.md` 두 줄(«진행 중» 추가 · «예정» 지움)을 되돌리면 원상이다.
- 작업 단계 — `--category` 를 주지 않으면 동작이 그대로이므로, 인자와 새 함수 · 알림 · 시험을 걷어 내면 원상이다. 사슬 문서는 새 항목을 철회 표시로 남긴다(지우지 않는다).

## 9. 결과

- 물음 다섯이 모두 (가)로 승인되어 그대로 만들었다 — 어긋난 것은 [결과 보고](walkthrough.md)<!--r208790474929--> 가 갖는다.
- `reserve --category AB` 가 분류 안 다음 번호를 낸다 · V5 에서 장부가 낸 번호가 `검사 D70` 과 장부 `check` 를 함께 지났다.
- 판은 올리지 않는다 — 결과 보고 4 절.
- 완료 870차 · 1 절 제목의 닻은 그 완료 항목 파일이 이었다.

## 변경이력

- **2026-12-10 (3차)** — 9 절 결과를 적고 닫았다 · 1 절 제목의 닻을 완료 항목으로 넘겼다(Claude Opus 5.5).

- **2026-12-10 (2차)** — 계획 본문(2 ~ 9 절 · 머리글의 병렬 묶음 행) — 멈춤 «Q-554 계획 승인» · 물음 다섯(Claude Opus 5.5).

- **2026-12-10** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 번호 장부 | 병렬로 연 가지에 사슬 안 번호를 조정자 AI 세션이 나눠 주는 스크립트(`number_ledger.py`)와 그 기록 |
| 분류 번호 | 사슬 항목 번호의 앞 두 자리를 큰 분류, 뒤 두 자리를 그 분류 안 순번으로 쓰는 꼴 |
