---
type: completed_entry
updated: 2026-08-29
status: reviewed
tag: t881686319662
---

# 348차 — STALE 16 을 읽고 판정했다 · 셋만 진짜였다 (2026-08-29)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [331~360차](../completed_331_360.md)<!--r142963007434--> |
| **경위** | 347차가 남긴 몫 — [`toolchain_portability`](../../Works/toolchain_portability/walkthrough.md)<!--r801604968102--> §6 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢 · **남긴 것** 은 🟡

**16행 · 문서 12개를 근거 일곱 덩어리로 묶어 읽었다.** 고친 것은 **셋**이다.

## 판정 표 — 이 작업의 산출물

| 문서 | 판정 |
|---|---|
| `Guide/system_internals` | **고쳤다** — 아래 |
| `Skills/doc_procedure/feature_plan` | **고쳤다** — `doc-migrate` 가 세 목록에서 빠져 있었다 |
| `Deploy/profile_bootstrap/feature_plan` | **고쳤다** — `WP-32` 만 변경이력에 없었다 |
| `SDD_Top` (근거 넷) | 고칠 것 없음 — **요구 목록을 일부러 두지 않는다**. 정본은 `Traceability.md` §4.2 |
| `SDD/documentation_system_design` | 고칠 것 없음 — 체계 §2.1·§1.3 을 **가리키기만** 한다 |
| `SDD/skill_layer_design` | 고칠 것 없음 — 아래 |
| `SDD/tag_tool_design` | 347차에 이미 고쳤다(`검사 D19` 가 잡았다) |
| `doc_checker`·`doc_rules`·`gen_tags`·`pandoc_slide`·`repo_ops` 계획서 | 고칠 것 없음 — 인용한 절이 안 바뀌었다 |

## 🔴 숫자가 어긋나도 고치면 안 되는 자리가 있었다

`skill_layer_design.md` 에 skill 개수가 두 번 적혀 있고 **둘 다 지금 값과 다르다.**

| 자리 | 적힌 값 | 실제 | 판정 |
|---|---|---:|---|
| 24행 「스킬 9개를 만든 작업이 전부 `Works/` 에 있었고」 | 9 | 15 | **그대로** — 과거 관찰 |
| 260행 「§1 은 스킬 10, §5 는 합이 11」 | 10 | 15 | **그대로** — 어제 잡은 불일치 기록 |

**둘 다 그때의 사실이다**(`작업 원칙 WP-21`). 고쳤다면 검사는 통과하고 **이력은 거짓이 됐다.**
판정 축은 *「숫자가 있나」* 가 아니라 **「현재값인가 스냅샷인가」** 였다.

## 고친 셋

| 무엇 | 왜 낡았나 |
|---|---|
| `system_internals` — *「조용히 건너뛴다」* | 이번에 **이유를 내게 바꿨다**(`SR-68`). 단정이 거짓이 됐다 |
| `system_internals` — 「`check_all.py` **117줄**」 | 실제 **225**. 자주 바뀌는 값이라 **고치지 않고 뺐다**(`WP-21`) |
| `doc_procedure` 계획서 | `doc-migrate` 가 `source:`·「대상」 행·표 **셋 다**에서 빠졌다 |
| `profile_bootstrap` 계획서 | `WP-31` 까지는 다 있는데 **`WP-32`(2026-08-27)만** 없었다 |

🔴 **뒤 둘은 신선도가 아니면 못 찾는다** — 어느 검사도 *「Feature 가 늘었는데 목록에 없다」* 를
보지 못한다. 해시가 *「근거가 바뀌었다」* 라고만 말한 자리에서 사람이 읽어 찾았다.

## 🟡 남긴 것

`typed_manifest_design` 의 변경은 `implements` frontmatter 한 줄(`SR-10`~`12` 추가)이라
`profile_bootstrap` 계획서에 닿지 않는다. **근거가 잘못 걸린 것은 아니다** —
그 계획서는 설계 «항목»(`DD-TM`)을 받지 요구 목록을 받지 않는다.

## 결과

**STALE 16 → 0.** 전량 `--update` 를 쓰지 않고 **읽은 문서마다 `--file` 로 열두 번** 찍었다.
