---
type: changelog_entry
updated: 2026-09-25
status: reviewed
tag: t271174415949
---

# 2026-09-25 · v8.237 — 새 Phase 번호를 `gen_work_task_index.py --next` 가 답한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `042_non_chain.md` 의 [Phase분할]<!--r781179298565--> 표 · `scripts/gen_work_task_index.py` |
| **색인** | [`CHANGELOG.md`](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 변경이다 |
| **경위** | [`phase_number_issue`](../../Works/phase_number_issue/work_plan.md)<!--r980864089618--> · 대기열 `Q-272` |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 네 갈래 중 **«쓸 수 있는 것이 늘었다»** 가 예다.
Phase 색인 생성기에 **다음 빈 Phase 번호**를 답하는 모드가 생겼고, 규격이 «번호는 그 도구로 받는다» 를 적었다.
따르는 쪽도 이 도구를 부른다.

## 무엇이 바뀌었나

| 어디 | 무엇 |
|---|---|
| `gen_work_task_index.py --next <Feature>` | 그 Feature 의 Phase 파일 번호를 **숫자로** 세어 최대 + 1 과 그 경로를 답한다. Feature 폴더 · 진입점 · Phase 폴더 어느 것이나 받는다 |
| [체계 §4.13.3]<!--r781179298565--> 표 | **«번호를 고를 때 — `--next` 가 답한다»** 한 행 |
| skill `doc-impl` §4 · `doc-work` §2.2 | 그 도구로 번호를 받는다는 한 줄 · 가리킴 |

**왜** — `ls` 는 사전순이라 `phase_99` 를 끝으로 보여 **이미 있는 `phase_100`** 을 고르게 한다.
2026-09-19 에 그렇게 골라 같은 이름으로 쓰자 옛 Phase 100 이 사라졌다.

## 따르는 쪽이 할 일

**이행 없음 — 새 모드가 생겼다.** 검사가 새로 울지 않고 기존 표기도 그대로다.

- 새 Phase 를 만들 때 `python <ai_agent_skills>/scripts/gen_work_task_index.py --root <저장소> --next <Feature>` 로 번호를 받는다.
