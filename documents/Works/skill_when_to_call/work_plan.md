---
type: work_plan
updated: 2026-08-29
status: closed
tag: t895709626405
---

# 「언제 부르나」를 다섯 skill 본문에 채운다 — 계획

| 항목 | 내용 |
|------|------|
| **무엇인가** | 규격이 요구하는 본문 셋 중 「언제 부르나」가 **8/15** 에 그쳤다. 실물을 채운다 |
| **상위** | [skill_layer_design](../../SDD/skill_layer_design.md)<!--r455557823047--> §1.1 이행 · [SR-36]<!--r819939602229--> |
| **성격** | **조율형** — 몫이 세 Feature 와 Feature 없는 곳 하나로 갈린다([체계 §3.8.8]<!--r135776853986-->) |
| **근거 조사** | [`skill_spec_conformance`](../../Analysis/skill_spec_conformance.md)<!--r266233974930--> — 박제 |
| **진척** | [work_task.md](work_task.md)<!--r407222356516--> |

> **이 문서가 쓰는 기호**([체계 §0.2](../../documentation_system/00_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음·통과** 는 🟢

---

## 1. 왜 조율형인가

다섯이 **세 묶음**에 흩어져 있고 하나는 **Feature 가 없다**([skill_layer_design](../../SDD/skill_layer_design.md)<!--r455557823047--> §2).

| skill | 묶음 | 자리 |
|---|---|---|
| `doc-place` · `doc-verify` | 문서 절차 | `doc_procedure` |
| `subtree-absorb` | 저장소 운용 | `repo_ops` |
| `pandoc-slide-optimizer` | 변환 | `pandoc_slide` |
| `change-contract` | 문서 도구 | **없다** — 이 문서가 직접 받는다 |

**`change-contract` 를 위해 Feature 를 열지 않는다** — 절 하나를 더하는 일이 그 근거가 되지 않고,
[체계 §1.1]<!--r675127520621--> 이 빈 폴더를 금지한다.

## 2. 조율표

| Phase | 무엇 | 자리 |
|---|---|---|
| A | `doc-place` · `doc-verify` | [`doc_procedure` Phase 172](../../Implementation/Skills/doc_procedure/feature_task/phase_172.md)<!--r662082184273--> |
| B | `subtree-absorb` | [`repo_ops` Phase 4](../../Implementation/Skills/repo_ops/feature_task/phase_04.md)<!--r705800297323--> |
| C | `pandoc-slide-optimizer` | [`pandoc_slide` Phase 2](../../Implementation/Skills/pandoc_slide/feature_task/phase_02.md)<!--r713997099606--> |
| D | `change-contract` | **이 폴더** — §5 |
| E | 계측기에 열 하나 | 이 폴더 — §6 |

## 3. 🔴 무엇을 쓰나 — `description` 을 베끼지 않는다

베끼면 **한 파일 안에 같은 표가 둘**이 되어 한쪽이 낡는다.

| 자리 | 답하는 것 | 언제 읽히나 |
|---|---|---|
| `description` | *「부를까 말까」* | 부르기 **전** |
| **본문 「언제 부르나」** | *「불렀다 — 어디부터 읽나」* | 부른 **뒤** |

**본보기는 [`doc-work`](../../../skills/doc-work/SKILL.md) §0 이다** — 시점마다 **어느 절로 가는지**를 준다.
그래서 이 절은 트리거 목록이 아니라 **지도**다.

```markdown
## 0. 언제 부르나

| 시점 | 무엇을 하나 |
|---|---|
| <실제 트리거> | §N 부터 |

**부르지 않아도 되는 때** — <경계 한 줄>
```

## 4. 절 번호를 어떻게 두나

| skill | 지금 첫 절 | 새 절 |
|---|---|---|
| `doc-place` | `## 0. 먼저 —` | `## 0.` 로 넣고 기존을 `## 0.1` 로 |
| `doc-verify` | `## 1. 실행` | `## 0.` 신설 — 뒤 번호는 그대로 |
| `subtree-absorb` | `## 0. 착수 전에` | `## 0.` 로 넣고 기존을 `## 0.1` 로 |
| `change-contract` | `## 왜 필요한가` | **번호가 없는 문서** — 맨 앞에 `## 언제 부르나` |
| `pandoc-slide-optimizer` | `## Overview` | `## When to Use` — **영어 문서**다 |

**번호를 미는 것은 `doc-place`·`subtree-absorb` 둘뿐이다.** 뒤 절이 밀리면
그 번호로 인용한 곳이 죽는다 — **`0.1` 로 내려 뒤를 건드리지 않는다.**

## 5. `change-contract` — Feature 없는 몫

이 폴더가 직접 받는다. 진척은 [work_task.md](work_task.md)<!--r407222356516--> 가 갖는다.

## 6. 되풀이를 막는다 — 계측기에 열 하나

`count_skill_spec.py` 는 배너·용어표·밖 정본·`version` 넷을 세고 **「언제 부르나」는 안 센다.**
그래서 8/15 인 것을 손으로 알았다.

| 강제력 | 이번 안 |
|---|---|
| 파생 | 불가 — 문장이라 생성 못 한다 |
| **가드** | **계측기에 열 하나** ← 택한다 |
| 체크리스트 | 이미 `SDD` §1.1 에 있었고 그것만으로 8/15 였다 |

**`검사 D` 코드로 올리지 않는다** — 절 제목 표기가 skill 마다 달라 정규식이 곧 오탐을 낸다.
계측기는 **보고만** 하므로 그 위험이 없다. 표기가 모이면 그때 올린다.

## 7. 함께 닫는 것 하나

`pandoc-slide-optimizer` 는 **용어 요약표도 없다**([조사 §4](../../Analysis/skill_spec_conformance.md)<!--r266233974930-->).
그 파일을 여는 김에 함께 넣는다([체계 §5.4]<!--r612884306329--> 손댈 때 함께).

## 8. 안 하는 것

| 무엇 | 왜 |
|---|---|
| 사슬 문서 신설 | `SR-36` 과 `SDD` §1.1 의 **이행**이다 — 새 약속이 아니다 |
| `wiki-*` 둘 | **보류**다(2026-08-28 사용자 결정) — 정본이 동결이다 |
| `pilot-hello` | **영구 면제**([ADR-0010](../../Decisions/0010_pilot_hello_spec_exemption.md)<!--r340398109046-->) |
| 규격을 고치기 | 사용자가 **실물을 채우는** 쪽으로 정했다 |

## 변경이력

- **2026-08-29** — 신설.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 조율형 | 한 작업의 몫이 **여러 자리로 갈릴 때** 만드는 조율 문서 |
| 묶음 | 함께 바뀌는 skill 끼리 묶은 단위. 구현 Feature 의 단위이기도 하다 |
| 강제력 사다리 | 파생 > 가드 > 체크리스트. 위쪽일수록 사람이 안 지켜도 안전하다 |
| 이행 작업 | 이미 있는 요구·규격을 **만족시키는** 작업. 새 요구를 세우지 않는다 |
