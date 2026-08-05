---
type: guide
updated: 2026-08-05
status: reviewed
---

# 문서 관리 체계 (Documentation System) — 문서맵

> [!NOTE]
> **정본이다.** 이 체계의 **규칙** 정본은 [`documentation_system/`](documentation_system/) 폴더가 갖는다.
> 이 파일은 **진입점**이다 — 어느 규칙이 어느 파일에 있는지 알려 준다.
> **작성예시는 짝 문서**에 있다 → [documentation_templates.md](documentation_templates.md)(v7.12 분리).
> **확정일**: 2026-08-05(**이 문서 v8.1**) · **작성자**: Claude (Opus 5, 1M context)
> **성격**: **여러 프로젝트에 공통으로 적용하는 규칙서**(가이드).
> 특정 프로젝트의 결정 기록이 아니다 — 그 사례는 **부록 A** 에 있다.
> **원 초안**: 사용자 작성 `documents_system.png`
> **형성 과정**: rev.1~6 의 논의·확정 기록은 **git 이력**에 있다
> (`ai_agent_skills/documents/documentation_system_v6.md`, 커밋 `ab6483e`).
> **체계 v7.33 이전의 단일 파일 판**은 `documentation_system.md.bak-split` 에 그대로 있다.

| 항목 | 내용 |
|------|------|
| **목적** | 프로젝트 문서를 **개발 생애주기 축**으로 정리하고, 위치·형식·수명주기를 고정한다 |
| **적용 대상** | **모든 프로젝트.** 성격에 따라 채택 범위가 다르다 — 체계 §1.1 |
| **분류 근간** | V-model(MRS → OCD → **SyRS** → SDD → Unit 구현 → Integration Test) + 상시 문서 + 비기능 작업(`Works/`) |
| **핵심 원칙** | (1) 문서 위치 = 생애주기 단계 (2) 한 사실은 한 곳(SSOT) (3) **고칠 수 있는 범위를 문서마다 정한다**(체계 §5) (4) **추적성은 링크로 표현한다**(체계 §4.9) |
| **세 층의 task** | `Project_Task.md`(프로젝트) · `Work_Task.md`(작업·기능) · `implementation_plan.md` — 체계 §3.13 |
| **처음이면** | **체계 §1 → §2 → §5** 순으로 세 파일만 읽어도 시작할 수 있다 |

---

## 1. 어디를 볼 것인가

| 하려는 것 | 열 파일 |
|---|---|
| 문서를 **찾는다** | [`10_adoption.md`](documentation_system/10_adoption.md) 의 발췌만 |
| 문서를 **쓴다·고친다** | 해당 규칙 파일 + [`04_format.md`](documentation_system/04_format.md) |
| **왜 이 규칙인가**를 안다 | [`Decisions/`](documentation_system/Decisions/) |
| **언제 무엇이 바뀌었나** | [`CHANGELOG.md`](documentation_system/CHANGELOG.md) |
| **이 체계를 고친다** | 규칙 파일 **전부**(아래) |

> **체계를 고칠 때 전부 읽는 이유** — 규칙 하나를 고치면 **그것을 인용한 다른 절**이 함께
> 낡는다. 인용처는 흩어져 있어 **부분 읽기로는 찾을 수 없다.**
> **실측(2026-08-02)**: 부분 읽기(8%)로 찾은 절 사이 충돌 **0건**, 전체 읽기로 **12건** —
> 그중 **8건이 최근 세 판의 반영 누락**이었다.
> **분할 후에는 규칙 파일 9개가 각각 한 번에 읽힌다**(2026-08-05) — 종전 단일 파일은
> 108,770 토큰이라 한 번에 **19.5% 만** 들어왔다.
> 함께 할 것: 바꿀 절 번호를 **`grep` 으로 인용처 전수 조사**(체계 §7.2 (3)).

---

## 2. 파일 지도

```text
documents/
├─ documentation_system.md          ← 이 파일. 진입점 · 문서맵
└─ documentation_system/
    ├─ 00_notation.md        체계 §0   표기 규칙 · 기호 · 색 원
    ├─ 01_scope.md           체계 §1   적용 범위 · 하위 Unit 배치
    ├─ 02_map.md             체계 §2   문서 지도
    ├─ 03_documents.md       체계 §3   문서별 상세
    ├─ 04_format.md          체계 §4   공통 형식 · 검사 코드
    ├─ 05_lifecycle.md       체계 §5   수명주기
    ├─ 06_traceability.md    체계 §6·§7 추적성 · 공존
    ├─ 10_adoption.md        체계 §10·§11 도입 · 발췌
    ├─ 98_glossary.md        용어 요약표 (정본)
    ├─ 99_appendix_a.md      부록 A — 이 작업공간 적용 사례
    ├─ CHANGELOG.md            변경이력 — 최근분 (누적)
    ├─ CHANGELOG_archive.md    변경이력 — 이전분 (박제)
    └─ Decisions/              결정 근거 (박제) — 왜 그렇게 정했나
```

> **변경이력을 둘로 나눈 이유는 크기뿐이다.** 절 태그를 붙이자 한 파일이 cap 을 넘었다.
> 절별 이력을 찾을 때는 **둘 다** 검색한다 — `grep '체계 §4' CHANGELOG*.md`

### 절 → 파일 대응

**기존 문서가 `체계 §4.6` 처럼 절 번호로 인용하고 있다.** 번호는 그대로 두었으므로 아래로 찾는다.

