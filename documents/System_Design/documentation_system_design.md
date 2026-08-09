---
type: sdd
updated: 2026-08-09
status: draft
source:
  - documents/documentation_system/README.md
  - documents/documentation_system/01_scope.md
  - documents/documentation_system/06_traceability.md
---

# 문서 체계 — 설계 (왜 이 구조인가)

| 항목 | 내용 |
|------|------|
| **상위** | [`SyRS`](../SyRS/SyRS.md) §1.2 **`SR-50`**·**`SR-52`** |
| **하위** | [`Implementation/documentation_system`](../Implementation/documentation_system/implementation_plan.md) |
| **수명주기** | **[갱신]** — 구조가 바뀌면 여기를 고친다 |
| **산출물** | [`documents/documentation_system/`](../documentation_system/README.md) — **제자리에 둔다**(§4) |
| **작성자** | Claude (Opus 5, 1M context) |

> [!IMPORTANT]
> **`documentation_system/README.md` 와 겹치지 않는다 — 선이 이것이다.**
>
> | 문서 | 읽는 사람 | 답하는 것 |
> |---|---|---|
> | `documentation_system/README.md` | 규칙을 **쓰는** 쪽 — 모든 프로젝트 | **어느 규칙이 어디** 있나 |
> | **이 문서** | 규칙을 **만드는** 쪽 — 이 저장소 | **왜 이 구조**인가 · 어느 요구를 이행하나 |
>
> **여기에 규칙 본문을 옮겨 적지 않는다.** 옮기는 순간 두 벌이 되어 갈라진다(체계 §4.3).
> *"어느 규칙이 어느 파일에"* 가 필요하면 **그 문서를 링크한다.**

---

## 0. 어느 절이 어느 요구를 이행하나

| 요구 | 절 | 이행물 |
|---|---|---|
| `SR-50` 문서 작성규칙 | **§1**·**§2** | `documents/documentation_system/` — 규칙 문서 |
| `SR-52` 추적 가능성 | **§3** | 체계 §4.9 링크 규격 · `검사 L2` |

> **새 절을 만들면 이 표에 행을 더한다.** 이 표는 **전수를 표방한다** —
> 요구가 늘었는데 행이 없으면 *"대응이 있다"* 로 잘못 읽힌다.

---

## 1. 설계 원칙 — 넷

규칙서가 **무엇을 지키려고** 그렇게 생겼는지다. 전문은
[`documentation_system/README.md`](../documentation_system/README.md) 머리글이 갖는다.

| # | 원칙 | 무엇을 막나 |
|:-:|---|---|
| 1 | **문서 위치 = 생애주기 단계** | *"이 문서를 어디 둘까"* 의 논쟁 |
| 2 | **한 사실은 한 곳**(SSOT) | 두 벌이 되어 갈라지는 것 |
| 3 | **고칠 수 있는 범위를 구역마다 정한다** | 과거 기록이 현재값으로 덮이는 것 |
| 4 | **추적성은 링크로 표현한다** | 요구가 어디서 멎었는지 모르게 되는 것 |

**왜 생애주기 축인가** — 근거는 [`01_scope.md`](../documentation_system/01_scope.md) §1 이 갖는다.
요약하면 셋이다: 위치에 논쟁이 없다 · 추적성이 생긴다 · 표준 용어라 설명이 필요 없다.

## 2. 층 구조 — 무엇으로 이루어졌나

**V-model 축이 주축이고, 그 밖의 것을 두 갈래로 받는다.**

| 축 | 무엇 | 자리 |
|---|---|---|
| **생애주기**(주축) | 요구 → 개념 → 설계 → 구현 → 검증 | `MRS`~`Integration_Test` |
| 작업(보조축) | 어느 작업의 산물인가 | `Works/<issue>/` |
| 의도 | 독자가 왜 읽는가 | `Reference/`·`Guide/` |

**채택 범위는 프로젝트 유형이 정한다** — 제품형 전면 · Unit형 부분 · 도구형 부분.
판별 순서와 유형별 표는 [`01_scope.md`](../documentation_system/01_scope.md) §1.1 이 갖는다.

**좁히는 것은 «채택 범위» 이지 «형식» 이 아니다.**
어느 폴더를 만들지는 좁히되, 채택한 것 안에서는 형식을 고정한다 —
**판단할 것을 줄이는 쪽이 지켜진다.**

## 3. 추적성 — `SR-52` 를 어떻게 이행하나

**사슬은 문서 사이의 링크로만 표현한다.** 별도 색인을 두지 않는다.

| 성질 | 값 |
|---|---|
| 방향 | **상향 단일** — 아래가 위를 가리킨다 |
| 위치 | 본문 **머리글 표**(frontmatter 아님) |
| 대상 | **사슬 안**뿐 — 참고 링크는 사슬이 아니다 |

**끊긴 자리가 곧 답이다.** 임의의 요구에서 아래로 내려갈 때 멎는 층이
그 요구의 미충족 지점이며, `검사 L2` 가 상위 링크 유무를 기계로 잰다.

> 사슬 그림과 각 단계의 뜻은 [`06_traceability.md`](../documentation_system/06_traceability.md) §6 이,
> 링크를 파일에 적는 법은 체계 §4.9 가 갖는다.

## 4. 산출물은 제자리에 둔다

규칙 문서를 `Implementation/` 안으로 옮기지 않는다.

**감시 층과 같은 형태다** — `scripts/`·`hooks/` 의 코드가 제자리에 있고
`Implementation/rule_monitoring/` 은 **진척만** 갖는다.
규칙서도 `documents/documentation_system/` 에 그대로 있고
`Implementation/documentation_system/` 이 *"어떤 순서로 만들어 왔나"* 만 갖는다.

**이유는 배포다** — 규칙서는 **다른 프로젝트가 참조하는 정본**이라,
이 저장소의 구현 폴더 안으로 들어가면 참조 경로가 구현 세부에 묶인다.

## 5. 여기 없는 것

| 무엇 | 어디가 갖나 |
|---|---|
| 규칙 **본문** | [`documentation_system/`](../documentation_system/README.md) `00`~`10` |
| 어느 규칙이 **어느 파일**에 | 같은 문서 §2 정본 표 |
| 작성 **예시** | [`templates.md`](../documentation_system/templates.md) |
| **왜 그 규칙인가**(개별) | [`Decisions/`](../documentation_system/Decisions/README.md) **13건** |
| 도입·마이그레이션 절차 | [`10_adoption.md`](../documentation_system/10_adoption.md) |

---

## 변경이력

- **2026-08-09** — 최초 작성. `SR-50`·`SR-52` 가 **짝 없는 요구**로 남아 있어
  설계 층을 세웠다(예정 30). 원칙은 새로 쓰지 않고 **흩어진 것을 모았다** —
  원천 6곳은 [`Works/doc_system_design_layer/`](../Works/doc_system_design_layer/implementation_plan.md) §4.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| 생애주기 축 | 요구 → 설계 → 구현 → 검증으로 문서 위치를 가르는 기준 |
| 상향 단일 | 추적 링크가 **아래에서 위로만** 가는 것 |
| 산출물 | 그 작업이 남기는 실물. 제자리에 두고 진척만 따로 갖는다 |
| 두 벌 | 같은 사실이 두 문서에 적혀 반드시 갈라지는 상태 |
