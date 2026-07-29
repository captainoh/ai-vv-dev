---
type: plan
updated: 2026-07-29
status: draft
source:
  - documents/documentation_system.md
  - documents/ (2026-07-29 실사)
---

# `ai_agent_skills/documents` 문서 체계 마이그레이션 — 계획서

> [!IMPORTANT]
> **수명주기: 갱신 → 박제** · **상태: 사용자 승인 대기**(`[3.3]`).
> 착수 전에 **§7 결정 4건**이 정해져야 한다.

| 항목 | 내용 |
|------|------|
| **목적** | `documents/` 를 [문서 관리 체계](../../documentation_system.md)의 **도구형 부분 적용**(§1.1)으로 재작성한다 |
| **적용 프로파일** | **도구형** — 채택: `Works/`·`Decisions/`·`Analysis/`·`Reference/`·`Guide/`·상시 문서·공통 형식 전부 / 제외: `MRS/`·`OCD/`·`System_Design/`·`Implementation/`·`Integration_Test/` |
| **대상 규모 (2026-07-29 스냅샷)** | md **27개** (배치 완료 2 · 루트 2 · issue 디렉토리 **23**) + png 1 |
| **핵심 발견** | issue 디렉토리 23개 중 `Works/` 행은 **11개뿐**. 나머지는 `Analysis/`·`Reference/` 로 흩어진다 |
| **가장 큰 덩어리** | `unified_skill_git_project/` **8개 → 4개 목적지로 분해** |
| **작성자** | Claude (Opus 5, 1M context) |

---

## 1. 선행 조건 상태 (체계 §10.1)

| # | 선행 조건 | 상태 |
|---|---|---|
| 1 | 이 체계 확정 | ✅ **v7.5** (2026-07-29) |
| 2 | 파생 요약층 정리 | ✅ **Pass A 동결** (2026-07-27) — `wiki/` 는 더 이상 `source:` 를 걸지 않는다 |
| 3 | 저장소 topology 확정 | ✅ **해당 없음** — `ai_agent_skills` 는 도구형이며 흡수·분리 대상이 아니다 |
| 4 | 미커밋 정리 | 🔴 **미완 — 착수 차단 요소**. §6 참조 |

**(2)가 이미 끝나 있어 이 마이그레이션이 싸졌다.**
Pass A 가 살아 있었다면 노트 전부의 `source:` 를 다시 걸어야 했다(체계 §10.1).

---

## 2. 실사 결과 — 폴더별로 안에 무엇이 들었나

> 체계 §10.3 의 분류표로 판정했다. **폴더 이름이 아니라 각 파일을 열어** 확인했다.

| 폴더 | md | 안에 실제로 든 것 | 가야 할 곳 |
|---|---:|---|---|
| (루트) | 2 | 규칙서 1 · 작업 계획서 1 | **갈린다** — §3 |
| `change_contract/` | 1 | 설계 근거 + 내부 동작 **혼재** | 🔴 **분해** — §4 |
| `cli_structure_reference/` | 3 | CLI별 파일 구조·경로 **나열**(조회용) | `Reference/` |
| `memory_sharing_isolation/` | 1 | 분석 보고서 | `Analysis/` |
| `pilot_agent_verification/` | 1 | 완료 보고**만** | `Works/`(규모 중) |
| `portability_analysis/` | 1 | 분석 보고서 | `Analysis/` |
| `portability_analysis/workspace_profile_portability/` | 3 | 계획 + 진척 + 완료 보고 (**전 과정**) | `Works/` |
| `register_antigravity_skill/` | 3 | 계획 + 진척 + 완료 보고 (**전 과정**) | `Works/` |
| `update_manual/` | 2 | 계획 + 진척 | `Works/` |
| `unified_skill_git_project/` | **8** | 설계 1 · 분석 3 · 검증 1 · 리뷰 1 · 미결 검토 1 · **폐기 1** | 🔴 **4곳으로 분해** — §7 |
| `Analysis/` · `Reference/` | 2 | 2026-07-29 신규 — **이미 제자리** | 손대지 않는다 |

