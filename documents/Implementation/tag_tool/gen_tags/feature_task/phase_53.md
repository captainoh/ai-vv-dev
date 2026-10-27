---
type: phase
updated: 2026-10-27
status: closed
tag: t337023093334
---

## Phase 53 ✅ — 밖 이름 캐시는 문서가 아니다 — 닻을 심지도 거두지도 않는다 (2026-10-27)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r532428285252--> · 설계 [DD-TT-09]<!--r672172461866--> — [SDD_tag_tool §11.7]<!--r756746961095--> |
| **조율** | [public_release 진척](../../../../Works/public_release/work_task.md)<!--r917204758454--> «새 clone 어긋남» 의 1 · 짝은 [doc_checker Phase 260](../../../rule_monitoring/doc_checker/feature_task/phase_260.md)<!--r172301595576--> · [relation_checkers Phase 229](../../../rule_monitoring/relation_checkers/feature_task/phase_229.md)<!--r125530521358--> |
| **변경 대상** | `scripts/gen_tags.py` 의 심기(`plant_all`) · `scripts/check_docs.py` 의 닻 수집(`anchor_spot_files`) · `tests/test_tag_external.py` |

### 왜

저장소를 형제 저장소 · git 밖 파일이 없는 자리에 새로 받아 `check_all` 을 돌리자 사전이 어긋났다.
git 밖 캐시 `Tag_external.md` 가 심기에서 파일 닻을 받고, 닻 수집이 그것을 사전의 한 행으로 올렸다.
새 clone 에는 캐시가 없으니 그 행이 빠져 «사전이 실물과 어긋난다» · 깨진 링크 둘이 났다.

### 할 것

- [x] 시험 먼저 둘 — 캐시의 닻이 사전에 오르지 않는다 · 심기가 캐시를 건너뛴다(대조군: 보통 문서는 심긴다).
  고치기 전 둘 다 실패했다 — 사전에 `368336892012` 행 · 캐시에 `tag: t…` 가 심겼다.
- [x] 닻 수집 — 공용 함수 `anchor_spot_files` 가 캐시를 뺀다(`EXT_CACHE`). 세 읽는 쪽(Tag 판정 · 판독기 · `gen_tags`)이 이 함수 하나를 쓰므로 셋이 같은 답을 낸다.
  `gen_tags` 에만 넣으면 Tag 판정과 사전이 갈린다.
- [x] 심기 — `plant_all` 이 캐시를 건너뛴다(발췌 사본과 같은 자리).
- [x] 설계 `§11.7` 캐시 규격표에 «닻: 없다» 행 · `SDD_RM §13.3.1` 닻 자리 표에 캐시 제외 — 검토 · 승인(2026-10-27 · 표면 검토 지적 0).
- [x] 규격도 같은 행을 갖는다 — 체계 `052` 캐시 규격표 · 판 `v8.263`.
