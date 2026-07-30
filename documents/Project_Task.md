---
type: log
updated: 2026-07-29
status: reviewed
---

# Project_Task — 프로젝트 전체 이력·예정

| 항목 | 내용 |
|------|------|
| **수명주기** | **[누적]** — 기존 줄을 고치지 않는다. 새 항목만 더한다 |
| **입도** | 🔴 **한 줄 + 링크.** 세부는 링크한 `Work_Task.md` 가 갖는다(체계 §3.13) |
| **정본 범위** | **완료 이력**과 **예정**의 정본이다. 세션 런북은 여기를 **링크만** 한다(§1.4) |

> **"진척이 안 보인다"** 싶으면 — 완료 항목은 **§2 로 옮겨진다.** §1 만 보면 없는 것처럼 보인다.

---

## 1. 진행 중

| 작업 | 상태 | 링크 |
|------|------|------|
| — | 없음 | |

## 2. 완료

- **2026-07-30** **`Guide/` 추출 완료** — 절차를 `Guide/` 3문서로 통합 · 중복 4건 소멸 · 루트 README 137→93행 · `HANDOVER.md` 삭제 → [walkthrough](Works/guide_extraction/walkthrough.md)

- **2026-07-30** **`memory` → `directives` 개명 이행 완료** — manifest·디렉터리·문서 15곳 · 박제 배너 7개 · 배포 검증 통과 → [계획·결과](Works/memory_rename/implementation_plan.md)

- **2026-07-30** `memory` 용어 충돌 **판정 완료** — `directives` 로 개명 결정(이행은 예정 9번) → [ADR-0002](Decisions/0002_memory_asset_rename.md)

- **2026-07-30** 문서 체계 **v7.12** — 수명주기 **구역 규격화** · **박제 정정 절차(§5.3)** 신설 · `type`→수명주기 유도(§4.2.2) · 검사 W4·L1·L3 · **작성예시 441행 분리** → [walkthrough](Works/doc_system_refactor/walkthrough.md)

- **2026-07-30** 세션 로드 구조 조회 문서 신설 — 세션 1턴에 주입되는 5계층 전수 → [레퍼런스](Reference/claude_session_context.md)

- **2026-07-29** 문서 체계 절차 **skill 화** — 검사기 1 + skill 4(`doc-work`·`doc-place`·`subtree-absorb`·`doc-verify`) → [walkthrough](Works/skillization/walkthrough.md)
- **2026-07-29** 문서 체계 **마이그레이션** — 도구형 부분 적용으로 재작성(이동 23 · 분해 1 · 신규 6) → [walkthrough 대신 계획서 §11](Works/doc_system_migration/implementation_plan.md)
- **2026-07-29** 문서 체계 **v7.10** — `Works` 상향 링크 규칙을 *"이행하는 작업이면"* 으로 좁혔다

- **2026-07-29** 문서 체계 **v7.9** — 전체 감사 후 일괄 정정(규격 충돌 2 · 파급 누락 9 · 서식 3 · 외부 감사 4 · 보강 3) → [체계 변경이력](documentation_system.md) · [감사 보고](Analysis/documentation_system_analysis.md)
- **2026-07-29** 문서 체계 **v7.8** — `Integration_Test/` 를 도구형·Unit형에 조건부 개방, `Works/` 와 가르는 판정 순서 신설
- **2026-07-29** 문서 체계 **v7.7** — `SyRS`(시스템 요구) 층을 전 유형에 도입, 골격 문서 규칙 + W3 검사
- **2026-07-29** 문서 체계 **v7.6** — 도구형에 `System_Design/` 조건부 개방
- **2026-07-29** 문서 체계 **v7.5** — 단계 번호에서 원문자(`①`) 제거, W2 검사 추가
- **2026-07-29** 출력 형식 규칙 확정 — 원칙 `[28]` 신설 → [측정](Analysis/output_format_token_cost.md)
- **2026-07-28** 문서 체계 **v7~v7.4** 확정 (일반 가이드화 · glossary/metrics 생성 규정 · task 3층 · 작업공간 단위 문서)
- **2026-07-27** 작업방식 프로필 이식 체계 구축 → [walkthrough](Works/workspace_profile_portability/walkthrough.md)
- **2026-07-19** `change-contract` 스킬 설계·구현 → [ADR-0001](Decisions/0001_change_contract_design.md)
- **2026-06-19** 메모리 공유·격리 분석 → [분석](Analysis/shared_asset_isolation.md)
- **2026-06-14** 배포 파이프라인 3개 CLI 실구동 검증 → [시험 결과](Integration_Test/results/2026-06-14.md)
- **2026-06-14** stale 배포물 정리 이슈 대응 → [walkthrough](Works/stale_cleanup/walkthrough.md)
- **2026-06-13** Antigravity 스킬 등록 → [walkthrough](Works/register_antigravity_skill/walkthrough.md)
- **2026-06-13** `manual.md` 코드 불일치 수정 → [계획](Works/update_manual/implementation_plan.md)
- **2026-06-13** 파일럿 스킬 검증 → [walkthrough](Works/pilot_agent_verification/walkthrough.md)

