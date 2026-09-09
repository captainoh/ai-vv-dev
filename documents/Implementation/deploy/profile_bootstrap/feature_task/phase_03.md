---
type: phase
updated: 2026-08-18
status: closed
tag: t885599444686
---

## Phase 03 — 표지 사전에 `ADR` 을 열었다 🟢 (2026-08-18)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `profiles/workspace/CLAUDE.template.md` · `profiles/claude/output-styles/readable-explanatory.md` |
| **계기** | 조율형 [`adr_section_marker`](../../../../Works/adr_section_marker/work_plan.md)<!--r755171840833--> — **Phase A** |
| **성격** | 배포는 **사용자 손**이다 — `bootstrap_profile.ps1` 을 돌려야 작업공간에 든다 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **통과** — 상태 표시 전용

---

### 한 것

- [x] 표지 사전 표에 `ADR-DS-0001 §9.5`[ADR-DS-0001](../../../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 예시 — **두 파일 모두**
- [x] 「표지는 **여덟** 낱말로 고정」 → **아홉**, 목록에 `ADR`

### 왜 여덟이 부족했나

`검사 R1` 이 인정하는 낱말에 `ADR` 이 없어 `ADR-DS-0001 §9.5`[ADR-DS-0001](../../../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 가 걸린다 —
**식별자 자체가 종류를 말하는데도** 그렇다.

지금은 **링크 면제로 우회**하고 있다(`](….md)` 가 앞에 오면 통과).
그래서 링크를 못 쓰는 자리에서는 쓸 수 없다 — **제목**(이 저장소는 제목 링크 선례가 0건) ·
코드 블록 · 한 줄에 `§` 번호가 둘일 때.

### 사전이 두 파일에 있는 이유

| 파일 | 왜 |
|---|---|
| `CLAUDE.template.md` | 작업공간 `CLAUDE.md`·`GEMINI.md` 의 **SSOT** |
| `readable-explanatory.md` | harness 가 **매 턴** 되돌려주는 자리 |

**`CLAUDE.md` 는 세션 시작에 한 번뿐**이라 형식 규칙을 출력 스타일에 두었다(2026-07-31 실측).
그래서 같은 사전이 두 곳에 있고, **한쪽만 고치면 갈라진다.**

### 검사는 B단이다

`scripts/check_docs.py` 의 `SECTION_MARKS` 는 [`doc_checker`](../../../rule_monitoring/doc_checker/feature_task.md)<!--r344324237103--> 가 받는다.
**규칙이 먼저고 검사가 뒤다** — 순서를 뒤집으면 검사가 규칙보다 넓어진다.
