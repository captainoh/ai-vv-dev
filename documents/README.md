---
type: moc
updated: 2026-08-15
status: reviewed
---

# 문서 지도 — `ai_agent_skills`

| 항목 | 내용 |
|------|------|
| **프로젝트 분류** | **도구형** — 개발자 자신이 쓰는 도구·규약([체계](documentation_system/README.md) §1.1) |
| **채택 범위** | **`OCD`**(v7.22 조건부 — 2026-08-09 조건 충족)·`SyRS`·`System_Design`·`Integration_Test`(조건부) + **`Implementation/`**(v7.19 조건부 개방 — 산출물 Unit `Skills`·`Deploy` · v7.22) + `Works`·`Decisions`·`Analysis`·`Reference`·`Guide` + 상시 문서 |
| **제외** | `MRS/`(시장이 없다) · `OCD/`(**조건부** — 아직 필요가 없어 안 만들었다 · 체계 v7.22)<br>~~`Implementation/`~~ → 🟢 **2026-08-01 채택** — 종전 근거 *"그 자리는 `Works/` 가 맡는다"* 는 **반증됐다**(감시 장치는 종료되지 않고 계속 고쳐진다 · 체계 v7.19) |

> **찾지 말고 아래 경로를 직접 연다.** 문서는 지도이고 **코드가 영토**다 —
> 함수명·설정값·명령은 반드시 코드에서 재확인한다.

---

## 1. 무엇을 찾으시나요

| 알고 싶은 것 | 볼 곳 |
|-------------|-------|
| **누가 · 어떤 시나리오로 쓰나** | [OCD](OCD/OCD.md) |
| **무엇을 만족해야 하나 · 무엇은 안 하나** | [SyRS](SyRS/SyRS.md) |
| **어떤 구조인가** | **[SDD_Top](System_Design/SDD_Top.md)** — 설계가 넷이다. 어느 것이 무엇을 받는지 먼저 본다 |
| **왜 그렇게 정했나** (박제 — 현재 코드와 다를 수 있다) | [Decisions/](Decisions/) |
| **접점이 맞는지 어떻게 확인하나** | [Integration_Test](Integration_Test/Integration_Test.md) |
| **지금 어디까지 왔나** | **[Project_Task.md](Project_Task.md)** |
| 재 보니 어떻더라 (박제) | [Analysis/](Analysis/) |
| 값·구조 조회 | [Reference/](Reference/) |
| **어떻게 설치·동기화하나** | [Guide/](Guide/install.md) |
| **코드·hook·skill 이 어떻게 맞물리나** | [Guide/system_internals.md](Guide/system_internals.md) — 호출 순서·발화 조건 |
| 비기능 작업의 산물 | [Works/](Works/) |
| 이 용어가 무슨 뜻인가 | [glossary.md](glossary.md) |

## 2. 정본(SSOT) 표

| 정보 | 정본 |
|------|------|
| 운용 개념 — 역할·시나리오·경계 | `OCD/OCD.md` |
| 시스템 요구·`boundary` | `SyRS/SyRS.md` |
| 현재 아키텍처 | `System_Design/typed_manifest_design.md` |
| 배포 시험 항목 | `Integration_Test/Integration_Test.md` |
| 완료 이력·예정 | `Project_Task.md` — **완료 이력은 `Project_Task/` 아카이브**(체계 §3.12.2) |
| 용어 | `glossary.md` |
| **명령어 사용법** | 각 **스킬의 `SKILL.md`** — 문서에 옮겨 적지 않는다 |
| **설치·동기화·검증 절차** | **`Guide/`** — [install](Guide/install.md) · [workflow](Guide/workflow.md) · [verify](Guide/verify.md).<br>저장소 루트 `README.md` 는 **Quick Start 3줄 + 링크**만 갖는다(체계 §3.11.2) |
| **`boundary`**(*"무엇은 하지 않는다"*) | **`SyRS/SyRS.md` §3** (SR-20~26) — 루트 README·Guide 는 링크만 |
| **배포 매트릭스** | **`System_Design/typed_manifest_design.md` §12** — 한때 3곳에 있었다(2026-07-30 정리) |
| **적용기 구조**(4단계·규약 3층·마커 2종) | **`System_Design/typed_manifest_design.md` §13** |
| **왜** 프로필은 배포가 아니라 «적용» 인가 | **저장소 `profiles/README.md`** — 설계 문서는 **링크만** 건다 |
| **설계 결정·버린 대안** | **`Decisions/`** — SDD 에 쓰지 않는다(체계 §3.3) |
| **마이그레이션 절차**(도구 3종을 어떤 순서로) | **`Guide/doc_migration.md`** — 규칙은 체계 §10, **어느 문서를 어디로**는 그 프로젝트의 계획서(§10.5) |
| **`relink_docs.py` 대응표 형식** | **`scripts/relink_docs.py` 의 docstring** — 문서에 옮겨 적지 않는다(스키마는 코드가 정본) |

