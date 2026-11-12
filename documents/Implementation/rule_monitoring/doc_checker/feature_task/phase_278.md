---
type: phase
updated: 2026-11-12
status: draft
tag: t842925761002
---

## Phase 278 — 시험 표본 루트 거르기 · `검사 D61` · 떼어 낸 작업 폴더의 `D6` (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 앞 Phase [277](phase_277.md)<!--r324124697650--> · 묶음 [W1 계획서](../../../../Works/worktree_first_snags/work_plan.md)<!--r843744718730--> |
| **대기열** | `Q-396` · `Q-405` · `Q-373`(worktree 쪽) |
| **이행** | 설계 [다중루트]<!--r679125401804--> · [DD-RM-71]<!--r407229113227--> · [SDD_tag_tool §11.13]<!--r311048614776--> 의 `D6` 몫 — 요구 [SR-198]<!--r550141757537--> · [SR-197]<!--r828456343667--> |
| **변경 대상** | `scripts/check_docs.py` · 시험 |
| **상태** | 진행 중 |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/worktree_first_snags/work_task.md)<!--r789460736314--> 이 갖는다 — 이 Phase 는 그 묶음의 구현 몫이다.

### 1. `Q-396` — `fixtures` 아래 `documents` 를 루트로 잡지 않는다

- `find_doc_roots` — git 갈래와 물러선 `rglob` 갈래 둘 다, `documents` 마디 앞에 `fixtures` 마디가 있으면 거른다(상수 `FIXTURE_PART`).
- 시험 `tests/test_doc_roots_fixtures.py` 셋 — 표본 거름 · `tests/real/documents` 는 그대로 잡음(넓어지지 않음) · git 밖 물러섬도 거름.
  고치기 전 코드로 돌리면 둘이 실패한다(2026-11-12 확인).
- 회귀 `check_all` 13 단계 — 2600 통과.
- 신선도 — `scripts/check_docs.py` · `tests/` 를 근거로 둔 문서 스물다섯 쌍이 STALE 로 떴다. 루트 판정을 말하는 문서를 grep 으로 찾아 읽었고(`040_relation` «다시 구현하지 않는다» · `130_tag_integrity` «루트로 유도») 거름 하나가 그 문장을 바꾸지 않는다 · 시험 파일 목록을 적은 문서는 없다 → 모두 «몫 아님» 으로 찍었다. 이 Phase 의 계획서(`doc_checker`)는 닫을 때까지 STALE 로 둔다.

### 2. `Q-405` — `검사 D61`

- `check_chain_consistency` — `D13` 의 행 판독을 그대로 쓰며 요구마다 처음 나온 행을 모으고, 머리글 `verifies` 에 없는 것을 `D61`(경고)로 낸다 · `D13` 의 «사슬이 없으면 건너뜀» 보다 앞이다.
- 코드 표 넷 — 계열(`test`) · 순서 · 설명 · 판 거름 `CODE_SINCE` 의 `v8.290`(따르는 저장소는 그 판을 밟기 전까지 거른다).
- 등재처 셋 — [체계 §5.6]<!--r111260224460--> 표 · [doc-verify §3]<!--r210846598718--> 표 · `Guide/system_internals` 코드 표(`검사 D3` 이 잡았다).
- 시험 `tests/test_check_d61.py` 다섯 — 설계 검증 칸 넷 + «사슬이 없어도 돈다».
- **이 저장소의 시험 계획에서 곧바로 한 건이 떴다** 🔴 — `Integration_Test.md` 머리글에 `SR-44`(`IT-39` · 2026-11-11) · `SR-45`(`IT-42` · 2026-11-12)가 없다. `Q-405` 의 셋째 사례다. 머리글을 고치는 것은 시험 계획 층이라 조정자 판단으로 올렸다 → 조정 쪽 결정(묶음의 판단 1 — 안 (가))으로 머리글에 두 ID 를 더했다 · `D61` 0 으로 돌아옴 · `D13` 변화 없음.

### 3. `Q-373` — 떼어 낸 작업 폴더의 `D6`

- `_worktree_layout()` — `git rev-parse --git-dir --git-common-dir` 가 갈리고 공통 폴더가 `.git` 이면 딸린 worktree 로 보고, 작업공간을 원래 폴더의 부모로 푼다 · `git worktree list` 로 같은 저장소의 worktree 를 모은다 · git 이 답하지 못하면 종전 그대로.
  공개 함수 `workspace_of()` · `same_repo_trees()` — 사전 발견(짝 [gen_tags Phase 56](../../../tag_tool/gen_tags/feature_task/phase_56.md)<!--r864253463762-->)도 이것을 쓴다.
- `_sibling_repo_names()` — 그 작업공간에서 찾고 같은 저장소의 worktree 를 뺀다.
- 시험 `tests/test_worktree_workspace.py` 다섯 — 딸린 worktree 의 작업공간 · 형제에서 원래 폴더 뺌 · 사전에서 뺌 · 원래 폴더는 종전 그대로 · git 밖은 부모. 고치기 전 코드에서 다섯 다 실패.
- 실측 — 이 떼어 낸 폴더에서 `check_docs` 의 `D6` 0 → 3 이 0 으로 돌아왔다.
  **일탈 하나** 🔴 — 같은 검사를 원래 폴더에서 견주려고 셸을 원래 폴더로 옮겨 읽기 전용으로 돌렸다(작업 폴더 규칙은 «`cd` 로 들어가지 않는다»). 뒤에 원래 폴더의 미커밋 0 · ignore 쪽 새 파일 없음을 확인했다.

## 변경이력

- **2026-11-12** — 열었다(`Q-396` 몫) · `Q-405` 몫(`D61`)을 더했다 — 회귀의 사본 대조 1 실패는 `sync_all` 몫이라 구현 끝에 한 번 돈다(조정 쪽 결정).
