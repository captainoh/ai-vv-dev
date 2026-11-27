---
type: completed_entry
updated: 2026-11-27
status: reviewed
tag: t237245462083
---

# 828차 · 2026-11-27 — 표면 검토 «검토 중» 표지 쌓임 — 검토자 안 hook 의 흩기 재귀를 끊고 끊긴 회차의 고아를 남기지 않는다 · 판 그대로

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [811~840차](../completed_811_840.md)<!--r633520442928--> — 색인은 그 문서가 갖는다 |
| **닫은 칸** | 없음 — 대기열 칸 없이 사람의 직접 요청에서 연 일이다 |
| **경위** | [계획서](../../Works/surface_reviewing_marker_pileup/work_plan.md)<!--r432201198277--> · [진척](../../Works/surface_reviewing_marker_pileup/work_task.md)<!--r827050885850-->(조정 기록) · [결과 보고](../../Works/surface_reviewing_marker_pileup/walkthrough.md)<!--r329132423464--> · [surface_checker Phase 242](../../Implementation/rule_monitoring/surface_checker/feature_task/phase_242.md)<!--r172150082804--> · [hooks Phase 175](../../Implementation/rule_monitoring/hooks/feature_task/phase_175.md)<!--r674336327635--> |
| **성격** | **누적** — 그때의 사실이다. 고치지 않는다(작업 원칙 [WP-21]<!--r476959438020-->) |

---

**물음**: 2026-11-27 들이기에서 큰 설계 파일의 표면 검토가 끊기고 «검토 중» 표지가 22개 쌓여 다음 회차들이 건너뛰었다 — 들이기가 30분 넘게 늦었다.

**답**: 검토자 `agy` 자신의 Stop hook 이 바뀐 문서 여럿을 흩어 검토자를 다시 부르는 고리였다(크기가 원인이 아니었다).
흩기 부모가 띄우기 전에 표지를 한 번 묻고, 끊을 때는 트리째 끊는다(사람 «여섯 모두 권고대로» · «표지 쌓임 설계 승인» · «들이기 진행»).

- **설계** — [DD-RM-51]<!--r518019415053--> 흩기 부모가 한 번 묻는다 · 건너뜀 줄에 표지 수 · 나이 · [DD-RM-17]<!--r286005509756--> 트리째 끊기.
- **코드** — `scripts/check_surface.py`(`reviewing_state` · `reviewing_line` · `run_tree` · 흩기 형제 상한) · `hooks/surface_check_notice.py`(`run_checker`).
- **시험** — 가짜 검토자 재현: 검토자 호출 13번 → 2번.

| 무엇 | 값 |
|---|---|
| 판 | `v8.329` 그대로 — 따르는 저장소에서 달라지는 검사가 없다 |
| 요구 · 운용 · 시험 계획 | 그대로 — 요구 [SR-44]<!--r587004512699--> · [SR-45]<!--r779814695026--> 가 이미 약속한다 |
| 함께 | 대기열 [Q-531]<!--r645517096448--> 등록(`gen_common` 이 짝 모듈을 스스로 찾게) |
