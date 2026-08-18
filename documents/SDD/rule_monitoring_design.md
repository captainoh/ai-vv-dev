---
type: sdd
updated: 2026-08-14
status: reviewed
implements: [SR-17, SR-18, SR-27, SR-28, SR-30, SR-31, SR-32, SR-33, SR-34, SR-37, SR-38,
             SR-39, SR-40, SR-41, SR-42]
---

# 규칙 준수 감시 — 설계 (진입점 · 문서맵)

| 항목 | 내용 |
|---|---|
| **상위** | [`SyRS`](../SyRS/SyRS.md) §1.1 · §3(boundary) — 요구 ID 는 frontmatter `implements` 가 갖는다(체계 §4.2.5[implements]<!--r619387331328-->) |
| **ID 접두** | **`RM`** — 이 설계의 항목은 `DD-RM-NN` 이다(체계 §4.2.5[implements]<!--r619387331328--> · `ADR-DS-0014`) |
| **하위** | [Feature 일곱](#12-feature-구성--이-설계를-누가-이행하나) — §12 가 목록과 이관표를 갖는다 |
| **수명주기** | **[갱신]** — 구조가 바뀌면 여기를 고친다 |
| **성격** | 「**지금 어떤 구조인가 · 판단내용**」(체계 §3.0[다섯질문]<!--r562054827430-->). 「어떻게 도입했나」는 하위 계획서 |
| **박제는 어디** | 「**그때** 왜 그렇게 정했나」는 [`Decisions/`](../Decisions/0001_change_contract_design.md)(체계 §3.3[SDD설명]<!--r426141148480-->) |
| **이 파일** | **진입점이다** — 규칙 본문은 [`rule_monitoring/`](rule_monitoring/) 이 갖는다(§7) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 없어서 문제가 났다.** 2026-07-31 까지 감시 층에는 설계를 둘 자리가 없었고,
> 그래서 계획서가 설계를 겸했다. 계획서는 종료 시 박제되는데 감시 구조는 계속 바뀌므로
> 갱신 압력이 `SyRS` 쪽으로 새기 시작했다. 체계 **v7.19** 가 그 진단으로 나왔다.
>
> **2026-08-06 에 파일을 나눴다**(2,408줄 · 약 81k 토큰 → 한 번에 안 읽혔다).
> **경로는 그대로 두었다** — 바깥에서 이 경로를 문서 85곳·코드 54곳이 가리킨다.
> 경위: [`Works/sdd_rule_monitoring_split/`](../Works/sdd_rule_monitoring_split/work_plan.md) §7

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 | 이행물 |
|---|---|---|
| `SR-30` 문서 사이의 연쇄 | **§4** (+§1 끝·§2.1) | `check_change_contract.py` · 공통 규칙 |
| `SR-31` 코드 변경 «환기» | **§3.4** | `session_close_notice.py --mode stop` — **되먹임**(08-04) |
| `SR-32` 문서 규격 이탈 | **§2** 검사기 · **§5** · **§3.9** | `check_docs.py` · **`H8`**(마감 시점 되먹임 · 2026-08-14) — 답변은 `SR-39` 가 갖는다 |
| `SR-27` 미차단 · `SR-28` C 범주 비움 | **§2** · **§1** | (boundary — 만들지 않은 것) |
| `SR-33` 작업 순서 | **§3.3** | `session_close_notice.py` — **`H3` 에 흡수**(08-04) |
| `SR-34` 관련 파일 짚기 | **§4.2** | `check_doc_staleness.py` — **1단** · `check_all` 2단계 · **루트 전수** |
| ~~`SR-35`~~ | — | **`SR-31` 로 통합**(2026-08-03) |
| `SR-36` 절차의 skill 화 | **이 설계의 몫이 아니다** | [skill_layer_design](skill_layer_design.md) |
| `SR-37` 세션 «시작» | **§3.6** | `hooks.json` — `H1` |
| `SR-38` 세션 «종료» | **§3.5** | `hooks.json` — `H4` |
| `SR-39` 답변 가독성 | **§3.2** | `check_answer.py` — **1단(알림형)** · `--log` 는 option |
| `SR-40` 문서 신설 «환기» | **§3.7** | `doc_check_notice.py` — `H2` 확장 |
| `SR-41` 환기의 «이행» | **§3.8** | `session_close_notice.py` — `H7`(`Stop` · `H3` 과 문턱 독립) |
| `SR-17` 회귀 점검 | **§9** | `tests/` · `mutate.py` (2026-08-17 신설) |
| `SR-42` 사슬 대조 | **§10** | `검사 D13` — 선언과 계산값을 맞댄다 (2026-08-17 신설) |
| `SR-18` 줄끝 | **§11** | `write_bytes` 규칙 · `tests/test_eol_write.py` (2026-08-17 신설) |
| **요구 대응 없음 — 도구** | **§helper** | helper — `normalize_frontmatter.py` · `relink_docs.py` |
| **요구 대응 없음 — 구성** | **§12** | Feature 일곱 · 옛 Phase 이관표 (2026-08-18 신설) |

> **이 표가 없으면 설계가 «없는 것처럼» 보인다.** 머리글의 상위 링크는 `SR-30~32` 를
> **묶어서** 가리킬 뿐 어느 절이 무엇을 이행하는지 말하지 않는다.
> **절에 요구 ID 가 없으면 검색으로 닿지 못한다** — 이 작업공간은 문서를 통째로 열지 않고
> **필요한 줄 주변만 보는 것이 기본**이기 때문이다.
>
> **새 절을 만들면 이 표에 행을 더한다.** 이 표는 **전수를 표방하므로**
> 요구가 늘었는데 행이 없으면 *"대응이 있다"* 로 잘못 읽힌다 — 빈칸이 아니라 **미충족이라고 적는다.**
>
> **위 절 번호가 어느 파일인지는 §7 대응표가 알려 준다.**
>
> **설계 항목 ID 는 «절 제목» 에 있다**(체계 §4.2.5[implements]<!--r619387331328-->) — 이 설계의 접두는 `RM` 이고
> 지금 부여된 것은 **`DD-RM-01`~`DD-RM-10`** 이다. **가리켜지는 절만** 갖는다.

---

## 7. 파일 지도

**절 번호는 분할 전 그대로다.** 코드·설정 54곳이 `SDD §3.x` 로 가리키고 있어 밀지 않았다.

```text
documents/SDD/
├─ rule_monitoring_design.md      ← 이 파일. 진입점 · §0 이행표 · 문서맵
└─ rule_monitoring/
    ├─ 01_categories.md      §1              무엇을 감시하는가 — 다섯 범주
    ├─ 02_overview.md        §2              세 층 구조 · 등급 축 · 상태 검사기
    ├─ 03a_hook_doc.md       §3 도입·3.1·3.7  hook H2 와 신설 환기 확장
    ├─ 03b_hook_answer.md    §3.2            hook H5 — 답변 검사기
    ├─ 03c_hook_code.md      §3.3·§3.4·§3.8·§3.9 hook H3·H7·H8 — Stop 시점의 세 판정
    ├─ 03d_hook_session.md   §3.5 · §3.6     hook H4 · H1 — 세션 종료와 시작
    ├─ 04_relation.md        §4              관계 검사기 — 변경 계약 · 신선도
    ├─ 05_thresholds.md      §5 · §6         임계값 · 경고 기준선 · 여기 없는 것
    ├─ 06_helper.md          §helper         helper 도구 — 고치는 쪽 (감시의 짝)
    ├─ 07_tests.md           §9              회귀 시험 — 감시 기계를 감시한다
    ├─ 08_chain.md           §10             사슬 대조 — 선언과 계산값을 맞댄다
    ├─ 09_eol.md             §11             줄끝 — 도구가 파일을 되쓸 때
    ├─ 98_glossary.md        용어 요약표 (정본)
    └─ CHANGELOG.md          변경이력 (누적) — 전 절의 이력이 여기 하나에
```

### 절 → 파일 대응

| 절 | 무엇을 정하나 | 파일 (`rule_monitoring/`) |
|---|---|---|
| §0 | 요구 → 절 이행표 | **이 파일** 위쪽 |
| §1 | 다섯 범주 · 검사기와 hook 의 구분 | [01_categories](rule_monitoring/01_categories.md) |
| §2 | 세 층 · 알림형·되먹임형 · 상태 검사기 | [02_overview](rule_monitoring/02_overview.md) |
| §3.1·§3.7 | `hook H2` — 문서 규격과 신설 환기 | [03a_hook_doc](rule_monitoring/03a_hook_doc.md) |
| §3.2 | `hook H5` — 답변 가독성 | [03b_hook_answer](rule_monitoring/03b_hook_answer.md) |
| §3.3·§3.4·§3.8·§3.9 | `hook H3`·`H7`·`H8` — `Stop` 시점의 세 판정 | [03c_hook_code](rule_monitoring/03c_hook_code.md) |
| §3.5·§3.6 | `hook H4`·`H1` — 세션 종료 · 시작 | [03d_hook_session](rule_monitoring/03d_hook_session.md) |
| §4 | 변경 계약 · 신선도 추적 | [04_relation](rule_monitoring/04_relation.md) |
| §5·§6 | 임계값 · 경고 기준선 · 만들지 않은 것 | [05_thresholds](rule_monitoring/05_thresholds.md) |
| §helper | **helper 도구** — 요구인가 helper 인가 · 승격 · 공통 층 조건 | [06_helper](rule_monitoring/06_helper.md) |
| §9 | 회귀 시험 — 무엇을 시험하나 · 뮤테이션 · 통합 시험과의 경계 | [07_tests](rule_monitoring/07_tests.md) |
| §10 | 사슬 대조 — 되짚는 경로 · 침묵할 자리 셋 | [08_chain](rule_monitoring/08_chain.md) |
| §11 | 줄끝 — 원인을 재는 선택 · 실사고 3회 | [09_eol](rule_monitoring/09_eol.md) |

> **가운데 열이 한국어 검색을 받는다** — 경로는 영문이라 「신선도」로 `grep` 해도
> 파일명은 안 걸린다. 대신 이 표의 「무엇을 정하나」가 걸린다(체계 §4.7.1[파일명영문]<!--r674405830696-->).

### 파일 경계를 절 번호가 아니라 **hook 실물**로 잡았다

| 절 | 실물 |
|---|---|
| `SDD §3.1` + `§3.7` | **같은 `hook H2`** — 뒤가 앞의 확장이다 |
| `SDD §3.3` + `§3.4` | **같은 `hook H3`** — 앞이 뒤에 흡수됐다 |
| `SDD §3.8` | **같은 `mode_stop`** — `H7` 은 `H3` 옆에 산다(2026-08-08) |
| `SDD §3.9` | **같은 `mode_stop`** — `H8` 도 그렇다(2026-08-14). 🔴 **요구는 `SR-32` 로 갈린다** |

> **`§3.8` 이 `03c` 에 있는 것이 어색해 보인다** — 다루는 것은 「코드」가 아니라 「문서 배치」다.
> 그래도 여기 둔 근거는 **경계를 실물로 잡는다**는 이 표의 기준 그대로다 —
> `H7` 은 `H3` 과 **같은 스크립트 · 같은 `Stop` · 같은 `mode_stop` 함수** 안에 있다.
> **둘은 문턱이 «독립» 이다** — `H3` 은 문서 아닌 편집이 있어야 돌지만
> `H7` 은 문서만 고친 턴에도 돌아야 한다. 한 함수에 있다고 한 조건이 아니다.

> **`§3.9`(`H8`)는 한 걸음 더 어색하다** — 이행하는 요구가 옆의 둘과 «다르다»(`SR-32`).
> 그래도 같은 파일에 두는 근거는 같다 — **경계를 요구가 아니라 실물로 잡는다.**
> `H8` 은 `H7` 과 **같은 `mode_stop` 안에서 같은 대화 기록을 읽고** 이어서 판정한다.
> 요구로 갈라 `02_overview` 로 옮기면 **한 함수가 두 파일에 설명된다.**

번호 순으로 자르면 이 둘이 각각 두 파일로 **찢어진다.**
`SDD §3.7` 이 *"침묵하는 자리 — `SDD §3.1` 의 여섯에 둘을 더한다"* 로 명시적으로 잇고 있다.

**그래서 한 파일 안에서 번호가 불연속이다**(`§3.1` 다음 `§3.7`).
**기준은 「머리글 한 줄로 복구되는가」였다** — 불연속 번호는 적으면 복구되지만,
**찢어진 정의는 복구되지 않는다.**

### 어디를 볼 것인가

| 하려는 것 | 열 파일 |
|---|---|
| 어느 요구가 어디서 이행되나 | **이 파일** §0 |
| hook 하나의 동작을 안다 | 위 대응표에서 그 `hook` 파일 하나 |
| 검사기·기준선을 안다 | 위 대응표의 §2 + §4 |
| **문서를 «고치는» 도구를 안다** | **§helper** — 검사기는 보고만 한다 |
| **이 설계를 고친다 · 판정한다** | **전부** — 절 사이 참조가 111건이다 |
| **어느 Feature 가 이것을 구현하나** | **§12** — 아래 |

## 12. Feature 구성 — 이 설계를 누가 이행하나

**§7 과 축이 다르다** — 저쪽은 **이 설계의 절**이 어느 파일에 있나이고,
여기는 **이 설계의 구현**이 어느 Feature 에 있나다.

| Feature | 무엇 | 옛 Phase |
|---|---|---|
| [`hooks`](../Implementation/rule_monitoring/hooks/feature_task.md) | `H1`~`H5` | 1·2·4·16·19·28·30·33·36·37·40·42 |
| [`doc_checker`](../Implementation/rule_monitoring/doc_checker/feature_task.md) | `check_docs.py` | 6·13·38·43 |
| [`relation_checkers`](../Implementation/rule_monitoring/relation_checkers/feature_task.md) | 변경 계약 · 신선도 | 10·12·14·20·21·22·27 |
| [`answer_checker`](../Implementation/rule_monitoring/answer_checker/feature_task.md) | `check_answer.py` | 5·7·8 |
| [`regression_tests`](../Implementation/rule_monitoring/regression_tests/feature_task.md) | `tests/` | 41·44 |
| [`spec_layer`](../Implementation/rule_monitoring/spec_layer/feature_task.md) | 요구·설계 정비와 감사 | 11·15·17·23·24·25·26·29·31·32·34·35·39 |
| [`helpers`](../Implementation/rule_monitoring/helpers/feature_task.md) | 문서를 **고치는** 도구 — §helper | — (2026-08-09 신설) |

> **「옛 Phase」 는 이관표다.** 2026-08-06 Feature 분할 전에는 번호가 **Unit 전역**이었고,
> 바깥이 그 번호로 인용하고 있어 **번호를 새로 매기지 않았다**(체계 §3.14[폴더문서]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).
> 지금 규격은 **Feature 별 유일**이다(체계 §3.12.3[Phase분할]<!--r781179298565--> · `v8.81`).

> **2026-08-15~17 에 만들어진 `19`·`21`~`24` 는 위 표의 번호가 아니다.**
> 분할 뒤인데 Unit 축에 잘못 놓인 것들이고, 2026-08-18 에 `spec_layer` **85~89** 로 옮겼다.
> 각 파일이 머리글에 「옛 번호」 행을 갖는다.
> 경위: [Unit 층 해체](../Works/rule_monitoring_unit_dissolution/work_plan.md)

**도입이 어떻게 끝났나는 [`Works/rule_monitoring_introduction/`](../Works/rule_monitoring_introduction/walkthrough.md) 가 갖는다.**
Feature 는 계속 살고, 도입은 2026-08-16 에 종료됐다(체계 §3.7.7[마감시점]<!--r336404081098-->).

---

## 변경이력

**이 파일은 변경이력을 갖지 않는다** — [`CHANGELOG.md`](rule_monitoring/CHANGELOG.md) 가 정본이다.
🔴 여기 다시 적으면 두 벌이 되어 반드시 어긋난다(`작업 원칙 [21]`).

---

## 용어 요약표 (`[17]`)

> 이 설계의 용어 정본은 [용어 요약표](rule_monitoring/98_glossary.md) 다.
> 아래는 **이 파일에만** 나오는 말이다.

| 용어 | 쉬운 설명 |
|------|-----------|
| 진입점 | 문서 뭉치를 열 때 먼저 보는 파일. **경로가 바뀌면 바깥 참조가 다 깨진다** |
| 문서맵 | 어느 내용이 어느 파일에 있는지 알려 주는 표. 내용을 **요약하지 않는다** |
| 파일 경계 | 어디서 자르나. 여기서는 절 번호가 아니라 **hook 실물**이 정했다 |
