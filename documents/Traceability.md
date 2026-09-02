---
type: traceability
updated: 2026-09-02
status: reviewed
tag: t180225282494
---

# 사슬 집계 — 어디까지 이어졌나

| 항목 | 내용 |
|------|------|
| **성격** | **지금 상태**다 — §1·§2 는 생성물, **§4 선언**과 §3 판단은 사람이 쓴다 |
| **생성** | `python scripts/gen_traceability.py --root <루트>` |

> **표 머리 두 줄은 생성기가 찾는 표지다** — 글자 하나도 바꾸지 않는다.
> 바꾸면 생성기가 못 찾아 그 자리에서 선다.

> **없는 단은 «열을 내지 않는다»** — 빈칸은 「대응이 없다」로 읽히는데
> 사실은 **「그 단이 없다」** 이므로 섞지 않는다.
> **어느 단이 없나는 [문서 지도](README.md)<!--r230848911510--> 「제외」 행이 갖는다.**

---

## 1. 단별 현황

| 단 | 항목 | 이어짐 | 끊김 |
|---|---:|---:|---:|
| OCD | 16 | 16 | 0 |
| SyRS | 76 | 75 | 1 |
| SDD | 53 | 42 | 11 |
| Impl | 16 | 10 | 6 |
| Test | 32 | — | — |

## 2. 끊긴 자리

| 항목 | 어디서 멎나 |
|---|---|
| `SR-80` | SyRS — 아래가 받지 않았다 |
| `DD-DS-08` | SDD — 아래가 받지 않았다 |
| `DD-DS-09` | SDD — 아래가 받지 않았다 |
| `DD-DS-10` | SDD — 아래가 받지 않았다 |
| `DD-DS-11` | SDD — 아래가 받지 않았다 |
| `DD-RM-09` | SDD — 아래가 받지 않았다 |
| `DD-RM-15` | SDD — 아래가 받지 않았다 |
| `DD-RM-18` | SDD — 아래가 받지 않았다 |
| `DD-RM-22` | SDD — 아래가 받지 않았다 |
| `DD-RM-25` | SDD — 아래가 받지 않았다 |
| `DD-RM-26` | SDD — 아래가 받지 않았다 |
| `DD-RM-27` | SDD — 아래가 받지 않았다 |
| `Implementation/Skills/doc_procedure` | Impl — 아래가 받지 않았다 |
| `Implementation/Skills/pandoc_slide` | Impl — 아래가 받지 않았다 |
| `Implementation/Skills/repo_ops` | Impl — 아래가 받지 않았다 |
| `Implementation/documentation_system/doc_rules` | Impl — 아래가 받지 않았다 |
| `Implementation/documentation_system/seed_tool` | Impl — 아래가 받지 않았다 |
| `Implementation/rule_monitoring/spec_layer` | Impl — 아래가 받지 않았다 |

## 3. 판단

**표는 「끊겼다」까지만 말한다.** *왜 아직인가 · 다음에 무엇을* 은 여기 적는다.
**개수를 여기 적지 않는다** — 위 표가 갖는다 🔴.

### 단마다 「아래」의 뜻이 다르다

| 단 | 「아래가 받았다」가 뜻하는 것 |
|---|---|
| `OCD` → `SyRS` | 그 시나리오를 받는 요구가 있다 |
| `SyRS` → `SDD` | 그 요구를 받는 설계 절이 있다 · **`boundary` 는 없음으로 만족된다** |
| `SDD` → `Impl` | 그 설계 항목을 `implements` 로 적은 Feature 가 있다 |
| **`Impl` → `Test`** | 🔴 **시험 문서가 그 Feature 를 «돈다» 고 적었다** — 시험의 유무가 아니다 |

**철회된 항목은 세지 않는다** — 사슬이 이어질 필요가 없다(`검사 D25` 와 같은 규칙).

### `SDD` 끊김 — 아직 안 만든 것이다

살아 있는 설계 항목 일곱이 **아직 어느 Feature 도 `implements` 로 적지 않았다.**
설계가 구현보다 앞서 서는 것은 정상이고, **그 간격이 보이는 것이 이 표의 값**이다.

**다만 「앞서 섰다」와 「구현이 선언을 빠뜨렸다」는 다르다** — 한 건씩 열어 갈라야 한다 🔴.
지금은 갈라지 않았다.

### `Impl` 끊김 — 대부분 «산출물이 문서» 다

남은 여섯 중 다섯은 산출물이 **skill 문서·규칙 문서**다 —
`Skills/doc_procedure`·`pandoc_slide`·`repo_ops` · `documentation_system/doc_rules` ·
`rule_monitoring/spec_layer`.

