---
type: work_plan
updated: 2026-12-14
status: closed
tag: t520264300355
---

# 표면 검토 처음 정리(`Q-601`)를 닫고 subtree 루트 어긋남을 대기열에 올린다 — 계획

> **한 줄 요약** — 일곱 저장소의 처음 정리가 모두 들어갔으므로 `Q-601` 을 완료 항목 하나로 닫는다(닻 승계).
> 따르는 저장소의 정리에서 드러난 «흡수된 module(subtree)을 독립 루트로 보는 검사 · hook» 어긋남은 새 대기열 행 하나로만 올린다 — 고치지 않는다.

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대기열** | `Q-601` — 닫는다(남은 세 몫 `cloudflare_proj` · `supabase2` · `firebase_proj` 가 끝났다) |
| **승인** | 사람(2026-12-14 · 조정자 창) «Q-601 닫기 · 검사기 어긋남 대기열 · cf 가지 둘 지우기» — 앞의 «cf 가지 둘 지우기» 는 다른 작업자 몫이다 · `Q-601` 처음 정리는 2026-12-13 사람이 조정자에게 위임했다(사슬 승인 포함) |
| **이 걸음** | 닫았다(2026-12-14) — [896차](../../Project_Task/completed_871_900/entry_2026-12-14_q601_first_sweep_close.md)<!--r890352369025--> · 판 그대로(`v8.348` — 3 절) |
| **변경 대상** | `documents/Project_Task.md`(`Q-601` 행 지움 · `Q-602` · `Q-603` 이관 기록에 저장소별 번호 · 새 행) · 이 폴더 셋 `documents/Works/surface_sweep_q601_close/work_plan.md` · `documents/Works/surface_sweep_q601_close/work_task.md` · `documents/Works/surface_sweep_q601_close/walkthrough.md` · 새 완료 항목 `documents/Project_Task/completed_871_900/entry_2026-12-14_q601_first_sweep_close.md` · 닻 승계로 경로가 붙는 참조 `documents/Works/surface_check_retire_q600/walkthrough.md` · `documents/Works/surface_quota_429_q604/work_plan.md` · 생성물 `documents/Project_Task/completed_871_900.md` · `documents/Tag.md` · `documents/documentation_system/Tag.md` · `documents/Works/README.md` · `documents/metrics.md`(바뀌면).<br>닫을 때 더함 — `--plant-anchors` 가 파일 닻 한 줄(`tag:`)씩 심은 `documents/Decisions/0049_surface_review_cycle_per_repo.md` · `documents/Works/surface_review_per_repo_q602/work_plan.md` · `documents/Works/surface_review_per_repo_q602/work_task.md` · `documents/Works/surface_review_per_repo_q602/walkthrough.md` — 이 걸음의 완료 항목이 그 파일들을 링크해 생겼다 · 본문은 그대로다 |
| **상위** | 없다 — 요구 · 설계 문서를 고치지 않는다(2 절) |
| **사슬 항목** | 없다 |
| **판 올림 예측** | 안 올린다 — 3 절 |
| **필요한 번호** | 새 대기열 행 하나 — `gen_tags.py --next-queue` 가 답한 `Q-613` · 닻은 `--mint 1` · 병렬 가지가 아니다(세션 시작 hook «이 가지는 병렬 가지가 아니다») |
| **작업 폴더** | 떼어 낸 작업 폴더 `<data>\0.spec_worktrees\aas-worker-20261214-3` · 가지 `aas-worker-20261214-3` · 바탕 `0d0d1577d` · 판 `v8.348` |
| **자리 판정** | `doc-place` 1-b단계 — 끝나면 더 고칠 것이 없다 → `Works/<issue>/` |
| **작은 지시인가** | 아니다 — 완료 항목이 새 파일이라 조건 2(새 파일 없음)에 어긋난다([작은지시]<!--r330907604190-->). 새 대기열 행 하나만이면 명시 예외였다 |
| **진척** | [work_task.md](work_task.md)<!--r380086391931--> · 결과는 [walkthrough](walkthrough.md)<!--r932206810570--> |
| **작성** | 2026-12-14 · Claude Opus 5.5(작업자 AI 세션 aas-worker-20261214-3) |

