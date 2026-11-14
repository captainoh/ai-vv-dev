---
type: sdd
updated: 2026-11-14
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
             SR-190, SR-191, SR-194, SR-195, SR-196, SR-198,
             SR-200, SR-201, SR-202, SR-203, SR-204, SR-205, SR-209, SR-210, SR-211, SR-212, SR-213]
---

# 규칙 준수 감시 — 설계 (진입점 · 문서맵)

<!--tag:head_table-->
| 항목 | 내용 |
|---|---|
| **상위** | [SyRS §1.1 규칙감시](../SyRS/000_SyRS_ai_agent_skills/011_compliance_watch.md)<!--r867804687927--> · [SyRS §3 경계](../SyRS/000_SyRS_ai_agent_skills/030_boundary.md)<!--r704091834133-->(boundary) — 요구 ID 는 frontmatter `implements` 가 갖는다([체계 §5.2.5]<!--r619387331328-->) |
| **ID 접두** | **`RM`** — 이 설계의 항목은 `DD-RM-NN` 이다([체계 §5.2.5]<!--r619387331328--> · [ADR-DS-0014](../documentation_system/Decisions/ADR-DS-0014_design_item_ids.md)<!--r712152315717-->) |
| **하위** | **Feature** — 이 문서 [Feature구성]<!--r554792231098--> 가 목록과 이관표를 갖는다 |
| **성격** | 설계 — 무엇을 담나는 [체계 §4.0]<!--r562054827430--> 이 갖는다 |
| **박제는 어디** | 「**그때** 왜 그렇게 정했나」는 [`Decisions/`](../Decisions/)([체계 §4.4]<!--r426141148480-->) |
| **이 파일** | **진입점이다** — 규칙 본문은 [`020_SDD_rule_monitoring/`](020_SDD_rule_monitoring/) 이 갖는다([SDD_RM §7]<!--r765196615220-->) |
| **서술 지도** | [`Analysis/code_map/020_rule_monitoring/`](../Analysis/code_map/020_rule_monitoring/) — 코드가 지금 하는 일을 그때 읽어 적은 것 · 규범은 이 설계가 정본이다 |
| **진입점** | [`SDD_Top`](000_SDD_ai_agent_skills.md)<!--r480729162539--> — 어느 설계가 어느 Unit 을 받나 |

## 0. 어느 절이 어느 요구를 이행하나

> **이행 선언은 [이행선언](../Traceability.md)<!--r122822553334--> §4.2 가 갖는다** — 여기 표를 두지 않는 까닭은 [체계 §4.4.2](../documentation_system/041_chain.md)<!--r399211200371--> 가 갖는다.

> **어느 구현이 이행하나는 [Feature구성]<!--r554792231098-->** 가 갖는다.
> **절 번호가 어느 파일인지는 [SDD_RM §7]<!--r765196615220--> 대응표가 알려 준다.**

> 설계 항목 ID 의 자리와 부여는 [체계 §5.2.5]<!--r619387331328--> 가 갖는다 — 이 설계의 접두는 `RM` 이다.

---

## 7. 파일 지도 [SDD_RM §7]<!--t765196615220-->

**절 번호는 분할 전 그대로 — 밀지 않는다.** 바깥이 `SDD §3.x` 로 가리킨다 — 그날의 실측(2026-08-06)은 변경이력 32차가 갖는다.
**`§8` 은 재사용하지 않는다** — helper 가 하루 쓰고 `§helper` 로 옮겨 간 번호다(2026-08-09) · 박제 문서 여럿에 `SDD §8` 로 남아 있다.

```text
documents/SDD/
├─ 020_SDD_rule_monitoring.md     ← 이 파일. 진입점 · 문서맵 (선언은 Traceability §4.2)
└─ 020_SDD_rule_monitoring/
    ├─ 010_categories.md     §1              무엇을 감시하는가 — 규칙의 범주
    ├─ 020_overview.md       §2              세 층 구조 · 등급 축 · 상태 검사기 · 판정 절차
    ├─ 031_hook_doc.md       §3 도입·3.1·3.7·3.11·3.12·3.15  hook H2·H10 — 신설 환기 · 마감 환기(§3.7.1) · 문장 검토 · 체계 밖 침묵
    ├─ 032_hook_answer.md    §3.2            hook H5 — 답변 검사기
    ├─ 033_hook_code.md      §3.3·§3.4·§3.8·§3.9·§3.10·§3.13·§3.14 hook H3·H7·H8·H9·H11 — Stop 시점의 판정
    ├─ 034_hook_session.md   §3.5 · §3.6     hook H4 · H1 — 세션 종료와 시작
    ├─ 035_hook_exec_guard.md §3.16          hook H12 — 셸 명령이 돌기 전에 막는 실행 안전 장치
    ├─ 040_relation.md       §4              관계 검사기 — 변경 계약 · 신선도
    ├─ 050_thresholds.md     §5 · §6         임계값 · 경고 기준선 · 여기 없는 것
    ├─ 060_helper.md         §helper         helper 도구 — 고치는 쪽 (감시의 짝)
    ├─ 090_tests.md          §9              회귀 시험 — 감시 기계를 감시한다
    ├─ 100_chain.md          §10             사슬 대조 — 선언과 계산값을 맞댄다
    ├─ 110_eol.md            §11             줄끝 — 도구가 파일을 되쓸 때
    ├─ 130_tag_integrity.md  §13             Tag 표기·참조 무결성 — 목적·판정·범위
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
    ├─ 250_number_ledger.md    §25           번호 장부와 병렬 후보 — 조정자의 발급 · 들이기 검사 · 호출자 확인 · 겹침 거부
    ├─ 980_glossary.md       용어 요약표 (정본)
    └─ CHANGELOG.md          변경이력 (누적) — 전 절의 이력이 여기 하나에
```