> 위 항목의 날짜는 **그때의 사실**이다. 이후 고치지 않는다(`[21]`).

## 3. 예정

| 우선 | 항목 | 차단 요소 |
|:---:|------|-----------|
| **1** | `metrics.md` + 생성기 `update_metrics.py` | **범위 밖으로 미뤘다** — 손으로 적은 metrics 는 체계 §4.5 가 금지한다 |
| 2 | MCP 서버 관리 편입 여부 | [검토안](Works/mcp_integration/implementation_plan.md) — **의사결정 대기** |
| 3 | `SyRS` 미작성 요구 채우기 | **사건 트리거** — manifest 스키마·새 CLI·IT 항목을 고칠 때 함께([SyRS §4](SyRS/SyRS.md)) |
| 4 | `Integration_Test` IT-02·IT-06 자동화 | 없음 — 먼저 손으로 돌려 오탐률 확인(체계 §4.5.4) |
| 5 | markdownlint MD060 설정 파일 | 없음. 저장소 전체가 같은 표 스타일을 쓴다 |
| 6 | **W2 모호 폭 문자** — 🔴 **31건**(2026-07-30 재산정) | 없음 — 체계 §0.1 대로 **손댈 때 함께** 고친다.<br>이전 «48건» 중 **17건은 구조적 오탐**이었고 v7.12 검사기 개정으로 사라졌다 → [경위](Works/doc_system_refactor/walkthrough.md) |
| 7 | `check_docs.py` 를 **다른 프로젝트**에 적용 | 미검증 — `--root ../triangle_game` |
| 8 | `session-handoff` skill 신설 **검토** | **사건 트리거**: 세션 시작 판정 **3회** + 규칙 밖 판단 **2건** 이상<br>현재 **1/3 · 1/2**(2026-07-29 첫 판정에서 «부분 완료라도 닫는다» 1건).<br>🔴 함정이 안 모이면 **만들지 않는다** — 체계 §1.4 가 이미 실행 순서를 담고 있어 **옮겨 적는 것**이 된다 |
| 9 | §4.9 v7.10 **상위 링크 판정 보강** — *"설계 변경"* 제3의 경우 | **사건 트리거**: 사례 **3/3 도달**(v7.12 · ADR-0002 · memory_rename 이행). **착수 가능** |
| 10 | 🆕 규격 밖 frontmatter 필드 **`lifecycle:` 정리** — **2개 파일** | 없음 — 착수 가능. `Analysis/output_format_token_cost.md`(`immutable`) · `Reference/claude_memory_system.md`(`living`).<br>§4.2 목록 밖이고 §4.2.2 의 `type` 유도와 **중복**이다. 검사기 `F2` 는 `status` 만 보므로 잡지 못한다 → [경위](Works/memory_rename/implementation_plan.md) |
| **11** | 🆕 **SDD 분해** — `typed_manifest_design.md`(605행)에 **5종이 섞여 있다** | 없음 — 착수 가능. **규모 대**.<br>🔴 **§9「범위 밖」3항목이 `SyRS §3`(SR-20·22·25)과 전부 중복** — 오늘 찾은 5번째 중복이다.<br>분해 대상: §2 결정 근거 → `Decisions/` · §9 → **삭제 + 링크** · §10 호환성 → `Reference/`·`Integration_Test/` · §11 외부 검토 → `Analysis/` · §12 재조사 → `Reference/`<br>⚠️ **§11·§12 는 `Analysis/manifest_design_review.md`·`Reference/*_structure.md` 와 겹칠 가능성** — 착수 전 대조 필요 |

> **작업공간 차원의 예정**은 이 표에 없다 — 이 문서는 **이 프로젝트**의 것이다.
> 작업공간 것은 `session_handoff/` 가 안내한다(체계 §1.4).

---

## 변경이력

- **2026-07-30 (6차)** — `Guide/` 추출을 **8/8 완료**해 §2 로 옮기고, **SDD 분해**를 예정 **11번**으로 등록했다.
  등록하며 대조한 결과 🔴 **5번째 중복**을 찾았다 — SDD **§9「범위 밖」3항목이 `SyRS §3` 과 전부 겹친다**
  (설정 파일 동기화=SR-20 · 자격증명=SR-22 · 외부 플러그인=SR-25).
  `guide_extraction` walkthrough 는 **중복 4건**으로 적혀 있고 **그대로 둔다** — 그 작업 범위의 사실이다(박제).
  5번째는 그 작업이 끝난 뒤 SDD 절 목록을 다시 훑다가 나왔으므로 **다음 작업의 몫**이다.
  ⚠️ **§11·§12 가 기존 `Analysis`·`Reference` 문서와 겹칠 가능성**을 함께 적었다 —
  0단계에서 배운 대로 **원천 목록을 먼저 확정**해야 하고, 여기서는 **목적지가 이미 있는지**가 그 짝이다.

