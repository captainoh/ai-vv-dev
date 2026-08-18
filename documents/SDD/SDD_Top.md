---
type: sdd_top
updated: 2026-08-09
status: draft
source:
  - documents/SDD/typed_manifest_design.md
  - documents/SDD/rule_monitoring_design.md
  - documents/SDD/skill_layer_design.md
  - documents/SDD/documentation_system_design.md
  - documents/SyRS/SyRS.md
---

# SDD_Top — 설계 진입점 (무엇이 어디에 있나)

| 항목 | 내용 |
|------|------|
| **상위** | [`SyRS`](../SyRS/SyRS.md) — **요구를 이행하지 않는다**(§0) |
| **형태** | **지도형** — 있던 설계들 위에 얹었다(기준 2) — `sub/` 가 없다 |
| **하위** | 이 저장소의 설계 **4개** — §1 |
| **수명주기** | **[갱신]** — 설계가 늘거나 짝이 바뀌면 여기를 고친다 |
| **성격** | **지도형**이다 — 사슬에 끼지 않는다(체계 §3.3.1[SDD분리]<!--r750361799249-->) |
| **작성자** | Claude (Opus 5, 1M context) |

> [!IMPORTANT]
> **여기에 설계 «내용» 을 옮겨 적지 않는다.**
> 이 문서가 답하는 것은 *"어느 설계가 어느 산출물을 받나"* 뿐이다.
> 옮기는 순간 두 벌이 되어 갈라진다(체계 §4.3[SSOT]<!--r578290112078-->).

---

## 0. 이 문서는 요구를 이행하지 않는다

`implements:` 가 없다. **지도형**이기 때문이다(체계 §3.3.1[SDD분리]<!--r750361799249-->).

| | 사슬형 | **이 문서** |
|---|---|---|
| 어떻게 생겼나 | 큰 설계를 **쪼갠** 것 | 있던 설계들 **위에 얹은** 것 |
| 각 설계의 상위 | 이 문서 | **그대로 [`SyRS`](../SyRS/SyRS.md)** |

**넷이 서로 다른 요구 묶음을 직접 이행하고 있다**(§2).
여기를 한 칸 끼우면 *"어느 설계가 어느 요구를 받나"* 가 한 단계 멀어진다.

## 1. 설계 ↔ Unit 대응

**이 표가 이 문서의 본체다.**

