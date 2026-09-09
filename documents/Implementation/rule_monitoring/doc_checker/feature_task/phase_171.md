---
type: phase
updated: 2026-08-28
status: closed
tag: t902545846769
---

## Phase 171 — `검사 D5` 가 Phase 이름의 «slug 변종» 을 못 봤다 🟢 (2026-08-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/check_docs.py` — `TRACE_PHASE` |
| **경위** | [319차](../../../../Project_Task/completed_301_330/entry_2026-08-28_surface_changed_first.md)<!--r492294963609--> 마감 중 `검사 D5` 가 **26 → 27** 로 늘어 드러났다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../../../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남**

---

### 무엇이 틀렸나

```python
r"(?:work_task|feature_task)/phase_\d+\.md"        # 종전 — 숫자로 «끝나는» 꼴만
r"(?:work_task|feature_task)/phase_\d+[^/]*\.md"   # 지금 — slug 가 붙어도 본다
```

Phase 파일 이름에 **slug 변종**이 있다 — `phase_14_changed_first.md` 꼴이다.
실측(2026-08-28): `feature_task/` 아래 **324개 중 16개**가 그 꼴이다.

**그 Feature 의 완료 항목은 통째로 «경위 없음» 이 된다.** `surface_checker` 가 전량 slug 이라
그 Feature 를 가리키는 등재는 **처음부터 걸릴 수밖에 없었다.**

### 이 회차에 `검사 D5` 가 두 번째로 좁았다

| 차수 | 무엇이 좁았나 |
|---|---|
| 317 | 변경이력을 **폴더형(`/Changelog/`)** 한 꼴로만 봤다 |
| **319** | Phase 이름을 **숫자로 끝나는** 꼴로만 봤다 |

🔴 **둘 다 규격이 아니라 코드가 좁았다** — 체계 §5.6 은 경위를 「작업 문서」라고만 정한다.
**실물의 변종을 세지 않고 짠 정규식**이 같은 자리에서 두 번 걸렸다.

### 시험

| 무엇 | 값 |
|---|---|
| 더한 시험 | **1** — slug 변종 둘(`feature_task` · `work_task`) |
| 전체 | **893 통과 · 1 xfail** |
