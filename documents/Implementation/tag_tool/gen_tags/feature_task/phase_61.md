---
type: phase
updated: 2026-12-05
status: closed
tag: t739521122985
---

## Phase 61 — `--convert-links` 를 고른 파일로 좁힌다(`--file`) (2026-12-05)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [60](phase_60.md)<!--r696341163246--> · 경위: 조율형 — [`Q-561` · `Q-564` 계획서](../../../../Works/convert_links_scope_q561_q564/work_plan.md)<!--r557306179740--> |
| **대기열** | [Q-561](../../../../Project_Task/completed_841_870/entry_2026-12-05_q561_q564_convert_links_scope.md)<!--r775808010567--> |
| **이행** | Tag 도구 설계 [DD-TT-04]<!--r525482671308--> 의 `--file` 문단 — 요구 [SR-260]<!--r774861610766--> |
| **변경 대상** | `scripts/gen_tags.py`(`convert_targets` · `convert_links(only=)` · `convert_anchor_map` · `convert_chosen` · `--file` 인자 · `main` 의 갈래) · `scripts/messages/ko.json` · `scripts/messages/en.json`(알림 일곱) · `tests/test_gen_tags.py`(시험 여덟) · `skills/doc-work/references/tag_generators.md` · `skills/doc-split/SKILL.md`(차례 7) · 안내서 둘(`Guide/invocation_map.md` · `Guide/system_internals/043_generator_deep_dive.md`) |
| **상태** | **닫았다**(2026-12-05) — [완료 852차](../../../../Project_Task/completed_841_870/entry_2026-12-05_q561_q564_convert_links_scope.md)<!--r775808010567--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/convert_links_scope_q561_q564/work_task.md)<!--r328778657138--> 이 갖는다.

### 1. 무엇을 했나

- **고른 파일로 좁힌다** — `--convert-links --file <경로>`(여러 번)는 고른 파일 안의 열쇠 없는 링크에만 열쇠를 붙인다. 경로는 `--root` 상대이고 `.\a\b.md` 꼴도 받는다.
- **먼저 다 맞대고, 그 다음 쓴다** — 경로 하나라도 없거나 전환이 훑지 않는 자리면 아무 파일도 쓰지 않고 그 경로를 알린 채 exit 1 로 끝난다.
  - 근거: 오타가 «0곳 고침» 으로 통과하면 손으로 맞출 링크를 놓친다.
- **«대상 밖» 을 가르는 목록은 훑는 목록 그 자체다** — `convert_targets` 를 전환과 맞대기가 함께 쓴다. 사본을 두지 않는다.
- **사전을 쓰지 않는다** — 좁힌 부름은 전환만 하고 돌아간다(`--apply-refs` 의 «쓰는 모드는 이것 하나만» 과 같은 꼴).
  - 결과: 다음 전체 생성까지 참조 수가 늦게 맞아 `gen_tags --check` 가 운다 — `--refs-only` 와 같은 성질이다. 인자 없는 `gen_tags` 는 사전 «만» 써서 문서를 바꾸지 않으므로, 안내 넷(skill 둘 · 안내서 둘)이 «그 뒤 인자 없이 한 번» 을 말한다(조정자 «Q-561 사전 늦음 — (가)»).
- **`--check` 와 함께면 «붙일 자리: 파일:줄» 만 찍는다** · `--convert-links` 없는 `--file` 은 알리고 exit 1 · `--file` 없이는 종전과 같다.
- **형제 루트 닻 지도를 떼어 냈다** — `run_root` 안에 있던 것을 `convert_anchor_map` 으로 옮겨 두 부름이 함께 쓴다. 동작은 그대로다.

### 2. 시험

`tests/test_gen_tags.py`

| 시험 | 무엇 |
|---|---|
| 고른 파일만 | 고른 문서만 바뀌고 다른 문서와 Tag 사전은 바이트 그대로다 |
| 경로 꼴 | `.\documents\a.md` 도 받는다 |
| 없는 경로 | 고른 다른 파일도 쓰지 않고 exit 1 · 경로와 «아무것도 쓰지 않았다» 가 나온다 |
| 대상 밖 | 있는 파일이라도 훑지 않는 자리면 exit 1 |
| `--check` | 붙일 자리를 «파일:줄» 로 찍고 쓰지 않는다 |
| 전환 없는 `--file` | exit 1 · 아무것도 안 바뀐다 |
| 고르지 않으면 | 두 문서가 함께 바뀐다(종전 동작) |
| 사전은 다음 전체 생성이 | 좁힌 뒤 `--check` 가 1 · 인자 없이 한 번 돌리면 0 · 그 실행은 사전 밖 문서를 바꾸지 않는다 |

## 변경이력

- **2026-12-05 (닫기)** — 닫았다 — 완료 852차(조정자 «Q-561 묶음 닫기 승인» · «Q-561 묶음 들이기 단계 시작»). Claude (Opus 5.5).

- **2026-12-05** — 열었다(코드 층) — 대기열 `Q-561` 안 (다)(조정자 «Q-561 묶음 계획 승인» · «Q-561 사전 늦음 — (가) · 안내서 둘 추가 승인»). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 좁힌 전환 | 링크에 열쇠를 붙이는 일을 사람이 고른 파일에만 하는 것 |
| 사전이 늦게 맞음 | 참조는 고쳤지만 Tag 사전의 참조 수는 다음 전체 실행 때 맞는 상태 |
