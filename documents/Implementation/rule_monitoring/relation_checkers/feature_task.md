---
type: feature_task
updated: 2026-08-30
status: draft
entrypoint: directory
tag: t766860068899
---

# 관계 검사기 (변경 계약 · 신선도) — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [feature_plan.md](feature_plan.md)<!--r391690730822--> |
| **성격** | 누적 — 기존 줄은 고치지 않는다([WP-18]<!--r490051484420-->) |
| **옛 자리** | `Implementation/rule_monitoring/Work_Task.md` 의 **Phase 10, 12, 14, 20, 21, 22, 27** |

> **옛 `Phase NN` 번호를 그대로 둔다** — 외부가 그 번호로 인용한다.
> 새로 매기면 `Project_Task` 등의 참조가 끊긴다([체계 §4.15]<!--r684398677296--> 가 절을 옮길 때 쓰는 방식).

---

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 10 | [변경 계약을 공통화 ✅ (2026-07-31) · SR-30SR-30](feature_task/phase_10.md)<!--r518981242911--> | 🟢 |
| 12 | [요구 문서로 가는 연쇄를 이었다 ✅ (2026-08-01) · SR-30SR-30](feature_task/phase_12.md)<!--r844637545191--> | 🟢 |
| 14 | [되돌아 올라가는 연쇄 ✅ (2026-08-01) · SR-30SR-30](feature_task/phase_14.md)<!--r433405002723--> | 🟢 |
| 20 | [SR-34 신선도 추적 이식 ✅ (2026-08-03) · 사다리 1단](feature_task/phase_20.md)<!--r154988983288--> | 🟢 |
| 21 | [`source:` 규격 확정 · `MISSING` 12 → 0 ✅ (2026-08-03)](feature_task/phase_21.md)<!--r330809508461--> | 🟢 |
| 22 | [「거짓 신선」 규칙 등재 ✅ (2026-08-03) · 사다리 3단](feature_task/phase_22.md)<!--r559341914499--> | 🟢 |
| 27 | [`doc-work` 종료 모드에 관계 검사기 둘을 넣었다 ✅ (2026-08-03)](feature_task/phase_27.md)<!--r300748264221--> | 🟢 |
| 28 | [체계의 «판정 축» 이 바뀌면 skill 을 짚는다 ✅ (2026-08-09)](feature_task/phase_28.md)<!--r257991338307--> | 🟢 |
| 51 | [사각지대: 현행 침묵을 시험으로 박제 🟡 (2026-08-07) · SR-30SR-30](feature_task/phase_51.md)<!--r205224110114--> | 🟡 |
| 52 | [사각지대 해소 · 고유 계약 파일 신설 ✅ (2026-08-07) · SR-30SR-30](feature_task/phase_52.md)<!--r203090482504--> | 🟢 |
| 60 | [계약이 Phase 파일도 본다 ✅ (2026-08-09 · 체계 v8.38)](feature_task/phase_60.md)<!--r177286379581--> | 🟢 |
| 62 | [검사 묶음이 바뀌면 skill 을 짚는다 ✅ (2026-08-09)](feature_task/phase_62.md)<!--r210587518486--> | 🟢 |
| 72 | [변경 계약에 정규식 조건 · 예정 마감 규칙 ✅ (2026-08-14)](feature_task/phase_72.md)<!--r597995148419--> | 🟢 |
| 74 | [「부분 신선」을 설계에 등재 ✅ (2026-08-14)](feature_task/phase_74.md)<!--r896879702794--> | 🟢 |
| 78 | [계약 `phase-to-feature-plan`: Phase 를 더하면 계획서를 본다 ✅ (2026-08-15)](feature_task/phase_78.md)<!--r389672937167--> | 🟢 |
| 82 | [신선도 요구 수준 시험 ✅ (2026-08-15)](feature_task/phase_82.md)<!--r988475350310--> | 🟢 |
| 83 | [신선도가 흡수한 Unit 도 본다 ✅ (2026-08-15)](feature_task/phase_83.md)<!--r399113954106--> | 🟢 |
| 84 | [변경 계약 `when.files` 다중 루트 ✅ (2026-08-15)](feature_task/phase_84.md)<!--r771811440173--> | 🟢 |
| 85 | [변경 계약이 새 파일 이름을 가리키게 한다 🟢 (2026-08-16)](feature_task/phase_85.md)<!--r705568368626--> | 🟢 |
| 86 | [박제 판정이 `status` 목록을 받는다 🟢 (2026-08-16)](feature_task/phase_86.md)<!--r429832087895--> | 🟢 |
| 87 | [신선도 기준선에 «부분 갱신» 을 열었다](feature_task/phase_87.md)<!--r801969577718--> | 🟢 |
| 88 | [「사라진 것」을 계산해 같은 파일 안을 연다](feature_task/phase_88.md)<!--r214679206556--> | 🟢 |
| 89 | [Phase — 시험의 «Feature 축» 과 죽어 있던 정규식 🟢 (2026-08-28)](feature_task/phase_89_test_feature_axis.md)<!--r139613014942--> | 🟢 |
| 90 | [부분 갱신의 단위를 «근거» 로 좁힌다 (2026-09-08)](feature_task/phase_90_source_scope.md)<!--r835361210280--> | 🟢 |

## 이 Feature 밖에서 고친 것

> 세부는 링크한 문서가 갖는다([체계 §4.14]<!--r358220900784-->) — 여기 옮겨 적지 않는다.

- **2026-08-09** — `check_doc_staleness.py` 의 **기준선 쓰기**를 `write_bytes` 로 바꿨다.
  `write_text()` 가 Windows 에서 CRLF 로 써 **거짓 STALE** 을 만들던 자리다.
  세 도구에 걸친 작업이라 이 Feature 에 닫히지 않아 `Works/` 로 갔다 →
  [crlf_write_fix](../../../Works/crlf_write_fix/work_task.md)<!--r882243522054-->