**통합 시험이 아니라 문서 검사가 잰다** — `check_all` 3·6단계가 그 자리다.
**그렇다면 이 단의 「아래」를 시험 하나로 잡는 것이 좁다** — 축을 넓힐지 판정이 남았다 🟡.

### 다음에 할 것

- `SDD` 일곱을 **「앞서 섰다」와 「선언 누락」으로 가른다**
- `Impl` 의 「아래」에 **문서 검사**를 넣을지 정한다 — 넣으면 다섯이 함께 풀린다

## 4. 이행 선언 — 어느 상위를 어느 아래가 받나 [이행선언]<!--t122822553334-->

> **여기가 정본이다** 🔴 — 진입점은 이 절을 «가리키기만» 한다.
> 표를 함께 남기면 같은 내용이 두 곳이 되어 **한쪽만 고쳐진다**.
>
> **생성물이 아니다** — 요구·절은 파일이 아니라 **«표의 행»** 이라 frontmatter 를 붙일
> 자리가 없다. 모아 올릴 아래가 없으므로 이 표가 사슬의 **가장 아래 선언**이다.

### 4.0 시장 요구 → 운용

**이 프로젝트에는 `MRS` 가 없다** — 까닭은 [문서 지도](README.md)<!--r230848911510--> 「제외」 행이 갖는다.
**그래도 절을 연다** — `MRS` 를 둔 프로젝트가 이 문서를 본보기로 쓸 때
**어느 자리에 무엇을 적는지** 보이지 않으면 그 층을 통째로 빠뜨린다.

| 시장 요구 | 이 운용들이 이행한다 |
|---|---|
| — | **이 프로젝트에는 없다.** `MRS` 를 둔 프로젝트가 여기를 채운다 |

> **씨앗이다 — 채우는 법은 §4.1 과 같다.** 첫 칸에 `MRS-nnnn`, 둘째 칸에
> 그것을 이행하는 `OC-` 를 나열한다. **비워 두지 말고 「없다」고 적는다** —
> 빈칸은 *「대응이 없다」* 로 읽히는데 사실은 **「그 층이 없다」** 이다.
>
> **집계(§1)에는 «열을 내지 않는다»** 🔴 — 없는 단을 0 으로 세면
> 도구형 프로젝트마다 없는 결함이 수십 건 뜬다. 이 절과 §1 은 규칙이 다르다.

### 4.1 운용 → 요구

| 시나리오 | 이 요구들이 이행한다 |
|---|---|
| [OC-0001]<!--r530278252764--> 요구에서 산출물까지 | [SR-31]<!--r987475076542--> · [SR-33]<!--r875951831942--> · [SR-36]<!--r819939602229--> · [SR-40]<!--r260158705239--> · [SR-41]<!--r659844952337--> · [SR-50]<!--r685513327852--> |
| [OC-0002]<!--r797636100554--> 지금 어디까지 왔나 | [SR-30]<!--r880583194675--> · [SR-32]<!--r561898453301--> · [SR-37]<!--r955597073367--> · [SR-38]<!--r901241810152--> · [SR-46]<!--r278053714655--> |
| [OC-0003]<!--r502446059195--> 그때 왜 그렇게 했나 | [SR-34]<!--r548586679669--> · [SR-50]<!--r685513327852--> |
| [OC-0004]<!--r301032638977--> 내 요구가 어디까지 갔나 | [SR-52]<!--r565875248294--> · [SR-42]<!--r398065835275--> |
| [OC-0005]<!--r916435838900--> 다중 사전 처리 | [SR-53]<!--r500305489772--> · [SR-60]<!--r482523573845--> |
| [OC-0006]<!--r604118372509--> 참조를 새로 붙인다 | [SR-28]<!--r760533883870--> · [SR-59]<!--r646308525683--> |
| [OC-0007]<!--r149941077295--> 이름을 붙인다 | [SR-56]<!--r890533981700--> · [SR-57]<!--r863405538484--> · [SR-58]<!--r415299667129--> |
| [OC-0008]<!--r318574220963--> 규약을 여러 CLI 로 배포한다 | [SR-01]<!--r510676956053-->~[SR-09]<!--r950549017240--> · [SR-13]<!--r848351712714-->~[SR-16]<!--r450574559537--> · [SR-61]<!--r805214130710--> · [SR-62]<!--r382116142892--> |
| [OC-0009]<!--r331327709630--> 별명 없는 표기를 만난다 | [SR-55]<!--r788271081410--> · [SR-63]<!--r268744601819-->~[SR-65]<!--r285730419664--> |
| [OC-0010]<!--r863950727441--> AI 의 답변을 사람이 읽는다 | [SR-39]<!--r152053730242--> |
| [OC-0011]<!--r666798926173--> 문서를 고치면 문장이 검토된다 | [SR-43]<!--r150995637068--> · [SR-44]<!--r587004512699--> · [SR-45]<!--r779814695026--> · [SR-74]<!--r671060399648--> |
| [OC-0012]<!--r673771277108--> 새 장치에 작업공간을 세운다 | [SR-05]<!--r936106556288--> · [SR-10]<!--r837442057675--> · [SR-68]<!--r932290108020--> · [SR-72]<!--r126777639369--> |
| [OC-0013]<!--r569795094030--> 빈 project 에 seed 를 심는다 | [SR-67]<!--r367911559419--> · [SR-69]<!--r422909862839--> · [SR-71]<!--r203299897369--> |
| [OC-0014]<!--r576518128301--> 문서를 가진 project 를 옮긴다 | [SR-36]<!--r819939602229--> |
| [OC-0015]<!--r424111690187--> 다중 project 운영 | [SR-75]<!--r586499091243--> · [SR-76]<!--r571424791715--> · [SR-77]<!--r782320190186--> · [SR-80]<!--r346598904280--> |
| [OC-0016]<!--r812783168718--> 품은 project 운영 | [SR-78]<!--r562298125501--> · [SR-79]<!--r922773592341--> |

