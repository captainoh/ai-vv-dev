---
type: phase
updated: 2026-11-12
status: draft
tag: t784440014825
---

## Phase 232 — 손으로 부른 표면 검사기도 같은 설정을 읽는다 (2026-11-12)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r914266666500--> · 앞 Phase [231](phase_231.md)<!--r907822755941--> · 묶음 [`W4-0` 계획서](../../../../Works/surface_direct_cmd/work_plan.md)<!--r652660240169--> 4.1 절 조율표 |
| **대기열** | `Q-411` |
| **이행** | 설계 [DD-RM-17]<!--r286005509756--> 의 설정 절 — 요구 [SR-44]<!--r587004512699--> · [SR-45]<!--r779814695026--> |
| **변경 대상** | `scripts/check_surface.py` · `tests/test_surface_direct_config.py` |
| **상태** | 열었다(2026-11-12) |
| **작성자** | Claude (Opus 5.5) · 작업자 AI 세션 |

### 조정 기록

조정 기록은 묶음의 [진척](../../../../Works/surface_direct_cmd/work_task.md)<!--r401348631538--> 이 갖는다.

### 1. 무엇을 했나

- `check_surface.py` 의 `main()` — `--cmd` 가 없고 `--dry-run` 이 아니면 그 저장소의 `.surface_check.json` 을 읽어 `cmd` · `log_file_arg` 를 얻는다(`reviewer_config()`).
  설정이 없거나 `cmd` 가 비면 종전처럼 «검토자가 설정되지 않았다» 로 건너뛴다 · 깨진 설정은 «읽지 못했다» 를 찍고 2 로 끝난다 · `--cmd` 를 주면 그것이 이긴다.
- 깨진 설정을 다루는 선은 hook 의 `load_config()` 와 같다 — 두 벌이다(검사기와 hook 이 서로를 들이지 않는다).
- 판 — 이 단위에서는 판을 올리지 않는다: 검사 항목 · 쓸 수 있는 꼴 · 규격 밖 표기 · 따르는 저장소가 읽는 자리가 그대로다(따르는 쪽에서 달라지는 것은 «손 호출이 검토자를 부른다» 하나) · 마감에서 `doc-edition` 으로 다시 본다.
- `Guide/system_internals.md` 의 `.surface_check.json` 행에 «hook 과 손으로 부른 검사기가 함께 읽는다» 를 더했다(신선도가 짚었다).
- 시험 `tests/test_surface_direct_config.py` 넷 — 설정에서 읽는다 · 설정 없음 · 깨진 설정 · `--cmd` 가 이긴다. 고치기 전 코드에서 둘이 실패했다(읽는다 · 깨진 설정).

## 변경이력

- **2026-11-12** — 열었다 · 구현.