---

## 3. 이 프로젝트의 예외 — 이제 하나다

| 예외 | 내용 |
|---|---|
| **`documentation_system/` 폴더가 루트에 있다** | 🟢 **2026-08-15 에 체계 §2 문서 지도에 들어왔다**(체계 `v8.49` · 「두는 저장소에만」 단서와 함께). 종전에는 **지도에 없었다** — 아래는 그때의 설명이다. 이것은 **이 프로젝트의 문서가 아니라 작업공간 전체의 규칙서**이며, 체계 §11 이 *"경로를 자동 로드 파일에 넣으라"* 고 요구해 **경로 안정성이 요구사항**이다. 저장소 3곳 + 자동 로드 파일 2개가 이 경로를 참조했다.<br>🟢 **2026-08-05: 규칙서 전체가 폴더 안으로 들어갔다** — 진입점은 `documentation_system/README.md`, 짝 문서는 `templates.md`, 결정 근거는 **그 폴더 안 `Decisions/`**(저장소의 `Decisions/` 와 범위가 다르다).<br>🟢 **2026-08-05 (2차): 옛 경로 stub 2개도 지웠다** — 박제 문서의 링크 **13건**(저장소 3곳)을 **링크 보수 예외**로 고쳤다(사용자 결정 · 체계 §5.2.1). 루트에 남는 것은 **폴더 하나**뿐이다 |
| ~~**`documentation_templates.md` 도 루트에 있다**~~ → 🟢 **2026-08-05 해소** | 위 규칙서의 **짝 문서**다(v7.12 분리). 종전 근거 *"같은 층에 두어 짝임을 드러낸다"* 는 규칙서가 **폴더**가 되면서 더 잘 지켜진다 — `documentation_system/templates.md` |
| ~~**`Guide/` 가 없다**~~ → 🟢 **2026-07-30 신설 완료** | 옛 근거 ~~*"절차 정본이 루트 `README.md` 에 있다. 옮기면 두 벌이 된다"*~~ 는 **반증됐다** — 옮기지 **않아서** 두 벌이 됐다(실측 중복 4건).<br>경위: [guide_extraction](Works/guide_extraction/implementation_plan.md) |

> `documents_system.png` 도 루트에 남는다 — `documentation_system/README.md` 가 **원 초안**으로 참조한다.

---

## 4. 폴더 배치

```text
documents/
├─ README.md                     [갱신] 이 문서
├─ Project_Task.md               [누적] 이력·예정
├─ glossary.md                   [누적] 용어 정본
├─ documentation_system/         [갱신] 🔴 작업공간 규칙서 (예외 — §3)
│    README(진입점) · 규칙 9 · templates · 98_glossary · CHANGELOG + Changelog/ · Decisions/
│
├─ OCD/OCD.md                    [갱신] 운용 개념 — 사슬의 꼭대기
├─ SyRS/SyRS.md                  [갱신] 시스템 요구
├─ System_Design/                [갱신] 아키텍처 — SDD_Top(진입점) + 설계 4개
├─ Implementation/<Unit>/<기능>/  계획[갱신] · Work_Task[누적] — Skills · Deploy · rule_monitoring · documentation_system
├─ Integration_Test/             계획[갱신] + results/<날짜>[박제]
│
├─ Works/<issue>/                계획[갱신→박제] · Work_Task[누적] · walkthrough[박제]
├─ Decisions/NNNN_<slug>.md      [박제] ADR
├─ Analysis/<topic>.md           [박제] 본문 · 배너만 갱신
├─ Guide/                        [갱신] 절차 정본 — install · workflow · verify · doc_migration
│                                       + system_internals(코드·hook·skill 의 맞물림)
└─ Reference/                    [갱신] 조회용
```

