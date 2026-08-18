---
type: completed_entry
updated: 2026-08-17
status: reviewed
---

# 188차 — frontmatter 목록의 여러 줄 표기를 규격으로 세웠다 (2026-08-17)

| 항목 | 내용 |
|------|------|
| **구간** | [181~210차](../completed_181_210.md) |
| **경위** | [변경로그 v8.78](../../documentation_system/Changelog/change_log_2026-08-17_v8.78_multiline_fm_list.md) |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

체계 §4.2[frontmatter]<!--r703342184161--> 에 **「목록은 여러 줄에 걸쳐도 된다 — 도구가 이어 붙여 읽는다」** 를 신설했다.
한 줄로 강제하지 않는 근거는 **폭**이다(`검사 W6`). 대신 읽는 쪽이 의무를 진다(`fm_list()`).
**같은 계열의 실패가 두 번째였다** — 앞엣것은 손계산(3곳 → 실제 5곳), 이번은 파서
(`implements` 7건 중 2건만 읽혀 `검사 D13` 이 조용했다).
→ [경위](../../documentation_system/Changelog/change_log_2026-08-17_v8.78_multiline_fm_list.md)