### 절 → 파일 대응

| 절 | 무엇을 정하나 | 파일 (`rule_monitoring/`) |
|---|---|---|
| §0 | 이행 선언 **포인터** | `Traceability.md` §4.2 (2026-08-28 이사) |
| §1 | 규칙의 범주 · 검사기와 hook 의 구분 | [010_categories](020_SDD_rule_monitoring/010_categories.md)<!--r475985684991--> |
| §2 | 세 층 · 알림형·되먹임형 · 상태 검사기 · **코드별 판정 절차**([DD-RM-14]<!--r566646774720-->) | [020_overview](020_SDD_rule_monitoring/020_overview.md)<!--r341432359681--> |
| §3.1·§3.7·§3.11·§3.12·§3.15 | hook 의 공통([DD-RM-02]<!--r725022693428-->) · `hook H2`·`H10` — 문서 규격 · 신설 환기 · **마감 환기**([SDD_RM §3.7.1]<!--r928192092251-->) · 문장 검토 · 「누가 고쳤나」 · 체계 밖 침묵([DD-RM-68]<!--r529845604762-->) | [031_hook_doc](020_SDD_rule_monitoring/031_hook_doc.md)<!--r578108176232--> |
| §3.2 | `hook H5` — 답변 가독성 | [032_hook_answer](020_SDD_rule_monitoring/032_hook_answer.md)<!--r686620836061--> |
| §3.3·§3.4·§3.8·§3.9·§3.10·§3.13·§3.14 | `hook H3`·`H7`·`H8`·`H9`·`H11` — `Stop` 시점의 판정 · **저장소 단위 검사**(`H9`) · **닫힌 시점 등재**(`H11`) · 어느 저장소를 보나 | [033_hook_code](020_SDD_rule_monitoring/033_hook_code.md)<!--r640646983620--> |
| §3.5·§3.6 | `hook H4`·`H1` — 세션 종료 · 시작 | [034_hook_session](020_SDD_rule_monitoring/034_hook_session.md)<!--r116360415916--> |
| §3.16 | `hook H12` — 표준 입력으로 python 에 코드를 넘기는 셸 명령을 돌기 전에 막는다 · 감시가 아닌 실행 안전 장치 · 표지 문 밖 | [035_hook_exec_guard](020_SDD_rule_monitoring/035_hook_exec_guard.md)<!--r438441711682--> |
| §4 | 변경 계약 · 신선도 추적 · **판 올림 환기**([DD-RM-38]<!--r983605047019-->) · 나뉜 문서의 옆 폴더([DD-RM-64]<!--r206470931883-->) | [040_relation](020_SDD_rule_monitoring/040_relation.md)<!--r902514521578--> |
| §5·§6 | 임계값 · 경고 기준선 · 밀린 판 · **판 거름**([DD-RM-65]<!--r731524318750-->) · 만들지 않은 것 | [050_thresholds](020_SDD_rule_monitoring/050_thresholds.md)<!--r214130400267--> |
| §helper | **helper 도구** — 요구인가 helper 인가 · 승격 · 공통 층 조건 | [060_helper](020_SDD_rule_monitoring/060_helper.md)<!--r562316895776--> |
| §9 | 회귀 시험 — 무엇을 시험하나 · 뮤테이션 · 통합 시험과의 경계 | [090_tests](020_SDD_rule_monitoring/090_tests.md)<!--r590367564796--> |
| §10 | 사슬 대조 — 되짚는 경로 · 침묵할 자리 셋 · **판정 절차**([D13판정절차]<!--r850776771356-->) | [100_chain](020_SDD_rule_monitoring/100_chain.md)<!--r733520554416--> |
| §11 | 줄끝 — 원인을 재는 선택 | [110_eol](020_SDD_rule_monitoring/110_eol.md)<!--r684830691607--> |
| §13 | Tag 표기·참조 무결성 — `검사 D15` 전부(목적 · 판정 · 범위) · 추적 ID 정의처와 인용(`검사 D53` · `D54`) | [130_tag_integrity](020_SDD_rule_monitoring/130_tag_integrity.md)<!--r354559569485--> |
| §14 | 경로 무결성 — script 가 참조한 문서 이름 · 수단 셋 · 「없음」 세 갈래 | [140_path_integrity](020_SDD_rule_monitoring/140_path_integrity.md)<!--r236557190545--> |
| §15 | 규격 저장소 링크 — 실물처럼 지나기 · 끊어짐은 **hook 만** 잰다 · 만드는 수단 | [150_spec_repo_link](020_SDD_rule_monitoring/150_spec_repo_link.md)<!--r171282400865--> |
| §16 | skill 의 Tag 층 — 닻 자리 · 사본 변환 · 검사 `D47` | [160_skill_tag_layer](020_SDD_rule_monitoring/160_skill_tag_layer.md)<!--r561040502515--> |
| §17 | 규격의 «자기 예시» — 판정기를 빌린다 · 검사 `D49` | [170_spec_example](020_SDD_rule_monitoring/170_spec_example.md)<!--r242861919969--> |
| §18 | 감시를 여러 harness 로 — 어댑터 셋 · **되먹임 사상** · 쓰기 자리 · 차례 | [180_harness_port](020_SDD_rule_monitoring/180_harness_port.md)<!--r522656490288--> |
| §19 | 문서의 평문 절 참조 — **한 판독기**로 `검사 R2`·`D22` 를 넓힌다 · 할 일 셋 · **새로 쓴 줄과 사전의 새 닻**을 되먹인다 | [190_doc_plain_ref](020_SDD_rule_monitoring/190_doc_plain_ref.md)<!--r848721078554--> |
| §20 | 소스 주석의 평문 절 참조 — **같은 판독기의 소스 입구** · 주석과 출력 문자열을 가른다 · `검사 D52` · **어디서도 안 풀리는 숨은번호** · **기계는 소스를 고치지 않는다** | [200_source_plain_ref](020_SDD_rule_monitoring/200_source_plain_ref.md)<!--r156369407223--> |
| §21 | 대기열 번호의 발급 — **본문을 훑지 않고 «닻» 으로 발급 최대를 구한다** · 조회와 검사 두 입구가 한 벌을 쓴다 · `검사 D55` 는 **새로 쓴 줄만** 본다 | [210_queue_number](020_SDD_rule_monitoring/210_queue_number.md)<!--r380052670397--> |
| §22 | 구조 낱말과 병기 · 본문 언어 — **병기를 떼고 견주는 공용 함수 하나**를 낱말 그대로 찾던 자리가 부른다 · 판정은 본문 언어와 무관 · 관문 시험이 계약 | [220_structural_words](020_SDD_rule_monitoring/220_structural_words.md)<!--r380692935483--> |
| §23 | 비밀 등급 폴더 — **문서 목록을 내는 함수 하나**가 비밀 폴더를 뺀다 · 비밀 참조는 대상이 있을 때만 잰다 · 정책 검사 셋(`D57` · `D58` · `D59`) · 관문 시험이 계약 | [230_secret_grades](020_SDD_rule_monitoring/230_secret_grades.md)<!--r426489581873--> |
| §24 | 박제 지도를 가리키는 살아 있는 참조 — **닻으로 가리킨 지도 절만** 짚는다(`검사 D60` · 경고) · 형제 루트까지 · 박제 · 누적 문서와 «변경이력» 줄은 거른다 · **바퀴 전 설계는 «서술 지도» 행으로 거른다**([DD-RM-67]<!--r315570368058-->) | [240_code_map_refs](020_SDD_rule_monitoring/240_code_map_refs.md)<!--r209549846521--> |
| §25 | 번호 장부와 병렬 후보 — **사슬 안 번호는 조정자 AI 세션이 스크립트로 장부에 발급**하고 들이기 검사가 병렬 가지의 장부 밖 번호를 막는다 · 커밋 전 발급은 무시되는 자리 · 호출자 확인은 실수 방지 · 병렬 후보는 세 겹의 확신도로 알리고 겹치는 가지는 사유 없이 열지 않는다 | [250_number_ledger](020_SDD_rule_monitoring/250_number_ledger.md)<!--r935181856821--> |

