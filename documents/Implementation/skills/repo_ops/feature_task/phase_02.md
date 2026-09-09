---
type: phase
updated: 2026-08-14
status: closed
tag: t788023521099
---

## Phase 2 — 현재 구조와 엔진 경계를 적었다 ✅ (2026-08-14)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **상위** | 요구 [SR-36]<!--r819939602229--> |
| **조율** | [`Works/skill_layer_fill`](../../../../Works/skill_layer_fill/work_plan.md)<!--r218628221406--> |

- [x] 🟢 §1.1 **현재 구조** 신설 — 세 스킬의 실물과 부속
- [x] 🟢 **엔진이 이 저장소에 없다**는 경계를 적었다

### 이 묶음만 설계의 두 자리 밖이다

`SDD` §1.2 는 엔진이 사는 자리를 둘로 정한다 — 저장소 `scripts/` · skill 안 `scripts/`.
**`wiki-*` 는 어느 쪽도 아니다.** `restore_wiki.py`·`sync_wiki.py` 는 `Dev_Wiki` 쪽이다.

| 결과 | 무엇 |
|---|---|
| 검증 | **이 저장소만으로 못 한다** |
| 감시 | 그 도구가 바뀌어도 **변경 계약도 신선도도 침묵한다** |

**지금은 값이 작다** — Pass A 가 2026-07-27 에 동결돼 그 도구를 돌리지 않는다.
**되살리면 다시 봐야 한다** — 그때는 이 경계가 실제 위험이 된다.

`subtree-absorb` 는 엔진이 **아예 없다** — `git subtree` 명령만 쓴다.
**skill 이 반드시 엔진을 갖는 것은 아니다**를 보여 주는 사례다.

**조율은 [`Works/skill_layer_fill`](../../../../Works/skill_layer_fill/work_plan.md)<!--r218628221406--> 이 갖는다.**
