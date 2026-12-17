---
type: changelog_entry
updated: 2026-12-17
status: reviewed
tag: t476541601407
---

# 2026-12-17 · v8.354 — 흡수한 module 만 루트로 돌려도 맨 위 루트의 사전과 번호를 잃지 않는다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | `gen_tags.py`(사전 발견 · 경로를 못 고친 파일 열쇠) · `check_docs.py`(떼어 낸 작업 폴더의 작업공간) — 규격 조각은 고치지 않았다 |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [module_parent_dict_q622_q623](../../Works/module_parent_dict_q622_q623/work_plan.md)<!--r332483123270--> · `gen_tags` [Phase 66](../../Implementation/tag_tool/gen_tags/feature_task/phase_66.md)<!--r816049618449--> · `doc_checker` [Phase 336](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_336.md)<!--r808302866872--> |

## 왜 올리나

[판올림판정]<!--r822839541044--> 의 «따르는 쪽에서 달라지는 것» 이 «예» 다.
흡수한 module 을 품은 저장소에서 module 루트로 돈 `gen_tags --check` 의 결과와 `검사 D37` 의 수가 달라진다.

## 무엇이 바뀌었나

- 사전 발견 — module 루트도 맨 위 루트와 형제 module 의 사전을 모은다. «나» 는 내 작업 트리의 맨 위와 그 안쪽이고, 그보다 위의 같은 저장소 작업 트리(저장소 안에 떼어 낸 worktree 의 원래 저장소)는 뺀다.
- 떼어 낸 작업 폴더 안의 module 루트는 그 폴더의 맨 위를 작업공간으로 본다 — 맨 위 루트는 종전대로 원래 작업 폴더의 부모를 본다.
- 경로를 못 고친 파일 열쇠 — 규격 저장소 사전이나 밖 캐시에서 풀리면 죽은 열쇠로 세지 않고 알림 한 줄을 낸다. 밖 캐시가 없으면 루트 밖으로 나가는 열쇠만 «판정 보류 N 건» 한 줄로 낸다 · 둘 다 실패가 아니다.
- 루트 «안» 을 가리키는데 못 푼 열쇠는 종전대로 죽은 열쇠다.

## 따르는 쪽이 할 일

없다 — 이행 없음.
module 루트에서 밖 캐시를 다시 지으면(`gen_tags.py --external`) 맨 위 번호가 캐시에 실려 `검사 D37` 이 줄어든다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 흡수한 module | subtree 로 들여 제 `documents/` 를 가진 하위 폴더 |
| 맨 위 루트 | module 을 품은 바깥 저장소의 문서 루트 |
| 밖 캐시 | 다른 저장소의 번호를 옮겨 둔 `Tag_external.md` |