- **2026-07-30 (5차)** — 체계 **v7.13** 개정(두 README 역할 분리)을 마치고
  후속 작업 **`Guide/` 추출**을 §1 진행 중에 등록했다.
  🔴 **§1 에 항목을 넣으면서 `Work_Task.md` 대신 계획서를 링크했다** —
  체계 §3.13.1 은 *"진행 중 항목은 반드시 `Work_Task.md` 를 링크한다"* 고 하나,
  **착수 전이라 진척서가 아직 없다.** 착수 시 링크를 `Work_Task.md` 로 바꾼다.
  계획서 작성 중 **`SyRS` 누락 2건**(`installLocation` · 프로젝트 소스 코드)을 새로 발견해 0단계에 넣었다.

- **2026-07-30 (4차)** — 예정 9번(개명 이행)을 **같은 날 완료**해 §2 로 옮겼다.
  §4.9 판정 보강이 **사건 트리거 3/3 에 도달**해 예정 9번으로 올라왔다(사례: v7.12 · ADR-0002 · 이행).
  이행 중 발견한 **규격 밖 frontmatter 필드 `lifecycle:`** 를 예정 10번으로 새로 등록했다 —
  §4.2 목록 밖이고 §4.2.2 의 `type` 유도와 중복인데 **검사기가 잡지 못한다**(`F2` 는 `status` 만 본다).

- **2026-07-30 (3차)** — 예정 9번의 **분석을 완료**해 §2 로 옮기고, 그 자리를 **이행 항목**으로 바꿨다.
  결론은 **개명한다**(`memory` → `directives`)이고 정본은 [ADR-0002](Decisions/0002_memory_asset_rename.md) 다.
  🔴 **23줄 주석을 지웠다** — 비교표는 [claude_memory_system.md §6](Reference/claude_memory_system.md) 에
  **이미 정본이 있었다**(그 주석이 중복이었다 · 체계 §4.3). 나머지는 ADR 이 흡수했다.
  🔴 **계획 단계 판정이 뒤집혔다** — 초기 분석은 `Works/<issue>/` 계획서를 권고했으나,
  조사가 이미 끝나 있어 남은 것은 **결정(ADR)과 이행(별 작업)** 이었다.
  §4.9 v7.10 빈틈 보강을 **예정 10번**으로 새로 등록했다(사례 2/3).

- **2026-07-30 (2차)** — 예정 10번을 **같은 날 완료**해 §2 로 옮겼다.
  예정 6번의 수치를 **48 → 31건으로 재산정**했다 — 이전 값에 구조적 오탐 17건이 섞여 있었다.
  🔴 **이전 «48건» 을 지우지 않고 재산정 경위를 링크로 남겼다** — 그때 잰 값은 그때의 사실이다(`[21]`).

- **2026-07-30** — 예정 **10번**(문서 체계 개정 v7.12)을 등록했다.
  세션 로드 구조 조회에서 출발해 예정 9번의 입도 위반을 짚는 과정에서
  **체계 문서 자체의 정합성 문제 6건**이 드러났다 — §5 는 수명주기를 *"구역 단위"* 로 선언했으나
  §2·§3·검사기는 **문서 단위로 구현**되어 있고, **박제 문서의 오류를 고칠 절차가 없다.**
  근거는 실측이다 — `check_docs.py` W2 **48건 중 17건이 종료된 issue 의 박제·누적 구역**이었고,
  §4.2.1 이 정의한 `status: closed` 는 문서 36개에서 **사용 0건**이었다.
  같은 세션에 [세션 로드 구조 레퍼런스](Reference/claude_session_context.md)도 신설했다(규모 소).

- **2026-07-29** — 최초 작성. 문서 체계 v7.9 마이그레이션에서 신설했다.
  이전에는 **완료 이력이 어디에도 없어** 각 작업 폴더를 열어야 알 수 있었다.
  기존 이력은 **각 문서의 작성일**에서 모았다 — 없는 날짜를 추정하지 않았다.

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 누적형 | 새 항목만 더하고 **기존 줄은 고치지 않는** 수명주기 |
| 입도(granularity) | 얼마나 잘게 적는가. 이 문서는 **한 줄 + 링크**가 규칙이다 |
| 사건 트리거 | 할 시점을 **날짜가 아니라 작업에 붙이는 것** |
| 차단 요소 | 그것이 풀려야 착수할 수 있는 것 |
