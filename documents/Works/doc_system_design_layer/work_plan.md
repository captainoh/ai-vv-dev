---
type: work_plan
updated: 2026-08-09
status: closed
---

# 문서 체계를 설계·구현 층에 올린다 — 계획서

| 항목 | 내용 |
|------|------|
| **목적** | `SR-50`·`SR-52` 가 **짝 없는 요구**로 남아 있다. 설계와 구현 층을 세워 사슬을 잇는다 |
| **변경 대상** | `System_Design/documentation_system_design.md`(신설) · `Implementation/documentation_system/`(신설) · `SyRS` |
| **진입점** | 진척은 [`work_task`](work_task.md) · 결과는 [walkthrough](walkthrough.md) |

> **이 문서가 쓰는 기호**(체계 §0.2[기호정의]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **확인됨**

---

## 1. 왜 하나

`Project_Task` **예정 30** 을 이행한다.
`SR-50`(문서 작성규칙)·`SR-52`(추적 가능성)를 이행하는 **설계가 없다.**

**다른 요구는 전부 짝이 있다** — `SR-01~09`→`typed_manifest_design` ·
`SR-30~41`→`rule_monitoring_design` · `SR-36`→`skill_layer_design`.

## 2. 기존 패턴을 그대로 쓴다

| 층 | `rule_monitoring`(있음) | `documentation_system`(신설) |
|---|---|---|
| 설계 | `System_Design/rule_monitoring_design.md` | `documentation_system_design.md` |
| 구현 진척 | `Implementation/rule_monitoring/` | `Implementation/documentation_system/` |
| 산출물 | `scripts/`·`hooks/` — **제자리** | `documents/documentation_system/` — **제자리** |

**산출물은 옮기지 않는다.** 감시 층의 코드가 `scripts/` 에 그대로 있듯
규칙서도 지금 자리에 남고, `Implementation/` 은 **진척만** 갖는다.

## 3. 🔴 갈림점 — `README` 와의 선을 «먼저» 긋는다

`documentation_system/README.md` 는 스스로를 *"진입점 — 어느 규칙이 어느
파일에 있는지 알려 준다"* 로 적는다. **새 SDD 가 그 일을 또 하면 두 벌이다.**

| 문서 | 읽는 사람 | 답하는 것 |
|---|---|---|
| `documentation_system/README.md` | 규칙을 **쓰는** 쪽(모든 프로젝트) | 어느 규칙이 어디 있나 |
| **새 SDD** | 규칙을 **만드는** 쪽(이 저장소) | 왜 이 구조인가 · 어느 요구를 이행하나 |

**이 선을 SDD 머리글에 못 박고 시작한다.** 쓰기 시작한 뒤에 긋지 않는다 —
*"어느 규칙이 어디"* 를 자연히 적게 되고 그 순간 갈라진다.

## 4. 원천 — 0단계에서 닫았다

설계 원칙은 **없는 것이 아니라 흩어져 있다**(`doc-place` §2).

| 원천 | 담긴 것 |
|---|---|
| `documentation_system/README.md` 머리글 | **핵심 원칙 4개** — 위치=생애주기 · SSOT · 구역별 수정 범위 · 링크 추적성 |
| `01_scope.md` §1 | **왜 생애주기 축인가** · 유형별 채택 판별 |
| `06_traceability.md` §6 | **추적성 사슬** 그림 — `SR-52` 의 근거 |
| `03_documents.md` 머리 | 폴더별 성격·수명주기 |
| `Decisions/` **13건** | 각 규칙을 왜 그렇게 정했나 · 버린 대안 |
| `10_adoption.md` §10 | 도입과 마이그레이션 |

## 5. 담을 것과 담지 않을 것

| 담는다 | 담지 않는다 |
|---|---|
| `SR-50`·`SR-52` **이행표** | 규칙 본문(`00`~`10`) |
| 구조 개요 — V-model 축 · 폴더 층 | 작성 예시(`templates`) |
| 판단과 근거 → `Decisions/` **링크** | 절별 상세 |
| 파일 지도 → `README.md` **링크** | 그 지도의 **사본** |

## 6. Unit 이름과 단수

**`Implementation/documentation_system/` 한 단**으로 연다.

- 이름은 **산출물 폴더와 같게** — `rule_monitoring` 과 같은 소문자 형태다
- 체계 §1.1[적용범위]<!--r675127520621--> 이 도구형에 *"기본이 `Implementation/<기능>/` 한 단"* 이라 정한다
- Feature 로 나누는 것은 **산출물 계열이 여럿일 때**다. 지금은 규칙서 하나다

## 7. 범위 밖

| 무엇 | 왜 |
|---|---|
| 규칙 본문 이동·재분류 | 산출물은 제자리다(§2) |
| 예정 **29** `SDD_Top` | Unit 이 넷이 되면 판단이 달라진다 — **끝난 뒤 재검토** |
| Unit 이름 대소문자 통일 | 소급하지 않는다 — 링크 파급이 크다 |

## 8. 검증

`check_all.py` 4종. 특히 **`검사 L2`**(상위 링크)와
**변경계약 `[syrs-to-design]`** — 대상이 생겨 **접혀야** 한다.

---

## 변경이력

- **2026-08-09** — 최초 작성. 0단계 원천 목록을 §4 에 닫았다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 짝 없는 요구 | 이행하는 설계가 없는 요구. 변경계약이 짚는다 |
| 두 벌 | 같은 사실이 두 문서에 적혀 반드시 갈라지는 상태 |
| 이행표 | 어느 요구를 어느 절이 이행하는지 잇는 표 |
| 산출물 | 그 작업이 남기는 실물. 제자리에 두고 진척만 따로 갖는다 |