### 4.2 요구 → 설계

| 요구 | 어느 설계 | 절 | 이행물 |
|---|---|---|---|
| [SR-43] 문장 표면 · [SR-44] 그 자리에서 · [SR-45] 건너뜀이 남는다 | `rule_monitoring_design` | **[§1](SDD/rule_monitoring_design.md)<!--r199595199472-->**(범주 `D`) · **[§3.11](SDD/rule_monitoring_design.md)<!--r286005509756-->**·**[§3.11.1](SDD/rule_monitoring_design.md)<!--r507957193423-->** | 외부 검토자 · hook · 층 판정 |
| [SR-30]<!--r880583194675--> 문서 사이의 연쇄 | `rule_monitoring_design` | **[§4](SDD/rule_monitoring_design.md)<!--r464105706355-->** (+[§1](SDD/rule_monitoring_design.md)<!--r199595199472--> 끝·[§2.1](SDD/rule_monitoring_design.md)<!--r627927397719-->) | 변경 계약 · 공통 규칙 |
| [SR-31]<!--r987475076542--> 코드 변경 «환기» | `rule_monitoring_design` | **[§3.4](SDD/rule_monitoring_design.md)<!--r656240867854-->** | `hook H3` — **되먹임**(08-04) |
| [SR-32]<!--r561898453301--> 문서 규격 이탈 | `rule_monitoring_design` | **[§2](SDD/rule_monitoring_design.md)<!--r711883871262-->** 검사기 · **[§5](SDD/rule_monitoring_design.md)<!--r297807378910-->** · **[§3.9](SDD/rule_monitoring_design.md)<!--r782887839036-->** | 문서 검사기 · **`hook H8`**(마감 시점 되먹임 · 2026-08-14) — 답변은 [SR-39]<!--r152053730242--> 가 갖는다 |
| [SR-27]<!--r239583953602--> 미차단 · [SR-28]<!--r760533883870--> C 범주 비움 | `rule_monitoring_design` | **[§2](SDD/rule_monitoring_design.md)<!--r711883871262-->** · **[§1](SDD/rule_monitoring_design.md)<!--r199595199472-->** | (boundary — 만들지 않은 것) |
| [SR-33]<!--r875951831942--> 작업 순서 | `rule_monitoring_design` | **[§3.3](SDD/rule_monitoring_design.md)<!--r164206202099-->** | **`hook H3` 에 흡수**(08-04) |
| [SR-76]<!--r571424791715--> 갖춰야 할 것이 빠지면 드러난다 | `rule_monitoring_design` | **[§5.5](SDD/rule_monitoring/05_thresholds.md)<!--r806728040674-->** | `검사 D35`(`DD-RM-26`) |
| [SR-77]<!--r782320190186--> 저장소가 표지 사전을 넓힌다 | `rule_monitoring_design` | **[§5.6](SDD/rule_monitoring/05_thresholds.md)<!--r957812193192-->** | `check_docs.py` · `check_answer.py` |
| [SR-75]<!--r586499091243--> 검사 범위가 어긋나면 드러난다 | `rule_monitoring_design` | **[§5.4](SDD/rule_monitoring/05_thresholds.md)<!--r159520905471-->** | `.doccheck.json` 의 `src_dirs` + 「목록 밖」 알림(`DD-RM-25`) |
| [SR-74]<!--r671060399648--> 누구의 편집인가 | `rule_monitoring_design` | **[§3.12](SDD/rule_monitoring/03a_hook_doc.md)<!--r249948547057-->** | `hook H10` — **거르지 않고 표시**(`DD-RM-24`) |
| [SR-73]<!--r198006157012--> 회귀가 «언제» 도나 | `rule_monitoring_design` | **[§2.5](SDD/rule_monitoring/02_overview.md)<!--r933993586605-->** | `check_all` **13단계** — 조건부 |
| [SR-72]<!--r126777639369--> 실효 설정을 드러낸다 | `rule_monitoring_design` | **[§5.3](SDD/rule_monitoring/05_thresholds.md)<!--r882477268766-->** | `check_docs.py --print-config` — [Phase 177](Implementation/rule_monitoring/doc_checker/feature_task/phase_177.md)<!--r506826483713--> |
| [SR-34]<!--r548586679669--> 관련 파일 짚기 | `rule_monitoring_design` | **[§4.2](SDD/rule_monitoring_design.md)<!--r317732756789-->** | 신선도 검사 — **1단** · `check_all` 2단계 · **루트 전수** |
| [SR-37]<!--r955597073367--> 세션 «시작» | `rule_monitoring_design` | **[§3.6](SDD/rule_monitoring_design.md)<!--r882574952911-->** | `hook H1` |
| [SR-38]<!--r901241810152--> 세션 «종료» | `rule_monitoring_design` | **[§3.5](SDD/rule_monitoring_design.md)<!--r205802159187-->** | `hook H4` |
| [SR-39]<!--r152053730242--> 답변 가독성 | `rule_monitoring_design` | **[§3.2](SDD/rule_monitoring_design.md)<!--r198367223677-->** | 답변 검사 — **1단(알림형)** · 로그는 option |
| [SR-40]<!--r260158705239--> 문서 신설 «환기» | `rule_monitoring_design` | **[§3.7](SDD/rule_monitoring_design.md)<!--r624051512088-->** | `hook H2` 확장 |
| [SR-41]<!--r659844952337--> 환기의 «이행» | `rule_monitoring_design` | **[§3.8](SDD/rule_monitoring_design.md)<!--r499634772542-->** | `hook H7`(`Stop` · `H3` 과 문턱 독립) |
| [SR-47]<!--r978710856005--> 마감 «완결성» | `rule_monitoring_design` | **[§3.13](SDD/rule_monitoring_design.md)<!--r768867648912-->** | `hook H11`(`Stop` · `H8` 과 문턱 독립) |
| [SR-48]<!--r235692438259--> 진행 중의 «나이» | `rule_monitoring_design` | **[§2.3](SDD/rule_monitoring_design.md)<!--r132571989905-->** | `검사 W15`(상태 검사기 · 문턱 조절) |
| [SR-17]<!--r752303719889--> 회귀 점검 | `rule_monitoring_design` | **[§9](SDD/rule_monitoring_design.md)<!--r640768083103-->** | 회귀 시험 — 뮤테이션으로 «비어 있지 않은가» 를 잰다 (2026-08-17 신설) |
| [SR-42]<!--r398065835275--> 사슬 대조 | `rule_monitoring_design` | **[§10](SDD/rule_monitoring_design.md)<!--r199281884634-->** | `검사 D13` — 선언과 계산값을 맞댄다 (2026-08-17 신설) |
| [SR-18]<!--r838906753666--> 줄끝 — 원인 | `rule_monitoring_design` | **[§11](SDD/rule_monitoring_design.md)<!--r962239496057-->** | `write_bytes` 규칙 |
| [SR-66]<!--r822742061632--> 줄끝 — 결과 | `rule_monitoring_design` | **[§2](SDD/rule_monitoring_design.md)<!--r711883871262--> · [§11.4](SDD/rule_monitoring/09_eol.md)<!--r696778859170-->** | `검사 E5` — 문서의 CR 바이트 |
| [SR-46]<!--r278053714655--> 문서 → 코드 심볼 | `rule_monitoring_design` | **[§2](SDD/rule_monitoring_design.md)<!--r711883871262-->** | `검사 R4` — `검사 R3` 의 거울상 |
| [SR-19]<!--r666153105159--> 검사가 언어에 안 매인다 | `rule_monitoring_design` | **[§2](SDD/rule_monitoring_design.md)<!--r711883871262-->** | 언어 표 — 대상 0건이면 알린다 |
| [SR-55]<!--r788271081410--> Tag 표기의 금지 조항 | `rule_monitoring_design` | **[§13.2](SDD/rule_monitoring_design.md)<!--r847302615594-->** | `검사 D15` — 중첩 · 표시 글자 · 열쇠 없는 링크 (2026-08-25) |
| [SR-62]<!--r382116142892--> 배포본의 이름 위반 알림 | `rule_monitoring_design` | **[§13](SDD/rule_monitoring_design.md)<!--r484801294454-->** | `검사 D15` — 배포된 자리까지 잰다 (2026-08-21 신설) |
| [SR-64]<!--r640388215771--> Tag 판정의 범위 | `rule_monitoring_design` | **[§13.3](SDD/rule_monitoring_design.md)<!--r897430516228-->** | `검사 D15` — 닻이 사는 모든 자리 (2026-08-21) |
| [SR-65]<!--r285730419664--> 닻을 못 거둘 때 | `rule_monitoring_design` | **[§13.4](SDD/rule_monitoring_design.md)<!--r352846170933-->** | `검사 D15` — 해소 판정을 유보한다 (2026-08-21) |
| **요구 대응 없음 — 도구** | `rule_monitoring_design` | **§helper** | helper 도구 — 「고치는 쪽」. 목록은 §helper 이 갖는다 |
| **요구 대응 없음 — 구성** | `rule_monitoring_design` | **[§12](SDD/rule_monitoring_design.md)<!--r554792231098-->** | Feature 일곱 · 옛 Phase 이관표 (2026-08-18 신설) |
| [SR-01]<!--r510676956053--> 단일 원본 배포 | `typed_manifest_design` | **[§3](SDD/typed_manifest_design.md)<!--r950512311144-->**·**[§5](SDD/typed_manifest_design.md)<!--r504749541962-->** | 저장소 구조 · `install.ps1` |
| [SR-02]<!--r606710443839--> 선언으로 배포 대상 정의 | `typed_manifest_design` | **[§4](SDD/typed_manifest_design.md)<!--r471504244070-->** | 타입형 `manifest.yaml` |
| [SR-03]<!--r252337437180--> 남의 전역 설정을 깨지 않는다 | `typed_manifest_design` | **[§13.4](SDD/typed_manifest_design.md)<!--r949639983795-->** | merge-block 마커 2종 |
| [SR-04]<!--r203713749482--> 멱등 | `typed_manifest_design` | **[§5.2](SDD/typed_manifest_design.md)<!--r433968925621-->** | 멱등 장치 2개 |
| [SR-05]<!--r936106556288--> 새 장치에서 재현 | `typed_manifest_design` | **[§13](SDD/typed_manifest_design.md)<!--r924630875732-->**·**[§13.2](SDD/typed_manifest_design.md)<!--r592819346003-->** | 적용기 5단계 |
| [SR-06]<!--r522389881670--> stale 정리 | `typed_manifest_design` | **[§5.2](SDD/typed_manifest_design.md)<!--r433968925621-->** | `-Prune`(미리보기 선행) |
| [SR-07]<!--r435962722164--> 실행 전 계획 제시 | `typed_manifest_design` | **[§5.2](SDD/typed_manifest_design.md)<!--r433968925621-->**·**[§13.2](SDD/typed_manifest_design.md)<!--r592819346003-->** | `-DryRun` |
| [SR-08]<!--r780487409877-->·[SR-09]<!--r950549017240--> 장치 종속 값 · 3층 규약 | `typed_manifest_design` | **[§13.2](SDD/typed_manifest_design.md)<!--r592819346003-->**·**[§13.3](SDD/typed_manifest_design.md)<!--r114306707585-->** | 플레이스홀더 치환 · 규약 3층 |
| [SR-13]<!--r848351712714--> 기계 점검 | `typed_manifest_design` | **[§13.6](SDD/typed_manifest_design.md)<!--r301070620400-->** | `-Validate` |
| [SR-14]<!--r561515173240--> 선언 파일에도 절대경로 금지 | `typed_manifest_design` | **[§13.5](SDD/typed_manifest_design.md)<!--r498024843046-->** | 치환 순서 제약 |
| [SR-15]<!--r932381583886--> 단계 건너뛰기 | `typed_manifest_design` | **[§13.2](SDD/typed_manifest_design.md)<!--r592819346003-->** | `-SkipMcp` |
| [SR-16]<!--r450574559537--> 잔여 작업 안내 | `typed_manifest_design` | **[§13.2](SDD/typed_manifest_design.md)<!--r592819346003-->** | 종료 시 수동 단계 목록 |
| [SR-61]<!--r805214130710--> 배포본의 닻 | `typed_manifest_design` | **[§13.7](SDD/typed_manifest_design.md)<!--r633091377038-->** | 주입 직전 강등 — 규칙은 [DD-DS-12]<!--r790384449790--> |
| [SR-10]<!--r837442057675-->~[SR-12]<!--r581489737230--> 품질(하드코딩·미리보기·이른 실패) | `typed_manifest_design` | 🔴 **절이 없다** | **미충족** — 배포기 코드가 지키나 설계에 절이 없다 |
| [SR-50]<!--r685513327852--> 문서 작성규칙 | `documentation_system_design` | **[§1](SDD/documentation_system_design.md)<!--r378441645391-->**·**[§2](SDD/documentation_system_design.md)<!--r478395455035-->** | `documents/documentation_system/` — 규칙 문서 |
| [SR-52]<!--r565875248294--> 추적 가능성 | `documentation_system_design` | **[§3](SDD/documentation_system_design.md)<!--r615028356440-->** | [체계 §4.9]<!--r333758366061--> 링크 규격 · `검사 L2` |
| [SR-53]<!--r500305489772--> 이름 사전의 배치 | `documentation_system_design` | **[§3.1](SDD/documentation_system_design.md)<!--r422655843319-->** | `Tag.md` — 발견되는 모든 자리 · `gen_tags.py` |
| [SR-55]<!--r788271081410--> 표기 2종 | `documentation_system_design` | **[§3.4](SDD/documentation_system_design.md)<!--r882914496327-->** | 접두를 표기에서 뗀다 · 문서명은 사전이 준다 |
| [SR-56]<!--r890533981700--> 사전의 사람 입력 | `documentation_system_design` | **[§3.5](SDD/documentation_system_design.md)<!--r178746036291-->** | 문서명·auto 열 · 왕복 보존 · 중복 검출 |
| [SR-57]<!--r863405538484--> 갱신은 별명만 | `documentation_system_design` | **[§3.6](SDD/documentation_system_design.md)<!--r240012270076-->** | 별명이 「문서명 + 절」을 담는다 |
| [SR-58]<!--r415299667129--> 원문 변경은 별도 모드 | `documentation_system_design` | **[§3.7](SDD/documentation_system_design.md)<!--r638945300112-->** | 추론과 조회를 가른다 |
| [SR-59]<!--r646308525683--> 후보만 내고 판별은 넘긴다 | `documentation_system_design` | **[§3.8](SDD/documentation_system_design.md)<!--r549198146629-->** | 두 단계 — 출력과 적용 |
| [SR-60]<!--r482523573845--> 대상은 두 갈래 | `documentation_system_design` | **[§3.3](SDD/documentation_system_design.md)<!--r455034603227-->** | `.md` 와 소스 — 주석 문법을 파싱하지 않는다 |
| [SR-61]<!--r805214130710--> 배포본의 닻 | `documentation_system_design` | **[§3.9](SDD/documentation_system_design.md)<!--r790384449790-->** | 사본은 참조만 갖는다 — 실행은 `DD-TM-04` 가 받는다 |
| [SR-53]<!--r500305489772--> 참조 동기화 범위 | `documentation_system_design` | **[§3.3](SDD/documentation_system_design.md)<!--r455034603227-->** | `--sync-refs` 대상 넷 · 제외 표시 · [체계 §4.3.1]<!--r813540782699--> |
| [SR-36]<!--r819939602229--> 절차를 skill 로 | `skill_layer_design` | **[§1](SDD/skill_layer_design.md)<!--r990198339806-->** 층의 `boundary`·구성 · **[§2](SDD/skill_layer_design.md)<!--r794295322084-->** 묶음 |  |
| [SR-01]<!--r510676956053-->·[SR-02]<!--r606710443839--> 원본 하나 · CLI 별 배포 | `skill_layer_design` | **[§3](SDD/skill_layer_design.md)<!--r849380673696-->** — 상세는 [typed_manifest_design](SDD/typed_manifest_design.md)<!--r993724034032--> 이 갖는다 |  |
| [SR-32]<!--r561898453301--> 규격 이탈 검출 | `skill_layer_design` | **[§4](SDD/skill_layer_design.md)<!--r224911059522-->** — `skills/` 축은 `documents/` 밖이다 |  |
| [SR-10]<!--r837442057675--> 절대경로 금지 | `skill_layer_design` | **[§1.2](SDD/skill_layer_design.md)<!--r316439777549-->** — 엔진이 어디 살든 인자로 받는다 |  |
| [SR-67]<!--r367911559419--> seed 를 심는다 · [SR-71]<!--r203299897369--> 본보기 사본 금지 | `documentation_system_design` | **[§3.10](SDD/documentation_system_design.md)<!--r612952399365-->** | `seed_docs.py` — **미구현** |
| [SR-68]<!--r932290108020--> 건너뜀에 이유 | `documentation_system_design` | **[§3.11](SDD/documentation_system_design.md)<!--r190707131827-->** | `check_all` — **미구현** |
| [SR-69]<!--r422909862839--> 골격에 트리거 | `documentation_system_design` | **[§3.12](SDD/documentation_system_design.md)<!--r120433489555-->** | `seed_docs.py` — **미구현** |
| [SR-78]<!--r562298125501--> 흡수된 module 의 자족 | `documentation_system_design` | **[§3.13](SDD/documentation_system_design.md)<!--r466318796714-->** | `gen_module_task.py` · `module_task/` 규격 · `check_all` **9단계** |
| [SR-79]<!--r922773592341--> 걸침의 양방향 | `documentation_system_design` | **[§3.14](SDD/documentation_system_design.md)<!--r538504341036-->** | 조율형 `Works` — 조율표와 「경위」. **기계는 아직 안 본다** |
| [SR-36]<!--r819939602229--> 되풀이 절차의 skill 화 | `skill_layer_design` | **[§5.1](SDD/skill_layer_design.md)<!--r394192543430-->** | `doc-migrate` |
| `SR-53`(사전 배치) · `DD-DS-04` | `tag_tool_design` | **[§1](SDD/tag_tool_design.md)<!--r725539448784-->**·**[§2](SDD/tag_tool_design.md)<!--r153229120598-->** |  |
| `SR-55`(표기 2종) · `DD-DS-07` | `tag_tool_design` | **[§1](SDD/tag_tool_design.md)<!--r725539448784-->** |  |
| `SR-56`(사람 입력·왕복) · `DD-DS-08` | `tag_tool_design` | **[§1](SDD/tag_tool_design.md)<!--r725539448784-->**·**[§2](SDD/tag_tool_design.md)<!--r153229120598-->** |  |
| `SR-57`(별명만 갱신) · `DD-DS-09` | `tag_tool_design` | **[§2](SDD/tag_tool_design.md)<!--r153229120598-->** |  |
| `SR-58`(모드 분리) · `DD-DS-10` | `tag_tool_design` | **[§4](SDD/tag_tool_design.md)<!--r525482671308-->** |  |
| `SR-59`(후보·판별) · `DD-DS-11` | `tag_tool_design` | **[§4](SDD/tag_tool_design.md)<!--r525482671308-->** |  |
| `SR-60`(대상 두 갈래) · `DD-DS-06` | `tag_tool_design` | **[§3](SDD/tag_tool_design.md)<!--r660463774686-->** |  |
| `SR-55`(표기 2종) · [체계 §4.3.1]<!--r813540782699--> 「파일을 가리킬 때」 | `tag_tool_design` | **[§6](SDD/tag_tool_design.md)<!--r559592855795-->** |  |
| `SR-55`(표기 2종)의 **금지** · [체계 §4.3.1]<!--r813540782699--> 「중첩형」 | `tag_tool_design` | **[§7](SDD/tag_tool_design.md)<!--r991805385003-->** |  |
| `SR-55`(표기 2종) · [ADR-DS-0021](documentation_system/Decisions/ADR-DS-0021_file_anchor_in_frontmatter.md)<!--r754892744491--> 「파일 닻」 | `tag_tool_design` | **[§4](SDD/tag_tool_design.md)<!--r525482671308-->**·**[§6](SDD/tag_tool_design.md)<!--r559592855795-->** |  |


