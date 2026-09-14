---
type: feature_task
updated: 2026-08-30
status: draft
entrypoint: directory
tag: t250673670320
---

# 진척 — helper 도구

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](feature_plan.md)<!--r287958951528--> · 설계는 [`SDD §helper`](../../../SDD/020_SDD_rule_monitoring/060_helper.md)<!--r562316895776--> |
| **현재 상태** | 도구 **2건** · 이력 **1건** · 계획된 다음 작업 **없음**(사건 구동) |
| **옮긴 것** | `gen_tags` Phase **12건** → [`tag_tool/gen_tags`](../../tag_tool/gen_tags/feature_task.md)<!--r767435030204-->(2026-08-20) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 1 | [Feature 를 열었다 ✅ (2026-08-09)](feature_task/phase_01.md)<!--r726324099504--> | 🟢 |
| 2 | [체계 §4.4 규격에 맞췄다 ✅ (2026-08-09)](feature_task/phase_02.md)<!--r592997834329--> | 🟢 |
| 3 | [`normalize_frontmatter` 의 `status` 집합화 🟢 (2026-08-16)](feature_task/phase_03.md)<!--r239263396918--> | 🟢 |
| 4 | [`type_from_path` 가 회수된 값을 만들고 있었다 🟢 (2026-08-16)](feature_task/phase_04.md)<!--r858768794492--> | 🟢 |
| 5 | [줄끝 항목을 가리킨다 🟢 (2026-08-17)](feature_task/phase_05.md)<!--r558417797658--> | 🟢 |
| 6 | [정규화가 회수된 `session` 키를 남기지 않는다 (2026-09-14)](feature_task/phase_06.md)<!--r526401009672--> | 🟢 |

## 이 Feature 밖에서 고친 것

> 세부는 링크한 문서가 갖는다([체계 §4.14]<!--r358220900784-->) — 여기 옮겨 적지 않는다.

- **2026-08-09** — 두 도구의 `write_text()` 를 `write_bytes` 로 바꿨다.
  Windows 에서 CRLF 로 써 **거짓 STALE** 을 만들던 자리다.
  세 도구에 걸친 작업이라 `Works/` 에 남았다 →
  [crlf_write_fix](../../../Works/crlf_write_fix/work_task.md)<!--r882243522054-->

  **이 Feature 가 그때 있었다면 여기로 왔을 것이다.** 옮기지 않은 이유는
  그 작업이 `relation_checkers` 소속 도구까지 함께 다루고,
  `Implementation/` 은 `walkthrough.md` 를 금지하기 때문이다([체계 §4.8.3]<!--r478213905566-->).

## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).
