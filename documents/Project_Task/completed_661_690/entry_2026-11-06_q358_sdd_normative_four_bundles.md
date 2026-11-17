---
type: completed_entry
updated: 2026-11-06
status: reviewed
tag: t841236715084
---

# 669차 · 2026-11-06 — 설계 네 묶음을 «규범» 만 담게 고쳤다 — `RM` · `Top` 은 `Q-381` 로 옮겼다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [661~690차](../completed_661_690.md)<!--r897714356569--> — 색인은 그 문서가 갖는다 |
| **경위** | [결과 보고](../../Works/spec_repo_sdd_normative/walkthrough.md)<!--r325695450048--> · [계획](../../Works/spec_repo_sdd_normative/work_plan.md)<!--r356886782143--> · [진척](../../Works/spec_repo_sdd_normative/work_task.md)<!--r308020834862--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 이 저장소의 `SDD` 를 «규범» 만 담게 개편한다.

**답**: 사람이 범위를 네 묶음으로 닫았다 — *«Q-358 RM 앞 — 다) · 새 대기열 등록»* · *«Q-358 마감 — 후보 권고대로»*(2026-11-06 · 작업자 AI 세션 창).

| 묶음 | 줄 전 → 후(그날 줄바꿈 수 · `CHANGELOG.md` 뺌) | 반영 커밋 |
|---|---|---|
| `deploy` | 1,054 → 795 | `eb945c03` |
| `skills` | 855 → 742 | `cccc7aa5` |
| `tag_tool` | 1,748 → 1,349 | `d87f87ea` |
| `documentation_system` | 1,932 → 1,679 | `9d9f168e` |

**판은 올리지 않았다** — 규격 문장을 안 고쳤다 · 규칙 문장은 [Q-374](entry_2026-11-07_q374_sdd_pilot_feedback_round4.md)<!--r774512895880--> 가 받는다.

## 남은 것

| 무엇 | 어디 |
|---|---|
| `RM` · `Top` 9,358 줄 — 옛 칸 그대로 | [Q-381](entry_2026-11-11_q381_sdd_normative_rm_top.md)<!--r124790145513--> |
| 호출처 없는 `keep_numbers` | [Q-382](entry_2026-11-07_small_cleanups_fuse_guard.md)<!--r289587181876--> |
| module 사전으로 다시 재기 | [Q-383](../completed_721_750/entry_2026-11-17_q383_module_dict_remeasure.md)<!--r213652404488--> |
| 되먹임 재료 | [Q-374](entry_2026-11-07_q374_sdd_pilot_feedback_round4.md)<!--r774512895880--> — 트리거가 찼다 |
| 조정자 세션의 저장소 진입 | [Q-355](entry_2026-11-07_q355_coordinator_seen_lines.md)<!--r884046031192--> — 사람이 «이 항목 뒤» 로 정했다 |
| «미정» 표지 셋 | `metrics.md` 목록 |

등록 때의 칸은 [진척](../../Works/spec_repo_sdd_normative/work_task.md)<!--r308020834862--> 의 «옛 대기열 칸» 절이 갖는다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 규범 | 사람이 정한 «이래야 한다» — 설계 문서에 남는다 |
| 묶음 | 표 한 장 · 사람의 답 한 번으로 고치는 설계 문서의 단위 |
