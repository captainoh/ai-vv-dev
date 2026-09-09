---
type: work_plan
updated: 2026-09-02
status: closed
tag: t792756285873
source:
  - scripts/gen_module_task.py
  - scripts/check_docs.py
---

# `modules:` 를 frontmatter 규격에 등재한다 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **무엇** | 발췌 판정의 입력인데 [체계 §5.2]<!--r703342184161--> 목록에 없어 `검사 F3` 이 운다 |
| **왜** | **도구는 쓰는데 규격이 모른다** — 쓰면 걸리고, 안 쓰면 발췌가 안 선다 |
| **변경 대상** | 04_format.md §4.2<!--r703342184161--> — 표 한 행 |
| **진척** | [work_task.md](work_task.md)<!--r627015467201--> · 결과는 [walkthrough](walkthrough.md)<!--r621662618731--> |
| **대기열** | `Project_Task` §2 의 `Q-194` — 이 작업으로 닫는다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **되고 있음** · ⬜ **아직**

---

## 1. 배경

`gen_module_task.py` 는 완료 항목의 `modules:` 를 읽어 **어느 module 로 발췌할지** 정한다.

```python
def modules_of(fm: dict) -> list[str]:
    """`modules: [a, b]` 를 읽는다. 없으면 빈 목록 — top 전용이다."""
```

**그 필드가 [체계 §5.2]<!--r703342184161--> 표에 없다.** `check_docs.py` 의 `VALID_FIELDS` 에도 없어
`검사 F3` 이 *"체계 §5.2 목록 밖"* 으로 보고한다.

**실측(2026-09-02)**: `triangle_game` 에서 **11건**.
**세는 규칙**: `check_docs.py --all-roots` 의 `F3` 중 `modules` 문구.

🔴 **딜레마가 성립한다** — 쓰면 `F3` 이 울고, 안 쓰면 발췌가 안 선다.
**규격이 실물을 못 따라잡은 자리**다.

## 2. 무엇을 바꾸나

| # | 무엇 | 어디 |
|:-:|---|---|
| 1 | 표에 `modules` 한 행 | `04_format.md` §4.2 |
| 2 | `VALID_FIELDS` 에 `"modules"` | `scripts/check_docs.py` |
| 3 | 회귀 시험 | `tests/` |
| 4 | 변경로그 `v8.167` | `Changelog/` |

## 3. 설계 판단

| 판단 | 대안 | 택한 이유 |
|------|------|-----------|
| 표에 **등재**한다 | 검사기에서만 허용 | 규격이 정본이다 — 코드만 고치면 다음 사람이 근거를 못 찾는다 |
| 자리는 `generated_by` **뒤** | `implements` 옆 | 관계 필드가 아니라 **도구가 읽는 값**이다 |
| `type` 제한을 두지 않는다 | `completed_entry` 전용으로 | 생성기가 `type` 을 안 보고 `modules:` 만 본다 — 규격이 코드보다 좁으면 갈린다 |

## 4. 영향 범위

| 대상 | 영향 | 조치 |
|------|------|------|
| `triangle_game` 의 11건 | 🟢 **경고가 사라진다** | 문서는 안 고친다 |
| `gen_module_task.py` | **없다** — 이미 읽고 있다 | — |
| 다른 저장소 | 없다 — `modules:` 를 쓰는 곳이 없다 | — |

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|---|------|-----------|
| V1 | `F3` 해소 | `triangle_game` 에서 `modules` 문구가 **0건** |
| V2 | 회귀 | `pytest tests -q` 통과 |
| V3 | 규격·코드 일치 | 표의 필드 집합 == `VALID_FIELDS` |

## 6. 되돌리기

표 한 행과 집합 한 원소이므로 `git revert` 로 원복한다.

---

## 변경이력

- **2026-09-02** — 신설. `Q-194` 를 열었다.

---

## 📖 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 발췌 판정 | 완료 항목을 **어느 module 로 옮길지** 정하는 것. `modules:` 가 입력이다 |
| `VALID_FIELDS` | `check_docs.py` 가 허용하는 frontmatter 키 집합. `검사 F3` 의 기준 |
