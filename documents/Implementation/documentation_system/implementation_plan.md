---
type: plan
updated: 2026-08-16
status: draft
implements: [SR-50, SR-52]
source:
  - documents/System_Design/documentation_system_design.md
---

# 문서 체계 — 구현 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | 문서 작성규칙을 **규칙 문서로 만들어 유지**하고 다른 프로젝트에 적용한다 |
| **상위** | [`SDD` 문서 체계 설계](../../System_Design/documentation_system_design.md) |
| **진척** | [Work_Task.md](Work_Task.md) |
| **산출물** | [`documents/documentation_system/`](../../documentation_system/README.md) — **제자리**(`SDD` §4) |

> **설계 판단은 여기 두지 않는다** — 정본은
> [`SDD`](../../System_Design/documentation_system_design.md) 다.
> 여기 옮겨 적으면 두 벌이 되어 갈라진다(체계 §4.3).

> **규칙 «본문» 은 더더욱 여기 없다** — `documents/documentation_system/` 이 갖는다.
> 이 문서가 답하는 것은 *"어떤 순서로 만들어 왔고 다음에 무엇을 하나"* 뿐이다.

---

## 1. 무엇을 만드나

| 산출물 | 자리 |
|---|---|
| 규칙 문서 `00`~`10` · `templates` | `documents/documentation_system/` |
| 결정 기록 | 같은 폴더 `Decisions/` |
| 판 이력 | 같은 폴더 `Changelog/` + `CHANGELOG.md`(생성) |

**셋 다 제자리에 둔다.** 이유는 배포다 — 규칙서는 **다른 프로젝트가
참조하는 정본**이라, 구현 폴더 안으로 들어가면 참조 경로가 구현 세부에 묶인다.

## 2. 어떤 순서로 고쳐 나가나

**계획된 Phase 는 없다.** 이 Unit 은 **사건 구동**이다 —
규칙을 실제로 고칠 일이 생길 때 `Work_Task.md` 에 판 번호와 함께 더한다.

> **골격이 아니다.** 산출물은 이미 규칙 파일 한 벌이고 판이 여러 번 올랐다.
> **판 번호와 문서 수를 여기 적지 않는다**(작업 원칙 `[21]`) — 정본은
> [`CHANGELOG.md`](../../documentation_system/CHANGELOG.md) 다. 적으면 손댈 때마다 낡는다.
> 앞으로 할 일을 지어내 적지 않는 것뿐이다.

**과거 이력은 소급하지 않는다** — 지난 판의 경위는
`documentation_system/Changelog/` 가 **이미 갖고 있다.**
여기 옮겨 적으면 두 벌이 된다.

## 3. 무엇이 이 Unit 밖인가

| 무엇 | 어디로 |
|---|---|
| 규칙을 **지키게 하는** 도구 | `Implementation/rule_monitoring/` |
| 문서를 **맞추는** helper | 같은 Unit 의 `helpers/`(`SDD §helper`) |
| 다른 프로젝트 **적용 절차** | [`Guide/doc_migration.md`](../../Guide/doc_migration.md) |

**첫 행이 가장 헷갈린다** — 「규칙」과 「규칙 감시」는 다른 Unit 이다.
`SR-50`(규칙서)와 `SR-32`(규격 검출)가 별개 요구인 것과 같다.

---

## 변경이력

- **2026-08-16 (5차)** — **§1 진행 중의 범위를 「끝나는 작업」으로 좁혔다**(`v8.56` · [Phase 88](Work_Task/phase_88.md)).
  §3.7.7(마감 시점 없음)과 §3.12.1(§1 은 표만) **사이의 한 줄**이 비어 있었다 —
  *"어느 `Work_Task` 를 링크하나"*. `Works/` 것과 `Implementation/` 것은 수명주기가 정반대인데
  같은 칸에 들어갈 수 있었다.
  🔴 **결함이 「검사가 늘 통과하는」 모양으로 났다** — `검사 W11` 의 조건이
  *"진척서가 `closed`"* 인데 `Implementation/` 의 진척서는 규격상 그 상태가 되지 않는다.
  **검사도 규칙도 고치지 않았고, 대상만 바로잡았다.** 표본이 1건이라 새 검사 축은 열지 않는다.
  경위: [`Works/running_section_scope`](../../Works/running_section_scope/implementation_plan.md)

- **2026-08-15 (4차)** — **이번 판들의 파급을 보수했다**(`v8.55` · [Phase 86](Work_Task/phase_86.md)).
  🔴 **가장 무거운 것은 방향이었다** — 검사기가 `Unit_Task` 를 이미 면제하는데
  체계 §5.2 에 그 행이 없었다. **코드가 앞서면 검사가 정상 동작해 아무도 의심하지 않는다.**
  나머지 넷은 `98_glossary` 5행 · `updated:` 3건 · `phase_NN` 표기 정합 · 지도·대응표다.
  **glossary 누적 갭은 분모를 못 세 예정 48 로 넘겼다.**

- **2026-08-15 (3차)** — **체계 §5·§10 의 결정 근거를 판정했다**(예정 22 · [Phase 85](Work_Task/phase_85.md) · `v8.53`).
  **ADR 후보는 0건**이다 — `§10` 은 `v8.14` 가 이미 「7줄·기준 미달」로 판정해 두었고,
  `§5` 는 그 표에 없어 직접 쟀다.
  🔴 **후보 셋 중 하나가 기준 셋을 다 만족하는데도 만들지 않았다** —
  `Works/stale_banner_scope` 가 **175행**으로 더 자세히 갖고 있어 **세 벌**이 된다.
  **문제의식이 「근거가 없다」가 아니라 「못 찾는다」였으므로 답은 링크였다.**

- **2026-08-15 (2차)** — 위 항목이 남긴 **예정 44 는 닫혔다**.
  검사기 집합화와 **검사 `D7`**(대조)은 `rule_monitoring` Unit 이 받았다 —
  [`doc_checker` Phase 86](../rule_monitoring/doc_checker/Work_Task/phase_86.md) · 체계 `v8.52`.
  **실물 생성만 남아 예정 45 로 갔다** — `triangle_game` 의 두 Unit 이라 이 저장소 밖이다.

- **2026-08-15** — **체계 §3.13.2 `Unit_Task` 규격**(`v8.51` · [Phase 84](Work_Task/phase_84.md)).
  흡수된 Unit 이 **단독 저장소로도 살 때** 진척을 적을 자리를 열었다.
  🔴 **새 층이 아니라 `Project_Task` 의 발췌본**이라 3층 구조는 그대로다 —
  4층이 되면 §1.3 이 `Project_Task` 를 금지한 근거와 부딪힌다.
  **검사기·대조·실물은 예정 44** 다.

- **2026-08-09** — 최초 작성. `SDD` 신설과 함께 Unit 을 열었다(예정 30).

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 산출물 | 그 작업이 남기는 실물. 제자리에 두고 진척만 따로 갖는다 |
| 사건 구동 | 미리 Phase 를 짜지 않고 **일이 생길 때** 더하는 방식 |
| 두 벌 | 같은 사실이 두 문서에 적혀 반드시 갈라지는 상태 |
