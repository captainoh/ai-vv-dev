---
type: phase
updated: 2026-09-14
status: closed
tag: t733457348617
---

# Phase 6 — 규칙 파일 빈 껍데기를 심고, 예시 닻을 옮기지 않는다 (2026-09-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r265737517530--> · 설계 [DD-DS-13]<!--r612952399365--> |
| **조율** | [`new_repo_settings`](../../../../Works/new_repo_settings/work_plan.md)<!--r286114324414--> 단계 C·E |
| **변경 대상** | `scripts/seed_docs.py` — `drop_template_anchor()` · `CONTRACT_TEMPLATE` · 안내 · `tests/test_seed_output.py` |
| **대기열** | `Q-250` |

---

## 무엇을 고쳤나

| 자리 | 전 | 후 |
|---|---|---|
| 예시 닻 | 본보기의 `tag: t123456789012` 를 **심은 문서 전부에** 옮겼다 | 뺀다 — 번호는 `gen_tags --plant-anchors` 가 준다 |
| 규칙 파일 | 설계는 심는다고 적었는데 **안 심었다** | `documents/change_contract.yaml` 빈 껍데기를 심는다 · 있으면 덮지 않는다 |
| 끝 안내 | 없었다 | 아직 안 심은 설정 넷을 이름으로 알린다 |

**예시 닻이 가장 컸다** — 도구형 seed 에서 문서 5개가 한 번호를 나눠 가졌고, `--plant-anchors` 는 «이미 있다» 로 건너뛰어 그 겹침을 못 풀었다.

## 검증

- 시험 여섯(예시 닻 셋 · 규칙 파일 셋) — 고치기 전 다섯이 실패했다
- 빈 project 재실험 — 닻 5 가 모두 다르고 규칙 파일이 섰다
