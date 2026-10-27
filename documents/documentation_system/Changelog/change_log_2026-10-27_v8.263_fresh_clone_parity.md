---
type: changelog_entry
updated: 2026-10-27
status: reviewed
tag: t122693347261
---

# 2026-10-27 · v8.263 — 새 clone 에서도 같은 답 — 캐시 닻 · 장치 설정 · 폴더 해시

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | [체계 §5.3.1]<!--r813540782699--> 의 «캐시 파일의 규격» 표 · [체계 §5.4]<!--r877926471159--> 의 `source:` 표 · `검사 D35` 행(체계 `051`) · 도구 셋(`gen_tags.py` · `check_docs.py` · `check_doc_staleness.py`) |
| **색인** | [CHANGELOG](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 그때의 사실이다 |
| **경위** | [public_release 진척](../../Works/public_release/work_task.md)<!--r917204758454--> «새 clone 어긋남» · [gen_tags Phase 53](../../Implementation/tag_tool/gen_tags/feature_task/phase_53.md)<!--r337023093334--> · [doc_checker Phase 260](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_260.md)<!--r172301595576--> · [relation_checkers Phase 229](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_229.md)<!--r125530521358--> |

## 왜 올리나

**검사가 새로 울 수 있다** — [판올림판정]<!--r822839541044--> 네 갈래 중 첫째다.

- 폴더 근거의 해시가 바뀐다 — 그 폴더에 git 이 무시하는 파일이 있으면 STALE 이 한 번 뜬다.
- 사전에서 캐시 행이 빠진다 — 캐시에 파일 닻이 심겨 있던 문서 루트.
- `검사 D35` 의 경고 기준선 셈이 준다 — `.surface_check.json` 이 없는 장치.

나머지 셋(쓸 수 있는 것 · 표기 · 읽는 자리)은 «아니오» 다.

## 무엇이 바뀌었나

**계기** — 저장소를 형제 저장소 · git 밖 파일이 없는 자리에 새로 받아 `check_all` 을 돌리자 작업 저장소와 답이 갈렸다(2026-10-27).
공개본을 받은 사람의 자리다.

| 무엇 | 전 | 후 |
|---|---|---|
| 밖 이름 캐시 `Tag_external.md` | 심기가 파일 닻을 심고, 닻 수집이 사전에 그 행을 올렸다 | **닻이 없다** — 심기와 닻 수집이 건너뛴다 |
| 폴더 근거의 해시 | 하위 전체(`__pycache__` · 기준선 파일 제외) | **git 이 무시하는 파일도 뺀다** — 셀 파일을 git 에 묻는다. git 이 없으면 종전대로 |
| `검사 D35` 의 `.surface_check.json` | 빠지면 경고 기준선이 셌다 | **알리되 세지 않는다** — 장치마다 두는 git 밖 설정이다 |

## 따르는 쪽이 할 일

1. 생성기를 차례대로 돌린다 — 사전에 캐시 행이 있었다면 빠진다.
2. 신선도가 **폴더 근거**로 STALE 을 내면 이번 판의 해시 방식 탓인지 본다 — 그 폴더의 추적 파일이 그대로면 «몫 아님» 으로 **그 쌍만** 찍는다(`--file` · `--source` · `--update`).
3. 경고 기준선이 `D35` 를 «줄었다» 로 알리면 `check_docs.py --update-baseline` 으로 굳힌다 — 선택이다.
4. 캐시에 남은 `tag:` 줄은 그대로 두어도 된다 — 더는 거두지 않는다.
