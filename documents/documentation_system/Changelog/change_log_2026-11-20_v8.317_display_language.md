---
type: changelog_entry
updated: 2026-11-20
status: reviewed
tag: t111126116923
---

# 2026-11-20 · v8.317 — 설정 열쇠 `display_language` 를 규격 표에 더한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | [체계 §4.12.1]<!--r989667223799--> «본문 언어와 번역어 구역» 표 — `display_language` 행 신설 · `doc_language` 행의 읽는 쪽 칸 |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | 박제 — 그 판의 사실이다 · 고치지 않는다 |
| **경위** | 대기열 `Q-509` 구현 묶음 2-1 · [계획서](../../Works/multilingual_catalog_base/work_plan.md)<!--r782950509173--> |

## 왜 올리나

규격 [판올림판정]<!--r822839541044--> 의 네 갈래 가운데 하나가 예다.

- **규격 표에 설정 열쇠가 하나 늘었다** — `.doccheck.json` 의 `display_language` 는 알림(검사 · hook · 생성기 · 장부)의 언어를 project 단위로 고른다.
  없으면 `doc_language`, 그것도 없으면 `ko` 다. 장치마다 다르게 쓰려면 장치 설정 `.surface_check.json` 의 같은 열쇠가 그 위에 선다.
- `doc_language` 행의 읽는 쪽 칸에 «알림 도구가 셋째 차례로 읽는다» 를 더했다.
- 함께 선 것: 고르는 함수 하나(`scripts/display_language.py` · 설계 [DD-RM-88]<!--r640568254027-->)와 언어별 알림 사전의 틀(`scripts/messages/` · [DD-RM-89]<!--r100471352443-->).
  지금 사전에 든 알림은 «사전이 없는 값» 하나뿐이고, 검사 · hook 의 알림을 사전으로 옮기는 일은 다음 묶음이다.

## 따르는 쪽이 할 일

**없다** — 열쇠가 없으면 알림은 `doc_language` 를 따르고, 그것도 없으면 지금처럼 한국어다.
알아야 할 것 — 알림 언어를 본문 언어와 다르게 쓰려면 `.doccheck.json` 에 `display_language` 를 적는다.
사전이 없는 값을 적으면 다음 차례로 넘기고 그 사실을 한 번 알린다.
