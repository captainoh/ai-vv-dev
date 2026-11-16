---
type: phase
updated: 2026-11-16
status: closed
tag: t563654152579
---

## Phase 57 ✅ — `--sync-refs` 의 물음 출력과 참조만 맞추기(`Q-453`) (2026-11-16)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [56](phase_56.md)<!--r864253463762--> · 경위: 조율형 [`tool_parser_fixes_q452_q453` 계획서](../../../../Works/tool_parser_fixes_q452_q453/work_plan.md)<!--r347225696975--> «조율표» 의 걸음 2 — Tag 도구 |
| **대기열** | `Q-453` |
| **이행** | Tag 도구 설계 [DD-TT-04]<!--r525482671308--> — 요구는 그 설계 항목이 갖는다 |
| **변경 대상** | `scripts/gen_tags.py` · `tests/test_gen_tags.py` · `documents/Guide/system_internals.md` · `documents/Guide/invocation_map.md` |
| **상태** | 닫았다(2026-11-16) — 걸음 1(설계) `2044b3ee` · 걸음 2 는 이 Phase 를 만든 커밋 · 판 안 올림 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 `aas-worker-20261116-2` |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/tool_parser_fixes_q452_q453/work_task.md)<!--r366409441911--> 이 갖는다.

### 1. 무엇을 했나

- **물음 출력** — `sync_refs` 에 선택 인자 `diffs` 를 더해 참조마다 (파일, 줄, 지금 표기, 맞출 표기)를 모은다 · 반환형은 그대로라 부르는 곳 · 시험이 안 깨진다.
  편집은 별명 · 경로 «구간» 이라 `ref_changes` 가 감싼 참조 토막을 찾아 앞뒤를 낸다. `--check` 는 파일마다 앞 다섯(`DIFF_SHOW`)과 «… 나머지 N» 을 찍는다.
- **`--refs-only`** — `--sync-refs` 를 함께 뜻한다 · 참조를 맞춘 뒤 사전을 짓지 않고 «사전은 쓰지 않았다» 를 찍고 끝난다.
- **병렬 가지 알림** — `--sync-refs` 로 사전을 다시 썼고 장부에 등록된 병렬 가지면 «작업 단계면 `--sync-refs --refs-only`» 를 알린다(막지 않는다). `parallel_branch` 는 장부를 읽기만 하고, 못 읽으면 빈 글자다.
- 안내서 둘 — `system_internals` 의 «넷째만 쓰기가 둘이다» 인용문 · `invocation_map` 의 `gen_tags` 갈래 표.
- 시험 넷 — 계획 단계의 재현을 옮겼다 · 고치기 전에 넷 모두 실패를 보았다. Tag 도구 시험 전체가 통과한다.
- 판을 올리지 않았다 — 물음은 같은 조건에서 울고 출력만 늘었다 · 새 인자는 문서의 꼴이 아니다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 물음 | 고치지 않고 어긋남만 재는 모드(`--check`) |
| `--refs-only` | 참조만 맞추고 공유 Tag 사전은 쓰지 않는 인자 |
| 참조 토막 | `[별명](경로)<!--r번호-->` 꼴의 참조 하나 |