**저장소의 `scripts/`** — 문서가 아니라 도구다. 문서 지도에는 없지만 여기서 가리킨다.

| 스크립트 | 하는 일 | 언제 |
|---|---|---|
| `check_docs.py` | 문서 서식·규격 검사 | 문서를 고친 뒤 **항상** |
| `check_change_contract.py` | **함께 고쳐야 할 곳**을 짚는다 | 고친 **직후** · 커밋 전 |
| `check_doc_staleness.py` | **근거가 바뀐 문서**를 짚는다 | 커밋 전 · 고친 뒤 `--update` |
| `check_answer.py` | 답변 가독성 (hook `H5` 가 부른다) | 자동 — 매 턴 |
| `gen_changelog_index.py` | 체계 **변경이력 색인**을 로그 파일에서 생성 | 로그를 더한 **직후** |
| `normalize_frontmatter.py` | 옛 frontmatter → 체계 규격 | **마이그레이션 때만** |
| `relink_docs.py` | 옮긴 뒤 저장소 전체 경로 갱신 | 〃 |

> **검사 종수를 여기 적지 않는다**(작업 원칙 `[21]`) — 바뀌는 값이라
> [체계 §4.6](documentation_system/README.md) 이 정본이다. 예전에 「14개 코드」로 적혀 있었고 낡아 있었다.
> **앞의 넷은 «공유» 다** — 다른 저장소에서도 이 경로를 부른다. 복사본을 만들지 않는다.
> 뒤의 둘은 **일회성 도구**이며 절차는 [`Guide/doc_migration.md`](Guide/doc_migration.md) 가 갖는다.

**추적성 사슬** (도구형 — **`OCD` 가 꼭대기** · 2026-08-09~):

```text
Works/<issue>/implementation_plan.md
   ▲ 상위 링크
System_Design/typed_manifest_design.md
   ▲
SyRS/SyRS.md
   ▲
OCD/OCD.md            (상위 없음 — 사슬의 끝 · `MRS` 는 두지 않는다)
```

---

## 변경이력

- **2026-08-15** — 🔴 **머리글의 「적용 체계」 칸을 없앴다**(사용자 결정 · [ADR-0011](Decisions/0011_drop_applied_system_version.md)).
  **세 번째 밀림이었다** — `v7.18`(실제 `v8.6`) · `v8.7`(두 판) · `v8.11`(실제 **`v8.49`** · **38판**).
  값을 갱신하지 않고 **자리를 없앤 근거**는 셋이다 — 체계가 그 칸을 **요구한 적이 없고**,
  어느 검사도 보지 않으며(`source:` 자체가 없다), **이 저장소는 체계의 원산지**라
  「적용 판」이 뒤처질 상황이 잘 생기지 않는다.
  **아래 과거 항목은 그때의 사실이라 고치지 않는다**(`작업 원칙 [21]`).

- **2026-08-06 (2차)** — 적용 체계를 **v8.11** 로 올렸다(**검사 `R2` 신설** — 가리키는 절이 실재하는가).
  이 프로젝트에 대한 영향은 **`check_docs.py` 가 검사 하나를 더 낸다**는 것과,
  그 검사가 찾아낸 **표지 오용 3건 + 규격 예시 1건**이 고쳐진 것이다.
  🔴 **`E3` 가 못 보던 자리다** — 파일이 살아 있으면 절이 죽어도 통과했다.

