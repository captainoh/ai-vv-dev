---
type: phase
updated: 2026-12-11
status: closed
tag: t315482627443
---

## Phase 331 — `검사 D73` 이 skill 설명의 길이를 잰다 (2026-12-11)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [329](phase_329.md)<!--r105369511933--> · 330 은 같은 날 다른 묶음 몫 |
| **조율** | [skill_desc_budget_q582 계획서](../../../../Works/skill_desc_budget_q582/work_plan.md)<!--r634580022741--> — 병렬 묶음 마(들이기 순서 둘째) |
| **이행** | 감시 설계 [DD-RM-104]<!--r489399932377--> «skill 의 설명이 정한 길이를 넘었다» — 요구 [SR-265]<!--r949490439210--> · 대기열 `Q-582` |
| **변경 대상** | `scripts/check_docs.py`(`MAX_SKILL_DESC_CHARS` · `Thresholds.skill_desc_chars` · `skill_description` · `check_skill_desc` · `run` · `run_one` · 코드 목록 둘) · `scripts/messages/ko.json` · `en.json`(`D73` 셋) · `tests/test_check_d62_d64.py` · 규격 `051_checks.md` 한 행 · 안내 `system_internals.md` · `invocation_map.md` · 참고 `claude_structure.md` · `skills/doc-verify/SKILL.md` §3 한 행 · 이 파일 · 진입점 색인(생성기) |
| **상태** | 닫았다(2026-12-11 · 작업 단계 마침) — 판 표기(`CODE_SINCE` · 규격 행의 판)는 들이기 단계의 판 올림에서 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261211-5` |

### 무엇을 하나 — 고치기 전에 적는다(2026-12-11)

- **까닭**: skill 목록 예산이 넘치면 설명이 앞부분만 남는데(2026-12-11 관찰 — 21 개 중 7 개가 앞 52~59자만), 설명 길이를 재는 장치가 없었다.
- **고칠 것**: `검사 D64` 옆에 같은 꼴의 문서 단위 검사 하나 — frontmatter `description` 의 글자 수가 `skill_desc_chars`(기본 400)를 넘으면 그 skill · 글자 수 · 상한을 알린다.
- **바꾸지 않는 것**: `검사 D64`(본문 분량) · 설명의 «꼴»(기계가 재지 않는다 — [DD-RM-104]<!--r489399932377-->).

### 1. 무엇을 했나

- `check_skill_desc` — `SKILL_BODY` 자리만 · 설명이 없으면 침묵 · 글자로 잰다. `run` 과 `run_one` 이 같은 자리에서 부른다.
- `skill_description` — 따옴표 한 줄 · 맨 값 · `>` · `|` 블록 값을 한 문자열로 읽는다(`doc.frontmatter` 는 블록의 뒷줄을 잃는다).
- 시험 열 — 넘으면 뜸 · 이하 침묵 · 글자로 잼 · 블록 값 · 설명 없음 · 곁 문서와 `skills/` 밖 · 기본 상한 · 설정 파일 · `skills/` 없는 저장소 · 편집 순간과 일괄이 같음.
- 처음 돌렸을 때 우리 skill 19 개가 상한을 넘었다 — 설명을 고친 쪽은 [Phase 320](../../../skills/doc_procedure/feature_task/phase_320.md)<!--r615279884638--> 이다.

## 변경이력

- **2026-12-11** — 열었다 · 고쳤다 · 닫았다(작업 단계 마침) — 번호는 장부(`Phase-rule_monitoring.doc_checker-331` · 조정자 전달). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| skill 목록 예산 | Claude Code 가 skill 이름과 설명을 늘 싣는 자리의 글자 한도 — 넘치면 덜 불린 skill 부터 설명이 잘린다 |
| 문서 단위 검사 | 파일 하나로 판정이 끝나 편집 순간과 일괄 검사가 같은 답을 내는 검사 |
