---
type: phase
updated: 2026-08-26
status: closed
tag: t936234743918
---

# Phase 161 — `doc-work` §2.7 에 「내 것만 찍는다」를 넣었다

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **진입점** | [feature_task.md](../feature_task.md)<!--r662879854391--> |
| **변경 대상** | `skills/doc-work/SKILL.md` §2.7 — 신선도 안내 |
| **경위** | [`baseline_file_scope`](../../../../Works/baseline_file_scope/walkthrough.md)<!--r444697190269--> |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 볼드 — **가장 자주 틀리는 곳**

---

## 무엇을 넣었나

```bash
python <ai_agent_skills>/scripts/check_doc_staleness.py --root <루트> --file <내 문서> --update
```

**남의 `STALE` 이 섞여 있으면 `--file` 로 내 것만 찍는다.**
전량 `--update` 는 **남의 문서에도 검토 도장을 찍는다.**

## 경고 기준선에는 이 모드가 없다

그쪽은 **총계**라 한 파일로는 판정이 성립하지 않는다 —
`check_docs.py --file` 이 기준선을 **아예 안 건드리는** 것이 그 이유다.
**두 기준선을 한 이름으로 부르지 않게** 이 절에 함께 적었다.

## 왜 이 절인가

`§2.7` 이 이미 *"`--update` 는 읽은 뒤에 돌린다"* 를 갖고 있다.
**같은 규율의 확장**이라 새 자리를 만들지 않았다 — 「읽은 것만 찍는다」가 그 문장의 다음 걸음이다.