| 설계 (`SDD/`) | 짝 Unit | 무엇을 다루나 |
|---|---|---|
| [typed_manifest_design](typed_manifest_design.md) | [`Deploy/`](typed_manifest_design.md#3-저장소-디렉터리-구조) | 자산을 여러 CLI 로 **배포·적용** |
| [rule_monitoring_design](rule_monitoring_design.md) | [`rule_monitoring/`](rule_monitoring_design.md#12-feature-구성--이-설계를-누가-이행하나) | 규칙을 **지키게** 하는 검사·hook |
| [skill_layer_design](skill_layer_design.md) | [`Skills/`](skill_layer_design.md#2-묶음--함께-움직이는-것끼리) | 되풀이 절차를 **skill 로** |
| [documentation_system_design](documentation_system_design.md) | [`documentation_system/`](documentation_system_design.md#4-산출물은-제자리에-둔다) | 문서 **작성규칙** 자체 |

**둘은 이름이 다르다** — `typed_manifest_design`↔`Deploy` · `skill_layer_design`↔`Skills`.

> **그래서 이 표가 필요하다.** 2026-08-09 이전에는 이 대응이 어디에도 없어,
> 진행 계획에 *"셋 중 이름이 겹치는 것은 하나뿐이라 짝이 안 보인다"* 고 적혔다.
> **짝은 처음부터 넷 다 있었다.**

**이름을 통일하지 않은 이유** — 설계 쪽 이름은 *"어떤 구조인가"*(`typed_manifest`)를,
Unit 쪽 이름은 *"무엇을 만드나"*(`Deploy`)를 말한다. 둘은 같은 것의 다른 면이라
한쪽으로 맞추면 다른 쪽이 부정확해진다. **대신 이 표로 잇는다.**

## 2. 어느 설계가 어느 요구를 받나

**「채워졌나」는 여기서 답하지 않는다** → [`SyRS §5`](../SyRS/SyRS.md) 충족 현황.
이 표는 *"누가 받나"* 만 답한다.

| 설계 | 받는 요구 |
|---|---|
| typed_manifest_design | `SR-01`~`SR-09`·`SR-13`~`SR-16`(배포·적용) · `SR-20`~`SR-26`·`SR-29`(boundary)<br>🔴 **`SR-10`~`SR-12` 는 절이 없다** — 그 설계 §0.1 이행표가 **「미충족」**으로 적는다(2026-08-17 정정) |
| rule_monitoring_design | `SR-30`~`SR-34`·`SR-37`~`SR-41` · **`SR-17`**(회귀 점검) · `SR-27`·`SR-28`(boundary) |
| skill_layer_design | `SR-36` · `SR-01`·`SR-02`(배포 면) · **`SR-32`(감시 면)** · **`SR-10`** |
| documentation_system_design | `SR-50`·`SR-52`·**`SR-53`**·**`SR-54`** · `SR-51`(boundary) |

**`SR-01`·`SR-02` 가 두 설계에 걸친다.** 두 벌이 아니다 —
`skill_layer_design` 은 *"스킬도 하나의 원본에서 나간다"* 를,
`typed_manifest_design` 은 *"그 배포를 무엇이 실행하나"* 를 답한다(§3 접점 1).

**`SR-32` 도 두 설계에 걸친다 (2026-08-14).** `rule_monitoring_design` 은 *"무엇으로 검출하나"* 를,
`skill_layer_design` §4 는 *"`skills/` 축이 왜 따로 도나"* 를 답한다 — `documents/` 밖이기 때문이다.

## 3. 설계 간 접점

**한 설계만 읽으면 놓치는 자리다.**

| # | 어디와 어디 | 무엇이 오가나 |
|:-:|---|---|
| 1 | 스킬 ↔ 배포 | 스킬은 **배포 대상**이다 — `manifest.yaml` 이 실어 나른다 |
| 2 | 감시 ↔ 문서 체계 | 검사기가 **규칙서의 규격**을 읽는다 — `SR-50`(규칙)과 `SR-32`(검출)는 별개 요구다 |
| 3 | 감시 ↔ 스킬 | hook 이 **skill 을 부르라고 환기**한다(`SR-40`·`SR-41`) |
| 4 | 문서 체계 ↔ 스킬 | `doc-work`·`doc-place` 가 체계 규칙을 **절차로** 담는다 |

**접점 4 는 2026-08-09 에 맞췄다** — 그 전까지 두 skill 의 판정 표가
체계의 옛 판(v7.22 이전)에 머물러 있었다(체계 v8.37 · 예정 26).

> **넷 다 기계가 짚는다.** 4 만 늦게 붙었다 —
> **변경 계약 `doc-system-axis-to-skill`** 이 체계의 판정 축이 바뀌면 두 skill 을 가리킨다.
> **신선도 검사로는 안 됐다** — 해시는 *"파일이 바뀌었나"* 만 알아,
> 한 파일에 든 색 원 규칙과 판정 축을 구분하지 못한다
> ([분석](../Analysis/skill_staleness_feasibility.md)).

## 4. 분할된 설계

**둘은 이미 안에서 한 번 더 나뉘어 있다**(체계 §3.3.1[SDD분리]<!--r750361799249--> 기준 1 — 분량).

| 설계 | 분할 폴더 | 진입점은 |
|---|---|---|
| rule_monitoring_design | [`rule_monitoring/`](rule_monitoring/) | 그 설계 파일 자신 |
| typed_manifest_design | [`typed_manifest/`](typed_manifest/) | 그 설계 파일 자신 |

**그 안까지 여기서 목록하지 않는다** — 각 설계 파일이 자기 조각을 안내한다.
**이 문서는 한 층만 본다.**

---

## 변경이력

- **2026-08-18 (3차)** — **§1 둘째 열을 각 설계 문서의 «구성 절» 로 돌렸다**(사용자 결정).
  종전에는 `Implementation/` 의 계획서를 직접 가리켰는데, `rule_monitoring` 이 가리키던 파일이
  **잔재라 사라졌다.** 넷을 한 형태로 맞췄고 헤더에서 `(Implementation/)` 를 뺐다.
  🟢 **`Skills` 가 이미 그 방식이었다** — 그 행만 「**Feature 셋**」 꼬리를 달고 있어 함께 뗐다(개수는 여기 적지 않는다).
  **이 문서가 답하는 것은 「어느 설계가 어느 산출물을 받나」 뿐이다**(위 IMPORTANT) — Feature 목록은 설계 쪽이 갖는다.
  경위: [Unit 층 해체](../Works/rule_monitoring_unit_dissolution/work_plan.md) Phase D

- **2026-08-09 (2차)** — §3 접점 4 를 **「어긋나 있다」에서 「맞췄다」로** 고쳤다.
  같은 날 체계 **v8.37** 과 변경 계약 `doc-system-axis-to-skill` 이 그 자리를 닫았다.

- **2026-08-09** — 최초 작성. 체계 **v8.36** 이 연 「진입점」 기준으로 세웠다.
  계기는 **설계 ↔ Unit 대응이 어디에도 없었다**는 것이다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 지도형 / 사슬형 | 진입점을 **옆에** 두나 / **위에** 끼우나(체계 §3.3.1[SDD분리]<!--r750361799249-->) |
| Unit | 산출물 계열 하나. `Implementation/` 아래 한 칸 |
| 접점 | 서로 다른 설계가 **맞닿는 자리**. 한쪽만 읽으면 놓친다 |
| 두 벌 | 같은 사실이 두 곳에 적혀 갈라지는 상태 |
