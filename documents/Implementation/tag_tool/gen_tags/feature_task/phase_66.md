---
type: phase
updated: 2026-12-17
status: draft
tag: t816049618449
---

## Phase 66 — module 만 루트로 돌려도 맨 위 사전을 잃지 않고 · 경로를 못 고친 파일 열쇠를 죽은 열쇠로 세지 않는다 (2026-12-17)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 앞 Phase [65](phase_65.md)<!--r375315324418--> |
| **조율** | [module_parent_dict_q622_q623 계획서](../../../../Works/module_parent_dict_q622_q623/work_plan.md)<!--r332483123270--> — 대기열 `Q-622` · `Q-623` · 짝 Phase [doc_checker 336](../../../rule_monitoring/doc_checker/feature_task/phase_336.md)<!--r808302866872--> |
| **이행** | Tag 도구 설계 [DD-TT-09]<!--r672172461866--> 의 [SDD_tag_tool §11.12]<!--r952962551694-->(경로를 못 고친 파일 열쇠) · [SDD_tag_tool §11.13]<!--r311048614776-->(조상 사전은 빼지 않는다) |
| **변경 대상** | `scripts/gen_tags.py`(`workspace_dicts` · 새 `_leaves_root` · 새 `unfixed_file_keys` · `_relink` · `sync_refs` · `main` 의 죽은 열쇠 갈래) · `scripts/messages/ko.json` · `scripts/messages/en.json` · `tests/test_gen_tags.py` · `tests/test_worktree_workspace.py` · 이 파일 |
| **상태** | 구현 · 단위 시험 마침(2026-12-17) — 멈춤 «Q-622·623 구현 멈춤» · 들이기는 [진척](../../../../Works/module_parent_dict_q622_q623/work_task.md)<!--r706152170198--> 이 잇는다 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션(aas-worker-20261217) |

### 조정 기록

조정 기록은 [진척](../../../../Works/module_parent_dict_q622_q623/work_task.md)<!--r706152170198--> 이 갖는다.

### 무엇을 하나 — 코드를 쓰기 전에 적는다(2026-12-17)

- `Q-623` — 흡수한 module 만 루트로 돌리면 `workspace_dicts` 가 품은 저장소(맨 위)를 «같은 저장소의 다른 worktree» 로 빼, 맨 위 · 형제 module 사전이 통째로 빠졌다. 2026-12-01 같은 저장소 제외가 남긴 퇴행이다(계획서 3.1).
- `Q-622` — module 만 루트로 돌린 `--check` 가 캐시에서 풀리는 맨 위 파일 열쇠를 «사전에서 못 찾았다» 로 세어 실패했다(계획서 3.2).

### 무엇을 바꿨나

- `workspace_dicts` — «나» 는 내 worktree 의 맨 위(`check_docs.worktree_top`)와 그 안쪽이다. 사전 하나는 그것을 품은 가장 안쪽 작업 트리로 가르고, 그 트리가 «나» 가 아니면 뺀다 — 맨 위보다 위의 같은 저장소 작업 트리(저장소 안에 떼어 낸 worktree 의 원래 저장소)는 조상이어도 남이다.
  처음에는 «조상은 다 남긴다» 였다 — 조정자 수정 요청(2026-12-17)으로 좁혔다.
- `_relink` — 못 찾은 파일 열쇠의 링크가 루트 밖으로 나가면 `away` 에 적는다(`_leaves_root` — 참조하는 파일 기준으로 잇고 정규화한다 · `#` 뒤는 뗀다). `sync_refs` 가 `away` 를 넘긴다(`left` 와 같은 꼴).
- `unfixed_file_keys` — 죽은 열쇠 후보 가운데 규격 저장소 사전이나 밖 캐시에서 풀리는 것은 알림(두 층은 한 번씩만 읽는다 · 차례는 `resolve_one` 과 같다), 캐시 파일이 없으면 `away` 에 든 것만 보류로 가른다. 내가 규격 저장소면 규격 층으로 풀지 않는다 — 제 사전이 낡았으면 진짜 죽은 열쇠가 숨는다.
- `main` — 알림은 하나씩(`gen_tags.unfixed_outside`), 보류는 한 줄(`gen_tags.pending_no_cache`), 둘 다 exit 0. 나머지는 종전대로 죽은 열쇠다.
- 알림 사전 — `gen_tags.unfixed_outside` · `gen_tags.pending_no_cache` 신설(ko · en).

### 시험

- `tests/test_worktree_workspace.py` — `TestModuleRootKeepsTheTop` 넷: (i) 떼어 낸 worktree 안 module 의 작업공간 (ii) 그 사전 — 맨 위 · 형제를 담고 원래 폴더 · 다른 worktree 는 뺀다 (iii) 원래 폴더 안 module 의 조상 사전 (iv) 같은 저장소 집합은 그대로. (i) ~ (iii) 은 바탕 코드에서 실패했고 (iv) 는 지키는 시험이라 통과했다.
  `TestWorktreeInsideTheRepo` 하나 — 저장소 «안» 에 떼어 낸 worktree 에서 원래 저장소는 «다른 작업 트리» 로 남아 그 사전이 빠진다. 1차 코드에서 실패했다.
- `tests/test_gen_tags.py` — 다섯: 캐시로 풀림 · 규격 사전으로 풀림 · 캐시 없음 + 루트 밖은 보류 · 대조군 둘(캐시 없음 + 루트 안 · 캐시 있음 + 안 풀림은 죽은 열쇠). 앞 셋은 바탕 코드에서 실패했다.
- 따르는 저장소 사본(`triangle_game` scratch clone)에서 계획서 3 절을 다시 쟀다 — 결과는 [진척](../../../../Works/module_parent_dict_q622_q623/work_task.md)<!--r706152170198--> 의 걸음이 갖는다.

## 변경이력

- **2026-12-17 (2차)** — 조정자 수정 요청 셋: 조상 판정을 내 worktree 맨 위로 좁힘 · 두 층을 한 번씩만 읽음 · 시험 하나(Claude Opus 5.5).
- **2026-12-17** — 열었다 · 코드 · 시험 — 번호는 장부(`Phase-tag_tool.gen_tags-66` · 조정자 전달)(Claude Opus 5.5).