---

## 3. 대응표 — 현재 경로 → 새 경로

### 3.1 `Reference/` 로 (조회용 구조·값 나열) — 3건

| 현재 | 새 위치 |
|---|---|
| `cli_structure_reference/claude_structure.md` | `Reference/claude_structure.md` |
| `cli_structure_reference/antigravity_structure.md` | `Reference/antigravity_structure.md` |
| `cli_structure_reference/codex_structure.md` | `Reference/codex_structure.md` |

- **근거**: 세 문서 모두 *"어디에 무엇이 있고 어떻게 로드되나"* 의 나열이다. 값이 바뀌면 고친다 → **갱신형**.

### 3.2 `Analysis/` 로 (재 보니 어떻더라 — 박제) — 4건

| 현재 | 새 위치 |
|---|---|
| `memory_sharing_isolation/analysis.md` | `Analysis/memory_sharing_isolation.md` |
| `portability_analysis/portability_analysis_report.md` | `Analysis/skill_path_portability.md` |
| `unified_skill_git_project/corrected_structure_and_maintainability.md` | `Analysis/unified_structure_corrected.md` |
| `unified_skill_git_project/multi_cli_concurrent_conflict_analysis.md` | `Analysis/multi_cli_concurrent_conflict.md` |

- **`manifest_design_improvements.md` 는 여기 없다** — §7 결정 3 참조.

### 3.3 `Works/<issue>/` 로 (한 작업의 산물) — 11건

| 현재 | 새 위치 | 비고 |
|---|---|---|
| `portability_analysis/workspace_profile_portability/implementation_plan.md` | `Works/workspace_profile_portability/implementation_plan.md` | |
| 〃 `task.md` | 〃 **`Work_Task.md`** | 🔴 **개명**(체계 v7.4) |
| 〃 `walkthrough.md` | 〃 `walkthrough.md` | |
| `register_antigravity_skill/implementation_plan.md` | `Works/register_antigravity_skill/implementation_plan.md` | |
| 〃 `task.md` | 〃 **`Work_Task.md`** | 🔴 개명 |
| 〃 `walkthrough.md` | 〃 `walkthrough.md` | |
| `update_manual/implementation_plan.md` | `Works/update_manual/implementation_plan.md` | |
| 〃 `task.md` | 〃 **`Work_Task.md`** | 🔴 개명 |
| `pilot_agent_verification/walkthrough.md` | `Works/pilot_agent_verification/walkthrough.md` | 계획서 없음(규모 중) |
| `unified_skill_git_project/pilot_verification_report.md` | `Works/unified_skill_scaffolding/walkthrough.md` | 구현 실구동 검증 |
| `unified_skill_git_project/subagent_review_stale_cleanup_issue.md` | `Works/stale_cleanup/walkthrough.md` | 리뷰 + 대응 완료 |
| `skillization_plan.md` | `Works/skillization/implementation_plan.md` | 착수 전 계획서 |

> **`portability_analysis/` 가 둘로 갈린다.** 상위 파일은 분석(`Analysis/`), 하위 폴더는 작업 전 과정(`Works/`)이다.
> 폴더 이름만 보고 통째로 옮겼다면 틀렸을 자리다.

### 3.4 `System_Design/` 로 (자체 아키텍처 설계) — 1건

| 현재 | 새 위치 |
|---|---|
| `unified_skill_git_project/typed_manifest_design.md` | `System_Design/typed_manifest_design.md` |

- **근거**: 체계 **v7.6** 이 도구형에 `System_Design/` 을 **조건부로 열었다**(§7 결정 2의 결과).
- **조건 확인**: (1) 설계 문서가 **실재한다**(rev.17까지 개정된 정본) (2) **단층으로 둔다** — `SDD_Top`/`sub` 로 나누지 않는다.
- **`Implementation/` 은 만들지 않는다** — 그 자리는 `Works/<issue>/` 가 맡는다.

### 3.5 `Decisions/` 로 (왜 그렇게 정했나 — 박제) — 1건

