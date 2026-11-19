---
type: changelog_entry
updated: 2026-11-19
status: reviewed
tag: t820510675546
---

# 2026-11-19 · v8.310 — `검사 R6` 은 git 이 있으면 이름 목록 대신 시험 · 문서 폴더만 건너뛴다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 검사기(`check_docs.check_src_coverage`) · 설계 [DD-RM-25]<!--r159520905471--> |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [doc_checker Phase 300](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_300.md)<!--r543204491760--> · [묶음 (4) 계획서](../../Works/checker_design_q498_q504/work_plan.md)<!--r815680083721--> · 대기열 `Q-501` |

## 왜 올리나

**검사가 새로 울 수 있다** — [판올림판정]<!--r822839541044--> 네 갈래 중 첫째다.
git 이 추적하는 `build/` · `cache/` · `output/` 같은 폴더에 소스가 문턱 이상 있는 저장소는 `검사 R6` 이 새로 운다.

## 무엇이 바뀌었나

- git 이 보는 파일을 얻으면 건너뛸 이름 목록을 쓰지 않는다 — 판정은 `.gitignore` 가 한다. 이름으로 건너뛰는 것은 **시험 폴더와 문서 폴더**뿐이다.
- git 밖이면 종전처럼 이름 목록 전체로 물러선다.
- 문서 폴더를 남긴 까닭 — 문서 폴더에 추적되는 측정 스크립트는 소스가 아니다. 이 저장소에서 문서 폴더까지 세면 목록 밖이 7 → 24 로 문턱을 넘었다(2026-11-19 실측).
- 처방 문구는 그대로다.

**실측(2026-11-19 · 읽기만)** — `ai_agent_skills` · `md_to_video` · `triangle_game` · `supabase2` · `firebase_proj` · `cloudflare_proj` 여섯 모두 고치기 전과 결과가 같다.

**판 거름(`CODE_SINCE`)에 적지 않았다** — 열쇠가 코드(또는 코드 · 경로) 단위라 `R6` 을 적으면 이미 울던 `R6` 까지 이 판을 밟기 전에 걸러진다. 경로도 늘 `.doccheck.json` 이라 새 몫만 가를 길이 없다.

## 따르는 쪽이 할 일

1. **`검사 R6` 이 새로 울면** 그 폴더가 git 이 추적하는 빌드 산출물인지 본다 — 산출물이면 `.gitignore` 에 넣는다 · 진짜 소스면 `.doccheck.json` 의 `src_dirs` 에 넣는다.
2. 새로 울지 않으면 할 일이 없다.
