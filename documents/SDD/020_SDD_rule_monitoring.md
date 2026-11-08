---
type: sdd
updated: 2026-11-08
status: reviewed
entrypoint: directory
tag: t141733652089
implements: [SR-17, SR-18, SR-19, SR-66, SR-27, SR-28, SR-30, SR-31, SR-32, SR-33, SR-34,
             SR-37, SR-38, SR-39, SR-40, SR-41, SR-42, SR-43, SR-44, SR-45,
             SR-46, SR-47, SR-48, SR-55, SR-62, SR-64, SR-65, SR-72, SR-73,
             SR-74, SR-75, SR-76, SR-77, SR-96, SR-97, SR-98,
             SR-99, SR-100, SR-101, SR-103,
             SR-105, SR-106, SR-110, SR-111, SR-112, SR-80, SR-115, SR-116,
             SR-60, SR-118, SR-119, SR-122, SR-123, SR-125, SR-131,
             SR-140, SR-141,
             SR-154, SR-155, SR-156, SR-159, SR-163, SR-188, SR-189,
             SR-190, SR-191]
---

# 규칙 준수 감시 — 설계 (진입점 · 문서맵)

<!--tag:head_table-->
| 항목 | 내용 |
|---|---|
| **상위** | [SyRS §1.1 규칙감시](../SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md)<!--r867804687927--> · [SyRS §3 경계](../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133-->(boundary) — 요구 ID 는 frontmatter `implements` 가 갖는다([체계 §5.2.5]<!--r619387331328-->) |
| **ID 접두** | **`RM`** — 이 설계의 항목은 `DD-RM-NN` 이다([체계 §5.2.5]<!--r619387331328--> · [ADR-DS-0014](../documentation_system/Decisions/ADR-DS-0014_design_item_ids.md)<!--r712152315717-->) |
| **하위** | **Feature 일곱** — 이 문서 [Feature구성]<!--r554792231098--> 가 목록과 이관표를 갖는다 |
| **성격** | 「**지금 어떤 구조인가 · 판단내용**」([체계 §4.0]<!--r562054827430-->). 「어떻게 도입했나」는 하위 계획서 |
| **박제는 어디** | 「**그때** 왜 그렇게 정했나」는 [`Decisions/`](../Decisions/0001_change_contract_design.md)<!--r664921806324-->([체계 §4.4]<!--r426141148480-->) |
| **이 파일** | **진입점이다** — 규칙 본문은 [`SDD_rule_monitoring/`](020_SDD_rule_monitoring/) 이 갖는다([SDD_RM §7]<!--r765196615220-->) |
| **작성자** | Claude (Opus 5, 1M context) |
| **진입점** | [`SDD_Top`](000_SDD_ai_agent_skills.md)<!--r480729162539--> — 어느 설계가 어느 Unit 을 받나 |

> **이 문서가 없어서 문제가 났다.** 2026-07-31 까지 감시 층에는 설계를 둘 자리가 없었고,
> 그래서 계획서가 설계를 겸했다. 계획서는 종료 시 박제되는데 감시 구조는 계속 바뀌므로
> 갱신 압력이 `SyRS` 쪽으로 새기 시작했다. 체계 **v7.19** 가 그 진단으로 나왔다.
>
> **2026-08-06 에 파일을 나눴다**(2,408줄 · 약 81k 토큰 → 한 번에 안 읽혔다).
> **경로는 그대로 두었다** — 바깥에서 이 경로를 문서 85곳·코드 54곳이 가리켰다(2026-08-06 실측).
> 경위: [sdd_rule_monitoring_split 계획서 §7](../Works/sdd_rule_monitoring_split/work_plan.md)<!--r564994713743-->

## 0. 어느 절이 어느 요구를 이행하나

> **이행 선언은 [이행선언](../Traceability.md)<!--r122822553334--> §4.2 가 갖는다** (2026-08-28 이동).
> **여기 표를 두지 않는다** 🔴 — 두면 같은 내용이 두 곳이 되어 한쪽만 고쳐진다
> ([체계 §4.4.2](../documentation_system/041_chain.md)<!--r399211200371-->).

> **어느 구현이 이행하나는 [Feature구성]<!--r554792231098-->** 가 갖는다.
> **절 번호가 어느 파일인지는 [SDD_RM §7]<!--r765196615220--> 대응표가 알려 준다.**

> **설계 항목 ID 는 «절 제목» 에 있다**([체계 §5.2.5]<!--r619387331328-->) — 이 설계의 접두는 `RM` 이고
> 지금 부여된 것은 **`DD-RM-01`~`DD-RM-67`** 다(2026-11-08 실측). **가리켜지는 절만** 갖는다.

---

## 7. 파일 지도 [SDD_RM §7]<!--t765196615220-->

**절 번호는 분할 전 그대로다.** 코드·설정 54곳이 `SDD §3.x` 로 가리키고 있어 밀지 않았다(2026-08-06 실측).

```text
documents/SDD/
├─ 020_SDD_rule_monitoring.md     ← 이 파일. 진입점 · 문서맵 (선언은 §4 로 이사)
└─ 020_SDD_rule_monitoring/
    ├─ 010_categories.md     §1              무엇을 감시하는가 — 규칙의 범주
    ├─ 020_overview.md       §2              세 층 구조 · 등급 축 · 상태 검사기 · 판정 절차
    ├─ 031_hook_doc.md       §3 도입·3.1·3.7  hook H2 — 신설 환기 · 마감 환기(§3.7.1)
    ├─ 032_hook_answer.md    §3.2            hook H5 — 답변 검사기
    ├─ 033_hook_code.md      §3.3·§3.4·§3.8·§3.9 hook H3·H7·H8 — Stop 시점의 세 판정
    ├─ 034_hook_session.md   §3.5 · §3.6     hook H4 · H1 — 세션 종료와 시작
    ├─ 040_relation.md       §4              관계 검사기 — 변경 계약 · 신선도
    ├─ 050_thresholds.md     §5 · §6         임계값 · 경고 기준선 · 여기 없는 것
    ├─ 060_helper.md         §helper         helper 도구 — 고치는 쪽 (감시의 짝)
    ├─ 090_tests.md          §9              회귀 시험 — 감시 기계를 감시한다
    ├─ 100_chain.md          §10             사슬 대조 — 선언과 계산값을 맞댄다
    ├─ 110_eol.md            §11             줄끝 — 도구가 파일을 되쓸 때
    ├─ 130_tag_integrity.md  §13             Tag 표기·참조 무결성 — 목적·판정 일곱·범위
    ├─ 140_path_integrity.md §14             경로 무결성 — script 가 참조한 문서 이름
    ├─ 150_spec_repo_link.md §15             규격 저장소 링크 — 실물처럼 지나기 · 끊어짐 알림 · 만드는 수단
    ├─ 160_skill_tag_layer.md §16             skill 의 Tag 층 — 닻 자리·사본 변환·검사 `D47`
    ├─ 170_spec_example.md §17               규격의 «자기 예시» — 판정기를 빌린다 · 검사 `D49`
    ├─ 180_harness_port.md §18               감시를 여러 harness 로 — 어댑터 셋 · 되먹임 사상 · 차례
    ├─ 190_doc_plain_ref.md §19              문서의 평문 절 참조 — 한 판독기 · 할 일 셋 · 새로 쓴 줄
    ├─ 200_source_plain_ref.md §20           소스 주석의 평문 절 참조 — 같은 판독기의 소스 입구 · 검사 `D52` · 안 풀리는 숨은번호 · 새로 쓴 줄
    ├─ 210_queue_number.md   §21              대기열 번호의 발급 — 닻으로 «발급 최대» 를 구한다 · 조회·검사 두 입구 · 검사 `D55`
    ├─ 220_structural_words.md §22           구조 낱말과 병기 · 본문 언어 — 병기를 떼고 견주는 공용 함수 · 낱말 그대로 찾던 자리 · 관문 시험
    ├─ 230_secret_grades.md    §23           비밀 등급 폴더 — 문서 목록에서 뺀다 · 비밀 참조 판정 · 정책 검사 · 관문 시험
    ├─ 240_code_map_refs.md    §24           박제 지도를 가리키는 살아 있는 참조 — 검사 `D60` · 과녁 · 출처 · 과도기 예외 · 관문 시험
    ├─ 980_glossary.md       용어 요약표 (정본)
    └─ CHANGELOG.md          변경이력 (누적) — 전 절의 이력이 여기 하나에
```

### 절 → 파일 대응

| 절 | 무엇을 정하나 | 파일 (`rule_monitoring/`) |
|---|---|---|
| §0 | 이행 선언 **포인터** | `Traceability.md` §4.2 (2026-08-28 이사) |
| §1 | 규칙의 범주 · 검사기와 hook 의 구분 | [010_categories](020_SDD_rule_monitoring/010_categories.md)<!--r475985684991--> |
| §2 | 세 층 · 알림형·되먹임형 · 상태 검사기 · **코드별 판정 절차**([DD-RM-14]<!--r566646774720-->) | [020_overview](020_SDD_rule_monitoring/020_overview.md)<!--r341432359681--> |
| §3.1·§3.7·§3.11·§3.12 | `hook H2`·`H10` — 문서 규격 · 신설 환기 · **마감 환기**([SDD_RM §3.7.1]<!--r928192092251-->) · 문장 검토 · 「누가 고쳤나」 | [031_hook_doc](020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> |
| §3.2 | `hook H5` — 답변 가독성 | [032_hook_answer](020_SDD_rule_monitoring/032_hook_answer.md)<!--r686620836061--> |
| §3.3·§3.4·§3.8·§3.9·§3.10·§3.13 | `hook H3`·`H7`·`H8`·`H9`·`H11` — `Stop` 시점의 판정 · **저장소 단위 검사**(`H9`) · **닫힌 시점 등재**(`H11`) | [033_hook_code](020_SDD_rule_monitoring/033_hook_code.md)<!--r640646983620--> |
| §3.5·§3.6 | `hook H4`·`H1` — 세션 종료 · 시작 | [034_hook_session](020_SDD_rule_monitoring/034_hook_session.md)<!--r116360415916--> |
| §4 | 변경 계약 · 신선도 추적 · **판 올림 환기**([DD-RM-38]<!--r983605047019-->) · 나뉜 문서의 옆 폴더([DD-RM-64]<!--r206470931883-->) | [040_relation](020_SDD_rule_monitoring/040_relation.md)<!--r902514521578--> |
| §5·§6 | 임계값 · 경고 기준선 · 밀린 판 · **판 거름**([DD-RM-65]<!--r731524318750-->) · 만들지 않은 것 | [050_thresholds](020_SDD_rule_monitoring/050_thresholds.md)<!--r214130400267--> |
| §helper | **helper 도구** — 요구인가 helper 인가 · 승격 · 공통 층 조건 | [060_helper](020_SDD_rule_monitoring/060_helper.md)<!--r562316895776--> |
| §9 | 회귀 시험 — 무엇을 시험하나 · 뮤테이션 · 통합 시험과의 경계 | [090_tests](020_SDD_rule_monitoring/090_tests.md)<!--r590367564796--> |
| §10 | 사슬 대조 — 되짚는 경로 · 침묵할 자리 셋 · **판정 절차**([D13판정절차]<!--r850776771356-->) | [100_chain](020_SDD_rule_monitoring/100_chain.md)<!--r733520554416--> |
| §11 | 줄끝 — 원인을 재는 선택 · 실사고 3회 | [110_eol](020_SDD_rule_monitoring/110_eol.md)<!--r684830691607--> |
| §13 | Tag 표기·참조 무결성 — `검사 D15` 전부(목적 · 판정 일곱 · 범위) · 추적 ID 정의처와 인용(`검사 D53` · `D54`) | [130_tag_integrity](020_SDD_rule_monitoring/130_tag_integrity.md)<!--r354559569485--> |
| §14 | 경로 무결성 — script 가 참조한 문서 이름 · 수단 셋 · 「없음」 세 갈래 | [140_path_integrity](020_SDD_rule_monitoring/140_path_integrity.md)<!--r236557190545--> |
| §15 | 규격 저장소 링크 — 실물처럼 지나기 · 끊어짐은 **hook 만** 잰다 · 만드는 수단 | [150_spec_repo_link](020_SDD_rule_monitoring/150_spec_repo_link.md)<!--r171282400865--> |
| §16 | skill 의 Tag 층 — 닻 자리 · 사본 변환 · 검사 `D47` | [160_skill_tag_layer](020_SDD_rule_monitoring/160_skill_tag_layer.md)<!--r561040502515--> |
| §17 | 규격의 «자기 예시» — 판정기를 빌린다 · 검사 `D49` | [170_spec_example](020_SDD_rule_monitoring/170_spec_example.md)<!--r242861919969--> |
| §18 | 감시를 여러 harness 로 — 어댑터 셋 · **되먹임 사상** · 쓰기 자리 · 차례 | [180_harness_port](020_SDD_rule_monitoring/180_harness_port.md)<!--r522656490288--> |
| §19 | 문서의 평문 절 참조 — **한 판독기**로 `검사 R2`·`D22` 를 넓힌다 · 할 일 셋 · **새로 쓴 줄만** 되먹인다 | [190_doc_plain_ref](020_SDD_rule_monitoring/190_doc_plain_ref.md)<!--r848721078554--> |
| §20 | 소스 주석의 평문 절 참조 — **같은 판독기의 소스 입구** · 주석과 출력 문자열을 가른다 · `검사 D52` · **어디서도 안 풀리는 숨은번호** · **기계는 소스를 고치지 않는다** | [200_source_plain_ref](020_SDD_rule_monitoring/200_source_plain_ref.md)<!--r156369407223--> |
| §21 | 대기열 번호의 발급 — **본문을 훑지 않고 «닻» 으로 발급 최대를 구한다** · 조회와 검사 두 입구가 한 벌을 쓴다 · `검사 D55` 는 **새로 쓴 줄만** 본다 | [210_queue_number](020_SDD_rule_monitoring/210_queue_number.md)<!--r380052670397--> |
| §22 | 구조 낱말과 병기 · 본문 언어 — **병기를 떼고 견주는 공용 함수 하나**를 낱말 그대로 찾던 자리가 부른다 · 판정은 본문 언어와 무관 · 관문 시험이 계약 | [220_structural_words](020_SDD_rule_monitoring/220_structural_words.md)<!--r380692935483--> |
| §23 | 비밀 등급 폴더 — **문서 목록을 내는 함수 하나**가 비밀 폴더를 뺀다 · 비밀 참조는 대상이 있을 때만 잰다 · 정책 검사 셋(`D57` · `D58` · `D59`) · 관문 시험이 계약 | [230_secret_grades](020_SDD_rule_monitoring/230_secret_grades.md)<!--r426489581873--> |
| §24 | 박제 지도를 가리키는 살아 있는 참조 — **닻으로 가리킨 지도 절만** 짚는다(`검사 D60` · 경고) · 형제 루트까지 · 박제 · 누적 문서와 «변경이력» 줄은 거른다 · **바퀴 전 설계는 «서술 지도» 행으로 거른다**([DD-RM-67]<!--r315570368058-->) | [240_code_map_refs](020_SDD_rule_monitoring/240_code_map_refs.md)<!--r209549846521--> |

> **가운데 열이 한국어 검색을 받는다** — 경로는 영문이라 「신선도」로 `grep` 해도
> 파일명은 안 걸린다. 대신 이 표의 「무엇을 정하나」가 걸린다([체계 §5.7.1]<!--r674405830696-->).

### 파일 경계를 절 번호가 아니라 **hook 실물**로 잡았다

| 절 | 실물 |
|---|---|
| `SDD §3.1` + `§3.7` | **같은 `hook H2`** — 뒤가 앞의 확장이다 |
| `SDD §3.3` + `§3.4` | **같은 `hook H3`** — 앞이 뒤에 흡수됐다 |
| `SDD §3.8` | **같은 `mode_stop`** — `H7` 은 `H3` 옆에 산다(2026-08-08) |
| `SDD §3.9` | **같은 `mode_stop`** — `H8` 도 그렇다(2026-08-14). 🔴 **요구는 [SR-32]<!--r561898453301--> 로 갈린다** |

**한 파일 안에서 번호가 불연속이다**(`§3.1` 다음 `§3.7`).

**버린 대안과 가른 기준은 [ADR-0022](../Decisions/0022_split_by_hook_not_section.md)<!--r381956320024--> 가 갖는다** —
번호 순으로 자르기 · 요구로 가르기 · *"머리글 한 줄로 복구되는가"*.

### 어디를 볼 것인가

| 하려는 것 | 열 파일 |
|---|---|
| 어느 요구가 어디서 이행되나 | `Traceability.md` §4.2 |
| hook 하나의 동작을 안다 | 위 대응표에서 그 `hook` 파일 하나 |
| 검사기·기준선을 안다 | 위 대응표의 [DD-RM-01]<!--r711883871262--> + [관계검사기]<!--r464105706355--> |
| **문서를 «고치는» 도구를 안다** | **§helper** — 검사기는 보고만 한다 |
| **이 설계를 고친다 · 판정한다** | **전부** — 절 사이 참조가 많다(2026-08-06 에 111건) |
| **어느 Feature 가 이것을 구현하나** | **[Feature구성]<!--r554792231098-->** — 아래 |

## 12. Feature 구성 — 이 설계를 누가 이행하나 [Feature구성]<!--t554792231098-->

**[SDD_RM §7]<!--r765196615220--> 과 축이 다르다** — 저쪽은 **이 설계의 절**이 어느 파일에 있나이고,
여기는 **이 설계의 구현**이 어느 Feature 에 있나다.

| Feature | 무엇 | 옛 Phase |
|---|---|---|
| [`hooks`](../Implementation/rule_monitoring/hooks/feature_task.md)<!--r680742804093--> | `H1`~`H5` | 1·2·4·16·19·28·30·33·36·37·40·42 |
| [`doc_checker`](../Implementation/rule_monitoring/doc_checker/feature_task.md)<!--r344324237103--> | `check_docs.py` | 6·13·38·43 |
| [`relation_checkers`](../Implementation/rule_monitoring/relation_checkers/feature_task.md)<!--r766860068899--> | 변경 계약 · 신선도 | 10·12·14·20·21·22·27 |
| [`answer_checker`](../Implementation/rule_monitoring/answer_checker/feature_task.md)<!--r717772834647--> | `check_answer.py` | 5·7·8 |
| [`regression_tests`](../Implementation/rule_monitoring/regression_tests/feature_task.md)<!--r782192031005--> | `tests/` | 41·44 |
| [`spec_layer`](../Implementation/rule_monitoring/spec_layer/feature_task.md)<!--r840375084452--> | 요구·설계 정비와 감사 | 11·15·17·23·24·25·26·29·31·32·34·35·39 |
| [`helpers`](../Implementation/rule_monitoring/helpers/feature_task.md)<!--r250673670320--> | 문서를 **고치는** 도구 — §helper | — (2026-08-09 신설) |

> **「옛 Phase」 는 이관표다.** 2026-08-06 Feature 분할 전에는 번호가 **Unit 전역**이었고,
> 바깥이 그 번호로 인용하고 있어 **번호를 새로 매기지 않았다**([체계 §4.15]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).
> 지금 규격은 **Feature 별 유일**이다([체계 §4.13.3]<!--r781179298565--> · `v8.81`).

> **2026-08-15~17 에 만들어진 `19`·`21`~`24` 는 위 표의 번호가 아니다.**
> 분할 뒤인데 Unit 축에 잘못 놓인 것들이고, 2026-08-18 에 `spec_layer` **85~89** 로 옮겼다.
> 각 파일이 머리글에 「옛 번호」 행을 갖는다.
> 경위: [Unit 층 해체](../Works/rule_monitoring_unit_dissolution/work_plan.md)<!--r199106827126-->

**도입이 어떻게 끝났나는 [`Works/rule_monitoring_introduction/`](../Works/rule_monitoring_introduction/walkthrough.md)<!--r958695121968--> 가 갖는다.**
Feature 는 계속 살고, 도입은 2026-08-16 에 종료됐다([체계 §4.8.7]<!--r336404081098-->).

---

## 변경이력

**이 파일은 변경이력을 갖지 않는다** — [`CHANGELOG.md`](020_SDD_rule_monitoring/CHANGELOG.md)<!--r720285140289--> 가 정본이다.
🔴 여기 다시 적으면 두 벌이 되어 반드시 어긋난다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->).

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

> 이 설계의 용어 정본은 [용어 요약표](020_SDD_rule_monitoring/980_glossary.md)<!--r161695956710--> 다.
> 아래는 **이 파일에만** 나오는 말이다.

| 용어 | 쉬운 설명 |
|------|-----------|
| 진입점 | 문서 뭉치를 열 때 먼저 보는 파일. **경로가 바뀌면 바깥 참조가 다 깨진다** |
| 문서맵 | 어느 내용이 어느 파일에 있는지 알려 주는 표. 내용을 **요약하지 않는다** |
| 파일 경계 | 어디서 자르나. 여기서는 절 번호가 아니라 **hook 실물**이 정했다 |
