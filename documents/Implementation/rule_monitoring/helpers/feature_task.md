---
type: feature_task
updated: 2026-08-09
status: draft
---

# 진척 — helper 도구

| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](feature_plan.md) · 설계는 [`SDD §helper`](../../../SDD/rule_monitoring/06_helper.md) |
| **수명주기** | **[누적]** — 새 Phase 만 더한다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->) |
| **현재 상태** | 도구 **2건** · 이력 **1건** · 계획된 다음 작업 **없음**(사건 구동) |

> **이 문서가 쓰는 기호**(체계 §0.2[기호정의]<!--r786734686802-->): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## Phase 목록

| # | Phase | 상태 |
|--:|---|:--:|
| 1 | [Feature 를 열었다 ✅ (2026-08-09)](feature_task/phase_01.md) | 🟢 |
| 2 | [체계 §3.4[SDD설명]<!--r426141148480--> 규격에 맞췄다 ✅ (2026-08-09)](feature_task/phase_02.md) | 🟢 |
| 3 | [`normalize_frontmatter` 의 `status` 집합화 🟢 (2026-08-16)](feature_task/phase_03.md) | 🟢 |
| 4 | [`type_from_path` 가 회수된 값을 만들고 있었다 🟢 (2026-08-16)](feature_task/phase_04.md) | 🟢 |
| 5 | [줄끝 항목을 가리킨다 🟢 (2026-08-17)](feature_task/phase_05.md) | ⬜ |
| 6 | [Tag 사전 생성기를 만들었다 ✅ (2026-08-18)](feature_task/phase_06.md) | 🟢 |
| 7 | [Tag 사전을 발견된 모든 자리에 만든다 ✅ (2026-08-18)](feature_task/phase_07.md) | 🟢 |
| 8 | [사전이 추적 ID 를 담는다 ✅ (2026-08-18)](feature_task/phase_08.md) | 🟢 |
| 9 | [정의처를 계열의 «집» 으로 판정한다 ✅ (2026-08-18)](feature_task/phase_09.md) | 🟢 |
| 10 | [`SKILL.md` 의 절 이름을 사전이 채운다 ✅ (2026-08-18)](feature_task/phase_10.md) | 🟢 |
| 11 | [열쇠를 숨은 번호로 뒤집었다 ✅ (2026-08-18)](feature_task/phase_11.md) | 🟢 |
| 12 | [`--sync-refs` 로 넓혔다 ✅ (2026-08-19)](feature_task/phase_12.md) | 🟢 |
| 13 | [동기화 범위를 넓히고 제외 표시를 붙였다 🟢 (2026-08-19)](feature_task/phase_13.md) | 🟢 |
| 14 | [닻을 «문서 밖» 에서도 읽고 ID 와 겹치지 않게 했다 🟢 (2026-08-19)](feature_task/phase_14.md) | 🟢 |
| 15 | [ID 인용에 열쇠를 붙이는 동기화 🟢 (2026-08-19)](feature_task/phase_15.md) | 🟢 |
| 16 | [병기된 설계 항목을 보게 하고 정의처를 지켰다 🟢 (2026-08-19)](feature_task/phase_16.md) | 🟢 |
| 17 | [코드 span 안의 절 번호도 따라간다 🟢 (2026-08-19)](feature_task/phase_17.md) | 🟢 |

## 이 Feature 밖에서 고친 것

> 세부는 링크한 문서가 갖는다(체계 §3.14[task3층]<!--r358220900784-->) — 여기 옮겨 적지 않는다.

- **2026-08-09** — 두 도구의 `write_text()` 를 `write_bytes` 로 바꿨다.
  Windows 에서 CRLF 로 써 **거짓 STALE** 을 만들던 자리다.
  세 도구에 걸친 작업이라 `Works/` 에 남았다 →
  [crlf_write_fix](../../../Works/crlf_write_fix/work_task.md)

  **이 Feature 가 그때 있었다면 여기로 왔을 것이다.** 옮기지 않은 이유는
  그 작업이 `relation_checkers` 소속 도구까지 함께 다루고,
  `Implementation/` 은 `walkthrough.md` 를 금지하기 때문이다(체계 §3.8.3[구성]<!--r478213905566-->).