> **표에 «없는» 것도 뜻이 있다** (2026-08-28 · 337차). 아래 넷은 **이행 선언이 아니라 서술**이라
> 표에서 뺐다 — 표의 행은 *「그 설계가 받는 요구」* 이고, 아래는 **받지 않는다**는 기록이다.
> **지운 것이 아니다** 🔴 — 사실은 여기 남는다.
>
> | 무엇 | 어느 설계 | 왜 표에 없나 |
> |---|---|---|
> | ~~`SR-35`~~ | `rule_monitoring_design` | **철회** — [SR-31]<!--r987475076542--> 로 통합(2026-08-03) |
> | ~~`SR-54`~~ | `documentation_system_design` | **철회**(2026-08-20) — 요구가 거둬졌다 |
> | `SR-36` | `rule_monitoring_design` | **남의 몫** — [skill_layer_design](SDD/skill_layer_design.md)<!--r455557823047--> 이 받는다(§4.2 에 그 행이 있다) |
> | `SR-20`~`SR-26`·`SR-29` | `typed_manifest_design` | **`boundary`** — 「범위 밖」 절이다. 정본은 [SyRS §3](SyRS/SyRS.md)<!--r704091834133--> |
>
> **「미충족」은 다르다 — 표에 남는다**([체계 §3.4.2]<!--r399211200371-->).
> 아직 받는 절이 없을 뿐 **그 설계가 받기로 한 것**이라 `implements` 에도 있어야 한다.