- **2026-08-06** — 적용 체계를 **v8.10** 으로 올렸다 — 어제 신설한 규격이 **체계 §4.1.1 → 체계 §3.14** 로 옮겨졌다.
  이 프로젝트에 대한 영향은 **§3 「예외」 표가 가리키는 근거가 바뀐 것**뿐이다(내용은 같다).
  🔴 **옛 절 번호로도 검색해야 출생 기록이 나온다** — 옛 로그의 절 태그는 그때의 사실이라 고치지 않는다.

- **2026-08-05 (2차)** — 적용 체계를 **v8.9** 로 올렸다(체계 §4.1.1 **「폴더가 된 문서의 구조」 신설**).
  v8.8(근거 추출)에서 이 줄을 올리지 않아 **두 판이 밀려 있었다** — 판 번호는 이 표에만 있으므로
  체계를 고칠 때 함께 보지 않으면 조용히 낡는다.

- **2026-08-05** — 🟢 **루트 예외가 3건 → 1건이 됐다.** 작업공간 규칙서가 통째로
  `documentation_system/` 폴더로 들어갔고(진입점 `README.md` · 짝 문서 `templates.md`),
  옛 경로 stub 2개도 지웠다. 박제 문서의 **링크 13건**(저장소 3곳)을 **링크 보수**로 고쳤다 —
  평문 서술 59건은 **그때의 사실**이라 그대로 두었다(체계 §5.2.1 신설).
  §2 정본 표·§4 폴더 배치·스크립트 표(`gen_changelog_index.py` 등재)를 함께 맞췄다.
  경위: [doc_system_relocate](Works/doc_system_relocate/walkthrough.md)

- **2026-07-30 (8차)** — 적용 체계를 **v7.18** 로 올렸다(**§5.3 (b) 노후 배너 규격** 신설).
  이 프로젝트에 대한 영향은 **박제 문서 5개의 배너가 대조표로 바뀐 것**이다 —
  배너가 `memory` **네 갈래를 통칭**해 개명되지 않은 것(하네스 경로 · `profiles/memory_policy.md` ·
  동결된 위키 노트명)까지 바뀐 것으로 읽혔다.
  **본문은 하나도 손대지 않았다** — 배너만 갱신형 구역이다(§5.2).

- **2026-07-30 (7차)** — 적용 체계를 **v7.17** 로 올렸다(정합성 감사 — 규격 충돌 해소 · 검사 **F4** 신설).
  이 프로젝트에 대한 영향은 **검사 코드가 13 → 14종**이 된 것과
  `Integration_Test` 의 `verifies` 가 **7 → 11개**로 맞춰진 것이다.
  **`SyRS` §3 제목이 바뀌었다** — 삭제된 `HANDOVER.md` 를 참조하던 부분을 뺐고,
  그 제목을 **앵커로 걸던 `Guide/install.md` 링크도 함께** 고쳤다.

- **2026-07-30 (6차)** — 정본 표에 **적용기 구조**와 **«왜 적용인가»** 2행을 추가했다(`profile_layer_upstream`).
  **`System_Design` 에 적용기가 한 번도 나오지 않았다** — 이 저장소의 기능은 둘인데 설계도는 배포기만 담고 있었다.
  구조는 **설계 §13**(신설)이 갖고, **이유**는 저장소 `profiles/README.md` 가 이미 정본이므로
  설계 문서에 옮겨 적지 않고 **링크만** 걸었다 — 그것이 8번째 중복이 될 뻔했다.

- **2026-07-30 (5차)** — 적용 체계를 **v7.16** 으로 올렸다(v7.15 필드 규격·F3 · v7.16 §4.9 «설계 변경»).
  같은 날 **저장소 루트 `README.md` 에 `## Overview` 절을 세웠다** —
  §3.11.2 「담는 것」 1번이 Overview 인데 **한 줄 정의만 있었다.**
  **1차 시도는 내용만 넣고 «Overview» 라는 이름을 안 붙였다** — 5개 절이 나란히 놓여
  **어디까지가 개요인지 경계가 없었고** GitHub outline 에서 찾을 수도 없었다.
  2차에서 **`## Overview` 를 상위 절로 두고 요약 문단 + 「한눈에」 표를 넣고**
  5개를 `###` 하위로 내렸다. 도입부의 중복 2문장은 「한눈에」 표로 흡수했다.
  함께 디렉터리 구조를 **표로 전환**해 링크를 부여했다 — 링크 **15 → 33개**.

