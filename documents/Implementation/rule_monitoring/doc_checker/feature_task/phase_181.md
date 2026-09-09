---
type: phase
updated: 2026-08-30
status: closed
tag: t280310280576
---

# Phase 181 — `검사 L2` 를 `phase` 계열까지 넓혔다 (2026-08-30)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | [계획서](../feature_plan.md)<!--r923254708673--> |
| **변경 대상** | `check_docs.py` 의 `check_upstream`·`_code_types` · `SDD` §2.4 |
| **짝 Phase** | [`doc_rules` Phase 146](../../../documentation_system/doc_rules/feature_task/phase_146.md)<!--r332687806286--> — 규격이 먼저다 |
| **경위** | 조율형 [`phase_upstream_link`](../../../../Works/phase_upstream_link/work_plan.md)<!--r473814445352--> Phase B |

> **이 문서가 쓰는 기호**([체계 §1.2](../../../../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음·통과** 는 🟢

---

## 1. 무엇을 넣었나

```python
    is_leaf = kind == "phase"
    if not (is_chain or is_leaf) and (doc.name not in PLAN_NAMES or not (is_works or is_tool_impl)):
        return []
```

- `_code_types()` 의 `"L2"` 에 `"phase"` 를 더했다 — `검사 D28` 의 층 배정이 그것을 읽는다
- docstring 을 고쳤다 — *"`Works/<issue>/work_plan.md` 만 대상"* 은 **이미 낡아 있었다**

## 2. 함께 되돌린 것 — 거짓 주석

`HEADER_ROWS` 옆에 *「`phase` 는 «일부러» 없다 — 최다 행을 `검사 L2` 가 이미 잰다」* 가 있었다.
**그 검사는 그 계열을 한 건도 보지 않았다.** 근거를 **AND 이기 때문**으로 갈아 끼웠다.

## 3. 시험

| 어디 | 무엇 |
|---|---|
| `test_chain_header_checks.py` | `PhaseUpstream` 묶음 4건 — 둘 다 없음 · 상위 · 변경 대상 · **박제 면제** |
| `test_check_docs.py` | `test_phase_is_deliberately_not_measured` 의 **근거를 참으로** 고쳤다 |

🔴 **단언은 그대로 두었다** — `검사 D12` 에 `phase` 를 열지 않는 것은 여전히 맞다.
**바뀐 것은 그 판단의 근거뿐이다.**

## 4. 실측

| 무엇 | 값 |
|---|--:|
| `phase` 문서 | 361 |
| 그중 박제 | 348 |
| 늘어난 지적 | **8** |
| 같은 작업에서 없앤 것 | 8 |
| 다른 저장소(`triangle_game`·`md_to_video`) | **0** |

🟢 회귀 시험 **전량 통과** — 늘어난 것은 4건이다.

## 5. 되먹임 성격

`FEEDBACK_PREFIX` 에 `L` 이 있어 **상시** 되먹인다(`검사 D12` 는 신설 문서에만).
살아 있는 `phase` 가 늘 10여 건이라 소음이 되지 않고, **새 Phase 를 만드는 순간** 걸린다.

---

## 변경이력

- **2026-08-30** — 세웠다. 체계 `v8.160` 을 받는다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 되먹임(feedback) | hook 이 지적을 모델에게 되돌려 주는 것. 파일은 그대로다 |
| 층 배정 | 어느 검사 코드가 **어느 계열에 걸리나** 를 적어 둔 지도(`_code_types`) |
