---
type: syrs
updated: 2026-11-26
status: draft
entrypoint: directory
tag: t923558861086
---

# §1.1 — 규칙 준수 감시

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [SyRS](../000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 어느 절이 어느 파일인지 |
| **이 파일** | `SyRS §1.1` — 규칙 준수 감시 |
| **용어** | [용어 요약표](../000_SyRS_ai_agent_skills.md)<!--r689615740742--> — 진입 파일 끝에 있다 |
| **변경이력** | [`CHANGELOG.md`](../CHANGELOG.md)<!--r553425725805--> — 이 파일은 갖지 않는다 |

---

### 1.1 규칙 준수 감시 [SyRS §1.1 규칙감시]<!--t867804687927-->

**이 저장소의 산출물은 배포기만이 아니다.** 문서 체계를 지키게 하는 도구
(`check_docs.py` · hook · skill)도 이 저장소가 낸다. 그 층의 요구가 **2026-07-31 까지 없었고**,
이 절이 그때 세운 것이다.

**이 절의 요구는 다루는 대상으로 여섯 조각에 나눴다**(2026-11-26).
요구 번호 · 닻은 나누기 전 그대로이고, 조각 안의 차례도 나누기 전과 같다.
`030_session_coord` 만 나누기 전 두 자리(검토 화면 요구의 앞과 뒤)를 차례대로 이었다.
나눈 경위는 [syrs_011_split 계획서](../../Works/syrs_011_split/work_plan.md)<!--r492765924632--> 가 갖는다.

| 절 | 무엇을 정하나 | 파일 |
|---|---|---|
| §1.1 (이어서) | 감시가 알리는 것 · 감시가 도는 자리 · 실행 안전 장치 | [010_watch_alarms](011_compliance_watch/010_watch_alarms.md)<!--r853564195994--> |
| §1.1 (이어서) | 문서를 나눈 뒤의 확인 | [020_split_after_check](011_compliance_watch/020_split_after_check.md)<!--r529802712093--> |
| §1.1 (이어서) | 다중 세션 조정 | [030_session_coord](011_compliance_watch/030_session_coord.md)<!--r696506069797--> |
| §1.1 (이어서) | 사람의 검토 화면 | [040_review_screen](011_compliance_watch/040_review_screen.md)<!--r304733046340--> |
| §1.1 (이어서) | 묶음을 함께 열기 | [050_bundle_parallel](011_compliance_watch/050_bundle_parallel.md)<!--r739039227832--> |
| §1.1 (이어서) | 박제 지도와 설계의 «미정» | [060_design_watch](011_compliance_watch/060_design_watch.md)<!--r909880575302--> |

## 변경이력

**이 조각의 이력은 [`CHANGELOG.md`](../CHANGELOG.md)<!--r553425725805--> 가 갖는다** — `SR-nn` 처럼 요구 ID 로 검색한다.
여기 다시 적으면 두 벌이 되어 갈라진다(작업 원칙 [WP-21]<!--r476959438020-->).
