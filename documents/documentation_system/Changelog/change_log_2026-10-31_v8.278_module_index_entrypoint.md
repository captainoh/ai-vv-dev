---
type: changelog_entry
updated: 2026-10-31
status: reviewed
tag: t728948041687
---

# 2026-10-31 · v8.278 — module 발췌의 구간 색인이 진입점 선언을 단다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 생성기(`gen_module_task` 의 구간 색인 머리) · [module진척]<!--r183608548257--> 한 단락 · 양식의 `module_task.md` 예시(선언 한 줄 · 안내 한 줄) |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [doc_checker Phase 267](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_267.md)<!--r516859118080--> · 대기열 `Q-338` · 사용자 결정 «권고대로» |

## 왜 올리나

**생성기의 출력이 달라진다** — 흡수한 module 이 있는 저장소는 다시 짓기 전까지 `check_all` 9단계(`gen_module_task.py --check`)가 «발췌가 어긋난다» 로 실패한다.
다시 지으면 `검사 D40` 이 준다 — [판올림판정]<!--r822839541044--> 의 첫째 갈래(검사 결과가 달라진다)다.

## 무엇이 바뀌었나

| 무엇 | 전 | 후 |
|---|---|---|
| 구간 색인 `module_task/completed_<구간>.md` 의 frontmatter | `type` · `updated` · `status` · `tag` | 그것에 더해 `entrypoint: directory` |
| 규격 | 진입점 선언은 [체계 §5.2]<!--r703342184161--> 가 정하고 발췌 쪽은 말이 없었다 | 구간 색인의 선언은 생성기가 단다 · 진입점 `module_task.md` 는 짝 폴더가 있으면 사람이 적는다 |
| 양식의 `module_task.md` 예시 | 짝 폴더를 가리키면서 선언이 없었다 | `entrypoint: directory` · «사람이 적는다» 안내 한 줄 |

새 규칙은 아니다 — «짝 폴더가 있으면 선언한다» 를 생성물이 따르지 않던 것을 고쳤다.

**실측(2026-10-31 · triangle_game `8e666cb6` 저장소 밖 clone)** — 새 생성기로 다시 지으니 색인 넷만 바뀌었다(선언 한 줄 · 갱신일).

| 루트 | `검사 D40` | `검사 D39` | 다른 코드 |
|---|--:|--:|---|
| 주 | 0 → 0 | 0 | 차이 없음 |
| `backend` | 4 → 1 | 0 | 차이 없음 |
| `hosting` | 1 → 0 | 0 | 차이 없음 |

`backend` 에 남은 하나는 진입점 `module_task.md` 다 — 생성기가 frontmatter 를 쓰지 않는 파일이다.
module 이 없는 저장소 다섯(ai_agent_skills · cloudflare_proj · md_to_video · supabase2 · firebase_proj)은 생성기가 «module 0개 · 이미 최신» 이다.

## 따르는 쪽이 할 일

1. **흡수한 module 이 있으면** — top 에서 `gen_module_task.py` 를 다시 돌린다. 구간 색인에 선언이 붙어 `검사 D40` 이 준다.
2. 진입점 `module_task.md` 옆에 짝 폴더 `module_task/` 가 있는데 선언이 없으면 **손으로** `entrypoint: directory` 를 적는다.
3. 그 뒤 경고 기준선을 다시 찍는다.
4. **module 이 없으면 고칠 것이 없다.**

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 구간 색인 | `module_task/` 안에서 한 구간의 발췌 항목을 나열하는 생성물 — 같은 이름 폴더 옆에 선다 |
| 진입점 선언 | frontmatter 의 `entrypoint:` — `directory` 면 «옆 폴더의 진입점» 이라는 뜻이다 |
| 다시 짓기 | 생성기를 돌려 생성물을 새 내용으로 쓰는 일 |
