---
type: changelog_entry
updated: 2026-12-15
status: reviewed
tag: t731646248828
---

# 2026-12-15 · v8.351 — 검사 · hook 이 흡수한 module 의 등록 · 등재를 top 에서 읽는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `020_scope.md` [체계 §2.3]<!--r639647583761--> «두 `Task` 가 한 저장소에 있을 때» 한 문장 · `검사 W16` · `hook H11` |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [subtree_root_checks_q613](../../Works/subtree_root_checks_q613/work_plan.md)<!--r542761361716--> · `doc_checker` [Phase 334](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_334.md)<!--r443016959126--> · `hooks` [Phase 178](../../Implementation/rule_monitoring/hooks/feature_task/phase_178.md)<!--r257505798693--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «따르는 쪽에서 달라지는 것» 이 «예» 다.
subtree 를 흡수하고 module 에 제 `Project_Task.md` 를 둔 저장소에서 `검사 W16` · `hook H11` 의 판정이 바뀐다 — top 에 바르게 등록 · 등재한 module 작업을 «없다» 로 짚던 것이 침묵한다(2026-12-15 `triangle_game`).

## 무엇이 바뀌었나

- 규격 — «흡수 상태에서는 top 만 쓴다» 뒤에 «검사 · hook 도 흡수된 module 의 등록 · 등재를 top 에서 읽는다» 한 문장.
- `검사 W16` — module 루트에서 품은 상위(같은 git 작업 트리 안 · `Project_Task.md` 를 가진 가장 바깥 조상)의 «진행 중» 표도 본다.
- `hook H11` — 흡수한 module 안의 닫힌 단위는 침묵 조건 넷을 품은 상위와 그 루트 두 자리에서 «자리» 로 맞댄다 — 같은 이름 폴더가 섞이지 않는다.
- 흡수가 없는 저장소 · module 루트 자신에 `.git` 이 있는 단독 저장소는 판정이 그대로다.

## 따르는 쪽이 할 일

없다 — 이행 없음.
흡수한 module 을 둔 저장소는 판을 밟으면 module 루트의 거짓 지적이 사라진다 — 문서를 고칠 것은 없다(규칙대로 top 에 적었다).

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수한 module | subtree 로 들여 제 `documents/` 를 가진 하위 폴더 |
| 품은 상위 | 그 module 을 품은 바깥 저장소의 문서 루트 — 흡수 상태의 정본 |
| 자리로 맞댄다 | 링크를 실제 파일 자리로 풀어 견준다 — 이름이 같아도 다른 폴더면 다르다 |
