---
type: phase
updated: 2026-09-19
status: closed
tag: t832294133001
---

## Phase 170 — 생성물의 갱신일을 쓰는 «공통 함수» 를 세우고 다섯에 물렸다 🟢 (2026-09-19)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/gen_common.py`(신설) · `gen_changelog_index` · `gen_traceability` · `gen_work_task_index` · `gen_works_index` · `gen_module_task` · `tests/test_generated_updated.py`(신설) |
| **상위** | [DD-DS-28]<!--r148718067014--> — 설계는 `SDD` §3.25<!--r148718067014--> 가 갖는다 |
| **조율** | [`generated_doc_updated_field`](../../../../Works/generated_doc_updated_field/work_plan.md)<!--r920077420466--> Phase 3a |

> **이 문서가 쓰는 기호**: **끝남**은 🟢

---

### 한 것

| # | 무엇 |
|:-:|---|
| 1 | `gen_common.py` — `same_ignoring_updated` · `stamp_updated` · `write_generated` |
| 2 | 생성기 다섯의 비교·쓰기 지점을 그 함수로 바꿨다 |
| 3 | 시험 아홉 — 갱신·멱등·줄끝·frontmatter 없는 경우 |

### 비교에서 «갱신일을 뺀» 것이 핵심이다

**매 실행 날짜를 찍으면 원본을 안 고쳐도 파일이 바뀐다.**
그러면 변경 계약이 매번 울고 생성기의 멱등이 깨진다.

```python
if same_ignoring_updated(cur, new) and raw == cur.encode("utf-8"):
    print("이미 최신"); return 0
```

**CRLF 방어는 그대로 두었다** — `raw == cur.encode()` 가 *「디스크가 이미 LF 인가」* 를 묻는다.
2026-08-08 실사고에서 CRLF 인 파일이 *「이미 최신」* 으로 판정되어 영영 안 쓰인 적이 있다.

### 「그 줄이 없다가 생긴 것」도 차이로 센다

비교용 정규화는 **값만 지우고 줄은 남긴다.**
줄째 지우면 `updated:` 가 아예 없던 문서에 그것이 **생기는 변화를 놓친다.**

### 낡은 값은 «다음 내용 변경 때» 맞아진다

지금 `CHANGELOG.md`·`Tag.md` 의 값은 낡은 채로 남는다 —
**안 다시 썼으므로 그 날짜가 「다시 쓰인 때」로는 정확하다.**
일회성 강제 갱신을 두지 않았다: 그러면 *「오늘 다시 썼다」* 는 거짓을 박게 된다.

## 변경이력

- **2026-09-19** — 작성.
