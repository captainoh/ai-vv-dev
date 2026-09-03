---
type: work_task
updated: 2026-09-01
status: closed
tag: t231363794849
---

# 진척 — 본문 전달 뒤 첫 전수의 지적 가르기

| 항목 | 내용 |
|------|------|
| **계획** | [work_plan.md](work_plan.md)<!--r876556118020--> |
| **현재 단계** | 마감 |
| **다음 작업** | 없다 |
| **차단 요소** | 없다 |

> **이 문서가 쓰는 기호**([체계 §0.2](../../documentation_system/00_notation.md)<!--r786734686802-->):
> 🟢 **끝남** · ⬜ **아직** · 🔴 **예상 밖이었던 것**

---

## 0단 — 좌표를 확정했다 🟢 (2026-09-01)

로그(`.surface_answers.jsonl`)에서 파일마다 **마지막 회차**만 남겨 뽑았다.

| 항목 | 건수 | 이번 대상 |
|---|--:|---|
| `C2` | 12 | 🟢 |
| `C1` | 2 | 🟢 |
| `S1` | 3 | ⬜ 예정 `Q-177` 이 갖는다 |

### `C2` 12건

| # | 파일 | 줄 |
|--:|---|---|
| 1 | `SyRS/SyRS.md` | L18, L49, L129 |
| 2 | `SDD/sub/SDD_rule_monitoring/01_categories.md` | L126, L147, L209 |
| 3 | `SDD/sub/SDD_rule_monitoring/02_overview.md` | L688 |
| 4 | `SDD/sub/SDD_rule_monitoring/03b_hook_answer.md` | L211 |
| 5 | `SDD/sub/SDD_rule_monitoring/03c_hook_code.md` | L66, L265, L271 |
| 6 | `SDD/sub/SDD_rule_monitoring/03d_hook_session.md` | L65, L81 |
| 7 | `SDD/sub/SDD_rule_monitoring/04_relation.md` | L158, L257, L606 |
| 8 | `SDD/sub/SDD_rule_monitoring/06_helper.md` | L30 |
| 9 | `SDD/sub/SDD_rule_monitoring/07_tests.md` | L44, L45, L46 |
| 10 | `SDD/sub/SDD_rule_monitoring/08_chain.md` | L64, L75, L119 |
| 11 | `SDD/sub/SDD_skills.md` | L67, L117, L147 |
| 12 | `SDD/sub/SDD_deploy.md` | L371 |

### `C1` 2건

| # | 파일 | 줄 |
|--:|---|---|
| 1 | `SDD/sub/SDD_rule_monitoring/03d_hook_session.md` | L132, L155, L156 |
| 2 | `SDD/sub/SDD_rule_monitoring/08_chain.md` | L83, L141 |

## 1단 — `C2` 12건 🟢 (2026-09-01)

**세는 규칙**: 회차가 아니라 **줄** 단위로 센다 — 한 회차가 좌표를 최대 셋까지 준다.

| 판정 | 줄 | 처리 |
|---|--:|---|
| 🔴 **값이 어긋났다** | **2** | 실측을 다시 재어 고치고 날짜를 달았다 |
| 시점이 없었다 | **13** | `git blame` 으로 **그 줄이 쓰인 날**을 달았다 |
| 모호 | 9 | 「지금 목록」 표 행 · 제목 · 상태 칸 — 기록만 |
| 오탐 | 3 | 요구 서술 · 규칙 서술 · 조건부 미래 |

### 🔴 값이 어긋난 둘

| 어디 | 문서가 적은 값 | 2026-09-01 실측 |
|---|---|---|
| `SyRS.md:18` | 「**넷**은 여전히 이 문서를 직접 이행한다」 | **다섯** |
| `SyRS.md:49` | `skills/` (**9개**) | **16개** |

**2026-08-30 회차와 같은 꼴이다** — 그때도 「셋이 이미 낡아 있었다」.
**날짜가 없어 낡은 줄 몰랐던 것**이지 누가 안 고친 것이 아니다.

### 날짜를 단 13줄

`01_categories`(2) · `03c_hook_code`(1) · `03d_hook_session`(1) · `04_relation`(3) ·
`08_chain`(3) · `skill_layer_design`(2) · `SyRS`(위 둘에 함께)

🔴 **값을 고치지 «않은» 것이 하나 있다** — `skill_layer_design.md:117` 의 「`doc-*` 넷」이다.
실물은 **10개**이나 그 문장이 *「doc-* 가 넷」* 인지 *「doc-* 중 넷」* 인지 갈리지 않는다.
**지어내면 거짓이 되므로 날짜만 달았다**(2026-08-14 실측).

## 2단 — `C1` 2건 🟢 (2026-09-01)

| 판정 | 건수 | 무엇 |
|---|--:|---|
| 진짜 | **0** | — |
| 오탐 | **2** | 둘 다 **인용**이다 |

| 어디 | 무엇을 인용하나 | 왜 오탐인가 |
|---|---|---|
| `03d_hook_session.md` L132·L155·L156 | 구현 파일 이름 | **설계 성질(범주)을 설명**하려고 쓴다 |
| `08_chain.md` L83·L141 | 시험 ID(`IT-19`·`IT-16`) | **근거**로 인용한다 — 대응 선언이 아니다 |

**가르는 줄은 [체계 §4.9](../../documentation_system/04_format.md)<!--r333758366061--> 그대로다** —
*「위층이 자기를 설명하려고 아래층 항목을 가져다 쓰는 것은 문장의 성분이지 매핑이 아니다」*.

2026-08-30 회차는 6건 중 **진짜 3 · 오탐 3** 이었다. 이번은 **2건 다 오탐**이다.

## 3단 — 마감 🟢 (2026-09-01)

- [x] `walkthrough` 작성 — 계획과 달랐던 것 넷
- [x] 곁가지를 예정 `Q-179` 로
- [x] `Project_Task` 완료 등재 · `check_all`

---

## 변경이력

- **2026-09-01** — 착수. 0단 좌표 확정.
