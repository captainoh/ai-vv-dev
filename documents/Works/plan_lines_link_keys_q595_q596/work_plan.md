---
type: work_plan
updated: 2026-12-12
status: draft
tag: t193487894845
---

# Feature 계획서의 빠진 Phase 줄과 문서 여섯의 열쇠 없는 링크 `Q-595` · `Q-596` — 계획

> **착수 들이기 때의 첫 꼴이다** — 계획 본문(목적이 살아 있나 · 재현 · 사슬 판정 · 변경 대상 · 시험 · 판 올림 예측 · 필요한 번호 · 물음)은 착수 커밋 «뒤» 에 채우고 멈춤 «가 계획 승인» 에서 선다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-595` · `Q-596` — 착수 때(2026-12-12) 예정 행 둘을 지우고 닻을 이 문서 1 절의 두 소제목으로 옮겼다 · 등록 때의 행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md` 가 갖는다 |
| **이 걸음** | 착수 들이기(2026-12-12 · 조정자 «착수 들이기 시작» 을 기다림) — 다음 멈춤 «가 계획 승인» |
| **변경 대상** | 계획 단계 — `documents/Works/plan_lines_link_keys_q595_q596/work_plan.md` · `documents/Works/plan_lines_link_keys_q595_q596/work_task.md` · `documents/Works/plan_lines_link_keys_q595_q596/walkthrough.md` · `documents/Project_Task.md`(«진행 중» 한 줄 · 착수 때 예정 행 둘 지움).<br>작업 단계 — 계획 승인 때 채운다 |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261212-2` · 가지 `aas-worker-20261212-2` · 바탕 `891f74bbd` · 병렬 가지(묶음 가 · 나 `Q-594` · 다 `Q-593` 과 함께 열림 · 들이기 차례 가 → 나 → 다) |
| **자리 판정** | `doc-place` 1단계 «한 작업의 산물» → `Works/` · 끝나면 더 고칠 것이 없다(1-b단계 «종료된다») · 병렬 묶음의 계획 단계는 `Works/<issue>/` 에 둔다(규격 [묶음병렬]<!--r397045887537-->) |
| **진척** | [work_task.md](work_task.md)<!--r849879406859--> · 결과는 [walkthrough](walkthrough.md)<!--r188312992092--> |
| **작성** | 2026-12-12 · Claude Opus 5.5(작업자 AI 세션 · 떼어 낸 작업 폴더) |

---

## 1. 대기열 — 무엇을 바라나

### 1.1 `Q-595` — Feature 계획서 변경이력의 빠진 줄 둘 [Q-595]<!--t890830277232-->

**대기열 행의 요지**(행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md`):

- `Implementation/skills/doc_procedure/feature_plan.md` 에 Phase 320 줄 · `Implementation/rule_monitoring/doc_checker/feature_plan.md` 에 Phase 330 줄이 없다.
- Phase 를 열고 닫은 일이 그 Feature 계획서 쪽에서 안 보인다.
- 트리거: 두 Feature 계획서 가운데 하나를 다른 일로 고칠 때 · 또는 사람이 열 때.
- 방안: 각 계획서 변경이력에 그 Phase 를 연 날짜 줄을 더한다 — 날짜는 Phase 파일 frontmatter 와 git 이력에서 뽑는다.

### 1.2 `Q-596` — 문서 여섯의 열쇠 없는 링크 [Q-596]<!--t484721804133-->

**대기열 행의 요지**(행 전문은 커밋 `891f74bbd` 의 `documents/Project_Task.md`):

- `gen_tags --convert-links` 가 고칠 자리가 여섯 문서에 남아, 그 명령을 돌리는 작업마다 계획 밖 파일이 되어 되돌리게 된다.
- 여섯: `Analysis/aas_series/04_usage_workflow.md` · `Analysis/aas_series/04a_obsidian_plugins.md` · `Works/aas_parallel_token_usage/walkthrough.md` · `Works/aas_parallel_token_usage/work_plan.md` · `Works/aas_series_guide_03_tag_changing_docs/work_plan.md` · `Works/short_form_trace_id_q563/work_task.md`.
- 트리거: 사람이 열 때 — 늦어도 `--convert-links` 를 돌리는 다음 작업 «앞».
- 방안: 여섯만 `--file` 로 좁혀 돌리고, 박제 문서(`walkthrough` · 닫힌 계획서)의 링크 열쇠는 글을 안 바꾸는 표기라 박제를 깨지 않는지 먼저 판정한다.

**사람의 원문**(2026-12-12 · 조정자 전달): «세 묶음 병렬로» · «일곱 모두 띄워».

**조정 쪽 판단**(사람의 원문이 아니다): 묶음 가 = `Q-595` · `Q-596` · 위임 없음 · 들이기 가 → 나 → 다 — 다 묶음 `Q-593` 의 판 걸음이 `--convert-links` 를 돌리기 전에 `Q-596` 이 들어가야 한다.

## 변경이력

- **2026-12-12** — 최초 작성(착수 들이기의 첫 꼴 · Claude Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 착수 들이기 | 병렬 묶음이 계획서를 쓰기 전에 «진행 중» 한 줄과 작업 문서 첫 꼴만 원래 작업 폴더에 먼저 넣는 걸음 |
| 링크 열쇠 | 링크 뒤에 붙는 숨은번호(`<!--r…-->`) — 파일이 옮겨도 Tag 사전이 새 자리를 잇는다 |
| 닻 | 문서 안 한 자리를 가리키는 숨은번호(`<!--t…-->`) |
| 박제 | 한 번 쓰면 고치지 않는 문서 — 고치면 그때의 사실이 거짓이 된다 |
