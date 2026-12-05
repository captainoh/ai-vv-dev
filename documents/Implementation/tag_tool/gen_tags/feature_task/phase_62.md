---
type: phase
updated: 2026-12-05
status: closed
tag: t527012648618
---

## Phase 62 — `--sync-refs` 를 고른 파일로 좁힌다(`--file`) (2026-12-05)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [61](phase_61.md)<!--r739521122985--> · 경위: 조율형 — [`Q-565` 계획서](../../../../Works/sync_refs_scope_q565/work_plan.md)<!--r196280017213--> |
| **대기열** | [Q-565](../../../../Project_Task/completed_841_870/entry_2026-12-05_q565_sync_refs_scope.md)<!--r791877624313--> |
| **이행** | Tag 도구 설계 [DD-TT-04]<!--r525482671308--> 의 `--sync-refs --file` 문단 — 요구 [SR-261]<!--r179329797215--> |
| **변경 대상** | `scripts/gen_tags.py`(`sync_targets` · `sync_refs(only=, left=)` · `match_chosen` · `convert_chosen` · `sync_chosen` · `main` 의 `--file` 갈래 · `run_root` 의 남은 파일 알림) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · `skills/doc-work/references/tag_generators.md` · `skills/doc-split/SKILL.md`(차례 7) · 안내서 셋(`Guide/invocation_map.md` · `Guide/system_internals.md` · `Guide/system_internals/043_generator_deep_dive.md`) |
| **상태** | **닫았다**(2026-12-05) — [완료 853차](../../../../Project_Task/completed_841_870/entry_2026-12-05_q565_sync_refs_scope.md)<!--r791877624313--> |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 [진척](../../../../Works/sync_refs_scope_q565/work_task.md)<!--r903520910924--> 이 갖는다.

### 1. 무엇을 했나

- **고른 파일로 좁힌다** — `--sync-refs --file <경로>`(여러 번)는 고른 파일 안의 열쇠 있는 참조만 사전에 맞추고 Tag 사전은 쓰지 않는다(`--refs-only` 와 같은 갈래로 돌아간다). `--refs-only --file` 도 같은 길이다.
- **남은 파일을 알리고 1** — 맞출 것이 남은 다른 파일은 쓰지 않고, 물음과 같은 꼴(«파일:줄 — 지금 → 맞출» · 파일마다 `DIFF_SHOW` 줄)로 찍은 뒤 수를 알린다. 고른 파일은 쓴 채로 exit 1.
  - 근거: 남은 참조는 추론이 아니라 확정된 고침이라 맞추지 않으면 낡는다 — 조용히 0 이면 `check_all` 10단계에서야 드러난다.
- **«대상 밖» 을 가르는 목록은 훑는 목록 그 자체다** — `sync_refs` 의 두 겹 훑기를 `sync_targets` 로 뽑아 맞추기와 맞대기가 함께 쓴다.
  - 결과: `sync_refs` 본문은 한 겹 깊은 들여쓰기를 그대로 두었다 — 본문을 옮기지 않아 diff 를 작게 했다(주석으로 밝혔다).
- **경로 맞대기를 두 모드가 함께 쓴다** — `convert_chosen` 의 맞대기 몫을 `match_chosen` 으로 떼어 냈다. 훑는 목록만 모드마다 넘긴다. 전환의 동작은 그대로다.
- **사전 재료는 저장소 전체에서 나온다** — 그래서 `sync_chosen` 은 경로를 먼저 다 맞댄 뒤 루트마다 고른 집합을 `run_root` 에 넘긴다. `run_root` 는 그 값을 `getattr` 로 읽는다(손으로 인자 묶음을 만드는 시험이 안 깨진다).
- **짝 판정** — `--file` 은 `--convert-links` · `--sync-refs` 가운데 하나와만 · 둘 다이거나 둘 다 없거나 `--auto-key` · `--suggest-refs` 와 함께면 exit 1 · `--file` 없이는 종전과 같다.
- **알림** — 새 `gen_tags.file_needs_mode` · `gen_tags.file_with_inference` · `gen_tags.sync_left` · `gen_tags.sync_left_hint` · 값만 바꾼 `gen_tags.file_out_of_scope` · `gen_tags.help.file` · 지운 `gen_tags.file_needs_convert`.

### 2. 시험

`tests/test_gen_tags.py`

| 시험 | 무엇 |
|---|---|
| 고른 파일만 · 남은 것 알림 | 고른 문서만 맞추고 남은 문서는 «파일:줄» · 수를 알린 뒤 exit 1 · 남은 문서와 Tag 사전은 바이트 그대로다 |
| 다 고르면 | 남은 것이 없으면 0 · `--refs-only --file` 도 같은 길 · 사전은 그대로 |
| 없는 경로 · 대상 밖 | 아무것도 쓰지 않고 exit 1 — 사전 파일은 맞추기가 훑지 않는 자리다 |
| `--check` | 고른 파일의 고칠 자리와 남은 파일을 갈라 찍고 쓰지 않는다 |
| 추론 · 후보와 함께 | exit 1 · 아무것도 안 바뀐다 |
| 두 모드를 함께 | exit 1 · 아무것도 안 바뀐다 |
| 고르지 않으면 | 두 문서가 함께 바뀐다(종전 동작) |

## 변경이력

- **2026-12-05 (닫기)** — 닫았다 — 완료 853차(조정자 «Q-565 닫기 시작»). Claude (Opus 5.5).

- **2026-12-05** — 열었다(코드 층) — 대기열 `Q-565` 안 (다)(조정자 «Q-565 계획 승인» · «Q-565 SDD 승인»). Claude (Opus 5.5).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 좁힌 맞추기 | 열쇠 있는 참조를 사전에 맞추는 일을 사람이 고른 파일에만 하는 것 |
| 남은 파일 | 고르지 않아 안 맞춘, 맞출 참조가 남은 파일 — 그 링크는 옛 자리를 가리킨 채다 |
