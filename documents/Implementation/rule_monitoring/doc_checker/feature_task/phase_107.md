---
type: phase
updated: 2026-08-18
status: closed
tag: t695219293014
---

## Phase 107 — 폭 계산에서 Tag 의 «숨은 번호» 를 뺐다 ✅ (2026-08-18)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `check_docs.py`(`strip_tags` 신설 · 적용 2곳) · `check_answer.py` · `SDD` §5 |
| **계기** | 조율형 [`tag_identifiers`](../../../../Works/tag_identifiers/work_plan.md)<!--r563552129705--> — **Phase B** |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과** — 상태 표시 전용

---

### 한 것

- [x] `TAG_HIDDEN` · `strip_tags` 신설 — `display_width` 바로 뒤
- [x] `metrics_of()` 의 폭 계산에 적용 — `검사 W6`
- [x] `own_identifiers()` 에 적용 — 제목의 숨은 번호가 `검사 R1` 면제로 새는 것을 막는다
- [x] `check_answer.py` 가 **같은 함수를 import** 한다
- [x] 회귀 시험 `test_tag_width.py` **9건** · `tests/README` 등재
- [x] `SDD` §5 에 *"`overflow_pct` 도 「읽는 화면」을 잰다"* 노트
- [x] 🟢 전체 **434건 통과** · 변이 18종 전부 잡힘

### `display_width` 를 고치지 않은 근거

그 함수는 **「글자의 폭」만 아는 순수 함수**다. markdown 지식을 넣으면
다른 데서 쓸 때 조용히 틀린다. 대신 **호출부 두 곳**에서 벗긴다.

### 규격 밖 표기는 빼지 않는다

하이픈이 섞이거나 12자리 미만이면 **폭에서도 드러난다.**
`검사 D15` 가 붙기 전까지 조용히 지나가지 않게 하는 성질이며, 시험 둘이 그것을 박제한다.

### 선례가 옆에 있었다

`SDD` §5 가 이미 *"`task_item_chars` 는 「본문」을 잰다 — 링크를 표시 텍스트로 바꾼 뒤 센다(count)"*
를 적고 있었다. **재려는 것은 사람이 보는 분량**이라는 같은 축이라, 노트를 나란히 달았다.
