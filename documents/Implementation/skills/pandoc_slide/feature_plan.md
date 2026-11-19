---
type: feature_plan
updated: 2026-11-12
status: draft
tag: t318201048385
source:
  - documents/SDD/030_SDD_skills.md
  - skills/pandoc-slide-optimizer/SKILL.md
---

# Pandoc 슬라이드 최적화 스킬 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [스킬묶음](../../../SDD/030_SDD_skills/010_scope.md)<!--r794295322084--> 「변환」 |
| **진척** | [feature_task.md](feature_task.md)<!--r639630780439--> |
| **대상** | `pandoc-slide-optimizer` — **독립 도구** |
| **만든 경위(박제)** | [`Works/register_antigravity_skill`](../../../Works/register_antigravity_skill/work_plan.md)<!--r266458547918--> |
| **작성자** | Claude (Opus 5, 1M context) |

> [!NOTE]
> **이 폴더는 «앞으로» 를 담는다.** 등록 당시의 경위는 `Works/` 가 박제로 갖는다.

---

## 1. 왜 별도 묶음인가

**문서 관리 체계와 무관하다.** 다른 스킬들은 체계를 가리키지만 이것은
Pandoc 마크다운 덱의 슬라이드 분량을 맞추는 **독립 도구**다.

| | 문서 절차 묶음 | 이 스킬 |
|---|---|---|
| 가리키는 정본 | 문서 관리 체계 | 없음 — 자기완결 |
| 함께 바뀌는가 | 셋이 같이 | **혼자** |

**함께 바뀌지 않는 것을 한 묶음에 넣으면**, 무관한 변경에도 서로를 확인하게 되어
**확인이 형식이 된다.**

---

## 2. 현재 구조

```text
skills/pandoc-slide-optimizer/
├─ SKILL.md                     절차 (Version 8)
└─ scripts/optimize_slides.py   🔴 «이 스킬 안» 이다 — 저장소 scripts/ 가 아니다
```

**사용법은 `SKILL.md` 가 정본이다.**

### 2.1 이 저장소에서 **전용 엔진**을 가진 둘 중 하나다

[엔진자리](../../../SDD/030_SDD_skills/010_scope.md)<!--r316439777549--> 가 가르는 축은 **「공유하는가」**다. 이 스킬의 엔진은 **아무도 안 쓴다** —
문서 체계와 무관한 독립 도구라 저장소 `scripts/` 로 올릴 이유가 없다.

| 무엇 | 이 스킬 |
|---|---|
| 엔진 자리 | **skill 안** `scripts/` |
| 쓰는 쪽 | 이 스킬만 |
| `version:` | **`8.0.0`** — 열 중 유일하게 올라가 있다 |

**종전 표기가 `scripts/optimize_slides.py` 였다**(2026-08-14 정정).
저장소 `scripts/` 로 읽혀 **엔진이 어디 사는지가 뒤집혔다.**

---

## 3. 다음에 손댈 때 함께 볼 것

- CLI 인식 확인은 **직접 호출**로 한다(`/skills` 목록이 아니라 —
  [`Guide/verify`](../../../Guide/verify.md)<!--r285635143294--> 의 [호출로확인](../../../Guide/verify.md)<!--r648752998348-->).
- 스킬을 고치면 `manifest.yaml` 등록도 본다([신규스킬추가](../../../Guide/workflow.md)<!--r306856030345-->).

---

## 변경이력

- **2026-11-12 (`W4` 닫음)** — [Phase 3](feature_task/phase_03.md)<!--r603784418487--> 을 닫았다 — 판 v8.291 · 완료 693차.

- **2026-11-12 (`W4`)** — [Phase 3](feature_task/phase_03.md)<!--r603784418487--> 을 열었다 — 슬라이드 최적화기의 출력 쓰기에 `newline=""`(요구 `SR-18` · 대기열 `Q-410`).

- **2026-10-29** — `상위` 행에 묶음 이름 「변환」 을 더했다 — 스킬 층 설계가 «묶음 ↔ Feature» 표를 걷고 대응을 각 Feature 계획서의 `상위` 행으로 넘겼다(`Q-336`). Phase 는 세우지 않았다 — 경위는 [`doc_procedure` Phase 231](../doc_procedure/feature_task/phase_231.md)<!--r722108998039--> 이 갖는다.

- **2026-09-26 (소급)** — **계획서가 가리키지 않던 Phase 1건을 보충한다**(`Q-280`) — 그 Phase 들이 변경 때 이 목록에 오지 않았다.
  **Phase 는 세우지 않았다** — 기록 보충이다. 날짜는 각 Phase 제목의 것이고, 제목에 없으면 그 파일이 처음 커밋된 날이다. 경위: [`phase_plan_link`](../../../Works/phase_plan_link/work_plan.md)<!--r751056622628-->
  - [Phase 1](feature_task/phase_01.md)<!--r204938216333--> — 엔진이 어디 사는지가 뒤집혀 있었다 (2026-08-14)

- **2026-08-29 (2차)** — **`version:` 이 빠졌다** — 이 묶음만의 판단이 아니라 **전 skill 16개**에 걸친
  규격 회수다([ADR-0024](../../../Decisions/0024_retire_skill_version_field.md)<!--r759469513600-->).
  배포 신선도는 이제 `test_integration` 이 **해시로** 잰다 — 사람이 올리는 값에 안 기댄다.

- **2026-08-29** — **「언제 부르나」와 용어표를 넣었다**([Phase 2](feature_task/phase_02.md)<!--r713997099606-->).
  **2026-08-28 의 「대상이 아니다」를 뒤집은 것이 아니다** — 저쪽은 «소급» 판정이었고
  이번에는 [`skill_when_to_call`](../../../Works/skill_when_to_call/work_plan.md)<!--r895709626405--> 이 **그 파일을 열었다**([체계 §6.4](../../../documentation_system/060_lifecycle.md)<!--r612884306329--> 「손댈 때 함께」).
  영어 문서라 `## When to Use`·`## Glossary` 다 — 계측기가 그것을 못 읽어 함께 고쳤다.

- **2026-08-28** — **본문 규격 소급의 «대상이 아니다»** 로 판정됐다(`Q-80` · 343차).
  설계 [`SDD_skills`](../../../SDD/030_SDD_skills.md)<!--r455557823047--> §1.1 이
  SSOT 배너의 적용 대상을 **「정본이 밖에 있는 스킬」** 로 못 박았는데,
  `pandoc-slide-optimizer` 는 **자기 완결**이라 가리킬 곳이 없다 — 달면 거짓이 된다.
  용어 요약표도 안 채웠다 — **영어 단독**이라 다른 스킬이 본뜰 자리가 아니다.
  경위: [`skill_spec_retrofit`](../../../Works/skill_spec_retrofit/walkthrough.md)<!--r537623677388-->

- **2026-08-01** — 최초 작성. 체계 **v7.22** 에 따라 스킬을 키우는 자리로 신설했다.
  **`Works/register_antigravity_skill` 은 옮기지 않았다**(`closed` 박제).

---

## 📖 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 독립 도구 | 다른 정본을 가리키지 않고 **혼자 완결되는** 스킬 |
| 묶음 | 함께 바뀌는 스킬끼리 묶은 단위 |
| 박제 | 종료 시 굳혀 더 고치지 않는 문서 |
