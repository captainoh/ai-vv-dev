---
type: phase
updated: 2026-12-11
status: closed
tag: t615279884638
---

## Phase 320 — skill 설명 20 개를 «무엇을 · 언제» 가 앞에 오는 꼴로 줄인다 (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r682138365086--> · 앞 Phase [319](phase_319.md)<!--r340217086494--> |
| **조율** | [skill_desc_budget_q582 계획서](../../../../Works/skill_desc_budget_q582/work_plan.md)<!--r634580022741--> — 병렬 묶음 마(들이기 순서 둘째) |
| **이행** | 스킬 설계 [스킬구성]<!--r375666842708--> 의 `description` 행 — 요구 [SR-265]<!--r949490439210--> · 대기열 `Q-582` |
| **변경 대상** | `skills/<이름>/SKILL.md` 20 개의 frontmatter `description`(본문은 그대로) · 안내 `Guide/workflow.md` 5.1 절 한 줄 · 이 파일 · 진입점 색인(생성기) |
| **상태** | 닫았다(2026-12-11 · 작업 단계 마침) — 배포는 들이기 단계에서 원래 작업 폴더의 `sync_all` |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261211-5` |

### 무엇을 하나 — 고치기 전에 적는다(2026-12-11)

- **까닭**: 설명이 길어 목록 예산이 넘치면 앞부분만 남는다(2026-12-11 관찰). 새 `검사 D73` 은 처음 돌렸을 때 19 개를 짚었다.
- **고칠 것**: 영어 첫 문장(무엇을) · `Use when …` · 우리말 `사용 시점 —` 한 줄. 상한 안 · `when_to_use` 없음.
- **바꾸지 않는 것**: skill 이름 · 본문 절차 · 배포 방식 · `pilot-hello`(대조군 — [ADR-0010](../../../../Decisions/0010_pilot_hello_spec_exemption.md)<!--r340398109046--> · 이미 상한 안).

### 1. 무엇을 했나

- 20 개의 설명을 바꿨다 — 빼낸 경고 · 근거 · 경위가 본문에 있는지 skill 마다 맞댔다. 없는 것은 없었다 — 본문으로 옮긴 문장은 없다.
- `pandoc-slide-optimizer` 와 `wiki-*` 둘은 블록 값(`>-`)을 따옴표 한 줄로 바꿨다 — 모든 frontmatter 가 YAML 로 읽힌다(확인).
- 부를 때를 가르는 경고는 설명에 짧게 남겼다 — `doc-adopt` «이미 알면 그 skill 을 바로 부른다» · `doc-coordinate` «세션 하나면 부르지 않는다» · `doc-seed` / `doc-migrate` 가 서로를 가리킨다 · `wiki-compile` 의 `restore_wiki.py` 먼저.

## 변경이력

- **2026-12-11** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-skills.doc_procedure-320` · 조정자 전달). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 설명(description) | skill frontmatter 의 한 값 — 부르기 전부터 늘 목록에 실려 모델이 부를지 정한다 |
| 대조군 | 배포가 되는지만 보려고 두는 skill — 규격에서 면제된다 |
