# 문서 관리 체계 (Documentation System) — v6 · **아카이브**

> [!WARNING]
> ## 이 문서는 현행 규칙서가 아니다
>
> **현행 정본은 [`documentation_system.md`](documentation_system.md)** 다 (2026-07-28 확정).
> 이 파일은 **rev.1~6 의 결정 과정 기록**으로만 남긴다 — *"왜 그렇게 정했나"*, 특히
> **rev.5 의 결론이 rev.6 에서 뒤집힌 경위**(§1.2·§8.3 #13)를 보려면 여기를 본다.
>
> **규칙을 따를 때는 이 문서를 근거로 삼지 마라.** 정본과 어긋나는 곳이 있다.
> 중간 판(rev.2~5)은 삭제했다 — 내용은 아래 변경이력과 git 이력에 있다.

> [!NOTE]
> **작성일**: 2026-07-28 · **작성자**: Claude (Opus 5, 1M context)
> **원 초안**: 사용자 작성 `documents_system.png`

| 항목 | 내용 |
|------|------|
| **목적** | 프로젝트 문서를 **개발 생애주기 축**으로 정리하고, 위치·형식·수명주기·작성 예시를 고정한다 |
| **분류 근간** | V-model(MRS → OCD → SDD → Unit 구현 → Integration Test) + 상시 문서 + 비기능 작업(`Works/`) |
| **적용 범위** | **제품형** 전면 / **Unit형** 부분(§1.3) / **도구형** 부분 — §1.1 |
| **핵심 원칙** | ① 문서 위치 = 생애주기 단계 ② 한 사실은 한 곳(SSOT) ③ **고칠 수 있는 범위를 문서마다 정한다**(§5) ④ **추적성은 링크로 표현한다**(§4.9) |
| **rev.6 변경** | **§1.2 결론 반전** — sub project 문서는 **sub project 아래** · **`Unit형` 신설**(§1.3) · **추적성 링크**(§4.9) · **이동 stub 규칙**(§4.10) · 마이그레이션 **선행 단계에 흡수 추가**(§10.1) |
| **남은 쟁점** | 0건 — 모두 확정 |

---

## 변경이력

- **2026-07-28 (rev.6)** — **저장소 흡수를 확정**하고, 그 결과 rev.5 의 결론 하나를 **뒤집었다**.
  ① `firebase_proj`·`supabase2` 를 `git subtree` 로 `triangle_game` 에 **흡수**하기로 정했다(§1.2).
  ② **§1.2 의 결론이 반대가 되었다** — rev.5 는 *"문서는 `triangle_game` 에 둔다"* 였으나,
  rev.6 은 **"sub project 문서는 sub project 아래에 둔다"** 이다.
  이유는 취향이 아니라 기계적이다 — `git subtree split` 은 **prefix 밖을 가져가지 않고**,
  prefix 안에서 밖으로 옮긴 것은 **삭제로 기록되어 push-back 시 sub repo 에서 지워진다**.
  rev.5 의 배치대로라면 되돌려 보낼 때 sub repo 의 문서 79개가 사라진다.
  ③ **`Unit형` 적용 범위를 신설**했다(§1.3) — 제품형의 하위 Unit 이면서 **별도 저장소로 push-back 되는** 경우.
  rev.5 의 제품형/도구형 둘로는 담기지 않아 `MRS/`·`OCD/` 같은 **빈 폴더**가 생긴다.
  ④ **문서 이동 시 원위치에 stub 을 남기는 규칙**을 넣었다(§4.10). 승격/강등의 비대칭도 함께 규정했다.
  ⑤ **추적성 링크**를 규정했다(§4.9) — 폴더는 *단계*를 표현하지만 *어느 요구를 만족시키는가*는 표현하지 못한다.
  방향은 **상향 단일**이다(하향은 Obsidian backlink 로 얻는다). stub 규칙은 §4.10.

- **2026-07-27 (rev.5.1)** — **wiki 구조 결정 완료**를 반영했다(§9).
  Pass A(프로젝트 노트 131개) **동결** · Pass B(`index`·`_moc`) **유지**로 정하고 조치 7건을 수행했다.
  결정 기록은 `Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md` 에 ADR 로 남겼다.
  아울러 **`firebase_proj` 도 `triangle_game` 제품의 일부**로 판정해 제품형에 포함했다(§1.1·§1.2) —
  `_moc/auth`·`_moc/deploy` 가 스스로 "3자가 한 인증 흐름을 이룬다"고 서술하고 있었다.

- **2026-07-27 (rev.5)** — 남은 쟁점 4건을 확정하고, 그 결과로 드러난 충돌을 함께 정리했다.
  ① **수명주기를 6분류에서 3분류로** 줄였다(§5) — 덮어쓰기·안정은 갱신에 흡수, 자동생성은 작성 주체 속성으로 이동.
  누적은 남겼다(합치면 완료 이력·변경이력이 손상된다).
  ② **`Implementation` 계획서의 "완료 시 박제"를 해제**했다(§3.4) — Feature 는 계속 살아 있으므로 성능 개선 시 같은 문서를 갱신한다.
  이로써 `Works` 계획서와의 **네 번째 구분점**이 생겼다(§3.7.1).
  ③ `SDD_Top`/`SDD_sub` 분리 기준과 `implementation_plan` 과의 경계를 정했다(§3.3.1).
  ④ `supabase2` 문서를 `triangle_game` 아래로 배치했다(§1.2) — 상대경로 링크가 저장소 경계를 넘지 못한다.
  ⑤ 마이그레이션은 **wiki 결정 이후**임을 못박고 절차를 상세화했다(§10).

- **2026-07-27 (rev.4)** — `task` 3층 구조, 작업 규모 3단계, 수치 SSOT 4분류·marker·트리거, 마이그레이션 재분류.
- **2026-07-27 (rev.3)** — 12개 문서 작성 예시, 두 계획서 차이, `task`/`walkthrough` 차이.
- **2026-07-27 (rev.2)** — 미결 8건 확정. `Works/` 신설, 시험 결과 분리, 상대경로 링크, 적용 범위 한정.
- **2026-07-27 (rev.1)** — 초안 최초 구체화. ADR·분석·수명주기 축·frontmatter·추적성 보완.

---

## 0. 표기 규칙

(표시 없음) 초안 · 🔵 rev.1 · 🟢 rev.2 · 🟣 rev.3 · 🟠 rev.4 · **🔴 rev.5**

---

## 1. 왜 생애주기 축인가

| 축 | 나누는 기준 | 이 체계에서의 위치 |
|----|-------------|--------------------|
| **생애주기 축** | 요구 → 개념 → 설계 → 구현 → 검증 | **주축** |
| 작업 축(issue) | 어느 작업의 산물인가 | 보조축 — `Works/` |
| 의도 축(Diátaxis) | 독자가 왜 읽는가 | 상시 문서(`Reference/`·`Guide/`)에만 |

1. **문서 위치에 논쟁이 없다.**
2. **추적성이 생긴다** — 요구 → 설계 → 구현 → 시험을 ID 로 따라갈 수 있다.
3. **표준 용어라 설명이 필요 없다.**

### 1.1 🟢 적용 범위

| 구분 | 정의 | 해당 | 적용 |
|------|------|------|:---:|
| **제품형** | 최종 사용자를 위한 기능을 만들고 요구→설계→구현→검증 사이클이 도는 프로젝트 | `triangle_game`·`md_to_video` | **전면** |
| **Unit형** 🆕 | 제품형의 **하위 Unit** 이면서, 별도 저장소로 **push-back 되는** 것 | `backend`(←`supabase2`) · `hosting`(←`firebase_proj`) | **부분** — §1.3 |
| **도구형** | 개발자 자신이 쓰는 도구·설정·규약 | `ai_agent_skills`·`Dev_Wiki`·`python` | **부분** |

**판별 기준** — *"이 프로젝트의 MRS 에 무엇을 적을 수 있는가?"*
빈 문서가 되거나 억지로 채우게 된다면 도구형이다.
**지킬 수 있는 범위로 좁히는 것이 체계의 일부다.**

**도구형 채택**: `Works/`·`Decisions/`·`Analysis/`·`Reference/`·`Guide/`·상시 문서·**공통 형식 전부**(§4).
**도구형 제외**: `MRS/`·`OCD/`·`System_Design/`·`Implementation/`·`Integration_Test/`.

> **Unit형과 도구형을 혼동하지 말 것.** 도구형은 *"제품이 아니라서"* MRS 가 없고,
> Unit형은 *"제품이 하나뿐이고 그것이 상위에 있어서"* MRS 가 없다.
> 그래서 Unit형은 `Implementation/`·`SDD_sub` 를 **갖고**, 도구형은 갖지 않는다. 상세는 §1.3.

> `Dev_Wiki` 는 **자기 `documents/` 만** 도구형 적용 대상이다.
> `Dev_Wiki/wiki/`(다른 프로젝트의 파생 문서 금고)는 이 체계의 대상이 아니다.

### 1.2 🟢 흡수된 하위 프로젝트 — `backend` · `hosting`

> **rev.6 에서 rev.5 의 결론이 뒤집혔다.** rev.5 는 *"문서는 `triangle_game` 에 둔다"* 였다.
> 아래가 현재 결정이다. rev.5 의 판단 근거였던 "상대경로가 저장소 경계를 못 넘는다"는
> **저장소를 합침으로써** 해소되었고, 대신 **다른 제약**이 배치를 정한다.

**결정 1 — 저장소를 흡수한다.** `firebase_proj`·`supabase2` 를 `git subtree` 로 `triangle_game` 에 들인다.

```text
triangle_game/
├─ documents/          제품 단위 문서
├─ lib/                앱 코드
├─ backend/            ← supabase2      (subtree · push-back 대상)
└─ hosting/            ← firebase_proj  (subtree · push-back 대상)
```

**결정 2 — sub project 문서는 sub project 아래에 둔다.**

```text
backend/
├─ supabase/           코드
└─ documents/          이 Unit 의 문서 (§1.3)
```

#### 왜 이 배치여야 하는가 — 기계적 이유

`git subtree push` 는 내부적으로 `git subtree split --prefix=<dir>` 을 쓴다.
이것은 **`<dir>` 아래만 남겨 그것을 root 로 하는 새 이력**을 만든다. 밖의 것은 결과에 **존재하지 않는다**.

여기서 rev.5 배치의 치명적 성질이 나온다.

| 배치 | push-back 시 sub repo 에서 벌어지는 일 |
|------|------------------------------------------|
| 문서를 `triangle_game/documents/` 로 **옮긴다**(rev.5) | 🔴 git 이 그 이동을 `backend/` 안의 **삭제**로 기록한다 → **문서 79개가 지워진다** |
| 문서를 `backend/documents/` 에 **둔다**(rev.6) | 🟢 코드와 함께 그대로 따라간다 |

즉 rev.5 배치는 "문서를 못 가져가는" 정도가 아니라 **되돌려 보낼 때 sub repo 의 문서를 지운다.**
선택지가 아니라 배제다.

부수적으로, 이 배치는 **코드와 문서가 같은 root 아래 있으므로 한 commit 에 담긴다**(`[27]` 작업 절차의 전제).

#### 경계 규칙 — 무엇을 어디에 두나

**판단 기준: "이 문서가 sub repo 에 혼자 있어도 말이 되는가."**

| 문서 | 위치 |
|------|------|
| `MRS/` · `OCD/` · `System_Design/SDD_Top.md` · `Integration_Test/` | **top** — 제품 단위 |
| `System_Design/sub/SDD_<Unit>.md` · `Implementation/<Feature>/` | **sub** — 그 Unit 의 것 |
| `Works/` · `Decisions/` · `Analysis/` · `Reference/` · `Guide/` | **닫히면 sub, 걸치면 top** |

**🔴 애매하면 top 에 둔다.** 이동의 결과가 비대칭이기 때문이다 — 상세는 §4.5.

#### 감수하는 것

push-back 된 sub repo 에서는 **위로 향하는 링크가 깨진다**(상위 문서가 그 저장소에 없다).
sub repo 의 `README.md` 에 *"이 저장소는 `triangle_game` 제품의 `<Unit>` 이며, 상위 문서(MRS·OCD·SDD_Top)는 제품 저장소에 있다"* 를 명시하고, 상위 참조는 **링크 대신 이름으로** 적는다.
sub repo 는 **작업처가 아니라 버전 보관용 사본(published copy)** 이라는 전제에서 감수할 만하다.

> **운영 규칙**: 흡수 후 **sub repo 에 직접 commit 하지 않는다.** 직접 commit 하면 이력이 갈라져 push-back 이 어긋난다.

**`firebase_proj` 도 같은 관계인 근거** — Dev_Wiki 의 횡단 노트가 스스로 그렇게 서술한다.

> *"Google OAuth 승인에 필요한 동의화면 홈페이지·약관·승인 도메인은 firebase_proj 가 호스팅
> → 클라이언트(triangle_game)·백엔드(supabase2)·도메인(firebase_proj) **3자가 한 인증 흐름을 이룬다**"* — `_moc/auth.md`

> *"광고 인증 체인: triangle_game(앱 SDK) → firebase_proj(`app-ads.txt` 호스팅) → AdMob 크롤러"* — `_moc/deploy.md`

**원칙**: **추적성 사슬은 한 저장소 안에서 닫혀야 한다.**
흡수로 세 저장소가 하나가 되었으므로 이 원칙이 비로소 성립한다 —
`backend/documents/` 와 `documents/` 는 **같은 저장소 안**이라 상대경로 링크가 열린다.

### 1.3 🆕 `Unit형` 프로파일 — 무엇을 채택하고 무엇을 뺄까

v6 의 나무(§2)는 **제품 단위**로 설계되었다. 그대로 Unit 에 적용하면 `backend/documents/MRS/` 같은
**빈 폴더**가 생긴다. 백엔드에는 시장 요구가 없다. §1.1 의 판별 기준이 그대로 적용된다.

| 문서 | Unit 채택 | 근거 |
|------|:---:|------|
| `README.md` | ✅ **필수** | push-back 된 sub repo 의 진입점. 상위 문서 위치를 여기서 안내한다(§1.2) |
| `Task.md` | ❌ | task 는 **3층**으로 정해져 있다(§3.13). Unit 층을 더하면 4층이 된다 |
| `metrics.md` | ❌ | **수치 SSOT** — 둘로 나누면 갈라진다. top 의 생성기가 sub 을 훑는다 |
| `glossary.md` | ❌ | **용어 정본은 하나** — 나누면 같은 말이 두 뜻을 갖는다 |
| `session_handoff.md` | ❌ | 세션은 작업공간 단위 |
| `MRS/` · `OCD/` | ❌ | 제품 단위 |
| `System_Design/SDD_Top.md` | ❌ | 제품 전체 구조 |
| **`System_Design/sub/SDD_<Unit>.md`** | ✅ | 그 Unit 의 내부 설계 — **1개** |
| **`Implementation/<Feature>/`** | ✅ | 그 Unit 의 Feature 들 |
| `Integration_Test/` | ❌ | 제품 단위. Unit 자체 검증은 `Implementation` 또는 `Works` 로 |
| `Works/<issue>/` | ✅ | 범위가 Unit 안에 닫히는 작업 |
| `Decisions/` · `Analysis/` · `Reference/` · `Guide/` | ✅ | 닫히면 sub, 걸치면 top |

> **🔴 제외 이유가 두 종류라는 점이 중요하다.**
> `MRS`·`OCD`·`SDD_Top`·`Integration_Test` 는 **대상이 제품이라서** 없다 — *범위*의 문제다.
> `glossary`·`metrics`·`Task` 는 **하나여야 해서** 없다 — ***SSOT*** 의 문제다.
> 뒤의 것을 앞의 것으로 착각해 sub 에 만들면 **조용히 갈라진다.**

**결과 배치**

```text
backend/
├─ supabase/                                코드
└─ documents/
    ├─ README.md                            [갱신] 진입점 + 상위 문서 안내
    ├─ System_Design/sub/SDD_Backend.md     [갱신] Unit 내부 설계
    ├─ Implementation/<Feature>/
    │   ├─ implementation_plan.md           [갱신]
    │   └─ task.md                          [누적]
    ├─ Works/<issue>/
    └─ Decisions/ · Analysis/ · Reference/ · Guide/
```

> `SDD_Top` 의 Unit 목록에 **Backend·Hosting** 을 앱 Unit 과 나란히 올리고,
> 각 Unit 의 `SDD_sub` **위치를 함께 적는다** — 앱 Unit 은 `documents/System_Design/sub/`,
> 흡수 Unit 은 `<unit>/documents/System_Design/sub/` 로 갈리기 때문이다.
> 이 갈림의 근거는 과거 이력이 아니라 **"이 디렉토리는 통째로 다른 저장소로 나간다"** 는 현행 제약이다.

---

## 2. 문서 지도

```text
documents/
├─ README.md                    [갱신]  문서 Map(진입점)
├─ Task.md                      [누적]  프로젝트 전체 이력·예정
├─ metrics.md                   [갱신]  자주 바뀌는 수치 — 생성기가 작성
├─ glossary.md                  [누적]  용어 정본
├─ session_handoff.md           [갱신]  세션 재개 런북
│
│  ── V-model 5단계 (제품형만) ──────────────
├─ MRS/MRS.md                          ① 시장 요구        [갱신]
├─ OCD/OCD.md                          ② 운용 개념        [갱신]
├─ System_Design/                      ③ 시스템 설계      [갱신]
│   ├─ SDD_Top.md                      전체 구조·Unit 배치·Unit 간 인터페이스
│   └─ sub/SDD_<Unit>.md               Unit 내부 설계                     🔴
├─ Implementation/                     ④ 구현
│   └─ <Unit_Name>/<Feature_Name>/
│       ├─ implementation_plan.md      [갱신] 계획·결정 — Feature 생애 동안  🔴
│       └─ task.md                     [누적] 진척
├─ Integration_Test/                   ⑤ 통합 시험
│   ├─ Integration_Test.md             [갱신] 계획
│   └─ results/YYYY-MM-DD.md           [박제] 회차 결과
│
│  ── 비기능 작업 (모든 프로젝트) ───────────
├─ Works/<issue_name>/
│   ├─ implementation_plan.md          [갱신→박제] issue 종료 시 굳는다     🔴
│   ├─ task.md                         [누적]  규모에 따라 생략
│   └─ walkthrough.md                  [박제]  완료 보고
│
│  ── 성격별 (모든 프로젝트) ───────────────
├─ Decisions/NNNN_<slug>.md     [박제] ADR
├─ Analysis/<topic>.md          [박제] 본문 · 배너만 갱신
├─ Reference/                   [갱신] 참조 자료 (변경 빈도 낮음)
└─ Guide/                       [갱신] 절차서 (변경 빈도 낮음)
```

---

## 3. 각 문서 상세와 작성 예시

> 예시는 **골격**이다. 그대로 복사해 채우면 된다. 내용(오프라인 앱)은 설명용 가상 사례다.

### 3.1 MRS — Market Requirement Specification

| 항목 | 값 |
|------|-----|
| 경로 | `documents/MRS/MRS.md` · 수명주기 **갱신** |

각 요구에 `MRS-NNN` 고유 ID 를 준다. **ID 가 없으면 추적성이 성립하지 않는다.**
요구를 철회할 때도 **항목을 지우지 않는다**(`status: withdrawn`) — 지우면 참조하던 하위 문서의 링크가 끊어진다.

````markdown
---
type: mrs
updated: 2026-07-27
status: reviewed
---

# MRS — 시장 요구 명세

## 갱신 내용
- **2026-07-27** MRS-003 우선순위 상향(권장→필수). 근거: 2026-07-20 인터뷰

## 1. 요구 목록

### MRS-003 · 오프라인 동작
| 항목 | 내용 |
|------|------|
| 요구 | 네트워크 없이 핵심 기능(조회·작성)이 동작해야 한다 |
| 출처 | 2026-07-20 인터뷰 — 지하철 사용 비중 40% |
| 우선순위 | 필수 |
| 상태 | active |
| 검증 방법 | 기내 모드에서 시나리오 S-01 수행 |

### MRS-005 · 다국어 ~~(철회)~~
| 항목 | 내용 |
|------|------|
| 상태 | **withdrawn** (2026-07-25) |
| 철회 사유 | 1차 출시가 국내 한정. 2차에서 재검토 |
````

### 3.2 OCD — Operation Concept Description

**권장 구성**: 사용자 역할 · 운용 시나리오 · **시스템 경계**(무엇이 시스템 **밖**인가) · 전제와 제약.

````markdown
---
type: ocd
updated: 2026-07-27
status: draft
implements: [MRS-001, MRS-003]
---

# OCD — 운용 개념

## 1. 사용자 역할
| 역할 | 설명 | 주 사용 시간 |
|------|------|-------------|
| 일반 사용자 | 콘텐츠 조회·작성 | 출퇴근 시간대 |

## 2. 운용 시나리오

### S-01 · 지하철에서 작성 (→ MRS-003)
1. 네트워크 없는 지하철에서 앱을 연다
2. 로컬에 저장된 목록이 즉시 보인다
3. 새 항목을 작성하면 **로컬 저장 + "동기화 대기" 표시**
4. 네트워크 복구 시 자동 반영

**전제**: 이전에 한 번 이상 온라인으로 앱을 연 적이 있다.
**실패 시**: 동기화 실패는 배지로만 알리고 작성 내용은 잃지 않는다.

## 3. 시스템 경계
| 안 | 밖 |
|----|-----|
| 로컬 저장·동기화 큐 | 인증 서버(외부 SaaS) |
````

### 3.3 SDD — System Design Description

| 항목 | 값 |
|------|-----|
| 경로 | `documents/System_Design/SDD_Top.md` (+ `sub/SDD_<Unit>.md`) · 수명주기 **갱신** |

**결정 이유는 여기 쓰지 않는다.** SDD 는 갱신형, 결정은 박제다.
설계가 바뀌어 본문을 덮어쓰면 옛 결정 이유가 **함께 지워진다** → `Decisions/` 에 두고 **링크만** 건다.

#### 3.3.1 🔴 `SDD_Top` / `SDD_sub` 분리

Unit 이 늘면 한 파일에 다 담을 수 없다. 두 층으로 나눈다.

```text
System_Design/
├─ SDD_Top.md              전체 구조 · Unit 목록 · **Unit 간** 인터페이스
└─ sub/
    ├─ SDD_Sync.md         Unit "Sync" 내부 설계
    └─ SDD_Storage.md      Unit "Storage" 내부 설계
```

**분리 기준** — 개수보다 분량이 실용적이다.

> `SDD_Top.md` 가 한 화면에 안 들어오거나,
> **한 Unit 의 설계가 다른 Unit 을 읽는 데 방해가 되면** 분리한다.

**`SDD_sub` 과 `implementation_plan` 의 경계** — 가장 헷갈리는 지점이다.

| | `SDD_sub` | `implementation_plan` |
|---|---|---|
| 답하는 것 | 이 Unit 이 **무엇으로 이루어져 있나** | 이 Feature 를 **어떤 순서로 만드나** |
| 담는 것 | 모듈 구조 · 인터페이스 · 데이터 모델 | 작업 목록 · 구현 중 결정 · 검증 방법 |
| 한 줄 | **구조** | **순서와 판단** |

**추적성 사슬이 한 단계 늘어난다.**

```text
MRS-003 → OCD S-01 → SDD_Top(Unit 배치) → SDD_Sync(내부 구조) → implementation_plan → task → 시험 결과
```

````markdown
---
type: sdd
updated: 2026-07-27
status: reviewed
implements: [MRS-001, MRS-003]
source: [lib/core/]
---

# SDD_Top — 시스템 설계 (전체)

## 1. 전체 구조
```text
[UI] ─ [App Service] ─┬─ [Storage Unit]  → sub/SDD_Storage.md
                      └─ [Sync Unit]     → sub/SDD_Sync.md
```

## 2. Unit 목록
| Unit | 책임 | 하지 않는 것 | 상세 |
|------|------|-------------|------|
| Storage | 로컬 영속화·조회 | 네트워크 접근 | [SDD_Storage](sub/SDD_Storage.md) |
| Sync | 대기열 관리·재시도 | 충돌 해소 판단 | [SDD_Sync](sub/SDD_Sync.md) |

## 3. Unit 간 인터페이스
```dart
abstract class LocalStore {          // Storage 가 제공, Sync 가 사용
  Future<void> upsert(Item item);    // 멱등
}
```
| 계약 | 내용 |
|------|------|
| `upsert` 멱등성 | 같은 id 로 여러 번 호출해도 결과가 같다 |

## 4. 주요 결정
| 항목 | 결정 | 근거 |
|------|------|------|
| 저장 계층 | 로컬 SQLite | [ADR-0007](../Decisions/0007_local_sqlite.md) |
````

### 3.4 🔴 Unit Implementation — 계획 (박제 해제)

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Implementation/<Unit_Name>/<Feature_Name>/implementation_plan.md` |
| 수명주기 | **갱신 — Feature 가 살아 있는 동안** |

**rev.4 의 "완료 시 박제"를 해제한다.**

성능 개선·리팩토링처럼 **같은 Feature 를 다시 손보는 일**이 반복된다.
그때마다 `Works/` 에 새 폴더를 만들면 **"이 기능은 지금 어떻게 동작하나"의 답이 두 곳으로 갈라진다** —
그것이 곧 드리프트다.

→ **같은 문서를 갱신하고, 무엇이 언제 왜 바뀌었는지는 변경이력이 담는다.**

> `Works/` 계획서는 반대로 **박제**다. issue 는 종료되면 다시 열리지 않기 때문이다(§3.7.1).

**개선 범위에 따라 건드릴 문서가 다르다**

| 개선 범위 | 문서 |
|-----------|------|
| 모듈 **내부** 최적화 | `implementation_plan.md` 갱신만 |
| **모듈 경계·인터페이스** 변경 | + `SDD` 갱신 + **ADR 신설**(왜 바꿨나) |
| 새 요구에서 출발 | + `MRS` 항목 추가 |

````markdown
---
type: plan
updated: 2026-07-27
status: reviewed
implements: [MRS-003]
source: [lib/core/sync/retry_policy.dart]
---

# Sync Queue · 재시도 정책 — 구현 계획

## 갱신 내용
- **2026-07-27** 백오프 상한 30분 → 10분. 사유: 복구 후 반영이 늦다는 피드백
- **2026-07-20** 재시도 상한을 5회 → 무제한(지수 백오프)으로 변경

## 1. 세부기능 구현 계획
| # | 작업 | 산출물 |
|---|------|--------|
| 1 | 대기열 스키마 정의 | `sync_queue` 테이블 |
| 2 | 지수 백오프 재시도 | `RetryPolicy` |

## 2. 구현 중 결정사항
| 결정 | 사유 | 범위 |
|------|------|------|
| 재시도 상한 없음(백오프 최대 10분) | 상한을 두면 오래 오프라인이던 사용자의 데이터가 유실된다 | 이 기능 안에서만 |

> **다른 모듈에 영향을 주는 결정이면 여기 쓰지 않고 ADR 로 올린다**(→ §3.9).

## 3. 검증 방법
| # | 항목 | 통과 기준 |
|---|------|-----------|
| 1 | FIFO 순서 유지 | 100건 투입 시 순서 동일 |
````

### 3.5 Unit Implementation — 진척 (`task.md`)

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Implementation/<Unit_Name>/<Feature_Name>/task.md` · 수명주기 **누적** |

**계획서와 분리하는 이유**: 계획서는 "지금 이 기능이 어떻게 설계돼 있나"를 담고,
진척은 "언제 무엇을 했나"를 쌓는다. 갱신과 누적이라 **한 파일에 두면 한쪽이 손상된다**(§5).

````markdown
---
type: log
updated: 2026-07-27
status: draft
status_impl: in_progress      # not_started | in_progress | done_verified
implements: [MRS-003]
---

# 진척 — Sync Queue · 재시도 정책

| 항목 | 내용 |
|------|------|
| **현재 상태** | 2/3 완료 |
| **다음 작업** | 네트워크 복구 감지 |
| **차단 요소** | 없음 |

## 진척
| # | 작업 | 상태 | 비고 |
|---|------|:---:|------|
| 1 | 대기열 스키마 | ✅ 검증포함 완료 | 단위 테스트 4건 |
| 2 | 지수 백오프 | ✅ 검증포함 완료 | 백오프 상한 10분 |
| 3 | 복구 감지 | ⬜ 미진행 | |

## 시험 결과
| 시험 | 결과 | 비고 |
|------|:---:|------|
| FIFO 순서 유지 | ✅ | 100건 |
````

> `status_impl` 이 frontmatter 에 있어야 **프로젝트 `Task.md` 가 자동 집계**할 수 있다(§3.13).

### 3.6 Integration Test — 계획과 결과 분리

| 항목 | 값 |
|------|-----|
| 계획 | `documents/Integration_Test/Integration_Test.md` — **갱신** |
| 결과 | `documents/Integration_Test/results/YYYY-MM-DD.md` — **박제** |

````markdown
---
type: test
updated: 2026-07-27
status: reviewed
verifies: [MRS-001, MRS-003]
---

# Integration Test 계획

## 1. 시험 항목
| ID | 검증 대상 | 요구 | 방법 | 합격 기준 |
|----|-----------|------|------|-----------|
| IT-01 | 콜드 스타트 | MRS-001 | 10회 측정 | 중앙값 ≤ 3.0s |
| IT-03 | 복구 후 동기화 | MRS-003 | 오프라인 20건 → 온라인 | 20건 모두 반영 |

## 2. 최근 결과
| 회차 | 판정 | 링크 |
|------|:---:|------|
| 2026-07-27 | ⚠️ partial | [결과](results/2026-07-27.md) |

> 결과 본문은 여기 옮겨 적지 않는다 — 두 벌이 되면 반드시 어긋난다.
````

````markdown
---
type: test_result
updated: 2026-07-27
status: reviewed
verifies: [MRS-001, MRS-003]
verdict: partial              # pass | fail | partial
---

# Integration Test 결과 — 2026-07-27

## 환경
| 항목 | 값 |
|------|-----|
| 빌드 | v0.8.2 (commit a1b2c3d) |
| 단말 | Pixel 7 / Android 14 |

## 결과
| ID | 판정 | 실측 | 비고 |
|----|:---:|------|------|
| IT-01 | ✅ | 중앙값 2.4s | |
| IT-03 | ❌ | 20건 중 18건 | 중복 id 2건 서버 거부 |

## 실패 분석 — IT-03
대기열 flush 중 재시도로 **같은 항목이 두 번 전송**되었다.
→ 후속: [Sync Queue 계획](../../Implementation/Sync/RetryPolicy/implementation_plan.md) 에 멱등 키 추가

> 이 문서는 **박제**다. 후속 조치로 해결되어도 이 결과는 고치지 않는다.
````

### 3.7 Works — 비기능 작업

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Works/<issue_name>/` · 적용 **모든 프로젝트** |

V-model 5단계는 **제품 기능**을 만드는 흐름이다. 그런데 실제 작업의 상당 부분은 기능이 아니다 —
문서 체계 정비, 배포기 개선, 리팩토링, 도구 도입, 조사.
이것을 `Implementation/<Unit>/<Feature>/` 에 넣으면 **존재하지 않는 Unit 을 지어내야 한다.**

**판별 기준** — *"이 작업의 산출물이 제품 기능인가, 개발 환경·도구·문서인가?"*

#### 3.7.1 두 계획서의 차이 (🔴 네 번째 항목 추가)

| | `Implementation/<Unit>/<Feature>/` | `Works/<issue>/` |
|---|---|---|
| **상위 문서** | **SDD 가 구조를 이미 정해 놓음** | **없음** |
| 계획서가 답하는 것 | "정해진 모듈을 **어떻게 코딩할까**" | "이 문제를 **왜 풀고** 어떻게 풀까" |
| 추적성 | `implements: [MRS-NNN]` **필수** | 없음 |
| 검증 | `Integration_Test` 가 **별도로** | **자체 검증** — walkthrough 에 기록 |
| 🔴 **완료 후** | **계속 갱신** — Feature 는 계속 산다 | **박제** — issue 는 종료된다 |
| 성격 | 설계의 **하위 실행** | **자기완결** — 미니 SDD + 계획 |

> **대상이 계속 사는가(Feature) / 종료되는가(issue)** — 이것이 수명주기를 가른다.

#### 3.7.2 `task.md` 와 `walkthrough.md` 의 차이

| | `task.md` | `walkthrough.md` |
|---|---|---|
| 언제 쓰나 | **작업 중** 계속 | **작업 후** 한 번 |
| 언제 읽히나 | **작업 중에만** | **작업 후에만** |
| 독자 | 나 자신(다음 세션의 나) | 남, 또는 미래의 나 |
| 답하는 질문 | **"지금 어디쯤인가"** | **"이게 무엇이었나"** |
| 수명주기 | 누적 | 박제 |

**한 문장 규칙**

> `task.md` 는 **완료 후 아무도 안 읽는다**고 가정하고 쓴다.
> `walkthrough.md` 는 **완료 후에만 읽힌다**고 가정하고 쓴다.

| 내용 | `task.md` | `walkthrough.md` |
|------|:---:|:---:|
| 완료 체크박스·진척률 · 다음 할 일 · 차단 요소 | ✅ | ❌ |
| **왜 그렇게 했나 · 문제의 원인·교훈** | ❌ 한 줄 + 링크 | ✅ |
| 검증 결과 | ✅ 통과/실패만 | ✅ 의미 해석까지 |

> ⚠️ **실제 위반 사례 (2026-07-27, 이 저장소)**
> `workspace_profile_portability` 작업에서 양쪽에 "결함 4건" 표를 넣었다. 한쪽만 고치면 어긋난다.
> **올바른 형태**: `task.md` 에는 `결함 4건 발견·수정 완료 → [walkthrough §4](walkthrough.md)` 한 줄.

#### 3.7.3 작업 규모 3단계

**실측 근거** — 이 저장소 issue 폴더 8개 중 3종을 갖춘 것은 **2개(25%)** 뿐이었다.
지키지 못한 게 아니라 **애초에 3종이 맞지 않는 작업**이 절반이었다.

`[27]` 이 요구하는 것은 **①앞 문서화**와 **③뒤 문서화** 둘뿐이다. `task.md` 는 `[27]` 에 없다.

| 규모 | 판단 기준 | 문서 |
|------|-----------|------|
| **소** | 한 세션에 끝나고 **설계 판단이 없음** | **폴더 없음** — 프로젝트 `Task.md` 에 항목 1건 |
| **중** | 한 세션이지만 **설계 판단이 있음** | `implementation_plan.md` **하나** — 완료 시 **「결과」 절을 덧붙임** |
| **대** | **여러 세션**에 걸침 | 3종 모두 |
| (조사만) | 코드 변경 없이 알아본 것 | **`Analysis/<topic>.md` 하나** |

#### 3.7.4 `Works/implementation_plan.md` 예시

````markdown
---
type: plan
updated: 2026-07-27
status: draft
---

# 배포 스크립트 멱등성 확보 — 계획

## 1. 배경·목적          ← Implementation 계획서에는 없는 절
배포 스크립트를 두 번 돌리면 백업이 매번 쌓이고 설정이 재작성되어,
"이번 실행이 무언가를 바꿨는지"를 알 수 없다.
같은 입력이면 같은 결과가 나오도록(멱등) 만든다.

## 2. 범위
| 포함 | 제외 |
|------|------|
| 설정 병합·파일 배치·MCP 등록 | 스킬 배포 — 이미 멱등 |

## 3. 설계 판단          ← Works 계획서가 SDD 역할을 겸하는 부분
| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 비교는 파싱 후 재직렬화로 | 텍스트 그대로 비교 | 들여쓰기·키 순서 차이로 매번 '변경됨'이 된다 |
| 텍스트는 `WriteAllText` | `Set-Content` | 후자는 끝에 개행을 자동 추가해 멱등이 깨진다 |

## 4. 영향 범위 (연관 코드)
| 대상 | 영향 | 조치 |
|------|------|------|
| `manifest.yaml` | 규칙 1건 추가 | 파서 호환 확인 |

## 5. 검증 계획
| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | 기존 동작 무영향 | DryRun 출력 전후 동일 |
| V2 | 멱등 | 2회 연속 실행 시 2회차 변경 0건 |

## 6. 되돌리기
전량 신설이므로 파일 삭제로 원복.
````

#### 3.7.5 `Works/task.md` 예시

````markdown
---
type: log
updated: 2026-07-27
status: draft
---

# 진척 — 배포 스크립트 멱등성 확보

| 항목 | 내용 |
|------|------|
| **현재 단계** | Phase 2 완료 → Phase 3 대기 |
| **다음 작업** | 문서 갱신 |
| **차단 요소** | 없음 |

## Phase 1 — 구현 ✅ (2026-07-27)
- [x] 기준선 캡처 (변경 **전에** 잡아야 비교가 성립)
- [x] V1·V2 검증 통과

## Phase 2 — 결함 수정 ✅ (2026-07-27)
- [x] 결함 4건 발견·수정 → **원인과 교훈은 [walkthrough §4](walkthrough.md)**

## Phase 3 — 문서화 ⬜
- [ ] README 갱신
````

> 위 예시에서 **결함 4건의 내용이 없다**는 점이 핵심이다. 여기는 "했다/안 했다"만 적는다.

#### 3.7.6 `Works/walkthrough.md` 예시

````markdown
---
type: plan
updated: 2026-07-27
status: reviewed
---

# 결과 보고 — 배포 스크립트 멱등성 확보

| 항목 | 내용 |
|------|------|
| 무엇을 했나 | 여러 번 돌려도 결과가 같도록 만들었다 |
| 결과 | 2회차 실행 시 변경 0건. 기존 동작 무영향(실증) |

## 1. 문제
## 2. 무엇을 만들었나
## 3. 설계 판단
## 4. 검증이 잡아낸 결함 4건        ← 원인·교훈은 여기에만
| # | 증상 | 원인 | 교훈 |
|---|------|------|------|
| 1 | YAML 파싱 실패 | 치환을 파싱 **전에** 해서 경로가 문법으로 해석됨 | 값을 텍스트 단계에서 끼워 넣으면 문법이 된다 |
| 2 | 변수가 리터럴로 남음 | 선언에 간접층을 두었으나 **읽는 주체가 없었음** | 오류 없이 조용히 통과했다 |
| 3 | 매번 "변경됨" | `Set-Content` 가 끝에 개행 자동 추가 | 텍스트는 바이트 그대로 쓴다 |
| 4 | merge-block 이 매번 갱신 | 정규식 `\s*` 가 개행까지 삼킴 | `[ \t]*` 로 좁힌다 |

## 5. 남은 것
````

### 3.8 Reference / Guide

| 폴더 | 내용 | 수명주기 |
|------|------|----------|
| `Reference/` | 참조할 규격·외부 명세 | **갱신**(빈도 낮음) |
| `Guide/` | Install 절차서·workflow 절차서 | **갱신**(빈도 낮음) |

````markdown
---
type: guide
updated: 2026-07-27
status: reviewed
source: [install/setup.ps1]
---
# 설치 절차
## 사전 준비 (확인 명령 포함)
## 설치
## 검증 — 무엇이 보이면 성공인가
## 문제 해결 — 증상 → 원인 → 조치
````

> **`Guide` 에는 "왜"를 쓰지 않는다.** 절차만 쓴다. 이유는 `Decisions/` 또는 `Analysis/` 로.

### 3.9 Decisions (ADR)

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Decisions/NNNN_<slug>.md` · 수명주기 **박제** |
| 번호 | 4자리 일련번호. **재사용하지 않는다** |

**번복할 때도 옛 ADR 을 고치지 않는다.** 새 ADR 을 쓰고 옛 것에 `status: superseded` 한 줄만 붙인다.

````markdown
---
type: decision
id: ADR-0007
updated: 2026-07-27
status: accepted            # proposed | accepted | superseded
supersedes: []
relates: [MRS-003]
---

# ADR-0007 · 저장 계층으로 로컬 SQLite 채택

## 맥락
MRS-003(오프라인 동작)을 만족하려면 로컬 영속화가 필요하다.

## 결정
**로컬 저장소로 SQLite 를 쓴다.**

## 근거
- 인덱스 기반 조회로 목록 지연을 50ms 이하로 유지할 수 있다.
- 상세 비교: [저장소 비교 분석](../Analysis/local_storage_comparison.md)

## 버린 대안
| 대안 | 버린 이유 |
|------|-----------|
| 파일(JSON) | 항목이 늘면 전체를 읽어야 해 조회가 선형으로 느려진다 |
| Key-Value | 조건 조회·정렬을 앱이 직접 구현해야 한다 |

## 결과
- `LocalStore` 를 SQLite 구현으로 채운다.
- 마이그레이션 관리가 필요해진다 → 후속 [ADR-0008](0008_migration_policy.md)
````

> **`## 버린 대안` 을 반드시 적는다.** 없으면 나중에 "왜 X 를 안 썼나"를 처음부터 다시 검토하게 된다.

### 3.10 Analysis

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Analysis/<topic>.md` · 수명주기 **본문 박제 + 배너만 갱신** |

**ADR 과의 차이**: 분석은 *"무엇을 알아냈나"*, 결정은 *"무엇을 택했나"* 다.

````markdown
---
type: analysis
updated: 2026-07-27
status: reviewed
---

> ⚠️ 이 문서는 **2026-07-05 시점 분석**이다. 현재 설계는 [SDD_Top](../System_Design/SDD_Top.md) 참조.

# 로컬 저장소 비교 분석 (2026-07-05 스냅샷)

## 조사 질문
오프라인 요구(MRS-003)를 만족할 로컬 저장 방식은 무엇인가.

## 방법
1,000건 · 10,000건 데이터셋으로 조회·쓰기 지연 측정(각 20회, 중앙값).

## 결과 (2026-07-05 측정)
| 방식 | 1천건 조회 | 1만건 조회 | 쓰기 |
|------|-----------|-----------|------|
| SQLite (인덱스) | 8ms | 12ms | 3ms |
| JSON 파일 | 15ms | **140ms** | 22ms |

## 해석
JSON 은 1만건에서 **선형으로 악화**된다.

## 한계
- 단말 1종(Pixel 7)에서만 측정했다.

> 이 문서의 **수치는 2026-07-05 의 사실**이다. 이후 갱신하지 않는다([21]).
````

### 3.11 상시 문서

````markdown
---
type: reference
updated: 2026-07-27
status: reviewed
---
# 용어집 (누적 — 항목을 지우지 않는다)
| 용어 | 쉬운 설명 | 처음 등장 |
|------|-----------|-----------|
| 콜드 스타트 | 앱이 메모리에 없는 상태에서 처음 실행되는 것 | [MRS-001](MRS/MRS.md) |
````

````markdown
---
type: runbook
updated: 2026-07-27
status: reviewed
---
# 세션 재개 런북 (갱신 — 과거 상태는 남기지 않는다)
## 지금 상태 (2026-07-27)
- 진행 중: Sync Queue 재시도 정책 (2/3 완료)
- 차단: 없음
## 재개 절차
1. `git pull` → 2. `flutter pub get`
3. 이어서 볼 문서: [진척](Implementation/Sync/RetryPolicy/task.md)
````

````markdown
---
type: moc
updated: 2026-07-27
status: reviewed
---
# 문서 지도

## 무엇을 찾으시나요
| 알고 싶은 것 | 볼 곳 |
|-------------|-------|
| 무엇을 만들려는가 | [MRS](MRS/MRS.md) |
| 어떤 구조인가 | [SDD_Top](System_Design/SDD_Top.md) |
| **왜 그렇게 정했나** | [Decisions/](Decisions/) |
| 지금 어디까지 왔나 | [Task.md](Task.md) |
| 자주 바뀌는 수치 | [metrics.md](metrics.md) |

## 정본(SSOT) 표
| 정보 | 정본 |
|------|------|
| 요구 목록 | `MRS/MRS.md` |
| 현재 설계 | `System_Design/SDD_Top.md` (+ `sub/`) |
| 완료 이력 | `Task.md` |
| 기능별 진행 상태 | 각 `Implementation/**/task.md` frontmatter |
| 자주 바뀌는 수치 | `metrics.md`(생성기가 작성) |
````

### 3.12 Task.md — 프로젝트 전체

| 항목 | 값 |
|------|-----|
| 경로 | `documents/Task.md` · 수명주기 **누적** |

````markdown
---
type: log
updated: 2026-07-27
status: reviewed
---

# Task — 진행/완료 현황

## 1. 현재 진행 중
> 각 `task.md` 의 `status_impl` 을 모아 만든다. 손으로 옮겨 적지 않는다.

| Unit / Feature | 상태 | 링크 |
|----------------|:---:|------|
| Sync / RetryPolicy | in_progress (2/3) | [진척](Implementation/Sync/RetryPolicy/task.md) |

## 2. 완료 항목
- **2026-07-27** 배포 스크립트 멱등성 확보 → [walkthrough](Works/idempotent_deploy/walkthrough.md)
- **2026-07-20** Sync Queue 대기열 스키마 → [계획](Implementation/Sync/RetryPolicy/implementation_plan.md)

## 3. 예정 항목
| 우선순위 | 항목 | 비고 |
|:---:|------|------|
| 1 | IT-03 멱등 키 추가 | [시험 결과](Integration_Test/results/2026-07-27.md) 후속 |
````

### 3.13 `task` 문서의 3층 구조

```text
documents/Task.md                              "프로젝트가 어디까지 왔나"
   ▲  기능 단위 · 시간순 이력 + 예정 · 한 줄 + 링크
   │  ← 완료 시 한 줄만 / 현재 현황은 status_impl 집계
<Feature>/task.md  또는  Works/<issue>/task.md  "이것이 어디까지 됐나"
   ▲  세부 단계 체크리스트 · 차단 요소 · 다음 단계
implementation_plan.md                         "어떻게 만들까 / 지금 어떤 설계인가"
```

**두 `task` 는 다른 질문에 답한다.** 갱신 주기가 10배쯤 다르다.

| 내용 | 하위 `task.md` | 프로젝트 `Task.md` |
|------|:---:|:---:|
| 세부 단계 체크박스 | ✅ | ❌ |
| 차단 요소 | ✅ 원인·해결책까지 | ✅ **있다/없다만** |
| 완료 | ✅ 마지막 줄 | ✅ **한 줄 + 링크** |
| 다음 우선순위·마일스톤 | ❌ | ✅ |

**정본 방향이 항목마다 다르다**

| 정보 | 정본 | 파생 |
|------|------|------|
| 기능별 **진행 상태** | 하위 `task.md` 의 `status_impl` | 프로젝트 `Task.md` 현황 표 |
| **완료 이력** | 프로젝트 `Task.md` | — |

기능이 끝나면 그 폴더는 더 이상 갱신되지 않으므로, **시간순 이력의 정본은 프로젝트 쪽**이어야 한다.

---

## 4. 공통 형식

### 4.1 문서 구조

```text
Part 1. frontmatter
Part 2. 갱신 내용 (변경이력)   ← 어느 문서든 이 구역은 '누적'이다
Part 3~. 본문
(말미) 용어 요약표             작업 원칙 [17]
```

### 4.2 frontmatter 규격

| 필드 | 뜻 | 값 |
|------|-----|-----|
| `type` | 문서 종류 | `mrs`·`ocd`·`sdd`·`plan`·`test`·`test_result`·`decision`·`analysis`·`reference`·`guide`·`log`·`runbook`·`moc` |
| `updated` | 최종 갱신일 — **절대 날짜** | `2026-07-27` |
| `status` | 상태 | `draft` \| `reviewed` \| `stale` |
| `source` | 근거 파일 — **신선도 추적용** | `[lib/core/storage/]` |
| `id` | 요구·ADR 식별자 | `MRS-003` · `ADR-0007` |
| `implements` | 설계·구현 → 요구 | `[MRS-003]` |
| `verifies` | 시험 → 요구 | `[MRS-001, MRS-003]` |
| `status_impl` | 구현 진척 | `not_started` \| `in_progress` \| `done_verified` |
| `verdict` | 시험 결과 | `pass` \| `fail` \| `partial` |
| `supersedes` | ADR 대체 관계 | `[ADR-0003]` |
| `generated_by` | **생성기가 쓰는 문서**임을 표시 | `scripts/update_metrics.py` |

> **`source:` 가 가장 중요하다.** 없으면 "근거는 바뀌었는데 문서는 그대로"를 **기계가 감지할 수 없다.**

### 4.3 SSOT — 한 사실은 한 곳

같은 정보가 여러 곳에 필요하면 **한 곳을 정본으로 정하고 나머지는 링크**한다.
링크는 **표준 마크다운 상대경로**를 쓴다(GitHub·IDE·Obsidian 어디서나 열린다).
정본 표는 각 프로젝트 `README.md` 에 둔다.

> **정당한 중복은 허용한다** — 용어 요약표, 관점이 다른 같은 다이어그램, 한 줄 요약과 포인터.

> 링크의 **두 가지 추가 규칙**은 뒤에 있다 — **추적성 링크 §4.9** · **문서 이동 시 stub §4.10**.

### 4.4 신선도(staleness) 추적

```powershell
python scripts/check_doc_staleness.py            # STALE 목록(있으면 exit 1)
python scripts/check_doc_staleness.py --update   # 문서를 실제로 고친 뒤 기준선 재기록
```

> ⚠️ **문서를 안 고치고 `--update` 만 돌리면 "거짓 신선"이 된다.**

### 4.5 수치는 손으로 적지 않는다

#### 4.5.1 네 종류로 나눈다

| 종류 | 예 | 어디에 |
|------|-----|--------|
| **규모 수치** | 테스트 수 · 코드 줄 수 | **`metrics.md`**(생성기가 작성) |
| **진척 수치** | 5개 중 3개 완료 | **`task.md` frontmatter 집계**(§3.13) |
| **성능 측정치** | 콜드 스타트 2.4s | **시험 결과 문서(박제)** |
| **위치 참조·과거 기록** | `api.py:768` · "당시 316→331" | **본문 그대로** |

**판별 두 질문** — ① 기계가 셀 수 있는가? ② "지금 몇 개"만 의미 있는가?
둘 다 예 → `metrics.md`. 하나라도 아니오 → 다른 곳.

#### 4.5.2 참조 방식 — 링크 기본, 핵심 문서만 marker

마크다운에는 **transclusion(값 끼워넣기)이 없다.** 링크만 걸면 독자가 클릭해야 숫자를 본다.
숫자를 봐야 의미가 통하는 소수의 문서(README·분석 요약)에는 **marker 삽입**을 쓴다.

```markdown
<!-- metrics:tests:begin -->
회귀 테스트 **839 통과 / 14 건너뜀** (2026-07-19 측정)
<!-- metrics:tests:end -->
```

| 방식 | 가독성 | 어긋날 위험 | 적용 |
|------|:---:|:---:|------|
| 링크만 | ✕ | 없음 | **기본** |
| marker 삽입 | ○ | 없음 | **소수 문서만** |
| 본문에 직접 | ○ | **높음** | 금지 |

#### 4.5.3 갱신 트리거 — 정본도 낡는다

**실측**: `md_to_video/documents/metrics.md` 의 측정일이 **2026-07-19**, 확인일이 2026-07-27 — **8일 밀림**.

역설적으로 본문 숫자보다 위험할 수 있다 — **"정본"이라 표시된 파일은 의심하지 않기 때문이다.**

→ **`metrics.md` 에 `source:` 를 넣어 신선도 검사가 재생성 누락을 잡게 한다.**

```yaml
---
type: reference
generated_by: scripts/update_metrics.py
updated: 2026-07-27
source: [tests/, app/, scripts/]      # ← 이것이 갱신 트리거가 된다
---
```

#### 4.5.4 전 프로젝트 확대 — 규약은 공통, 생성기는 개별

| 층 | 공통/개별 |
|----|-----------|
| 규약 — 파일명 `metrics.md` · `generated_by` · 경고 배너 · 참조 방식 | **공통**(이 문서) |
| 생성기 `update_metrics.py` | **프로젝트별** — 세는 방법이 다르다 |

### 4.6 서식 검사

| 코드 | 무엇을 잡나 | 왜 위험한가 |
|------|-------------|-------------|
| E1 | 고아 표 행 | 표가 끊겨 파이프가 **글자 그대로** 찍힌다 |
| E2 | 닫히지 않은 코드 블록 | 뒷부분이 **통째로 코드로** 렌더된다 |
| E3 | 깨진 상대 링크 | 클릭해도 열리지 않는다 |
| W1 | 표 칸 수 불일치 | 내용이 **한 칸씩 밀린다** |

### 4.7 네이밍

| 대상 | 규칙 |
|------|------|
| 단계 폴더 | 약어는 대문자(`MRS`·`OCD`·`SDD_Top`), 나머지는 첫 글자 대문자(`System_Design`·`Guide`·`Works`) |
| 파일 | 의미 중심. 순서가 중요한 ADR 만 번호 접두(`0007_`) |
| Unit·Feature·issue 이름 | 소문자 + 밑줄. **공백·괄호 금지** |

### 4.8 가독성

의미 단위 줄바꿈은 작업 원칙 `[22]` 를 따른다. 여기 옮겨 적지 않는다(SSOT).

### 4.9 🆕 추적성 링크 — 생애주기 사슬을 링크로 잇는다

**폴더는 "어느 단계인가"를 표현하지만, "이 구현이 어느 요구를 만족시키는가"는 표현하지 못한다.**
그것은 링크만 할 수 있다. V-model 의 존재 이유가 추적성이므로, 이 링크가 체계의 일부다.

#### 규칙

| # | 규칙 | 이유 |
|---|------|------|
| **①** | **상향 단일 방향**으로만 적는다 — `Implementation` → `SDD_sub` → `SDD_Top` → `OCD` → `MRS` | 양방향으로 적으면 같은 사실이 두 곳에 생겨 **SSOT 가 깨진다**(§4.3). 하향은 Obsidian **backlink 로 공짜로 얻는다** |
| **②** | 위치는 **본문 머리글 표에 한 줄**(`상위`) — frontmatter 가 아니다 | 머리글 표는 이미 규정돼 있고(`[19]`), 본문 마크다운 링크가 도구 인식이 가장 확실하다 |
| **③** | **사슬 안에서만** 적는다. `Works/`·`Decisions/`·`Analysis/`·`Reference/`·`Guide/` 는 **강제하지 않는다** | 이들은 생애주기가 아니라 **성격별** 분류다. 억지로 이으면 그래프가 뭉개진다 |
| **④** | **문서를 만들 때 한 번 쓴다.** 나중에 몰아서 걸지 않는다 | 유지 부담을 생성 시점 1회로 고정한다 |

**표기 예** — `backend/documents/Implementation/Auth/implementation_plan.md` 의 머리글 표에:

```markdown
| 상위 | [SDD_Backend](../../System_Design/sub/SDD_Backend.md) → [OCD](../../../../documents/OCD/OCD.md) |
```

#### 부산물 — 그래프를 **빠진 곳 탐지기**로 쓴다

링크를 걸면 Obsidian 그래프가 사슬을 그린다. 그래프는 목적이 아니라 **검증 도구**다.

| 그래프에서 보이는 것 | 뜻하는 것 |
|---|---|
| 상위 링크가 **없는** `Implementation` 문서 | 요구 근거 없이 만들어진 구현 |
| backlink 가 **없는** `MRS` 항목 | 구현되지 않은(또는 추적이 끊긴) 요구 |
| 사슬 중간이 **끊긴** 지점 | 설계 문서가 빠졌다 |

**전제 — vault 를 repo root 로 연다.** `documents/` 를 vault 로 열면 `backend/documents/` 가
**vault 밖**이 되어 그래프에 뜨지 않는다(§1.2 의 배치 때문). vault 는 `triangle_game/` 이어야 한다.
코드 디렉토리의 `README` 등이 함께 잡히므로 Obsidian 의 제외 설정을 함께 둔다.

> **⚠️ 유지되지 않으면 그래프가 거짓말을 한다.** 상대경로는 Obsidian 이 자동 갱신해 주지 않는다
> (`[[wikilink]]` 는 해 주지만 GitHub 에서 열리지 않아 §4.3 이 상대경로를 택했다).
> 그래서 ①④ 로 부담을 최소화하고, 이동 시에는 §4.10 의 stub 으로 끊김을 메운다.

### 4.10 🆕 문서 이동 — 원위치에 stub 을 남긴다

문서가 **top ↔ sub 사이를 이동**하면, **원래 위치에 이동한 곳을 가리키는 상대경로 링크**를 남긴다.

```markdown
---
type: stub
updated: 2026-07-28
---

# (이동됨) 매치 결과 반영 설계

이 문서는 **[backend/documents/System_Design/sub/SDD_Backend.md](../../../backend/documents/System_Design/sub/SDD_Backend.md)** 로 옮겼다.
```

#### 왜 필요한가 — 이동의 결과가 **비대칭**이기 때문이다

| 이동 | 통합 저장소에서 | push-back 시 sub repo 에서 |
|------|----------------|---------------------------|
| **승격** `<unit>/documents/` → `documents/` | 단순 rename | 🔴 **문서가 삭제된다** |
| **강등** `documents/` → `<unit>/documents/` | 단순 rename | 🟢 문서가 추가된다 (무해) |

승격은 `git subtree split` 에서 **prefix 안의 삭제**로 기록되므로(§1.2), sub repo 에서 문서가 사라진다.
**원위치에 stub 을 남기면 삭제가 아니라 이동으로 보인다** — sub repo 는 포인터를 갖게 된다.

**따라서 기본값은 "애매하면 top 에 둔다"** 이다. 나중에 내리는 것(강등)은 무해하고,
올리는 것(승격)만 손이 가기 때문이다.

> **stub 은 이력이 아니라 링크 보수용이다.** 가리키는 참조가 모두 갱신되면 지워도 된다.
> 다만 크기가 작으므로 굳이 청소하지 않아도 된다. 마이그레이션 때 일괄 정리한다.

---

## 5. 🔴 수명주기 — 3분류로 단순화

**기준은 하나다: "이미 쓴 문장을 나중에 고쳐도 되는가?"**

| 값 | 고쳐도 되나 | 해당 |
|----|-------------|------|
| **갱신** | ✅ 고친다. 현재 상태만 유지 | MRS · OCD · SDD · **Implementation 계획서** · 시험 계획 · `Reference` · `Guide` · `README` · `session_handoff` · `metrics` |
| **누적** | ❌ 새 항목만 추가, **기존 항목 불변** | `Task.md` · `glossary.md` · 모든 `task.md` · **어느 문서든 변경이력 구역** |
| **박제** | ❌ 아무것도 못 고침 | **시험 결과** · **`Analysis` 본문** · **ADR** · `walkthrough` · **`Works` 계획서(종료 후)** |

### 5.1 rev.4 의 6분류를 왜 줄였나

| 없앤 값 | 어디로 | 사유 |
|---------|--------|------|
| 덮어쓰기 | → **갱신** | "통째로 다시 씀"과 "부분 수정"은 **결과가 같다** — 현재 상태만 남는다 |
| 안정 | → **갱신** | `Reference`·`Guide` 는 **변경 빈도만 낮을 뿐** 갱신형이다 |
| 자동생성 | → **속성**(`generated_by`) | 수명주기가 아니라 **작성 주체**의 문제다 |

**누적은 남겼다.** 갱신에 합치면 `Task.md` 의 완료 이력과 변경이력이 **현재 상태로 덮어써진다** —
`[21]` 이 금지하는 바로 그것이다.

### 5.2 문서가 아니라 **구역** 단위로 본다

한 문서 안에서도 구역마다 다를 수 있다.

| 문서 | 본문 | 변경이력 | 배너 |
|------|------|----------|------|
| SDD | 갱신 | **누적** | — |
| `Analysis` | **박제** | 누적 | 갱신 |
| `Task.md` | 누적 | 누적 | — |

> **어느 문서든 변경이력 구역은 항상 누적이다.**

---

## 6. 추적성

```text
MRS-003 (요구)
   ↓ OCD 시나리오 S-01 이 참조
   ↓ SDD_Top(Unit 배치) → SDD_Sync(내부 구조)   ← ADR-0007 이 설계 근거를 박제
   ↓ implementation_plan  (implements: [MRS-003])
   ↓ task.md              (status_impl: done_verified)
   ↓ Integration_Test/results/*  (verifies: [MRS-003], verdict: partial)
```

**이 사슬을 실제 문서에 어떻게 적는가는 §4.9(추적성 링크)** 가 정한다 —
방향은 **상향 단일**, 위치는 **본문 머리글 표**, 대상은 **사슬 안**뿐이다.
위 그림은 *논리적* 사슬이고, §4.9 는 그것을 *파일에 적는 방법*이다.

검사 자동화는 **나중에** — 체계가 자리 잡기 전 도구를 만들면 경보만 쌓인다.
다만 **Obsidian 그래프를 눈으로 보는 것**은 지금도 된다(§4.9 "빠진 곳 탐지기").

---

## 7. 기존 체계와의 관계

| 규칙 | 축 | 처리 |
|------|-----|------|
| 작업 원칙 `[3.6]` | 작업 축 | **병존** — `Works/` 로 수용. `[3.6]` 개정 불필요 |
| `documentation_guide.md` | 의도 축 | 병합 + **원 위치 복귀**(§7.1) |
| Dev_Wiki 2계층 | 주제 축(파생) | 판단은 §9 |

### 7.1 `documentation_guide.md` 처리

이 문서를 참조하는 곳이 **`md_to_video` 에 7곳** 있고, 현재 `ai_agent_skills` 로 옮겨져 **모두 깨져 있다.**
내용도 wiki 문서가 아니라 `md_to_video/documents/` 의 구조·정본 목록·스크립트를 다룬다.

| 항목 | 처리 |
|------|------|
| 위치 | **`md_to_video/documents/` 로 원복** |
| 이름 | **유지** — 참조 7곳이 이 이름을 쓴다 |
| `wiki_documentation_guide.md` 로 개명 | **권하지 않음** — wiki 규칙이 아니므로 오해를 키운다 |

---

## 8. 확정 사항 (박제)

### 8.1 rev.2 확정 8건

| # | 쟁점 | 확정 |
|---|------|------|
| 1 | `[3.6]` 과의 충돌 | 병존 — `Works/` 신설 |
| 2 | `documentation_guide.md` | 병합 + 원 위치 복귀 |
| 3 | 시험 계획·결과 | 분리 |
| 4 | 링크 표기 | 상대경로 |
| 5 | 적용 범위 | 제품형 전면 / 도구형 부분 — **rev.6 #20 이 `Unit형` 을 더해 3분류로 확장** |
| 6 | "스냅샷" 용어 | 박제 의미로 통일 |
| 7 | 폴더명 | 약어 대문자 + 첫 글자 대문자 |
| 8 | 추적성 자동화 | 나중에 |

### 8.2 rev.4 확정 4건

| # | 쟁점 | 확정 |
|---|------|------|
| 9 | Feature 진척 | `task.md` 신설 — 계획서에서 분리 |
| 10 | Feature `task` ↔ 프로젝트 `Task` | 입도 분리 + 자동 집계 |
| 11 | `Works` 3종 강제 | 규모 3단계 |
| 12 | 수치 SSOT | 4분류 + 링크 기본/marker 보조 + `source:` 트리거 |

### 8.3 🔴 rev.5 확정 5건

| # | 쟁점 | 확정 | 근거 |
|---|------|------|------|
| 13 | `supabase2`·`Dev_Wiki` 분류 | ~~`supabase2`=제품형(문서는 `triangle_game` 에)~~, `Dev_Wiki`=도구형 | 상대경로 링크가 저장소 경계를 못 넘는다 |

> **#13 의 앞부분은 rev.6 의 #18 로 대체되었다**(아래 §8.4). 기록은 **그때의 판단**이므로 지우지 않는다(`[21]`).
> 당시 전제였던 *"저장소가 갈려 있다"* 가 **흡수로 사라졌고**, 대신 `subtree split` 의 성질이 배치를 정한다.
| 14 | 성능 개선의 위치 | **`Implementation` 에서 계속 갱신** | `Works` 에 새로 만들면 "이 기능은 지금 어떻게 동작하나"의 답이 갈라진다 |
| 15 | 마이그레이션 방식 | **프로젝트별 일괄 + 백업 후 재작성**, 단 **wiki 결정 이후** | 점진은 두 체계 공존. 순서를 바꾸면 provenance 를 두 번 고친다 |
| 16 | Unit 증가 시 SDD | **`SDD_Top` / `sub/SDD_<Unit>`** | 분량 기준 분리 |
| 17 | 수명주기 분류 | **6분류 → 3분류**(갱신·누적·박제) | 덮어쓰기·안정은 갱신과 결과가 같고, 자동생성은 작성 주체 속성이다 |

### 8.4 🆕 rev.6 확정 5건

| # | 쟁점 | 확정 | 근거 |
|---|------|------|------|
| 18 | 하위 프로젝트 문서 위치 | **sub project 아래에 둔다** — #13 앞부분을 **대체** | `subtree split` 은 prefix 밖을 안 가져가고, 밖으로 옮긴 것은 **삭제로 기록되어 push-back 시 sub repo 에서 지워진다** |
| 19 | 저장소 topology | `firebase_proj`·`supabase2` 를 **`git subtree` 로 흡수** | 앱↔백엔드 접점 3곳이 함께 바뀐다. 흡수하면 교차 변경이 한 commit 이 된다 |
| 20 | 적용 범위 | **`Unit형` 신설** — #5(제품형/도구형 2분류)를 **3분류로 확장** | 하위 Unit 은 제품형도 도구형도 아니다. 그대로 두면 `MRS/` 같은 빈 폴더가 생긴다 |
| 21 | 추적성 표현 | **상향 단일 방향 링크**, 사슬 안에서만 | 양방향은 SSOT 를 깬다. 하향은 Obsidian backlink 로 얻는다 |
| 22 | 문서 이동 | **원위치에 stub**, 기본값은 **"애매하면 top"** | 승격은 sub repo 에서 **삭제**로, 강등은 **추가**로 나타난다 — 비대칭 |

---

## 9. wiki 구조 — **결정 완료 (2026-07-27)**

> ✅ **Pass A 동결 · Pass B 유지**로 결정하고 조치를 마쳤다.
> 결정 기록: [`Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md`](../../Dev_Wiki/documents/Decisions/0001_pass_a_freeze.md)

| 층 | 결정 |
|----|------|
| **Pass A** — `wiki/projects/*` 노트 **131개** | **동결** — 삭제하지 않고 갱신만 중단. 그 시점 스냅샷으로 보존 |
| **Pass B** — `index.md` · `_moc/*` | **유지** — `Dev_Wiki/wiki/` 에서 직접 편집 |
| **현재 사실의 정본** | 각 프로젝트의 **`documents/` 와 코드** |

**수행한 조치 7건** — 프로젝트 index 6개·`_moc` 4개 배너, `wiki/index.md` 개정,
프로젝트 `CLAUDE.md` 4개 §0 전환, 워크스페이스 `CLAUDE.md` 부록 개정,
`wiki-consult`(v0.4.0)·`wiki-compile`(v0.3.0) 스킬 개정.

**부수 효과** — 마이그레이션이 가벼워졌다. Pass A 가 살아 있었다면 재배치 후
**131개 노트의 `source:` 를 전부 다시 걸어야** 했는데, 그 작업이 통째로 사라졌다.

**폐지(C안)는 보류** — `supabase2`·`firebase_proj` 흡수가 끝나면 `_moc` 4개 중 3개가 **한 프로젝트 내부**가 되어
남는 횡단 노트는 `_moc/tech-stack` 하나가 된다. 그 시점에 재검토한다.

아래는 결정에 쓰인 판단 재료다.

### 9.1 wiki 의 네 역할과 v5 도입 후 상태

| # | 역할 | v5 도입 후 |
|---|------|-----------|
| ① type 분류 | documents 가 생애주기 축으로 이미 분류됨 | **약화** |
| ② 재조직 | `SDD_Top` 이 전체 구조를, `README` 가 지도를 담음 | **약화** |
| ③ **현재화** | **거의 소멸** — §9.2 |
| ④ 횡단(Pass B) | 대체 수단 없음 | **유일하게 남음** |

### 9.2 🔴 왜 ③이 소멸하나

wiki 가 "현재 상태만 남긴다"는 가치를 가졌던 이유는 **documents 에 박제 문서가 뒤섞여** 있었기 때문이다.

v5 에서 박제는 **시험 결과·`Analysis` 본문·ADR·`walkthrough`** 로 한정되고
나머지는 전부 갱신형이 된다 → **documents 자체가 현재 상태를 유지한다.**

### 9.3 그럼에도 남는 근거

| 근거 | 출처 |
|------|------|
| "싼 것은 요약이 아니라 선택이다" — 압축 효과 부정 | `ai_agent_skills/CLAUDE.md`, 2026-07-20 실측 |
| 전체 노트의 **42% 가 낡은 상태** | 동일 |
| documents 20개 : wiki 노트 16개 ≈ **1:1** | 2026-07-27 확인 |
| `source:` 신선도 추적이 **documents 층에도** 생김 | §4.4 |
| `Decisions/`·`Analysis/` 가 documents 에 생김 | §3.9·§3.10 |
| `README`·`Task.md`·`metrics.md` 가 documents 진입점이 됨 → wiki `index` 와 겹침 | §3.11 |

### 9.4 세 시나리오

| 안 | 내용 | 비용 | 잃는 것 |
|----|------|------|---------|
| A 유지 | 마이그레이션 후 전면 재컴파일 | **높음** — 6개 프로젝트 노트의 `source:` 전부 재작성 | 없음 |
| **B 축소** | **Pass A(프로젝트 노트) 폐지**, Pass B(횡단 index·MOC)만 유지 | 중 | ②재조직 일부 |
| C 폐지 | Dev_Wiki 를 아카이브 | 낮음 | ④횡단 지도 |

---

## 10. 🔴 마이그레이션

### 10.1 순서

```text
① 이 문서 확정  →  ② wiki 구조 결정 ✅ 2026-07-27 완료
                 →  ③ 저장소 흡수 (subtree)        🆕 rev.6
                 →  ④ 마이그레이션
```

②를 먼저 한 이유 — wiki 노트는 `source: documents/...` 로 원천을 걸므로,
문서를 재배치·재작성하면 **모든 노트의 `source:` 를 다시 걸어야** 했다.
**Pass A 동결로 그 작업이 사라졌다**(§9).

**③을 ④보다 먼저 하는 이유** — 순서가 뒤집히면 **문서를 두 번 옮기게 된다.**
마이그레이션은 단순 이동이 아니라 **재작성**이므로(§10.2), 흡수 전에 하면
`supabase2`·`firebase_proj` 문서를 한 배치로 재작성한 뒤 흡수 후 다시 재배치해야 한다.
**저장소 topology 를 먼저 확정하고 그 위에서 재작성한다.**

③의 세부 순서 — `firebase_proj`(28파일·정체) 를 **시험 대상**으로 먼저 흡수하고,
`subtree push` **왕복을 실검증**한 뒤 `supabase2` 를 흡수한다.

### 10.2 절차 (프로젝트별 일괄)

| 단계 | 작업 | 비고 |
|------|------|------|
| 1 | 커밋 + **태그**(`pre-doc-migration`) | 폴더를 지워도 git 이력에서 복구된다 |
| 2 | `documents/` → `documents_backup/` **복사** | 재작성 중 참조용 |
| 3 | 새 체계로 **재작성** | 단순 이동이 아니다 — §10.3 |
| 4 | **검증** — 원본 대비 누락 확인 | §10.4 |
| 5 | 외부 참조 갱신 | `README.md`·`CLAUDE.md`·wiki `source:` |
| 6 | `documents_backup/` **삭제** | 남기면 "어느 쪽이 정본인가" 혼란. git 이력에 있다 |

> **작업 시점은 사용자가 명시적으로 지시한다.** 이 문서가 확정되어도 자동으로 시작하지 않는다.

### 10.3 재분류 — 단순 이동이 아니다

`ai_agent_skills/documents/` 실사 결과, 폴더의 절반은 `Works/` 로 가지 않는다.

| 현재 | 실제 내용 | 이후 |
|------|-----------|------|
| `register_antigravity_skill` · `update_manual` · `workspace_profile_portability` | plan·task·walkthrough | `Works/` |
| `pilot_agent_verification` | **walkthrough 만** | `Works/`(규모 "중") |
| `memory_sharing_isolation` · `portability_analysis_report` | 분석 보고서 | **`Analysis/`** |
| `cli_structure_reference` | 구조 문서 3개 | **`Reference/`** |
| `change_contract/design_and_usage` | 설계 + 사용법 | **`Guide/`** 또는 분해 |
| `unified_skill_git_project` | 설계 문서 **8개** | **분해 필요** — 설계는 `Analysis/`, 결정은 `Decisions/` |

**마지막 항목이 가장 크다.** `typed_manifest_design.md` 같은 문서는 **설계 + 결정 + 검증이 한 파일에 섞여** 있어
기계적으로 옮길 수 없다. 내용을 보고 갈라야 한다.

### 10.4 검증

재작성은 **정보 손실 위험**이 있다. 완료 후 확인한다.

| # | 확인 | 방법 |
|---|------|------|
| 1 | 다루지 않은 원본 문서가 없는가 | `documents_backup/` 파일 목록 대조 체크리스트 |
| 2 | 깨진 링크가 없는가 | 서식 검사 E3(§4.6) |
| 3 | 외부 참조가 살아 있는가 | `grep -rn "documents/"` 로 저장소 전체 확인 |
| 4 | frontmatter 가 모두 붙었는가 | `type`·`updated`·`status` 누락 검사 |

### 10.5 대상 프로젝트

| 대상 | 현재 | 이후 |
|------|------|------|
| `triangle_game/documents` | 주제 폴더 + issue 폴더 혼재 | **제품형 전면** (+`supabase2`→`Implementation/Backend/`, `firebase_proj`→`Implementation/Hosting/` 흡수) |
| `supabase2/documents` | 있음 | **`triangle_game` 으로 이동.** repo 에는 `README.md` 포인터만 |
| `firebase_proj/documents` | 평면 8개 문서 | **`triangle_game` 으로 이동.** repo 에는 `README.md` 포인터만 |
| `md_to_video/documents` | Diátaxis + `plans/` 하이브리드 | **제품형 전면** |
| `ai_agent_skills/documents` | issue 디렉토리 9개 | **도구형 부분** — §10.3 재분류 |
| `Dev_Wiki/documents` | `architecture_design/` 13개 + 산재 | 도구형 부분. `Decisions/` 는 **2026-07-27 신설 완료** |
| `documentation_guide.md` | ai_agent_skills 에 이동됨 | **md_to_video 로 원복** |
| `documentation_system*.md` (5개 판) | ai_agent_skills 에 누적 | 최종본만 `documentation_system.md` 로 통합, 나머지 삭제 |

---

## 📖 용어 요약표 ([17])

| 용어 | 쉬운 설명 |
|------|-----------|
| V-model | 요구 → 설계 → 구현으로 내려갔다 시험으로 올라오는 개발 모델 |
| MRS / OCD / SDD | 시장 요구 명세 / 운용 개념 기술서 / 시스템 설계 기술서 |
| `SDD_Top` / `SDD_sub` | 전체 구조·Unit 배치 / 각 Unit 내부 설계 |
| ADR | "왜 그렇게 정했나"를 결정당 파일 하나로 **박제**한 기록 |
| `Works/` | 제품 기능이 아닌 작업(도구·문서·리팩토링)의 문서를 담는 폴더 |
| 추적성(traceability) | 요구 → 설계 → 구현 → 시험이 ID 로 이어져 따라갈 수 있는 성질 |
| **수명주기 3분류** | **갱신**(고쳐도 됨) · **누적**(새 항목만 추가) · **박제**(아무것도 못 고침) |
| 박제(immutable) | 한 번 쓰면 고치지 않음. 고치면 그때의 사실이 거짓이 된다 |
| 입도(granularity) | 얼마나 잘게 나누어 적는가. 층마다 달라야 중복이 안 생긴다 |
| `status_impl` | 구현 진척을 기계가 읽도록 frontmatter 에 적는 필드 |
| `generated_by` | 그 문서를 **생성기가 쓴다**는 표시. 사람이 고치면 안 된다 |
| transclusion | 다른 문서 내용을 본문에 끼워 넣는 기능. **마크다운에는 없다** |
| marker 삽입 | 주석 마커로 감싼 구간만 생성기가 교체하는 방식 |
| 갱신 트리거 | 자동 생성 파일을 언제 다시 만드는가의 규칙. 없으면 정본도 낡는다 |
| `source:` | 문서가 근거로 삼은 파일 목록. 신선도 자동 감지의 전제 |
| 저장소 경계 | 서로 다른 git repo 사이의 선. 상대경로 링크는 이 선을 못 넘는다 |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| 제품형 / 도구형 | 최종 사용자용 기능을 만드는 프로젝트 / 개발자 자신이 쓰는 도구·규약 프로젝트 |
| **Unit형** | 제품의 하위 Unit 이면서 **별도 저장소로 push-back 되는** 것. rev.6 신설(§1.3) |
| `git subtree` | 다른 저장소를 **이력을 보존한 채** 하위 디렉토리로 흡수하는 명령 |
| `subtree split` | 특정 디렉토리 아래만 남겨 **그것을 root 로 하는 새 이력**을 만드는 것. **prefix 밖은 결과에 없다** |
| prefix | subtree 가 다루는 디렉토리 경로. 배치 규칙(§1.2)의 근거가 되는 개념 |
| push-back | 통합 저장소의 하위 디렉토리를 **원래 저장소로 되돌려 보내는** 것 |
| published copy | 작업처가 아니라 **결과를 내보내 보관하는** 사본. sub repo 가 이 역할이다 |
| 승격 / 강등 | 문서를 sub → top 으로 올리기 / top → sub 으로 내리기. **결과가 비대칭**이다(§4.10) |
| stub | 내용 없이 **"진짜는 여기 있다"만 적어 둔** 자리표시 문서 |
| backlink | 나를 가리키는 문서 목록을 Obsidian 이 **자동으로** 보여주는 기능. 하향 링크를 대신한다 |
| vault | Obsidian 이 하나의 묶음으로 다루는 폴더. **밖의 파일은 그래프에 뜨지 않는다** |
| 상향 단일 방향 | 하위 문서만 상위를 가리키게 하는 규칙. 양방향은 SSOT 를 깬다 |
