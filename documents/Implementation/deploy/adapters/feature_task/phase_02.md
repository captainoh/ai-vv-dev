---
type: phase
updated: 2026-11-20
status: closed
tag: t986129979563
---

## Phase 02 — 변환 어댑터의 안내를 설치 때 고른 언어로 `Q-509` 구현 묶음 2-2 (2026-11-20)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r174149657386--> · 조율 [묶음 2-2 계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> |
| **대기열** | `Q-509 의 일부` |
| **이행** | 설계 [DD-TM-14]<!--r171647537070--> — 요구 [SR-226]<!--r269511672715--> |
| **변경 대상** | `adapters/agent_md_to_codex_toml/handler.ps1` · `adapters/claude_hooks_to_codex/handler.ps1` · `adapters/claude_hooks_to_antigravity/handler.ps1` · `adapters/lib/hook_python.ps1` · `tests/test_codex_hooks_transform.py` · `tests/test_antigravity_hooks_transform.py` |
| **상태** | 닫았다(2026-11-20) — 완료 795차 · 판 그대로(`v8.318`) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261120-e` |

### 조정 기록

조정 기록과 사람의 결정은 조율의 [계획서](../../../../Works/multilingual_installer_language/work_plan.md)<!--r142606992304--> «결정» 표와 [진척](../../../../Works/multilingual_installer_language/work_task.md)<!--r700608199094--> 이 갖는다.

### 1. 무엇을 하나

- 어댑터는 `install.ps1` 이 고른 언어를 인자로 받아 같은 사전 읽기 함수로 안내를 낸다(사람 «가) 인자로 받기») — project 차례를 다시 구하지 않는다.
- 생성물(변환 결과 파일)의 내용은 그대로다 — 바뀌는 것은 화면 안내뿐이다.

### 2. 결과

- 변환 어댑터 셋이 `-Language` 를 받아 같은 사전 읽기 함수로 안내를 낸다 — 배포기가 고른 언어를 그대로 쓴다(사람 «가) 인자로 받기» · 설계 문장 고침 승인 «사슬 두 곳 승인 · ADR 가»).
- 공용 파일 `hook_python.ps1` 의 알림도 사전으로 옮겼다 · 생성물(변환 결과 파일)의 내용은 그대로다.
- 변환 시험 둘의 «공백» 단언을 이름 단언으로 바꿨다 — 종전 단언은 오류 출력에 우연히 섞인 한국어로 통과하고 있었다(2026-11-20).

### 변경이력

- **2026-11-20 (2차)** — 결과를 채우고 닫았다 · 완료 795차(Claude Opus 5.5).

- **2026-11-20** — 열었다(Claude Opus 5.5).
