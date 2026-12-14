---
type: work_plan
updated: 2026-12-14
status: closed
tag: t600489279874
---

# 실행하지 않는 공통 규칙 행 `Q-602` · `Q-603` 을 대기열에서 걷는다 — 계획

> **한 줄 요약** — 두 행은 «이 행은 실행하지 않는다» 고 적힌 공통 규칙 행이라 «예정» 에 둘 까닭이 약하다.
> 공통 규칙은 [ADR-0048](../../Decisions/0048_surface_review_pause_experiment.md)<!--r861764277764--> · [ADR-0049](../../Decisions/0049_surface_review_cycle_per_repo.md)<!--r145442941320--> 본문이, 저장소별 행 번호 열넷은 [896차](../../Project_Task/completed_871_900/entry_2026-12-14_q601_first_sweep_close.md)<!--r890352369025--> 의 일곱 저장소 표가 이미 갖는다.
> 두 행을 완료 항목 하나로 닫고(닻 승계), `ADR-0049` 2.1 절 끝의 «저장소별 행이 모두 닫히면 닫는다»(A1)를 사람이 거둔 사실을 그 결정의 변경이력에 적는다 — 본문은 고치지 않는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-602` · `Q-603` — 닫는다(실행 없이 걷는다) |
| **승인** | 사람(2026-12-14 · 조정자 창) «Q-602·603 걷기 : 가 진행 · A1 거둠 · 나-1과 나-2 를 바로 진행하는 것으로 한다.» |
| **이 걸음** | 닫았다(2026-12-14) — [897차](../../Project_Task/completed_871_900/entry_2026-12-14_q602_q603_common_rows_close.md)<!--r787584408617--> · 판 그대로(`v8.348` — 3 절) |
| **변경 대상** | `documents/Project_Task.md`(`Q-602` · `Q-603` 행 지움 · `Q-611` · `Q-612` 의 «공통 규칙은» 가리킴을 닫힌 기록으로) · `documents/Decisions/0049_surface_review_cycle_per_repo.md`(변경이력 한 줄만) · 이 폴더 셋 `documents/Works/surface_common_rows_close_q602/work_plan.md` · `documents/Works/surface_common_rows_close_q602/work_task.md` · `documents/Works/surface_common_rows_close_q602/walkthrough.md` · 새 완료 항목 `documents/Project_Task/completed_871_900/entry_2026-12-14_q602_q603_common_rows_close.md` · 닻 승계로 경로가 붙는 참조 `documents/Works/surface_check_retire_q600/walkthrough.md` · 생성물 `documents/Project_Task/completed_871_900.md` · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md`(바뀌면) |
| **상위** | 없다 — 요구 · 설계 문서를 고치지 않는다(2 절) |
| **사슬 항목** | 없다 |
| **판 올림 예측** | 안 올린다 — 3 절 |
| **필요한 번호** | 없다 — 새 대기열 행을 내지 않는다 · 병렬 가지가 아니다(세션 시작 hook «이 가지는 병렬 가지가 아니다») |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261214-4` · 가지 `aas-worker-20261214-4` · 바탕 `bb98d80ff` · 판 `v8.348` |
| **자리 판정** | `doc-place` 1-b단계 — 끝나면 더 고칠 것이 없다 → `Works/<issue>/` |
| **작은 지시인가** | 아니다 — 완료 항목이 새 파일이라 조건 2(새 파일 없음)에 어긋난다([작은지시]<!--r330907604190-->) |
| **진척** | [work_task.md](work_task.md)<!--r767515479868--> · 결과는 [walkthrough](walkthrough.md)<!--r768141918812--> |
| **작성** | 2026-12-14 · Claude Opus 5.5(작업자 AI 세션 aas-worker-20261214-4) |

---

## 1. 할 일

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | 완료 항목 — 두 행의 공통 규칙 글을 그대로 옮겨 남기고, 닻 `t787584408617`(`Q-602`)을 파일 닻으로 · `t169411816223`(`Q-603`)을 머리글 행으로 승계 | `Project_Task/completed_871_900/` |
| 2 | `Q-602` · `Q-603` 행 지움 · `Q-611` · `Q-612` 의 «공통 규칙은 [Q-60x]» 를 닫힌 기록(완료 항목) · `ADR-0049` 가리킴으로 | `Project_Task.md` |
| 3 | `ADR-0049` 변경이력 한 줄 — «2026-12-14 사람이 거둠 — 원문 3)» · 본문은 그대로 | `Decisions/` |
| 4 | 생성기 · `check_all` · 커밋 · fast-forward · push | — |

**1 에서 글을 옮기는 까닭**: 지우기 전에 그 글이 다른 곳에 있는지 보라는 차례(`doc-work` 곁 문서 `queue_closing.md`)가 있다.
뜻은 결정 기록 둘에 다 있다(결과 보고 1.1 절) — 그래도 저장소별 행이 가리키던 글을 한 자리에서 보이게 완료 항목에 원문 그대로 남긴다.

**2 를 하는 까닭**: `Q-611` · `Q-612` 가 «공통 규칙은 `Q-602`(`Q-603`)» 로 닫힐 번호를 지시형으로 가리킨다 — 닫으면 `검사 D6` 에 걸린다.

## 2. 사슬 문서를 여나 — 열지 않는다

**판정 한 줄**([doc-work §1.3]<!--r194771593753-->) — 시스템이 «하는 일» 이 달라지지 않는다.
대기열 칸 둘을 닫고 결정 기록에 변경이력 한 줄을 더할 뿐이다.
주기 값을 기계가 읽는 자리로 옮기는 일은 이어지는 걸음(나-1 · 판 올림)이 사슬을 판정한다.

## 3. 판 올림 — 안 올린다

규격(`documentation_system/`) · `scripts/` · `hooks/` 를 고치지 않는다([판올림기각]<!--r270071254259-->).

## 변경이력

- **2026-12-14** — 착수(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 공통 규칙 행 | 실행하지 않고 저장소별 행들이 따를 규칙과 링크만 갖던 대기열 행(`Q-602` · `Q-603`) |
| 닻 승계 | 닫는 대기열 행의 숨은 번호를 완료 항목 파일이 이어받는 것 |
| A1 | `ADR-0049` 2.1 절 끝 «공통 규칙 행은 저장소별 행이 모두 닫히면 닫는다» — 2026-12-14 받았다가 같은 날 거뒀다 |