| 출처 | 새 위치 |
|---|---|
| `change_contract/design_and_usage.md` 의 **결정 부분** | `Decisions/0001_change_contract_design.md` |

### 3.6 제자리 유지

| 파일 | 판단 |
|---|---|
| `documentation_system.md` | **루트 유지 (명시적 예외)** — §7 결정 1 |
| `documents_system.png` | 루트 유지 — 위 문서가 원 초안으로 참조한다 |
| `Analysis/output_format_token_cost.md` · `Reference/claude_memory_system.md` | 이미 제자리 |

### 3.5 신규 생성 — 상시 문서

| 파일 | 수명주기 | 내용 |
|---|---|---|
| `README.md` | [갱신] | 문서 지도(진입점). 체계 §3.11 형식 |
| `Project_Task.md` | [누적] | 프로젝트 전체 이력·예정. 한 줄 + 링크 |
| `glossary.md` | [누적] | 용어 정본 |
| ~~`metrics.md`~~ | — | **이번 범위 밖** — 생성기(`update_metrics.py`)를 먼저 만들어야 한다(체계 §4.5.5) |

---

## 4. 분해가 필요한 문서 — 1건

| 문서 | 섞여 있는 것 | 분해 후 |
|---|---|---|
| `change_contract/design_and_usage.md` | (1) **왜 이렇게 만들었나**(결정·버린 대안) (2) **내부 동작**(현재 어떻게 생겼나) | (1) → `Decisions/0001_change_contract_design.md` **[박제]**<br>(2) → `Reference/change_contract_internals.md` **[갱신]** |

- **왜 갈라야 하나**: 두 부분의 **수명주기가 다르다**(체계 §5).
  내부 동작은 구현이 바뀌면 고쳐야 하고, 결정 근거는 고치면 **그때의 판단이 거짓이 된다.**
- **주의**: 이 문서는 스스로 *"`SKILL.md` 은 운영 매뉴얼, 본 문서는 왜와 내부 동작"* 이라 밝히고 있다.
  **`Guide/` 로 보내지 않는다** — 절차서는 `SKILL.md` 가 정본이다(SSOT).
- **확신도**: 분해 필요성은 확인된 사실(머리글이 두 성격을 명시). 분해 지점은 실제 본문을 열어 정한다.

---

## 5. 🔴 외부 참조 — 가장 큰 위험

`documents/` 를 가리키는 파일이 **repo 안에만 20개**다.

```text
plugin.json · manifest.yaml · README.md · CLAUDE.md · CHANGELOG.md · HANDOVER.md
install/install.ps1 · install/bootstrap_profile.ps1 · adapters/… · profiles/…
skills/change-contract/SKILL.md · skills/wiki-compile/… · skills/wiki-consult/…
wiki/concepts/… (4건)
```

**`documentation_system.md` 는 repo 밖에서도 참조된다** — 이것이 §7 결정 1 의 근거다.

| 참조하는 곳 | 성격 |
|---|---|
| 작업공간 `CLAUDE.md` · `GEMINI.md` | 🔴 **자동 로드 파일**(원칙 [28]·변경이력) |
| `triangle_game/CLAUDE.md` · `documents/README.md` · `glossary.md` | 다른 저장소 |
| `triangle_game/documents/Works/*` (4건) | 다른 저장소 |
| `firebase_proj/documents/README.md` · `triangle_game/hosting/documents/README.md` | 🔴 **push-back 대상 sub repo** |
| `session_handoff/2026-07-28_doc-system.md` | 작업공간 문서(git 밖) |

- **결과**: 이 문서를 옮기면 **다른 저장소 3곳의 참조를 함께 고쳐야** 하고, sub repo 는 push-back 까지 필요하다.

---

## 6. 🔴 착수 차단 요소

| # | 차단 | 해소 방법 |
|---|---|---|
| 1 | **미커밋 8건** (`ai_agent_skills`) | 커밋 먼저. 그래야 되돌릴 태그가 의미를 갖는다 |
| 2 | 되돌릴 태그 없음 | 커밋 후 `pre-doc-migration-ai-skills` 태그 |

