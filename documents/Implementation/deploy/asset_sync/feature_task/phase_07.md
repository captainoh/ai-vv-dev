---
type: phase
updated: 2026-09-26
status: closed
tag: t276698982779
---

## Phase 07 ✅ — 배포기가 macOS·Linux 에서도 돈다 — 링크 종류와 홈 경로 (2026-09-18 변경 · 2026-09-26 기록)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `install/install.ps1` 의 «0. 플랫폼 상수» · `New-JunctionIdempotent` · `-LinkSpecRepoInto` · `-Validate` 댕글링 점검 |
| **계기** | 커밋 `ac85e60d`(2026-09-18, 사용자) «update install for iOS» — macOS 장치에 적용 |
| **상위** | [DD-RM-34]<!--r606918594742--> 이행 — 링크를 만드는 수단 · [DD-TM-01]<!--r504749541962--> |
| **기록 경위** | **뒤늦은 기록이다** — 변경 때 Phase 를 안 세웠다. STALE 쓸이 2회차([`stale_sweep_2026-09_r2`](../../../../Works/stale_sweep_2026-09_r2/work_plan.md)<!--r898439999085-->)가 근거 `install/install.ps1` 의 diff 에서 찾았다 |

---

### 무엇이 바뀌었나 (2026-09-18 · `ac85e60d`)

- [x] **링크 종류를 플랫폼이 가른다** — `$script:LinkItemType` 이 Windows 는 `Junction`, POSIX 는 `SymbolicLink` 다.
  `$IsWindows` 가 없는 PowerShell 5.1 은 «윈도우» 로 읽는다.
- [x] **홈 경로** — `$script:UserHome` 이 `USERPROFILE` 이 비면 `$HOME` 으로 푼다. macOS·Linux 의 pwsh 에는 `USERPROFILE` 이 없어
  `~` 가 빈 문자열이 되고 **현재 폴더 밑에 배포**하던 것을 막는다(그날 실측).
- [x] 기존 링크 판정 · 멱등 확인 · `-Validate` 의 댕글링 점검이 `Junction`·`SymbolicLink` **둘 다**를 링크로 본다.
- [x] 출력 문구가 «junction» 에서 «링크» · 링크 종류 이름으로 바뀌었다.

### 이 Phase 에서 함께 고친 문서 (2026-09-26)

| 문서 | 무엇 |
|---|---|
| 이 Feature 계획서 | CLI 별 방식 표 · 용어 요약표를 플랫폼별로 |
| `SDD_RM` §15.3 · §15.3.1 | 링크 종류 · 찾는 조건식 · POSIX «만드는 쪽» 사건 트리거 닫음 |
| `SDD_deploy` 구조도 | `install.ps1` 이 세 플랫폼 배포기 · `install.sh` 는 보조 |
| `Guide/install` §1.4 · `Guide/verify` | Codex 배포 방식 · «댕글링 링크» |

### 검증

- 이 기록 시점(2026-09-26)에는 **Windows 에서 코드 읽기로만** 확인했다 — macOS 실행 결과는 그날 사용자 실측(커밋 주석)이 갖는다.

> **이 문서가 쓰는 기호**: ✅ **끝남**
