---
type: work_plan
updated: 2026-08-18
status: closed
tag: t755171840833
source:
  - profiles/workspace/CLAUDE.template.md
  - profiles/claude/output-styles/readable-explanatory.md
  - scripts/check_docs.py
---

# `ADR` 표지 + `검사 R2` 를 skills 축으로 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **변경 대상** | `profiles/workspace/` · `profiles/claude/` · `scripts/check_docs.py` · `tests/` |
| **진척** | [work_task.md](work_task.md)<!--r903736174087--> · 결과는 `walkthrough.md`(마감 때) |
| **작성자** | Claude (Opus 5, 1M context) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🔴 **가장 자주 틀리는 곳** · 🟢 **끝남·통과** · ⬜ **아직** — 상태 표시 전용

---

## 1. 배경 — 둘 다 「조용한 결함」이다

**(1) 표지 사전에 `ADR` 이 없다.**
`검사 R1` 이 인정하는 것은 여덟 낱말뿐이라 `ADR-DS-0001 §9.5`[ADR-DS-0001](../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 가 걸린다.
[ADR-DS-0001](../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 은 **식별자 자체가 종류를 말하는데도** 그렇다.

**(2) `검사 R2` 가 skills 축에서 꺼져 있다.**
진입점을 `root/<축>/documentation_system/README.md` 로 찾는데 `skills/` 에는 없어
*"대상을 못 찾으면 판정하지 않는다"* 는 방침대로 조용히 꺼진다.
`SKILL.md` 의 체계 절 참조 **126건**이 절 실재 검사를 전혀 못 받고 있다.

## 2. 실측 — 착수 전에 쟀다

| 무엇 | 결과 |
|---|---|
| `R2` 를 skills 축에서 켜면 | **0건** — 현재 위반 없음 |
| 심은 결함(`체계 §5.99`) | 🟢 `skills/doc-trace/SKILL.md` 에서 **잡힌다** |
| `ADR` 을 표지에 넣으면 R1 | 45 → **45** · skills 축 22 → **22** |
| `99_appendix_a.md` 제목을 되돌리면 | `ADR` 없이 **1건** → 있으면 **0건** |

**오늘의 경고는 하나도 줄지 않는다.** 지금 걸린 45건에 `ADR` 관련이 없는 것은
**어제 링크 면제로 우회했기 때문**이다.

**우회한 흔적은 검사에 남지 않는다** — 제목에서 `§9.5` 를 떼어 본문으로 내린 것도,
한 문장을 두 줄로 쪼갠 것도 검사기 눈에는 「통과」다.
**규칙의 gap 은 그것을 피해 간 사람의 수고로 메워지고, 그 수고는 계측되지 않는다.**

그래서 이 작업의 성과는 건수가 아니라 **되돌린 제목 하나가 통과하는 것**으로 증명된다.

## 3. 조율표 — 이 작업의 자리

| Phase | 무엇 | 자리 |
|---|---|---|
| A | 표지 사전 둘 — `profiles/` | [`profile_bootstrap`](../../Implementation/deploy/profile_bootstrap/feature_task.md)<!--r444593284832--> |
| B | `SECTION_MARKS` · `_ref_targets` · 시험 넷 | [`doc_checker`](../../Implementation/rule_monitoring/doc_checker/feature_task.md)<!--r344324237103--> |
| C | 우회 되돌리기 · 검증 · 마감 | 여기(이 폴더) |

## 4. A단 — 규칙(SSOT)

표지 사전이 **두 파일**에 있고 둘 다 「여덟 낱말로 고정」이라 적혀 있다.

| 파일 | 자리 |
|---|---|
| `profiles/workspace/CLAUDE.template.md` | 148행 「다른 문서의 절」 |
| `profiles/claude/output-styles/readable-explanatory.md` | 90행 표 · 96행 「여덟 낱말」 |

**마커 안을 직접 고치지 않는다** — 작업공간 `CLAUDE.md`·`GEMINI.md` 는 산출물이다.
**부트스트랩 재실행은 사용자가 한다**(`install/bootstrap_profile.ps1`).

## 5. B단 — 검사 둘

### 5.1 `ADR` 을 표지로 인정

`check_docs.py` 의 `SECTION_MARKS` 에 한 낱말을 더한다.
**`check_answer.py` 는 고칠 것이 없다** — 그 상수를 import 해 쓴다(지표 정본은 저쪽이다).

### 5.2 `검사 R2` 를 skills 축에서 켠다

`_ref_targets` 의 진입점을 못 찾으면 **`documents/` 를 한 번 더 본다.**
「대상을 못 찾으면 판정하지 않는다」는 방침은 그대로 두고, 포기 전에 한 자리를 더한다.

### 5.3 시험 넷

| # | 무엇 |
|:-:|---|
| 1 | `ADR-DS-0001 §9.5`[ADR-DS-0001](../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 가 **통과**한다 |
| 2 | `§9.5` 홀로는 **여전히 걸린다** |
| 3 | skills 축에서 없는 절이 **잡힌다** |
| 4 | 체계 문서가 없는 저장소는 **조용하다** |

**4번이 핵심이다** — fallback 이 「체계를 안 쓰는 저장소」까지 울게 만들면
[체계 §7]<!--r276227597986--> 이 경고한 **경보 피로**가 그대로 돌아온다.

## 6. C단 — 우회 되돌리기

| 자리 | 무엇 |
|---|---|
| `99_appendix_a.md` 제목 | `(ADR-DS-0001 §9.5 적용)`[ADR-DS-0001](../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 으로 되돌린다 |
| `10_adoption.md:35` | 덧붙인 링크 줄을 남길지 **읽어 보고 정한다** |

## 7. 검증

| # | 무엇 | 판정 |
|:-:|---|---|
| V1 | 되돌린 제목이 통과 | `R1` 이 그 줄을 안 잡는다 |
| V2 | 표지가 다른 것을 안 덮음 | `§9.5` 홀로는 걸린다 |
| V3 | `R2` 가 skills 를 본다 | 심은 결함으로 |
| V4 | 퇴행 없음 | 경고 총량이 늘지 않는다 |
| V5 | 회귀 | 시험 472 · 변이 18 |

## 8. 되돌리기

**git 이다.** A·B·C 를 단별로 커밋한다.
**A단은 사용자 손이 낀다** — 부트스트랩을 돌린 뒤에야 작업공간에 반영된다.

## 9. 범위 밖

| 무엇 | 왜 |
|---|---|
| `검사 R2` 의 `REF_SEC` 에 `ADR` 추가 | ADR 은 **파일이 여럿**이라 대상 파일 찾기가 별개 문제다 |
| `LOOKBACK` 값 조정 | 16자면 `ADR-DS-0001 §9.5`[ADR-DS-0001](../../documentation_system/Decisions/ADR-DS-0001_reject_summary_layer.md)<!--r378432267566--> 가 든다 — 건드릴 이유가 없다 |
| `SKILL.md` 이름 동기화 | **예정 78** |

---

## 변경이력

- **2026-08-18** — 착수. 두 결함은 [199차 마감](../tag_alias_bulk/walkthrough.md)<!--r769471935945--> 뒤
  `SKILL.md` 참조 방식을 분석하다 나왔다.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 표지 사전 | `R1` 이 인정하는 낱말의 고정 목록. 규칙이 정하고 검사가 잰다 |
| 면제(우회) | 규칙을 통과한 게 아니라 예외 조항에 걸려 안 잡히는 상태 |
| fallback | 첫 자리에서 못 찾았을 때 한 번 더 볼 자리 |
| 조용히 꺼짐 | 대상을 못 찾아 검사가 판정을 포기하는 것. 통과와 구별되지 않는다 |
| 경보 피로 | 경고가 쌓여 아무도 보지 않게 되는 상태 |
| 퇴행(regression) | 고치면서 멀쩡하던 것이 망가지는 일 |
| 마커 구간 | 남의 설정 파일에 우리 블록만 끼워 넣는 구역. 직접 고치면 덮인다(overwrite) |