> **`triangle_game` 때 태그를 만들지 않아 실제로 곤란했다** — 세션 런북이
> *"`pre-doc-migration` ⚠️ 만들지 않았다"* 라고 기록하고 있다. 같은 실수를 반복하지 않는다.

---

## 7. 착수 전 결정 4건 — ✅ **전부 확정 (2026-07-29)**

| # | 쟁점 | 결정 | 결과 |
|---|---|---|---|
| 1 | `documentation_system.md` 이동 | **루트 유지** | 참조 수정 0건. 예외임을 `README.md` 와 체계 부록 A 에 명시 |
| 2 | `typed_manifest_design.md` 위치 | 🔴 **체계를 고친다** | **v7.6** — 도구형에 `System_Design/` **조건부** 허용 |
| 3 | 폐기·미결 문서 3건 | 권고안대로 | §7.3 |
| 4 | `metrics.md` | **범위 밖** | 생성기가 먼저다 |

> **결정 2 는 이 프로젝트 밖으로 영향이 나간다.** 체계 본문이 바뀌었으므로
> `md_to_video`·`Dev_Wiki` 등 다른 도구형 프로젝트도 같은 선택지를 갖게 된다.
> 그래서 **조건 둘**을 함께 달았다 — (1) 실재할 때만(빈 폴더 금지) (2) 단층(`SDD_Top`/`sub` 없음).

### 7.1 결정 1 — `documentation_system.md` 는 루트에 둔다

| 안 | 내용 | 판정 |
|---|---|---|
| **A** | **루트 유지** — 명시적 예외로 문서화 | ✅ **채택** |
| B | `Guide/documentation_system.md` 로 이동 | 미채택 |

- **근거 셋**:
  1. 이것은 **`ai_agent_skills` 의 문서가 아니라 작업공간 전체의 규칙서**다. 프로젝트 문서 분류의 대상 밖이다.
  2. 체계 §11 이 *"전문: <이 문서의 경로>"* 를 **자동 로드 파일에 넣으라**고 요구한다 → **경로 안정성이 요구사항**이다.
  3. 이동 이득이 작다 — 규칙서 하나를 `Guide/` 에 넣는다고 찾기가 쉬워지지 않는다.
- **대가**: 체계 §2 의 문서 지도에 없는 파일이 루트에 남는다 → **`README.md` 에 예외로 적어 상쇄**한다.

### 7.2 결정 2 — 체계를 고쳐 `System_Design/` 을 연다 (v7.6)

- **문제**: `typed_manifest_design.md` 는 **살아 있는 아키텍처 정본**(rev.17)인데 도구형에 놓을 자리가 없었다.
- **버린 대안**: `Reference/`(조회용이라 성격 어긋남) · `Guide/`(절차서가 아님) · 이 프로젝트만 예외(설명되지 않는 예외가 생김).
- **채택 이유**: 도구형은 *"제품이 아니라서"* MRS 가 없는 것이지 *"구조가 없어서"* 가 아니다.
  배포기·생성기·규약 도구는 **자체 아키텍처를 갖는다.**
- **선행 작업**: 체계 §1.1 개정 + 변경이력 — **완료**(v7.6, 2026-07-29).
- **확신도**: 체계 개정은 **완료된 사실**. 다른 도구형 프로젝트에 미칠 영향은 **아직 미검증**이다.

### 7.3 결정 3 — 폐기·미결 문서

| 문서 | 상태 | 결정 |
|---|---|---|
| `unified_structure_report.md` | *"[폐기 2026-06-14] 이력 보존용"* | `Analysis/unified_structure_draft_deprecated.md` — **폐기 표시 유지** |
| `mcp_integration_design_review.md` | *"의사결정 대기"* | `Works/mcp_integration/implementation_plan.md` |
| `manifest_design_improvements.md` | *"개선 사항 반영 대기"* | `Analysis/manifest_design_review.md` |

- **폐기 문서를 남기는 이유**: *"왜 이 방식을 안 쓰나"* 의 근거다. 지우면 같은 안이 다시 제안된다.
- **미결 검토안이 `Decisions/` 가 아닌 이유**: `Decisions/` 는 **박제**다. **결정되지 않은 것을 박제하면 안 된다.**

