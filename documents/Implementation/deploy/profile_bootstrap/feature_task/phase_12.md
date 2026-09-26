---
type: phase
updated: 2026-09-26
status: closed
tag: t581285419676
---

## Phase 12 ✅ — 적용기가 macOS·Linux 에서 홈을 찾는다 (2026-09-18 변경 · 2026-09-26 기록)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `install/bootstrap_profile.ps1` 의 «0. 플랫폼 상수» · Claude 전역 설정 · Output Style 배치 · 검증 모드의 경로 |
| **계기** | 커밋 `ac85e60d`(2026-09-18, 사용자) «update install for iOS» — macOS 장치에 적용 |
| **상위** | [DD-TM-02]<!--r924630875732--> 이행 — 프로필 적용기 |
| **짝 Phase** | [`asset_sync` Phase 07](../../asset_sync/feature_task/phase_07.md)<!--r276698982779--> — 같은 커밋의 배포기 몫 |
| **기록 경위** | **뒤늦은 기록이다** — 변경 때 Phase 를 안 세웠다. STALE 쓸이 2회차([`stale_sweep_2026-09_r2`](../../../../Works/stale_sweep_2026-09_r2/work_plan.md)<!--r898439999085-->)가 근거 `install/bootstrap_profile.ps1` 의 diff 에서 찾았다 |

---

### 무엇이 바뀌었나 (2026-09-18 · `ac85e60d`)

- [x] `$script:UserHome` — `USERPROFILE` 이 비면 `$HOME` 으로 푼다. macOS·Linux 의 pwsh 에는 `USERPROFILE` 이 없어
  `Join-Path` 가 상대경로를 내고 **현재 폴더 밑에 설정을 쓰던** 것을 막는다(그날 실측).
- [x] 그것을 쓰는 자리 넷 — Claude 전역 `settings.json` 병합 · Output Style 배치 · 검증 모드의 두 확인.
- [x] 판정은 배포기의 «0. 플랫폼 상수» 와 **같다** — 두 스크립트가 같은 규칙으로 홈을 푼다.

### 이 Phase 에서 함께 고친 것 (2026-09-26)

- 그 주석이 `install.ps1 §0` 으로 배포기의 절을 가리켜 `검사 D52`(소스 주석의 절 참조에 숨은번호 없음)에 걸렸다 —
  문서 절이 아니라 **코드의 구획**이라 `«0. 플랫폼 상수»` 로 이름을 적었다.

### 검증

- 이 기록 시점(2026-09-26)에는 **Windows 에서 코드 읽기와 구문 검사로만** 확인했다 — macOS 실행 결과는 그날 사용자 실측(커밋 주석)이 갖는다.

> **이 문서가 쓰는 기호**: ✅ **끝남**
