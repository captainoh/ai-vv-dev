---
type: phase
updated: 2026-11-12
status: closed
tag: t622058660467
---

## Phase 168 — hook 기록의 자리를 원래 작업 폴더 옆으로 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r281039382772--> · 앞 Phase [167](phase_167.md)<!--r995033735305--> · 묶음 [W2 계획서](../../../../Works/hook_log_home/work_plan.md)<!--r382887529695--> 3.2 절 |
| **대기열** | `Q-402` · `Q-408` |
| **이행** | 설계 [DD-RM-72]<!--r405974970011--> — 요구 [SR-39]<!--r152053730242--> · [SR-45]<!--r779814695026--> |
| **변경 대상** | `hooks/harness.py` · `hooks/surface_check_notice.py` · 시험 — 짝 Phase: [answer_checker 83](../../answer_checker/feature_task/phase_83.md)<!--r791215390264--> · [surface_checker 231](../../surface_checker/feature_task/phase_231.md)<!--r907822755941--> |
| **상태** | 닫았다(2026-11-12) — 완료 690차 · 판은 안 올림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/hook_log_home/work_task.md)<!--r274376867304--> 이 갖는다.

### 1. 무엇을 했나

- `harness.original_folder(start)` — `start` 가 든 저장소의 원래 작업 폴더: `git rev-parse --show-toplevel --git-common-dir` 한 번으로, 공통 `.git` 이 `.git` 폴더면 그 부모 · 아니면 작업 트리 맨 위 · git 이 답하지 못하면 표지 루트 · 그것도 없으면 `None`.
- `harness.log_home(start)` — 그 폴더의 부모. 답변 측정 · 표면 검토 기록의 공용 자리다.
- 표면 hook — `log_file(root)` 가 `log_home(root)/.surface_answers.jsonl` 을 낸다(모르면 종전 `root.parent`). 검사기에 넘기는 `--log` 와 재진입 실패 행이 함께 쓴다 · 재진입 실패 행의 `repo` 는 원래 작업 폴더 이름.
- 시험 `tests/test_log_home.py` 신설 9 — 보통 저장소 · 하위 폴더 · module 루트 · 떼어 낸 작업 폴더 · git 없음 · 표지도 없음 · 쓰는 쪽 셋(`check_answer._log_dir` · 표면 hook · 검사기의 저장소 이름). 고치기 전 코드에서 9 실패.
- 시험 `tests/test_surface_reviewer_guard.py` 의 재진입 묶음 — `subprocess.run` 을 갈아 끼우면 새 git 호출이 «첫 호출» 이 되어 검사기 명령으로 읽혔다 · 기록 자리 함수를 고정해 그 시험이 묻는 것(재진입)만 보게 했다.

## 변경이력

- **2026-11-12 (닫음)** — 닫았다 — 묶음 W2 마감 · 판은 안 올림 · 완료 690차.
- **2026-11-12** — 열었다 · 구현 1.
