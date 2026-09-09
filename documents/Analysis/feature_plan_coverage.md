---
type: analysis
updated: 2026-08-15
status: reviewed
tag: t200769091492
source:
  - documents/Implementation/rule_monitoring/doc_checker
---

# Feature 계획서가 Phase 를 얼마나 아는가 — 2026-08-15 스냅샷

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | `doc_checker` 의 Phase **17개**를 계획서와 대조했다 |
| **왜** | *"계획서와 `Work_Task/` 를 비교하면 누락이 보인다"* 를 판정하려고 |
| **수명주기** | **[박제]** — 그날의 사실이다. 나중에 갱신하지 않는다(`작업 원칙 WP-21`[WP-21]<!--r476959438020-->) |
| **경위** | [`Works/feature_plan_drift`](../Works/feature_plan_drift/work_plan.md)<!--r891161348684--> |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 큰 발견**

> 🔴 **수치는 여기가 정본이다.** 계획서·Phase 는 링크만 건다.

---

## 1. 대응 (n = 17)

| 상태 | Phase | 수 |
|---|---|:-:|
| 계획서에 **절**을 갖는다 | 53 · 54 · 63 · 64 · 66 | 5 |
| **변경이력에만** 있다 | 69 · 76 | 2 |
| **아무 데도 없다** | 58 · 59 · 70 · 73 · 77 | 5 |
| 옛 Unit 계획서에서 **흡수** | 06 · 13 · 38 · 43 | 4 |

검사 코드로 보면 더 뚜렷하다 — `검사 L4`(Phase 73)와 `검사 R2`(Phase 70)는
계획서에 **한 번도 나오지 않는다**.

## 2. 🔴 절 신설이 멈춘 시점이 한 지점이다

| 무엇 | 날짜 |
|---|---|
| 마지막으로 절을 받은 Phase(§8 `검사 D5`) | 2026-08-13 |
| 계획서 `updated:` | 2026-08-13 |
| 체계 `v8.43` 이 **조율형 `Works/`** 를 규격화 | 2026-08-14 |

그 뒤 Phase 69 · 70 · 73 · 76 · 77 중 절을 받은 것은 **0개**다.

## 3. 이후 작업 넷은 전부 조율형 폴더를 열었다

| 작업 | 조율형 폴더 | 3종 |
|---|---|:-:|
| `검사 D6` | `queue_reference_integrity` | 🟢 |
| `검사 R2` | `format_section_split` | 🟢 |
| `검사 L4` | `walkthrough_type_integrity` | 🟢 |
| `검사 W8` 계측 | `task_item_length_metric` | 🟢 |

**앞 문서화가 그쪽에 있다.** 같은 내용을 Feature 계획서에도 쓰면 두 벌이 되므로,
절이 안 생긴 것 자체는 규칙에 맞다([체계 §5.3]<!--r578290112078-->).

## 4. 감시 공백 — 이 방향을 보는 장치가 0개였다

| 장치 | 이 방향을 보나 | 왜 |
|---|:-:|---|
| `검사 D2` | ❌ | 3종이 **있나**만 본다. 최신인지는 안 본다 |
| 신선도 | ❌ | 계획서 `source:` 에 **`Work_Task` 가 없다** |
| 변경 계약 | ❌ | 트리거는 있는데 `then` 이 `Project_Task` 하나다 |
| `gen_work_task_index` | ❌ | 색인만 만든다 |

**변경 계약이 가장 아깝다** — `work-task-updated` 는 `v8.38` 부터
`documents/Implementation/**/Work_Task/*.md` 를 **이미 트리거로 갖고 있었다**.
빠진 것은 장치가 아니라 `then` **한 덩어리**다.

## 5. Feature 계획서 일곱의 `source:` — 생성물 선례는 없다

| Feature | `source:` 에 담긴 것 |
|---|---|
| `doc_checker` | `SDD` 2 + `scripts/check_all.py` |
| `relation_checkers` | `SDD` 1 + `change_contract.common.yaml` |
| 나머지 다섯 | `SDD` 만 |

**전부 손으로 쓰는 문서다.** 생성물을 근거로 삼은 곳이 하나도 없다 —
`Work_Task.md`(색인)를 넣자는 안을 기각한 실측 근거다.

## 6. 재현

```bash
# Phase 목록
cat documents/Implementation/rule_monitoring/doc_checker/feature_task.md
# 계획서가 그 Phase 를 아는가
grep -c "phase_NN" documents/Implementation/rule_monitoring/doc_checker/feature_plan.md
```

## 변경이력

- **2026-08-15** — 최초 작성.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 앞 문서화 | 코드를 고치기 전에 무엇을 왜 바꾸는지 적는 것(`작업 원칙 WP-27`[WP-27]<!--r755489042361-->) |
| 조율형 Works | 한 작업이 여러 자리에 걸칠 때 조율표로 잇는 작업 폴더 |
| `source:` | 그 문서가 근거로 삼은 파일 목록. 신선도 검사가 이것을 본다 |
| 생성물 | 기계가 만드는 파일. 손으로 고치지 않고 근거로도 삼지 않는다 |
