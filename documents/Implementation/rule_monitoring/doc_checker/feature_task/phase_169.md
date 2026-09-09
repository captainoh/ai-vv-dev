---
type: phase
updated: 2026-08-28
status: closed
tag: t156355179503
---

## Phase 169 — `검사 D5` 가 「한 파일형 변경이력」을 경위로 안 봤다 🟢 (2026-08-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `scripts/check_docs.py` — `TRACE_FILES` |
| **경위** | [317차](../../../../Project_Task/completed_301_330/entry_2026-08-28_split_requirement_table.md)<!--r232964118601--> 마감 중 `검사 D5` 가 **26 → 27** 로 늘어 드러났다 |

> **이 문서가 쓰는 기호**([체계 §1.2](../../../../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 볼드로 적는다 · 🟢 **통과**

---

### 무엇이 틀렸나

```python
TRACE_FILES = ("walkthrough.md",) + TASKDOC_NAMES + PLAN_NAMES                 # 종전
TRACE_FILES = ("walkthrough.md", "CHANGELOG.md") + TASKDOC_NAMES + PLAN_NAMES  # 지금
```

체계 §5.6 은 `검사 D5` 의 예외를 **변경이력·ADR·`Analysis`** 셋으로 정한다.
그런데 코드는 변경이력을 **`TRACE_DIRS` 의 `/Changelog/`** 로만 알아봤다 —
**폴더형 한 꼴만** 본 것이다.

**변경이력은 두 꼴이다.** 체계 문서는 「변경 하나 = 파일 하나 + 색인」으로 갔지만
`SDD/020_SDD_rule_monitoring/CHANGELOG.md` 는 아직 **한 파일**이고, 그 파일 자신이
*«아직 한 파일이다 — 생성기 일반화가 먼저다»* 라고 적어 두었다.

**규격과 코드가 어긋난 것이지 규격이 바뀐 것이 아니다** — 판을 올리지 않았다.
[Phase 140](phase_140.md)<!--r174436630855--> 과 같은 형태다.

### 어떻게 드러났나

317차가 작업 폴더 없이 끝나는 작업이라 「경위」를 그 설계의 변경이력에 두었다.
**규격대로 적었는데 검사가 울었다** — 잠복이 아니라 **첫 사용에서 바로** 나왔다.

이 저장소에 한 파일형 변경이력이 **다섯** 있다
(`documentation_system` · `Project_Task` · `SDD/rule_monitoring` · `SDD/typed_manifest` · `SyRS`).
그중 어느 것을 경위로 걸어도 같은 일이 났을 것이다.

### 시험

| 무엇 | 값 |
|---|---|
| 더한 시험 | **2** — 날짜 불릿 갈래 · 항목 파일 「경위」 행 갈래 |
| 전체 | **882 통과 · 1 xfail** |
| `검사 D5` | **27 → 26** — 늘어난 한 건이 사라졌다 |

**두 갈래 다 시험한 이유**는 `검사 D5` 가 순회를 둘 갖기 때문이다 —
옛 인라인 형태(날짜 불릿)와 폴더형(항목 파일)이고, `_has_trace()` 를 **둘 다** 쓴다.
