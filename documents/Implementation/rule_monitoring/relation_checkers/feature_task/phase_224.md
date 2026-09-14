---
type: phase
updated: 2026-09-14
status: closed
tag: t971919190340
---

# Phase 224 — 변경 계약 엔진이 자기 시험과 규칙 파일 모양 검사를 스스로 갖는다 (2026-09-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r391690730822--> · 설계 [DD-RM-05]<!--r442485736559--> |
| **변경 대상** | `scripts/check_change_contract.py` — `contract_health()` · `tests/test_change_contract.py` · `skills/change-contract/SKILL.md` 「주의」 |
| **대기열** | `Q-256` |
| **짝 작업** | `md_to_video` 의 시험 파일 정리 — 같은 날 끝났다. 기록은 `md_to_video` 의 `documents/Project_Task/completed_045_074/entry_2026-09-14_change_contract_test_cleanup.md` |

---

## 무엇이 문제인가

2026-07-31 에 엔진 사본을 없앴는데 `md_to_video/tests/test_change_contract.py` 가 걷힌 사본을 계속 import 해,
**그 저장소의 `pytest tests/` 전체가 수집 단계에서 멈춘다**(시험 853개 · 2026-09-14 재현).
그런데 `change-contract` skill 「주의」 절이 **그 파일을 본보기로 권한다.**

그 파일이 재던 것은 둘이다 — **엔진 성질**(매칭 · 건너뛰기 · `--all`)과 **규칙 파일 모양**.
둘 다 엔진이 사는 이 저장소가 가져야 사용 저장소가 엔진을 import 할 이유가 없어진다.

## 무엇을 하나

| 무엇 | 어디 |
|---|---|
| 규칙 파일 모양 검사 — 규칙을 **조용히 무력하게** 만드는 것만 | `contract_health()` |
| 엔진 성질 시험 셋 | `tests/test_change_contract.py` |
| 「주의」 절 — 사용 저장소에 엔진 import 시험을 두지 않는다 | skill |

**모양 검사가 잡는 것 — 설계 [DD-RM-05]<!--r442485736559--> 의 «없으면» 칸에서 골랐다.**

| 틀린 모양 | 지금 엔진이 하는 일 | 축 |
|---|---|---|
| `id` 없음 | `load_rules()` 가 건너뛴다 | 고유 · 공통 |
| `when.files` 없음 | 규칙이 아예 돌지 않는다 | 고유 · 공통 |
| `then` 항목에 `path`·`what` 없음 | 짚어도 무엇을 할지 모른다 | 고유 · 공통 |
| **한 파일 안** `id` 중복 | 뒤의 것이 앞을 덮는다 | 고유 · 공통 — 파일 사이 덮기는 의도라 뺀다 |
| `guard` 경로 없음 | 출력에 찍기만 한다 | **고유만** — 공통 계약의 가드는 저장소마다 다르다 |

**`title` 과 `then` 자체의 부재는 잡지 않는다** — 규칙이 무력해지지 않고, 기존 시험의 최소 규칙이 그 꼴이다.

**옮기지 않는 옛 시험 둘** — 엔진 사본 비교(사본이 없다) · 엔진 소스의 프로젝트 이름 누출(지금 0건 · 공통 계약 쪽은 «박힌 이름» 검사가 본다).

## 검증

- 시험을 먼저 썼다 — 모양 검사 «잡는가» 여섯이 실패했고, «안 잡는가» 셋과 엔진 성질 셋은 처음부터 통과했다. 고친 뒤 계약 시험 68 · 전체 시험 통과
- 실제 규칙 파일에 대 보았다 — 새 검사가 더한 지적은 **0건**이다

| 저장소 | 지적 |
|---|---|
| `ai_agent_skills` · `md_to_video` · `supabase2` · `firebase_proj` · `triangle_game` 의 subtree 둘 | 0 |
| `triangle_game` | 1 — **이 Phase 전부터 있던** «없는 경로»(`tools/upload_quizzes.ps1`) |

- 짝 작업 뒤 `md_to_video` 는 `pytest tests/` 가 수집 오류 없이 돈다(842 통과 · 14 건너뜀)

## 계획대로 되지 않은 것

**기존 시험의 공통 계약 probe 하나를 좁혀야 했다** — `COMMON_PINNED_THEN` 은 «박힌 이름» 하나를 재려던 최소 규칙인데,
`when.files`·`what` 이 없어 새 모양 검사가 두 건을 더 냈다. probe 는 **결함 하나만** 담아야 하므로 그 둘을 채웠다.
**모양 검사의 범위를 좁게 잡은 것이 여기서 값을 했다** — `title`·`then` 부재까지 잡았다면 다른 최소 규칙 probe 넷도 함께 깨졌다.

## 문서

- `Reference/change_contract_internals.md` 의 건강 축 표에 **C(모양)** 를 더했다 — 그 표가 A·B 만 적어 새 검사를 모르는 독자가 생긴다
- `Guide/system_internals.md` · `SDD` 040 은 `contract_health` 를 이름으로만 부르거나 규칙 스키마만 다뤄 고칠 것이 없었다

**판을 올리지 않는다** — 새로 울 수 있는 검사지만 따르는 저장소 규칙 파일에서 오늘 0건이다(선례: `검사 D41`~`D43`).