### 7.4 결정 4 — `metrics.md` 는 범위 밖

- **근거**: 손으로 적은 `metrics.md` 는 체계 §4.5 가 **금지**한다. 생성기(`update_metrics.py`)가 먼저다.
- **후속**: 별도 작업으로 남긴다.

---

## 7-A. (참고) 결정 이전의 선택지 검토

### 결정 1: `documentation_system.md` 를 옮길 것인가

| 안 | 내용 | 대가 |
|---|---|---|
| **A** (권고) | **루트 유지** — 명시적 예외로 문서화 | 체계 §2 의 문서 지도에 없는 파일이 루트에 남는다 |
| B | `Guide/documentation_system.md` 로 이동 | **저장소 3곳 + 자동 로드 파일 2개**의 참조를 고쳐야 한다. sub repo 는 push-back 필요 |

- **A 를 권하는 근거 셋**:
  1. 이것은 **`ai_agent_skills` 의 문서가 아니라 작업공간 전체의 규칙서**다. 프로젝트 문서 분류의 대상 밖으로 보는 것이 자연스럽다.
  2. 체계 §11 이 *"전문: <이 문서의 경로>"* 를 **자동 로드 파일에 넣으라**고 요구한다 → **경로 안정성이 요구사항**이다.
  3. 이동 이득이 작다 — 규칙서 하나를 `Guide/` 에 넣는다고 찾기가 더 쉬워지지 않는다.
- **확신도**: 참조 개수는 확인된 사실. *"이득이 작다"* 는 판단이다.

### 결정 2: `typed_manifest_design.md` 를 어디에 둘 것인가

**이것이 체계와 현실이 어긋나는 유일한 지점이다.**

- **문제**: 이 문서는 **살아 있는 아키텍처 설계 정본**(개정 이력 rev.17까지)인데,
  **도구형 프로파일은 `System_Design/` 을 제외**한다(체계 §1.1).

| 안 | 내용 | 대가 |
|---|---|---|
| **A** (권고) | `Reference/typed_manifest_design.md` | *"조회용"* 이라기엔 설계 문서다. 이름과 성격이 어긋난다 |
| B | 도구형에 **`System_Design/` 을 예외 채택** | 체계 §1.1 을 이 프로젝트에서 깬다. 다른 도구형 프로젝트에 선례가 된다 |
| C | `Guide/` | 절차서가 아니다. 더 어긋난다 |
| D | **체계를 고친다** — 도구형에도 `System_Design/` 허용 | 영향이 이 프로젝트 밖으로 나간다 |

- **A 를 권하는 근거**: `Reference/` 는 **갱신형**이라 수명주기가 맞다. 위치보다 수명주기가 어긋나는 편이 더 위험하다.
- **다만 D 가 옳을 수도 있다**: 도구형이라도 **자체 아키텍처가 있는 프로젝트**는 존재한다.
  이 프로젝트가 그 첫 사례이고, `md_to_video`·`Dev_Wiki` 도 같은 문제를 만날 수 있다.
- **확신도**: 🔴 **낮음** — 넷 중 어느 것도 명백히 옳지 않다. **사용자 판단이 필요하다.**

### 결정 3: 폐기·미결 문서 2건을 어떻게 할 것인가

| 문서 | 상태 | 선택지 |
|---|---|---|
| `unified_structure_report.md` | *"[폐기 2026-06-14] 이력 보존용"* 이라고 **본문이 스스로 밝힘** | **A** `Analysis/` 에 폐기 표시 유지 / **B** 삭제(git 이력에 남는다) |
| `mcp_integration_design_review.md` | *"의사결정 대기"* — **아직 미결** | **A** `Decisions/` (박제인데 미결이라 어긋남) / **B** `Works/mcp_integration/implementation_plan.md` / **C** `Analysis/` |
| `manifest_design_improvements.md` | *"개선 사항 반영 대기"* — 검토 의견 | **A** `Analysis/` / **B** `Works/` 로 묶기 |

