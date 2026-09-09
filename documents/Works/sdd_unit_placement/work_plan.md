---
type: work_plan
updated: 2026-09-02
status: closed
tag: t336863453420
---

# `SDD` 의 층을 «`Unit` 이 있나» 로 가른다 — 계획서

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **성격** | **조율형**([체계 §4.8.8](../../documentation_system/042_non_chain.md)) — 몫이 넷으로 갈린다 |
| **변경 대상** | 03a_chain.md §3.4 · 01_scope.md §1.1 · 02_map.md §2 · 04_format.md §4.2 · 05_lifecycle.md |
| **판정** | [ADR-DS-0022](../../documentation_system/Decisions/ADR-DS-0022_sdd_sub_by_unit.md)<!--r113328883545--> |
| **계기** | 사용자 지적 — *「기준은 sub unit 이 있는가이다」*(2026-09-02) |
| **진척** | [work_task.md](work_task.md)<!--r674117621381--> · **결과** [walkthrough.md](walkthrough.md)<!--r889375625898--> |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음**

---

## 1. 왜 하나

체계 §4.4 가 `SDD` 경로를 **유형별로** 갈랐는데, 세 줄이 전부
**「`Unit` 이 있으면 `sub/`」로 설명된다.** 유형은 대리 변수였고 이 저장소에서 근사가 깨졌다 —
도구형인데 `Implementation/` 에 Unit 이 **다섯**이다.

🔴 **같은 절의 자식(§3.4.1)은 이미 옳게 적혀 있었다.** 고칠 것은 새 규칙이 아니라 **어긋남**이다.

## 2. 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| 1 | 규정 개정 · ADR · 변경로그 | `Implementation/documentation_system/doc_rules/phase_150` |
| 2 | 실물 이동 · 이름 통일 · 링크 | **여기**(`Works/`) |
| 3 | `_section_ids()` 경로 결합 해제 | `Implementation/rule_monitoring/doc_checker/phase_189` |
| 4 | `doc-sdd/SKILL.md` 경로 표 | `Implementation/skills/doc_procedure/phase_180` |

## 3. 이름 대응

| 지금 | 옮길 자리 |
|---|---|
| `typed_manifest_design.md` | `010_SDD_deploy.md` |
| `skill_layer_design.md` | `030_SDD_skills.md` |
| `rule_monitoring_design.md` | `020_SDD_rule_monitoring.md` |
| `documentation_system_design.md` | `040_SDD_documentation_system.md` |
| `tag_tool_design.md` | `050_SDD_tag_tool.md` |

분할 폴더는 **진입점 옆**으로 따라간다.

## 4. 범위 밖 — 별도 물음 둘

- **`Q-198`** — `Implementation/<Unit>/` 폴더 이름의 **대소문자 혼용**. 파급이 이번만큼 크다.
- **`Q-199`** — 새 규칙의 **기계 강제**. 지금은 문서에 세우는 것이 먼저다.

둘 다 [Project_Task](../../Project_Task.md)<!--r589388193006--> §2 에 등록했다(2026-09-02).

## 변경이력

- **2026-09-02** — 작성. 착수와 종료가 같은 세션이다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 대리 변수 | 재고 싶은 값 대신 **맞히기 쉬운 값**으로 대신 재는 것 |
| 조율형 | 한 작업의 몫이 **여러 자리**로 갈릴 때 쓰는 `Works` 형태 |
