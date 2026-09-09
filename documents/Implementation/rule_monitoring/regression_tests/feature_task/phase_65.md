---
type: phase
updated: 2026-08-28
status: closed
tag: t994921041404
---

## Phase 65 — `검사 R4` 의 대조군을 여덟 개 깔았다 🟢 (2026-08-28)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `tests/test_check_r4.py` — 본 시험 5 · 대조군 8 |
| **경위** | [`doc_symbol_liveness`](../../../../Works/doc_symbol_liveness/work_plan.md)<!--r860044662276--> — **Phase D** |

> **이 문서가 쓰는 기호**([체계 §1.2](../../../../documentation_system/010_notation.md)<!--r786734686802-->):
> 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남**

---

### 1. 대조군이 본 시험보다 많다

이 검사는 **안 걸려야 하는 것**이 훨씬 넓다. 지적 하나를 얻으려고 512건을 흘렸다면
검사가 아니라 소음이므로, 「침묵하는가」를 본 시험만큼 잰다.

| 대조군 | 무엇을 지키나 |
|---|---|
| 파일 이름 꼴 | `check_all`·`md_to_video` — 512건의 정체 |
| 표준 라이브러리 | `Path` 의 읽기·쓰기 메서드 |
| 변경이력 구역 · 박제 · 펜스 | 역사 서술과 그때의 사실 |
| `tests/` helper | `R3` 과 축이 반대인 자리 |
| 아는 언어가 있을 때 | `check_lang_coverage` 가 조용한가 |

### 2. 🔴 「선언 ≠ 언급」을 시험이 못 박는다

`test_declaration_not_mention` 은 주석에 *「`GONE_X` 를 지웠다」* 를 심고
문서가 그 이름을 쓰면 **여전히 지적이 나는지** 본다.

**이 한 갈래가 뒤집히면 검사가 통째로 침묵한다** — 실물 SKILL_REF·TAG_NEST 가
정확히 그 꼴이었다.

### 3. `.ps1` 을 읽는지 잰다

`test_powershell_is_read` 는 `install/` 에 `.ps1` 하나만 두고
`source_files()` 가 그것을 돌려주는지 본다. **`install/` 이 그래서 안 보였다.**

### 4. 결과

전체 **916 통과 · 1 xfail**.