---

## 1. 할 일

| # | 무엇 | 자리 |
|:-:|---|---|
| 1 | 세 몫의 끝을 각 저장소 git 으로 읽어 맞춘다(읽기만) | 일곱 저장소 원래 작업 폴더 |
| 2 | 완료 항목 — 일곱 저장소 정리 결과 표 · 닻 `t890352369025` 승계 | `Project_Task/completed_871_900/` |
| 3 | `Q-601` 행 지움 · `Q-602` · `Q-603` 의 «정리를 닫을 때 올린다» 를 저장소별 번호로 | `Project_Task.md` |
| 4 | 새 대기열 행 — subtree 를 독립 루트로 보는 `check_docs` · `hook H11` 과 «흡수 상태에서는 top 만 쓴다» 규칙의 어긋남 | `Project_Task.md` «예정» 끝 |
| 5 | 생성기 · `check_all` · 커밋 · fast-forward · push | — |

**3 을 하는 까닭**: 두 행이 «나머지 셋은 그 저장소의 `Q-601` 정리를 닫을 때 올린다» 를 적고 있다.
`Q-601` 을 닫으면 그 문장은 닫힌 번호를 가리키는 지시형 참조가 되어 `검사 D6` 에 걸린다.
행 자신이 «올리면 번호를 여기 적는다» 고 정했으므로 번호로 바꾼다 — 내용과 트리거는 그대로다.

## 2. 사슬 문서를 여나 — 열지 않는다

**판정 한 줄**([doc-work §1.3]<!--r194771593753-->) — 시스템이 «하는 일» 이 달라지지 않는다.
대기열 칸을 닫고 행 하나를 더할 뿐이다.
새 행이 겨냥하는 검사 · hook 수정은 이번에 하지 않는다 — 고칠 때 그 행을 여는 작업이 사슬을 판정한다.

## 3. 판 올림 — 안 올린다

규격(`documentation_system/`) · `scripts/` · `hooks/` 를 고치지 않는다([판올림기각]<!--r270071254259-->).

## 4. 같은 뿌리의 기존 행이 있나

- 결과: [Q-348]<!--r956249046310--> 이 가장 가깝다 — 흡수한 module 루트를 홀로 검사할 때 품은 저장소의 문서를 못 찾는다(`검사 D43`).
- 판단: 합치지 않는다. 저쪽은 «module 루트 단독 검사에서 경로를 어디서 찾나» 이고, 이쪽은 «흡수된 채로 한 일을 누가 갖나» 다 — 규칙도 코드 자리도 다르다.
- 근거: `grep -n "H11\|repo_root_of\|subroot\|흡수" documents/Project_Task.md` (2026-12-14) — 걸린 행은 `Q-348` 하나였다.
- 확신도: 중간이라고 본다 — 두 행 모두 «subtree 를 홀로 본다» 는 바탕은 같아, 고치는 쪽에서 한 번에 풀 수도 있다. 새 행에 이웃으로 적는다.

## 변경이력

- **2026-12-14** — 착수 · 본문 · 닫기(Claude Opus 5.5 · 작업자 AI 세션).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 처음 정리 | 매 턴 표면 검토를 멈춘 저장소마다 사슬 문서 전부를 한 번 묻고 꼴만 고치는 회차(`Q-601`) |
| subtree | 다른 저장소를 폴더째 흡수한 것 — 그 폴더도 자기 `documents/` 를 갖는다 |
| 닻 승계 | 닫는 대기열 행의 숨은 번호를 완료 항목 파일이 이어받는 것 |
| 이관 기록 | 한 행의 실행을 다른 행으로 넘겼다는 사실과 그 번호 |