> 가운데 열이 한국어 검색을 받는다 — 정본은 [체계 §4.15]<!--r684398677296--> 가 갖는다.

### 파일 경계를 절 번호가 아니라 **hook 실물**로 잡았다

**파일 경계는 절 번호가 아니라 hook 실물로 잡는다.**
**버린 대안과 가른 기준은 [ADR-0022](../Decisions/0022_split_by_hook_not_section.md)<!--r381956320024--> 가 갖는다** —
번호 순으로 자르기 · 요구로 가르기 · *"머리글 한 줄로 복구되는가"*.

### 어디를 볼 것인가

| 하려는 것 | 열 파일 |
|---|---|
| 어느 요구가 어디서 이행되나 | `Traceability.md` §4.2 |
| hook 하나의 동작을 안다 | 위 대응표에서 그 `hook` 파일 하나 |
| 검사기·기준선을 안다 | 위 대응표의 [DD-RM-01]<!--r711883871262--> + [관계검사기]<!--r464105706355--> + [경고기준선]<!--r571050023468--> |
| **문서를 «고치는» 도구를 안다** | **§helper** — 정본은 [helper 설계](020_SDD_rule_monitoring/060_helper.md)<!--r562316895776--> 다 |
| **이 설계를 고친다 · 판정한다** | **전부** — 절 사이 참조가 많다(추정) |
| **어느 Feature 가 이것을 구현하나** | **[Feature구성]<!--r554792231098-->** — 아래 |

