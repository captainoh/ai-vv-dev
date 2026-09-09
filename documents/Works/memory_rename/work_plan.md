---
type: work_plan
updated: 2026-07-30
status: closed
tag: t876464385462
source: [manifest.yaml, directives/, install/install.ps1]
---

# `memory` → `directives` 개명 이행 — 계획과 결과

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | manifest 자산 `memory` 와 디렉터리 `memory/` 를 `directives` 로 개명 |
| **결정 근거** | [ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> — 이 문서는 **이행**만 다룬다 |
| **규모** | **중**(§3.7.3) — 한 세션 · 설계 판단은 ADR 이 이미 함 · 계획서 하나 + 「결과」 절 |
| **상위 문서** | **없다.** 이 작업은 `System_Design` 을 **이행**하지 않고 **고친다** — v7.10 이 다루지 않는 「설계 변경」이다(`Project_Task.md` 예정 10번) |
| **상태** | **종료**(`status: closed`) — 본문은 이제 박제다(§5.2) |

---

## 1. 배경·목적

- **목적**: ADR-0002[ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 의 결정을 코드·문서에 반영
- **범위 밖**: 개명 판단 자체 — ADR-0002[ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 가 갖는다
- **핵심 제약**: 박제 문서는 **덮어쓰지(overwrite) 않는다**(§5.2) → 배너로 처리(§5.3 (b))

## 2. 범위 — ADR §결과의 6단계

| # | 단계 | 대상 |
|:---:|---|---|
| 1 | 디렉터리 rename | `memory/` → `directives/` (파일 4개) |
| 2 | manifest 수정 | `id` · `src` · `overlay` 3 |
| 3 | 갱신형 문서 | `System_Design` · `Reference` · repo `README` |
| 4 | 박제 문서 배너 | §5.3 (b) |
| 5 | 배포 검증 | `install.ps1 -DryRun` · `-Validate` |
| 6 | `profiles/memory_policy.md` | **손대지 않는다** — 그 파일은 (나) 자동 메모리를 다룬다 |

## 3. 설계 판단

### 3.1 배포는 재실행하지 않았다 — 필요가 없다

- **근거**: manifest 의 `src`(원본)만 바뀌고 `map`(대상)은 그대로다
  - **결과**: 배포 산출물의 **내용이 동일**하다 → 배포본은 이미 올바른 상태
- **결과**: 재배포는 다음 정규 배포 때 새 경로에서 자연히 읽힌다
- **대신 한 것**: `-DryRun` 으로 **경로가 해석되는지만** 확인
- **확신도**: 높음 — `-DryRun` 이 `rule 'directives'` 로 같은 3 대상을 잡았다

### 3.2 `Reference/claude_memory_system.md` §6 은 지우지 않고 과거형으로 바꿨다

- **문제**: 개명으로 *"이름이 겹치는 함정"* 이 **해소** → 그 절의 전제가 사라진다
- **선택지**
  - 지운다 → ❌ 옛 이름으로 찾는 사람이 길을 잃는다
  - 그대로 둔다 → ❌ 해소된 문제를 현재 문제로 읽는다
  - **과거형 + 옛 이름 병기** → ✅ 채택
- **결과**: 제목을 *"이름이 **겹쳤던** 함정 — 해소됨"* 으로, 표에 `directives/`(옛 이름 `memory/`) 병기

### 3.3 `glossary.md` 는 옛 항목을 남기고 새 항목을 더했다

- **조건**: 이 문서는 **누적형** — 기존 항목 불변(§5.2)
- **결과**: `memory 자산`(옛) + `directives 자산`(현행) **두 항목 공존**
- **근거**: 새 항목에 *"위 «memory 자산» 의 개명 결과"* 를 명시해 둘을 잇는다
- **판단**: 옛 이름으로 찾는 사람이 있으므로 **공존이 맞다**

### 3.4 박제 문서에 `status` 를 바꾸지 않았다

- **후보**: `status: stale` 부착
- **기각 근거**
  - `stale` 은 §4.4 신선도 추적용 → 섞이면 오해
  - 이 문서들은 **전체가 낡은 게 아니라 경로 표기 1~9곳만** 낡았다
- **결과**: 배너만 붙였다 — §5.3 (b)가 요구하는 것이 정확히 그것이다

---

## 4. 영향 범위 — 실제로 고친 곳

| 성격 | 파일 | 건수 |
|---|---|---:|
| **코드·설정** | `manifest.yaml` | 5 |
| | `directives/` (디렉터리 rename) | 1 |
| | `install/sync_all.ps1` (주석) | 1 |
| **갱신형 문서** | `documents/SDD/010_SDD_deploy.md` | 6 |
| | `documents/Reference/claude_memory_system.md` | 5 + §6 재작성 |
| | `documents/Reference/claude_session_context.md` | 2 |
| | `README.md` (repo 루트) | 2 |
| | `documents/glossary.md` | 새 항목 1 |
| **박제 배너** | `Analysis/` 3 · `Integration_Test/results/` 1 · `Works/workspace_profile_portability/` 3 | **7 파일** |
| **손대지 않음** | `profiles/memory_policy.md` — (나)를 다룬다 | — |
| | `CHANGELOG.md` — 누적 과거 기록 | — |
| | `CLAUDE.md:119` — 동결된 wiki 노트 **파일명** | — |
| | `Decisions/0002_*` — ADR 본문(개명 전 상태 서술) | — |
| | `Works/doc_system_refactor/*` — *"예정 9번"* 작업 참조이지 경로 참조 아님 | — |

---

## 5. 검증 계획과 결과

| # | 항목 | 기준 | 결과 |
|:---:|---|---|:---:|
| 1 | manifest 경로 해석 | `-DryRun` 이 `rule 'directives'` 를 잡는다 | ✅ |
| 2 | 배포 대상 불변 | AGENTS.md · GEMINI.md · CLAUDE.md 3개 | ✅ 동일 |
| 3 | 배포기 자체 검증 | `-Validate` 통과 | ✅ 스킬 9개 |
| 4 | 문서 무결성 | E3·F1·F2·W4·L1·L3 = 0 | ✅ |
| 5 | 잔여 참조 성격 | 남은 것이 **전부 정당한 것**인가 | ✅ 아래 |

**5번 상세 — 남은 `memory/` 참조 전수**

| 파일 | 건수 | 왜 남아도 되나 |
|---|---:|---|
| `Analysis/` 3파일 | 9 | 박제 + **배너 부착** |
| `Works/workspace_profile_portability/` 2파일 | 4 | 박제 + **배너 부착** |
| `Decisions/0002_*` | 3 | ADR 본문 — 개명 **전** 상태를 서술 |
| `Reference/claude_memory_system.md` | 2 | **의도적 옛 이름 병기**(§3.2) |
| `glossary.md` | 1 | 누적형 옛 항목(§3.3) |
| `CHANGELOG.md` | 1 | 누적 과거 기록 |

---

## 6. 되돌리기

- **코드**: `git revert` — manifest 5줄 + 디렉터리 rename + 주석 1줄
- **문서**: 배너 7개 제거 + 갱신형 문서 되돌리기
- **위험**: **낮음** — 배포본 내용이 개명 전후 동일하므로 배포 상태를 건드리지 않는다

---

## 7. 결과 (2026-07-30 종료)

**6단계 전부 완료.** 계획과 달라진 것만 적는다.

| 계획 | 실제 | 왜 |
|---|---|---|
| ADR: 코드 파급 **6곳** | **7곳** | `install/sync_all.ps1` 주석 1줄을 ADR 이 세지 않았다 |
| ADR: 박제 배너 **8개 파일** | **7개 파일** | `CHANGELOG.md` 를 셌으나(count), 변경이력은 **그 자체가 시점을 밝히므로** 배너가 불필요하다 |
| ADR: 갱신형 문서 **약 35건** | **15곳 + §6 재작성** | ADR 의 35건은 `memory` **낱말 전체** 집계였다. (가)를 실제 가리키는 것만 세면 절반 이하 |
| 재배포 필요 | **불필요** | §3.1 — `src` 만 바뀌고 `map` 은 그대로라 산출물이 동일 |

**부수 발견 — 범위 밖으로 남긴 것**

- `documents/Analysis/output_format_token_cost.md` frontmatter 에 **`lifecycle: immutable`** 이 있다
  - **문제**: §4.2 필드 목록 **밖**의 값이다. 검사기 `F2` 는 `status` 만 보므로 잡히지 않았다
  - **왜 문제인가**: §4.2.2 가 *"수명주기는 `type` 에서 유도한다"* 로 정했으므로 **중복 정보**다
  - **조치**: 이번 작업 범위 밖 → `Project_Task.md` 예정에 등록
  - **확신도**: 높음 — 필드 목록과 실물을 직접 대조

---

## 변경이력

- **2026-07-30 (2차)** — 완료로 **§7 결과** 절을 덧붙이고 `status: closed` 로 굳혔다(§5.2).

- **2026-07-30** — 최초 작성. ADR-0002[ADR-0002](../../Decisions/0002_memory_asset_rename.md)<!--r783790280724--> 이행 작업.

---

## 용어 요약표 ([WP-17]<!--r615032407641-->)

| 용어 | 쉬운 설명 |
|------|-----------|
| 노후 배너 | 박제 문서가 낡았음을 맨 위에 알리는 줄. 본문은 고치지 않는다(§5.3 (b)) |
| `src` / `map` | manifest 의 **원본 경로** / **배포 대상 경로**. 개명은 `src` 만 바꾼다 |
| merge-block | 남의 설정 파일에 우리 구간만 마커로 감싸 끼워 넣는 방식 |
| `-DryRun` | 실제로 배포하지 않고 **무엇을 할지만** 출력하는 모드 |
| 설계 변경 | 설계를 이행하는 것도 절차를 손보는 것도 아니라 **설계 문서 자체를 고치는** 작업 |
| 누적형 | 새 항목만 더하고 기존 줄은 고치지 않는 수명주기 |
