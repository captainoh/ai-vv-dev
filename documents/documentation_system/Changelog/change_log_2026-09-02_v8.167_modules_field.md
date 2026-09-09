---
type: changelog_entry
updated: 2026-09-02
status: reviewed
tag: t583959661622
---

# 2026-09-02 · v8.167 — `modules:` 를 frontmatter 규격에 등재한다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **대상** | 040_format.md §4.2<!--r703342184161--> — 표 한 행 |
| **색인** | [체계 변경이력](../CHANGELOG.md)<!--r562333878984--> |
| **성격** | **박제** — 2026-09-02 의 판단이다 |

---

## 무엇을 바꿨나

| # | 무엇 | 어디 |
|:-:|---|---|
| 1 | 표에 `modules` 한 행 | §4.2 |
| 2 | `VALID_FIELDS` 에 `"modules"` | `check_docs.py` |
| 3 | 회귀 시험 2건 | `tests/test_check_docs.py` |

## 🔴 딜레마가 성립하고 있었다

`gen_module_task.py` 는 완료 항목의 `modules:` 를 읽어 **어느 module 로 발췌할지** 정한다.
그런데 그 필드가 §4.2 표에도 `VALID_FIELDS` 에도 없었다.

| 쓰면 | 안 쓰면 |
|---|---|
| `검사 F3` 이 *"§4.2 목록 밖"* 으로 운다 | 발췌가 서지 않는다 |

**규격이 실물을 못 따라잡은 자리다.** 실측(2026-09-02): `triangle_game` 에서 **11건**.

## 자리를 `generated_by` 뒤로 둔 근거

`implements`·`verifies` 는 **사슬 관계**를 적는 필드이고, `modules` 는 그것이 아니다 —
**도구가 읽는 값**이라 `source`·`generated_by` 와 같은 무리다.

## `type` 제한을 두지 않았다

생성기가 `type` 을 보지 않고 `modules:` 만 읽으므로,
규격을 `completed_entry` 전용으로 좁히면 **코드보다 좁아져 갈린다.**

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 발췌 판정 | 완료 항목을 **어느 module 로 옮길지** 정하는 것 |
| `VALID_FIELDS` | `check_docs.py` 가 허용하는 frontmatter 키 집합 |
