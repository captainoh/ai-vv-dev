---
type: decision
id: ADR-0017
updated: 2026-08-20
status: accepted
tag: t975898890304
supersedes: []
relates: [SR-53, DD-TT-01]
---

# ADR-0017 · `gen_tags` 는 helper 가 아니다 — 짝 Unit 을 세웠다
<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [문서 지도](../README.md)<!--r230848911510--> — 결정 목록은 그 §2 가 갖는다 |
| **결정** | `gen_tags` 를 **helper 에서 빼고** 설계·Unit·Feature 를 따로 세웠다 |
| **적용 범위** | 이 저장소의 `SDD/` · `Implementation/` 배치 |
| **성격** | **박제** — 그때의 판단이다. 뒤집으려면 새 ADR 을 쓴다 |

---

## 1. 계기 — 12개 Phase 가 어느 설계도 이행하지 않았다

`gen_tags.py` 는 `Implementation/rule_monitoring/helpers/` 에서 **Phase 12건**에 걸쳐 만들어졌다.
그런데 그 Feature 의 `상위` 와 `source:` 어디에도 **그 도구가 없었다.**

| 확인 | 결과 |
|---|---|
| `SDD §helper` 의 도구 표 | `normalize_frontmatter` · `relink_docs` **둘뿐** |
| helpers Feature 의 `implements` | `DD-RM-10` — Tag 와 무관 |
| `DD-DS-04`~`11` 을 이행하는 구현 층 | **0곳** |

## 2. 판정 — 그 절 자신의 질문이 배제한다

`SDD §helper` 는 이렇게 묻는다.

> 이것이 사용자에게 **«약속한»** 것인가, 그 약속을 지키려고 **«필요한»** 것인가.
> 앞이면 `SyRS` 로 가고, 뒤라야 helper 다.

`gen_tags` 는 `SR-53`·`SR-55`~`SR-60` 을 **직접 이행한다** — **약속 쪽**이다.
`normalize_frontmatter`(규격을 맞추는 **수단**)와 성격이 다르다.

**helper 표에 없었던 것은 우연이 아니라 자리를 잘못 잡은 결과였다.**

## 3. 결정 — 세 층을 함께 세웠다

| 층 | 무엇 |
|---|---|
| 설계 | [`SDD/050_SDD_tag_tool.md`](../SDD/050_SDD_tag_tool.md)<!--r400381723350--> — `DD-TT-01`~`06` |
| Unit | `Implementation/tag_tool/` — **형제 Unit** |
| Feature | `tag_tool/gen_tags/` — Phase 12건을 옮기고 번호를 다시 매겼다 |

**형제 Unit 인 근거는 `SDD_Top` §1 이다** — 그 표가 **설계 하나 = Unit 하나**를 지킨다(지금 5/5).
설계를 형제로 세운 순간 짝 Unit 도 형제여야 한다.

## 4. 버린 대안

| 대안 | 왜 버렸나 |
|---|---|
| helper 표에 한 줄 더한다 | **판정 질문이 배제한다** — 약속을 수단으로 적는 것이 된다 |
| `documentation_system` 아래 Feature | 설계는 둘인데 Unit 이 하나가 되어 `SDD_Top` §1 이 **전수를 못 표방한다** |
| 옮기지 않고 표지만 | 사용자 판정 — **자리 자체가 본보기**다([체계 §6.4]<!--r612884306329--> · `v8.104`) |

## 5. 자리를 옮긴 값 — 본보기였다

**AI 가 실제로 그 옛 자리를 따라갔다** — 같은 세션에서 조율표에 `helpers phase_18~20` 이라고 적었다.
본문에는 끌 예시가 없었고 가르친 것은 **자리**였다.
그 관찰이 체계 **`v8.104`**(자리도 본보기가 된다)로 규격에 되먹여졌다.

## 6. 경위

[`tag_alias_model`](../Works/tag_alias_model/work_plan.md)<!--r466326868214--> Phase 3~5.

## 변경이력

- **2026-08-20** — 신설. 설계·Unit·Feature 를 함께 세운 근거와 버린 대안 셋을 박제했다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| helper | 요구 대응이 **없는** 보조 도구. 약속을 지키려고 필요한 것 |
| 형제 Unit | 상하가 아니라 **나란히** 놓인 Unit. 설계가 형제면 Unit 도 형제다 |
| 전수를 표방한다 | 그 표가 **빠짐없음**을 약속한다는 뜻 |
| 배치 예시 | 문서의 내용이 아니라 **놓인 자리**가 본보기로 작동하는 것 |
