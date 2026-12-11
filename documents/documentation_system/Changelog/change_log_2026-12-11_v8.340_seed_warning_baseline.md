---
type: changelog_entry
updated: 2026-12-11
status: reviewed
tag: t803943678657
---

# 2026-12-11 · v8.340 — 경고 기준선이 빠진 것을 검사 D35 가 알린다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `051_checks.md` — `D35` 행(다섯째 자리 `documents/.doc_warnings.json` · 그 빠짐은 경고 기준선이 세지 않는다) · 검사기 `check_docs.py`(`REQUIRED_CONFIGS` · 알림 `D35.missing_baseline` · `count_warnings` · `CODE_SINCE`) · 알림 사전 ko · en · skill `doc-seed`(설정 표 다섯째 행 · 실행 순서 9) 걸음) |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [seed_warning_baseline_q589](../../Works/seed_warning_baseline_q589/work_plan.md)<!--r277826535632--> · 대기열 `Q-589` · 요구 [SR-263]<!--r663111680590--> · [SR-264]<!--r986835077039--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «검사가 새로 울 수 있다» 가 «예» 다.

- 경고 기준선(`documents/.doc_warnings.json`)이 없는 project 에서 `검사 D35` 가 새로 운다.
  종전에는 기준선이 없으면 «늘었나» 판정이 조용히 멎었고, 그 침묵이 «늘지 않았다» 와 같아 보였다.
- 그래서 그 갈래를 코드 표(`CODE_SINCE` 의 `D35:documents/.doc_warnings.json`)에 이 판으로 적었다 — 이 판을 밟기 전의 따르는 저장소에서는 걸러진다.
- 그 지적은 경고 기준선이 세지 않는다 — 기준선을 쓰는 순간 한 건이 굳고 쓴 뒤에는 «줄었다» 가 뜨기 때문이다.

## 무엇이 바뀌었나

| 자리 | 바뀐 것 |
|---|---|
| 규격 `D35` 행 | 재는 자리에 경고 기준선을 더했다 · 그 빠짐은 기준선이 세지 않고, 알림은 «첫 결과를 읽고 고친 뒤 굳힌다» 를 덧붙인다 |
| `check_docs.py` | 빠지면 알림 이름 `D35.missing_baseline` · 계수에서 뺀다 · `documents` 축에서만 잰다 |
| skill `doc-seed` | 설정 표 5번 · 실행 순서 9) — 8) 의 결과를 읽은 «뒤» `check_docs.py --update-baseline` |

## 따르는 쪽이 할 일

- 경고 기준선이 있는 저장소 — 할 일이 없다.
- 없는 저장소 — 이 판을 밟으면 `검사 D35` 가 «경고 기준선이 없다» 를 낸다.
  첫 검사 결과를 읽고 고칠 것을 고친 «뒤» `check_docs.py --root <루트> --update-baseline` 으로 굳힌다.
  읽기 전에 굳히면 고칠 경고가 기준선에 묻힌다 — 문서를 옮기는 중(`doc-migrate`)이면 그 절차가 끝난 뒤 굳힌다.