| 절 | 무엇을 정하나 | 파일 |
|---|---|---|
| §0 | 표기 규칙 · 기호 · 색 원 | [표기 규칙](documentation_system/00_notation.md) |
| §1 | 적용 범위 · 하위 Unit 배치 · 작업공간 문서 | [적용 범위](documentation_system/01_scope.md) |
| §2 | 문서 지도(폴더 나무) | [문서 지도](documentation_system/02_map.md) |
| §3 | 각 문서를 어디에 두고 무엇을 담나 | [문서별 상세](documentation_system/03_documents.md) |
| §4 | frontmatter · 서식 · 링크 · 검사 코드 | [공통 형식](documentation_system/04_format.md) |
| §5 | 수명주기(갱신·누적·박제) | [수명주기](documentation_system/05_lifecycle.md) |
| §6 · §7 | 추적성 · 기존 규칙과의 공존 | [추적성·공존](documentation_system/06_traceability.md) |
| §8 | 설계 근거 표 | [Decisions/README](documentation_system/Decisions/README.md) |
| §9 | 파생 요약층(wiki) 기각 | [ADR-DS-0001](documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md) |
| §10 · §11 | 도입 절차 · 자동 로드 발췌 | [도입·발췌](documentation_system/10_adoption.md) |
| 부록 A | 이 작업공간 적용 사례 | [부록 A](documentation_system/99_appendix_a.md) |

---

## 3. 세 갈래로 갈라 둔 이유

| 갈래 | 답하는 것 | 수명주기 | 자리 |
|---|---|---|---|
| **규칙** | 지금 무엇을 하나 | 갱신 | 규칙 파일 9개 |
| **결정 근거** | 왜 이 규칙인가 | 박제 | `Decisions/` |
| **변경이력** | 언제 무엇이 바뀌었나 | 누적 | `CHANGELOG.md` |

**성장 속도가 다르기 때문이다.** 규칙은 수렴하지만 근거는 **단조 증가**한다 —
결정을 한 번 할 때마다 한 덩이가 영구히 쌓인다. 한 파일에 두면 규칙을 읽을 때마다
근거의 부피를 함께 짊어진다.

**절별 변경이력 파일은 만들지 않는다.** 이력 항목의 **84%가 2개 이상 절에 걸치므로**
절별로 쪼개면 한 항목이 여러 곳에 복제된다(작업 원칙 `[21]`).
대신 항목마다 **`대상:` 절 태그**가 붙어 있어, `CHANGELOG.md` 에서 `체계 §4` 로 검색하면
그 절의 이력만 나온다 — **기계가 뽑으므로 낡지 않는다.**

경위: [`Works/doc_system_split/`](Works/doc_system_split/implementation_plan.md)

---

## 변경이력

- **2026-08-05 (v8.1)** — **규칙 파일 13개를 영문 이름으로 바꾸고 체계 §4.7 을 고쳤다.**
  한글 파일명이 이 저장소의 **유일한 예외**였다(문서 127개 중 114개가 영문).
  `git` 이 한글 경로를 **8진 이스케이프**로 내보내 `status`·`log --stat` 에서 읽을 수 없었다.
  `git mv` 로 이력을 보존하고 참조 **63줄 / 16개 파일**을 갱신했다 —
  **경로는 영문, 링크 표시 텍스트는 한글**이라 한국어 검색이 그대로 된다.
  체계 **§4.7.1 · §4.7.2** 를 신설해 영문 파일명과 번호 접두 예외를 규격화했다.

- **2026-08-05 (v8.0)** — **한 파일을 진입점 + 규칙 파일 9개 + `Decisions/` + `CHANGELOG` 로 갈랐다.**
  종전 3,211줄·108,770 토큰이라 한 번의 `Read` 에 **19.5% 만** 들어왔고,
  끊긴 자리가 체계 §1.4 의 **표 머리 행**이라 두 열이 있다는 것만 보였다.
  **경로는 바꾸지 않았다** — `documents/README.md` 가 이 경로를 요구사항으로 못 박고 있어
  같은 이름의 파일과 폴더를 나란히 두었다.
  절 번호는 **그대로** 두어 저장소 안팎의 인용을 보존했고, 파일 밖을 가리키게 된 참조
  **410건**에 「체계」 표지를 붙였다(작업 원칙 `[29]`).
  근거는 요약하지 않고 **원문 그대로** `Decisions/` 로 옮겼다 — 요약하면 사본이 되어 낡는다.

- 그 이전 이력은 [`CHANGELOG.md`](documentation_system/CHANGELOG.md) 가 갖는다.

---

## 용어 요약표 (`[17]`)

> 체계 전체의 용어 정본은 [용어 요약표](documentation_system/98_glossary.md) 다.
> 아래는 **이 파일에만** 나오는 말이다.

| 용어 | 쉬운 설명 |
|------|-----------|
| 진입점 | 문서 뭉치를 열 때 가장 먼저 보는 파일. 경로가 바뀌면 외부 참조가 깨진다 |
| 문서맵 | 어느 내용이 어느 파일에 있는지 알려 주는 표. 내용을 **요약하지 않는다** |
| 절 태그 | 변경이력 항목에 붙은 `대상:` 줄. 절별 이력을 `grep` 으로 뽑는 근거 |
| 단조 증가 | 줄지 않고 늘기만 하는 것. 결정 근거 기록이 그렇다 |
