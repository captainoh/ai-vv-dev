---
type: phase
updated: 2026-10-27
status: closed
tag: t172301595576
---

## Phase 260 ✅ — 장치 설정의 «빠짐» 은 알리되 경고 기준선이 세지 않는다 (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> · 설계 [DD-RM-26]<!--r806728040674-->(`검사 D35`) · [경고기준선]<!--r571050023468--> |
| **지킬 요구** | [SR-76]<!--r571424791715--> — 갖추지 않은 저장소에서 «알린다» 는 그대로 |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «새 clone 어긋남» 의 4 · 짝은 [gen_tags Phase 53](../../../tag_tool/gen_tags/feature_task/phase_53.md)<!--r337023093334--> · [relation_checkers Phase 229](../../relation_checkers/feature_task/phase_229.md)<!--r125530521358--> |
| **변경 대상** | `scripts/check_docs.py` — `REQUIRED_CONFIGS` · `DEVICE_CONFIGS` · `count_warnings` · `tests/test_check_docs.py` |

### 왜

`.surface_check.json` 은 장치마다 두는 git 밖 설정이다(실행 파일의 절대 경로를 담는다).
새 clone 이면 어느 장치든 빠져 있어 `검사 D35` 가 경고 기준선을 0 → 1 로 늘렸고, `check_all` 3단계가 실패했다.
받은 사람이 할 일은 설정을 만드는 것이지 기준선을 고치는 것이 아니다.

- 사용자 결정(2026-10-27): 알리되 기준선에서 뺀다.
- 버린 길: `D35` 를 통째로 상태 코드([DD-RM-56]<!--r557300615566-->)에 넣기 — 커밋되는 설정(`.gitattributes` 등)이 사라진 것까지 못 잡는다.

### 할 것

- [x] 시험 먼저 셋 — 장치 설정의 빠짐은 세지 않는다 · 커밋되는 설정의 빠짐은 센다(대조군) · 알림은 그대로 나온다.
  고치기 전 첫째만 실패했다(`{'D35': 1} != {}`).
- [x] `REQUIRED_CONFIGS` 넷째 칸 «장치 설정» → `DEVICE_CONFIGS` · `count_warnings` 가 그 자리의 `D35` 를 거른다.
- [x] 알림 문구에 «장치마다 두는 git 밖 설정이라 새 clone 이면 정상이다» 를 덧붙였다.
- [x] 설계 `§5.2` 「세지 않는 것」 표 한 행 · `§5.5` 새 소절 — 검토 · 승인(2026-10-27 · 표면 검토 지적 0).
- [x] 규격 `검사 D35` 행(체계 `051`)에 한 줄 · 판 `v8.263`.