- **2026-07-30 (4차)** — 적용 체계를 **v7.14** 로 올렸다(§1.1 조건 2 완화 — 설계 문서를 나누는 순서 신설).
  이 프로젝트에 대한 영향은 **`System_Design/typed_manifest_design.md`(605행)의 분해 판단**이다 —
  예정 11번을 할 때 **성격 분해를 먼저** 하고, 그 뒤에도 크면 층 분리를 판단한다.

- **2026-07-30 (3차)** — 🟢 **`Guide/` 신설로 루트 예외가 3건 → 2건이 됐다**(`guide_extraction`).
  §2 정본 표에서 **설치·동기화 절차의 정본을 `Guide/` 로** 옮기고 **경계(`SyRS §3`)** 행을 추가했다.
  §1「무엇을 찾으시나요」·§4 폴더 배치에도 `Guide/` 를 넣었다.
  **`HANDOVER.md`(저장소 루트)가 삭제됐다** — 내용은 루트 `README`·`Guide/`·`SyRS`·`CLAUDE.md §1` 로 분산됐다.

- **2026-07-30 (2차)** — 적용 체계를 **v7.13** 으로 올렸다.
  §3 의 **`Guide/` 예외 근거를 취소선으로 정정**했다 — *"옮기면 두 벌이 된다"* 는 판단이 **반증됐다.**
  옮기지 **않아서** 두 벌이 됐고 실측 중복이 4건이다.
  체계 §1.1 이 도구형에 `Guide/` 를 채택 목록에 넣었고, 다른 3개 프로젝트에는 **이미 있다** —
  즉 이것은 **예외가 아니라 미이행**이었다.
  **§2 정본 표의 «설치·동기화 절차 → 저장소 루트 `README.md`» 는 아직 고치지 않았다** —
  `Guide/` 가 실재하기 전에 링크를 옮기면 깨진다. `guide_extraction` 작업에서 함께 바꾼다.

- **2026-07-30** — 적용 체계를 **v7.12** 로 올리고, 루트 예외를 **2건 → 3건**으로 늘렸다.
  체계 §3 의 작성예시 16개(441행)가 **`documentation_templates.md`** 로 분리되어 루트에 파일이 하나 늘었다.
  `Guide/` 가 아니라 루트에 둔 이유는 **규칙서와 같은 층에 있어야 짝임이 위치로 드러나기** 때문이다.
  경위: [Works/doc_system_refactor/](Works/doc_system_refactor/implementation_plan.md)

- **2026-07-29** — 최초 작성. 문서 체계 **v7.9** 마이그레이션으로 `documents/` 를 **도구형 부분 적용**으로 재작성하며 신설했다.
  이전에는 진입점이 없어 **어디에 무엇이 있는지 알려면 폴더를 뒤져야 했다.**
  경위: [Works/doc_system_migration/](Works/doc_system_migration/implementation_plan.md)

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 도구형 | 개발자 자신이 쓰는 도구·규약 프로젝트. 시장 요구(MRS)가 없다 |
| SyRS | 시스템이 **무엇을 만족해야 하나**. 상위는 `OCD` 다(2026-08-09~) |
| OCD | 누가 · 어떤 시나리오로 쓰나 · 시스템 경계. **도구형에서는 사슬의 꼭대기** |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| 수명주기 | 갱신(고쳐도 됨) · 누적(새 항목만) · 박제(못 고침) |
| 추적성 사슬 | 요구 → 설계 → 구현이 **상향 링크**로 이어진 연결 |
| MoC | Map of Content — 문서 지도. 이 문서의 `type` |
