---
type: analysis
updated: 2026-08-09
status: reviewed
tag: t501519728295
---

# `Works/` 의 작업이 `Implementation` Feature 로 덮이나 — 실측

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **물음** | `Works/` 에 흩어진 작업 중 **고칠 자리가 없는 산출물**이 있나 |
| **답** | **거의 없다** — 빈 곳 하나(`adapters/`)뿐이고 그것은 **2026-06-13 이후 멈춰 있다** |
| **경위** | [`Project_Task`](../Project_Task.md)<!--r589388193006--> 예정 **32** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **확인됨**

> **작업 폴더를 만들지 않았다.** 코드도 문서도 고치지 않은 **조사**라
> `Analysis/` 문서 하나가 전부다([체계 §4.8]<!--r255637057060--> 셋째 갈래).

---

## 1. 물음을 바꿨다

예정 32 는 *"25개 중 몇이 `Implementation` 이었어야 하나"* 를 물었다.
**그 답은 값이 낮다** — 박제는 옮기지 않으므로([체계 §1.1]<!--r157026667174-->) 알아도 할 일이 없다.

| | 등록 당시 | **실제로 물은 것** |
|---|---|---|
| 묻는 것 | 그때 자리가 맞았나 | **지금 고칠 자리가 있나** |
| 결과 | 목록 | **열어야 할 Feature** |

**`repo_ops` 가 그 형태의 실증이다**(2026-08-09) —
`skillization`(박제)이 만든 skill 을 그 뒤 **4번 고쳤는데 기록할 자리가 없었다.**

## 2. 재는 법 — 역방향

**25개를 다 읽지 않았다.** `Implementation/` 쪽에서 거꾸로 훑었다.

> **산출물 계열을 세고, 그 계열을 받는 Unit 이 있는지 본다.**
> 없으면 빈 곳이다. 25개 읽기보다 싸고, **놓치는 방향이 반대다**(과잉 대신 누락).

## 3. 실측 — 계열별 주인

| 계열 | 받는 곳 | 100커밋 |
|---|---|---:|
| `scripts/` | `rule_monitoring` **8 Feature** + Unit 직속 | **49** |
| `tests/` | `rule_monitoring/regression_tests` | 29 |
| `hooks/` | `rule_monitoring/hooks` | 22 |
| `skills/` | `Skills` **3 Feature** | — |
| `install/` · `profiles/` · `manifest.yaml` | `Deploy` **2 Feature** | — |
| `documents/documentation_system/` | `documentation_system` | — |
| **`adapters/`** | **없다** | **4** |
| `agents/` · `commands/` · `directives/` · `overrides/` · `packaging/` | 없다 | **각 1** |

## 4. `scripts/` 는 전수 덮인다(overwrite)

**아홉 중 여덟이 Feature 소유다.**

| 스크립트 | 주인 |
|---|---|
| `check_docs` · `gen_changelog_index` | `doc_checker` |
| `check_change_contract` · `check_doc_staleness` | `relation_checkers` |
| `check_answer` | `answer_checker` |
| `normalize_frontmatter` · `relink_docs` | `helpers` |
| `replay_hook` | `hooks` |
| **`check_all`** | **Unit 직속** — 넷을 묶는 진입점이라 한 Feature 에 안 속한다 |

**`check_all.py` 를 무소속으로 판정할 뻔했다.** Feature 계획서에 없어서다.
그러나 Unit `Work_Task` 가 **두 번** 기록하고 있었다 — **기록은 남고 있다.**

## 5. 빈 곳 하나 — 그리고 그것은 멈춰 있다

`adapters/agent_md_to_codex_toml`(transform 핸들러)만 어느 Feature 에도 없다.
`typed_manifest_design`(설계)이 언급할 뿐이다.

| 언제 | 무엇 |
|---|---|
| 2026-06-13 (×2) | **실제 코드 변경**(Ver 0.1 · 0.2) |
| 2026-07-29·30 | **문서 마이그레이션의 부수** — 경로 이동뿐 |

**두 달 가까이 코드가 안 바뀌었다.** 나머지 다섯 계열(`agents`·`commands`·
`directives`·`overrides`·`packaging`)도 각 1회로 같은 상태다.

**지금 Feature 를 열면 빈 폴더가 된다**([체계 §2.1]<!--r675127520621--> 금지).
**사건 트리거로 남긴다** — 고칠 일이 생기면 그때 `Deploy` 아래에 연다.

## 6. 판정

| # | 항목 | 판정 |
|:-:|---|---|
| 1 | 고칠 자리가 없는 **살아 있는** 산출물 | 🟢 **없다** |
| 2 | `adapters/` 외 5계열 | ⬜ **멈춤** — 사건 트리거 |
| 3 | `Works/` 25개 이동 | ❌ **하지 않는다**(박제 · [체계 §1.1]<!--r157026667174-->) |
| 4 | 체계 표의 낱말 | 🟢 **v8.37 이 이미 고쳤다** |

**예정 32 의 물음 둘 중 하나는 등록 당일에 해소됐다.**

## 7. 왜 지금은 덮여 있나

**같은 날 세 가지가 자리를 채웠다.**

| 무엇 | 언제 |
|---|---|
| `documentation_system` Unit 신설 | 2026-08-09 (예정 30) |
| `repo_ops` Feature 신설 | 2026-08-09 |
| [체계 §4.8]<!--r255637057060--> **조건을 예시 앞으로**(v8.37) | 2026-08-09 |

**예정 32 를 등록한 아침에는 빈 곳이 여럿이었고, 저녁에는 하나였다.**


## 변경이력

- **2026-09-11** — 변경이력 구역을 뒤늦게 열었다(소급 · `v8.210`).

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 산출물 계열 | 한 Unit 이 키우는 실물의 묶음(`skills/` · `scripts/` …) |
| 자리 부재 | 고칠 대상은 사는데 **기록을 적을 문서가 없는** 상태 |
| 역방향 조사 | 대상을 다 읽는 대신 **받는 쪽에서 거꾸로** 훑는 것 |
| 사건 트리거 | 할 시점을 날짜가 아니라 **조건에** 붙이는 것 |