> **「어느 설계」 칸은 이동하며 «신설» 했다** — 넷을 합치면 `§2` 가 어느 문서의 §2 인지
> 알 수 없다. 값은 진입점 파일 이름(확장자 뺀 것)이고 **기계가 이 칸으로 문서를 가른다**.
>
> **`skill_layer_design` 네 행은 「이행물」이 비어 있다** 🟡 — 옮기기 «전» 부터
> **2열**이었다(규격은 3열). 이동은 «옮기는 것»이라 채우지 않았다.

### 4.3 그 아래는 표를 두지 않는다

`SDD → Impl` 은 `feature_plan.md` 의 `implements:` 가, `Impl → Test` 는 시험 문서의
`implements:` 가 정본이다. **항목 단위로 기계가 읽으므로 표를 두면 두 벌이 된다** —
체계 §3.4.2 가 `Implementation` 을 뺀 것과 **같은 근거**다.

**`Impl → Test` 만 「문서 단위」다** 🟡 — 시험 문서가 아홉 Feature 를 통째로 가리켜
`IT-nn` 별 간선이 없다. **항목 표가 그 자리를 적는다**(2026-08-28 · 338차) —
열을 못 늘려 「검증 대상」 칸에 **병기**하고, `검사 D13` 이 `implements` 와 맞댄다.

