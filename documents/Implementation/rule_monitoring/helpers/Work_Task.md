---
type: log
updated: 2026-08-09
status: draft
---

# 진척 — helper 도구

| 항목 | 내용 |
|------|------|
| **진입점** | [계획서](implementation_plan.md) · 설계는 [`SDD` §8](../../../System_Design/rule_monitoring/06_helper.md) |
| **수명주기** | **[누적]** — 새 Phase 만 더한다(`작업 원칙 [21]`) |
| **현재 상태** | 도구 **2건** · 이력 **1건** · 계획된 다음 작업 **없음**(사건 구동) |

> **이 문서가 쓰는 기호**(체계 §0.2): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## Phase 1 — Feature 를 열었다 ✅ (2026-08-09)

- [x] 🟢 **`SDD §8` 신설** — [06_helper.md](../../../System_Design/rule_monitoring/06_helper.md)
- [x] 🟢 **이 Feature 신설** — 담은 것은 `normalize_frontmatter.py`·`relink_docs.py`
- [x] **왜 열었나** — 어느 Feature 에도 안 닿는 도구가 `Works/` 로 밀려나고 있었다.
      체계 §3 333행의 예외(*"존재하지 않는 Unit 을 지어내야 한다"*)로 빠져나간 것이다
- [x] **공통 층은 열지 않았다** — 나머지 두 Unit(`Deploy`·`Skills`)에
      등재 없는 도구가 **0건**이다(체계 §1.1)

경위: [`Works/helper_layer/`](../../../Works/helper_layer/walkthrough.md)

## 이 Feature 밖에서 고친 것

> 세부는 링크한 문서가 갖는다(체계 §3.13) — 여기 옮겨 적지 않는다.

- **2026-08-09** — 두 도구의 `write_text()` 를 `write_bytes` 로 바꿨다.
  Windows 에서 CRLF 로 써 **거짓 STALE** 을 만들던 자리다.
  세 도구에 걸친 작업이라 `Works/` 에 남았다 →
  [crlf_write_fix](../../../Works/crlf_write_fix/Work_Task.md)

  **이 Feature 가 그때 있었다면 여기로 왔을 것이다.** 옮기지 않은 이유는
  그 작업이 `relation_checkers` 소속 도구까지 함께 다루고,
  `Implementation/` 은 `walkthrough.md` 를 금지하기 때문이다(체계 §3.7.3).
