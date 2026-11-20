---
type: changelog_entry
updated: 2026-11-20
status: reviewed
tag: t408562067484
---

# 2026-11-20 · v8.318 — 번호 장부가 계획서에 적힌 새 Feature 의 첫 Phase 를 발급한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `scripts/number_ledger.py`(`reserve Phase`) · 감시 설계 [DD-RM-79]<!--r220421373998--> |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | 박제 — 그 판의 사실이다 · 고치지 않는다 |
| **경위** | 대기열 `Q-518` · [묶음 계획서](../../Works/ledger_new_feature_q518/work_plan.md)<!--r575827054976--> |

## 왜 올리나

규격 [판올림판정]<!--r822839541044--> 의 네 갈래 가운데 하나가 예다.

- **쓸 수 있는 것이 늘었다** — 조정자 AI 세션이 `number_ledger.py reserve Phase --feature <Unit>/<Feature>` 로 원래 작업 폴더에 아직 없는 새 Feature 의 첫 Phase 를 받는다.
  그 가지의 계획서 «변경 대상» 에 `documents/Implementation/<Unit>/<Feature>/` 아래 경로가 있어야 한다.
  지금까지는 Feature 폴더가 없으면 거부해, 원래 작업 폴더에 빈 폴더를 잠깐 만들어 우회했다(2026-11-20).

검사가 새로 울 자리는 없다 — 들이기 검사(`check_all` 20단계)는 오히려 덜 운다.
`--feature` 는 지금처럼 `<Unit>/<Feature>` 두 마디만 받는다.

## 따르는 쪽이 할 일

**없다.**
알아야 할 것 — 병렬 가지에서 새 Feature 를 만들면 계획서 «변경 대상» 에 `…/<Feature>/feature_task/` 를 적고 `open-branch --plan` 으로 연다.
그러면 장부가 첫 Phase 를 내준다 — 빈 폴더 우회를 하지 않는다.