## 변경이력

- **2026-09-02 (2차)** — **§4.1·§4.2 에 [SR-80]<!--r346598904280--> 을 이었다** — 상위는 [OC-0015]<!--r424111690187--> 다.
  **처음부터 두 자리를 함께 적었다** — 앞 항목(410차)이 위 방향만 비어 하루를 조용히 지났다.

- **2026-09-02** — **§4.1 에 [SR-74]<!--r671060399648-->·[SR-75]<!--r586499091243-->·[SR-76]<!--r571424791715--> 를 처음으로 이었다.**
  [OC-0011]<!--r666798926173--> 이 하나를, [OC-0015]<!--r424111690187--> 가 둘을 받는다.
  🔴 **빠져 있던 것을 «채웠다» 지 옮긴 것이 아니다** — 셋 다 §4.1 어디에도 없었다.
  §4.2(요구 → 설계)에는 셋 다 있어 **`검사 D25` 가 조용했다** — 그쪽은 아래 방향만 본다.
  **위 방향은 기계가 안 본다** — 그래서 하루 동안 아무 소리도 나지 않았다.
  경위: [`quality_req_upstream`](Works/quality_req_upstream/walkthrough.md)<!--r454983437130-->

- **2026-08-28 (4차)** — **§4.0 을 열고 §4.2 절 열에 열쇠를 붙였다**(체계 `v8.155`).
  🔴 **`MRS` 가 없는데도 §4.0 을 연 근거는 «본보기» 다** — 자리가 안 보이면
  그 층을 둔 프로젝트가 통째로 빠뜨린다. 표에는 「없다」고 적고
  **단별 현황에는 열을 내지 않는다** — 없는 단을 0 으로 세면 없는 결함이 뜬다.
  §4.2 의 절 **80곳**이 이제 그 절로 바로 간다. 붙이려고 **절 닻 25개를 심었다** —
  절반이 닻이 없었다(96쌍 중 49). 사슬 문서의 절은 **설계 항목일 때만** 닻을 받아 왔다.