## 12. Feature 구성 — 이 설계를 누가 이행하나 [Feature구성]<!--t554792231098-->

**[SDD_RM §7]<!--r765196615220--> 과 축이 다르다** — 저쪽은 **이 설계의 절**이 어느 파일에 있나이고,
여기는 **이 설계의 구현**이 어느 Feature 에 있나다.

| Feature | 무엇 | 옛 Phase |
|---|---|---|
| [`hooks`](../Implementation/rule_monitoring/hooks/feature_task.md)<!--r680742804093--> | `H1`~`H12`(`H10` 은 `surface_checker`) | 1·2·4·16·19·28·30·33·36·37·40·42 |
| [`doc_checker`](../Implementation/rule_monitoring/doc_checker/feature_task.md)<!--r344324237103--> | `check_docs.py` | 6·13·38·43 |
| [`relation_checkers`](../Implementation/rule_monitoring/relation_checkers/feature_task.md)<!--r766860068899--> | 변경 계약 · 신선도 | 10·12·14·20·21·22·27 |
| [`answer_checker`](../Implementation/rule_monitoring/answer_checker/feature_task.md)<!--r717772834647--> | `check_answer.py` | 5·7·8 |
| [`regression_tests`](../Implementation/rule_monitoring/regression_tests/feature_task.md)<!--r782192031005--> | `tests/` | 41·44 |
| [`spec_layer`](../Implementation/rule_monitoring/spec_layer/feature_task.md)<!--r840375084452--> | 요구·설계 정비와 감사 | 11·15·17·23·24·25·26·29·31·32·34·35·39 |
| [`helpers`](../Implementation/rule_monitoring/helpers/feature_task.md)<!--r250673670320--> | 문서를 **고치는** 도구 — §helper | — (2026-08-09 신설) |
| [`surface_checker`](../Implementation/rule_monitoring/surface_checker/feature_task.md)<!--r326981465361--> | 표면 검사기 — `hook H10` · `check_surface.py` | — (2026-08-25 신설) |

> **「옛 Phase」 는 이관표다.** 2026-08-06 Feature 분할 전에는 번호가 **Unit 전역**이었고,
> 바깥이 그 번호로 인용하고 있어 **번호를 새로 매기지 않았다**([체계 §4.15]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).
> 지금 규격은 **Feature 별 유일**이다([체계 §4.13.3]<!--r781179298565--> · `v8.81`).

Feature 는 계속 산다 — 정본은 [체계 §4.8.7]<!--r336404081098--> 이 갖는다.

---

## 변경이력

**이 파일은 변경이력을 갖지 않는다** — [`CHANGELOG.md`](020_SDD_rule_monitoring/CHANGELOG.md)<!--r720285140289--> 가 정본이다.
**여기 다시 적으면 두 벌이 되어 반드시 어긋난다**(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->).

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

> 이 설계의 용어 정본은 [용어 요약표](020_SDD_rule_monitoring/980_glossary.md)<!--r161695956710--> 다.
> 아래는 **이 파일에만** 나오는 말이다.

| 용어 | 쉬운 설명 |
|------|-----------|
| 진입점 | 문서 뭉치를 열 때 먼저 보는 파일 |
| 문서맵 | 어느 내용이 어느 파일에 있는지 알려 주는 표. 내용을 **요약하지 않는다** |
| 파일 경계 | 어디서 자르나. 여기서는 절 번호가 아니라 **hook 실물**이 정했다 |