- **권고**: 순서대로 **A · B · A**.
  - 폐기 문서는 **남긴다** — *"왜 이 방식을 안 쓰나"* 의 근거다.
  - 미결 검토안은 `Decisions/` 가 아니다 — **결정되지 않은 것을 박제하면 안 된다.**
- **확신도**: 중간. 세 건 모두 뒤집어도 큰 손해가 없다.

### 결정 4: `metrics.md` 를 이번에 만들 것인가

| 안 | 내용 |
|---|---|
| **A** (권고) | **범위 밖** — 생성기(`update_metrics.py`)를 먼저 만들어야 한다(체계 §4.5.5) |
| B | 이번에 생성기까지 함께 만든다 |

- **A 근거**: 손으로 적은 `metrics.md` 는 체계가 **금지**한다(§4.5). 생성기 없이 만들면 규칙 위반이다.

---

## 8. 절차 (체계 §10.2)

| 단계 | 작업 | 주체 |
|---|---|---|
| 1 | **커밋 + 태그** `pre-doc-migration-ai-skills` | 🔴 **사용자** (`[3.11]`) |
| 2 | `documents/` → `documents_backup/` **복사** | AI |
| 3 | 새 체계로 **재작성** (§3·§4) | AI |
| 4 | **검증** — §9 | AI |
| 5 | **외부 참조 갱신** — §5 의 20개 + repo 밖 | AI |
| 6 | `documents_backup/` **삭제** | AI |

> **6단계를 빠뜨리지 않는다.** `triangle_game/documents_backup/` 이 **아직 남아 있다** —
> 같은 실수의 실물 증거다. 남기면 *"어느 쪽이 정본인가"* 혼란이 생긴다.

---

## 9. 검증 체크리스트 (체계 §10.4)

| # | 확인 | 방법 |
|---|---|---|
| 1 | 다루지 않은 원본이 없는가 | `documents_backup/` 파일 목록 **27건** 대조 |
| 2 | 깨진 링크가 없는가 | E3 검사 — **코드 펜스 안은 제외**(2026-07-29 오탐 사례) |
| 3 | 외부 참조가 살아 있는가 | `grep -rn "documents/"` 를 **작업공간 전체**에 |
| 4 | frontmatter 가 모두 붙었는가 | `type`·`updated`·`status` 누락 검사 |
| 5 | 빈 폴더가 없는가 | 체계 §1.1 이 금지 |
| 6 | W2 모호 폭 문자 | 갱신형 문서만. **박제·변경이력 구역은 그대로** |

---

## 10. 되돌리는 법

| 상황 | 방법 |
|---|---|
| 전체 취소 | `git reset --hard pre-doc-migration-ai-skills` |
| 일부만 확인 | `git show pre-doc-migration-ai-skills:documents/<경로>` |
| 작업 중 참조 | `documents_backup/` (6단계 전까지 존재) |

---

## 용어 요약표 (`[17]`)

| 용어 | 쉬운 설명 |
|------|-----------|
| 도구형 | 개발자 자신이 쓰는 도구·규약 프로젝트. V-model 단계 폴더를 갖지 않는다 |
| 재분류 | 폴더 이름이 아니라 **내용**을 보고 문서 위치를 다시 정하는 일 |
| 분해 | 한 파일에 든 설계·결정·검증을 **수명주기가 달라** 나누는 일 |
| 수명주기 | 그 문서를 어디까지 고쳐도 되는가 — 갱신 / 누적 / 박제 |
| 박제(immutable) | 한 번 쓰면 고치지 않는 문서 |
| SSOT | 한 사실의 유일한 원본. 나머지는 링크만 건다 |
| push-back | 통합 저장소의 하위 디렉토리를 원래 저장소로 되돌려 보내는 것 |
| E3 | 깨진 상대 링크를 잡는 서식 검사 코드 |
| W2 | 모호 폭 문자(`①`)를 잡는 서식 경고 |
| 되돌릴 태그 | 마이그레이션 직전 상태를 가리키는 git 태그. 없으면 통째로 되돌리지 못한다 |