- **2026-08-28 (3차)** — **§4 이행 선언을 받았다**(체계 `v8.154`).
  다섯 진입점(`SyRS` §0.1 · `SDD` 넷)의 이행표가 **이사해 왔고** 그쪽에는 포인터만 남았다.
  🔴 **§4 는 생성물이 아니다** — 요구·절은 파일이 아니라 «표의 행» 이라 선언을 붙일
  자리가 없다. 모아 올릴 아래가 없으므로 **여기가 사슬의 가장 아래 선언**이다.
  「어느 설계」 칸은 이동하며 신설했다 — 넷을 합치면 절 번호만으로 문서를 못 가른다.
  경위: [`traceability_declaration`](Works/traceability_declaration/walkthrough.md)<!--r858737721052-->

- **2026-08-28 (2차)** — **판단 구역을 채우고 「아래」의 뜻을 단마다 밝혔다**(327차).
  🔴 **철회된 설계 항목이 「끊김」으로 세어지고(count) 있었다** — `DD-DS-05` 다.
  `검사 D25` 는 철회를 침묵시키는데 생성기가 그 규칙을 안 따랐다.
  `live_design_ids()` 를 세워 **두 곳이 같은 규칙**을 쓰게 했다.
  `surface_checker` 는 시험이 있는데 **선언이 빠져** 있었다 — 시험 문서에 더했다.

- **2026-08-28** — 신설. 씨앗만 두었다.

> **이 문서가 쓰는 기호**([체계 §0.2](documentation_system/00_notation.md)<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음·통과**

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 단(stage) | 사슬의 한 층. `MRS`·`OCD`·`SyRS`·`SDD`·구현·시험 |
| 이어짐 | 그 항목을 **아래 단이 받은** 것 |
| 끊김 | 상위는 섰는데 **받는 아래가 없는** 것 |
