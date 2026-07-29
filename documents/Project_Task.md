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
- **2026-06-19** 메모리 공유·격리 분석 → [분석](Analysis/memory_sharing_isolation.md)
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
| 6 | **W2 모호 폭 문자 48건** | 없음 — 체계 §0.1 대로 **손댈 때 함께** 고친다 |
| 7 | `check_docs.py` 를 **다른 프로젝트**에 적용 | 미검증 — `--root ../triangle_game` |

> **작업공간 차원의 예정**은 이 표에 없다 — 이 문서는 **이 프로젝트**의 것이다.
> 작업공간 것은 `session_handoff/` 가 안내한다(체계 §1.4).

---

## 변경이력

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
