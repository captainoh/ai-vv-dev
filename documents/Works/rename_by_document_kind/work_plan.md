---
type: work_plan
updated: 2026-08-16
status: closed
tag: t757328101927
source:
  - documents/documentation_system/050_format.md
  - scripts/check_docs.py
  - scripts/relink_docs.py
---

# 문서 종류에 맞춘 파일·폴더 개명 — 계획

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| 무엇 | `type` 24개가 문서 이름 하나씩에 대응하도록 실물을 개명한다 |
| 왜 | A안의 전제가 «이름 하나 = 값 하나» 인데 실물이 아직 옛 이름이다([체계 §5.2.0]<!--r227778700382-->) |
| 변경 대상 | 저장소 셋 · 파일 260 · 폴더 30 · 링크 1,216 |
| 되는 항목 | `Project_Task.md` 예정 52 |
| 상위 링크가 없는 이유 | 문서 체계를 **이행하는** 것이 아니라 그 규격에 실물을 맞추는 **개발 절차** 작업이다([체계 §5.9]<!--r333758366061-->) |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **통과·되고 있음** · ⚠ **주의** — 상태 표시 전용

---

## 1. 배경

체계 `v8.58`~`v8.62` 가 `type` 을 **문서 종류**로 정했다.
그 규격의 전제는 *"`type` 은 문서명으로 바로 대조할 수 있다"* 인데,
**실물 이름이 아직 옛 것이라 그 전제가 성립하지 않는다.**

| 옛 이름 | 새 이름 | 자리 |
|---|---|---|
| `implementation_plan.md` | `feature_plan.md` | `Implementation/` |
| `implementation_plan.md` | `work_plan.md` | `Works/` |
| `Work_Task.md` · `Work_Task/` | `feature_task.md` · `feature_task/` | `Implementation/` |
| `Work_Task.md` | `work_task.md` | `Works/` |
| `Unit_Task.md` · `Unit_Task/` | `module_task.md` · `module_task/` | 흡수 Unit |
| `System_Design/` | `SDD/` | 모든 저장소 |

**`SyRS` 는 그대로 둔다** — `SRS`(소프트웨어 요구)와 다른 표준 약어다.
**폴더 소문자 통일은 철회했다.**

## 2. 범위

**실측(2026-08-16 · 실행 결과)** — 착수 시 추정은 파일 260·폴더 30 이었다.

| 저장소 | 파일 | 폴더 | 링크 |
|---|---:|---:|---:|
| `ai_agent_skills` | 158 | 15 | 1,137 |
| `triangle_game`(세 루트) | 66 | 12 | 353 |
| `md_to_video` | 37 | 3 | 88 |

`triangle_game` 은 **문서 루트가 셋**이다 — top · `backend/documents` · `hosting/documents`.
뒤의 둘은 **subtree prefix** 라 원 저장소로 **push-back** 해야 한다.

| 포함 | 제외 |
|---|---|
| 파일·폴더 개명 · 링크 보수 · 코드 관용과 회수 · skill | 박제 문서의 평문 — 그때의 서술이다([체계 §6.2.1]<!--r827212297369-->) |
| subtree 둘의 push-back | `SyRS` 개명 · 폴더 소문자 통일 |

## 3. 설계 판단 — 왜 3단인가

**코드는 하나이고 저장소가 셋이다.**

| 순서 | 무슨 일이 나나 |
|---|---|
| 코드 먼저 | 아직 안 고친 저장소가 즉시 깨진다 |
| 개명 먼저 | 코드가 옛 이름을 찾아 검사가 깨진다 |

| 단 | 무엇 | 끝나면 |
|:--:|---|---|
| 1 | 코드·계약이 두 이름을 다 받는다 | 어느 저장소든 통과 |
| 2 | 저장소 셋을 차례로 개명 + 링크 보수 | 중간에 멈춰도 안전 |
| 3 | 옛 이름 회수 · `skill` 을 새 이름으로 | 규격 하나로 수렴 |

**`skill` 이 3단에 있는 이유** — 세 저장소가 다 읽으므로
개명이 덜 끝난 동안 새 이름을 말하면 **누군가에게는 틀린 지시**가 된다.

## 4. 조율표 — 이 작업의 자리

| Phase | 무엇 | 자리 |
|:---:|------|------|
| A | 코드 관용 → 회수 · 회귀 시험 | [`doc_checker` Phase 90](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_90.md)<!--r896181039503--> |
| B | 변경 계약 2건 | [`relation_checkers` Phase 85](../../Implementation/rule_monitoring/relation_checkers/feature_task/phase_85.md)<!--r705568368626--> |
| C | `skill` 5건 — 3단에서 | [`doc_procedure` Phase 08](../../Implementation/skills/doc_procedure/feature_task/phase_08.md)<!--r316069218889--> |
| D | `ai_agent_skills/documents` | 여기(이 폴더) |
| E | `triangle_game` — top · prefix · push-back | 여기 |
| F | `md_to_video` | 여기 |
| G | 체계 규칙 파일의 평문 — 3단에서 | 여기 |

**G 가 3단인 이유는 C 와 같다** — push-back 전에는 `supabase2`·`firebase_proj` 를
**단독으로 여는 사람**에게 옛 이름이 그대로다. 규격이 새 이름만 말하면 그쪽에 틀린 지시가 된다.
**변경이력 구역은 대상이 아니다** — 그때의 서술이다([체계 §6.2.1]<!--r827212297369-->).

## 5. 검증 계획

| # | 항목 | 통과 기준 |
|:-:|------|-----------|
| V1 | 깨진 링크 | `검사 E3` 0건 — 세 저장소 |
| V2 | 과도기 | 1단 뒤 셋이 전부 `check_all` 통과 |
| V3 | 회귀 시험 | 314건 + 관용 시험 6건 |
| V4 | 옛 이름 잔재 | 살아 있는 문서에 0건(박제 제외) |
| V5 | 대소문자 | `work_task.md` 77건이 rename 으로 보인다 |
| V6 | 회수 | 3단 뒤 옛 이름을 넣으면 `검사 L4` 가 잡는다 |
| V7 | `subtree split` | rename 이 rename 으로 나간다 |
| V9 | 다중 루트 | `--all-roots` 가 세 루트 전부 0건 |

**V1 이 판정선 · V6 가 마감선**이다.

## 6. 되돌리기

- 1단은 **넓히기만** 하므로 되돌려도 기존 동작이 남는다.
- 2단은 `git mv` 와 텍스트 치환 — **커밋 단위로 되돌린다.**
- **되돌릴 수 없는 지점은 `work_task.md` 77건**이다(대소문자만 바뀐다).
  `core.ignorecase=true` 라 **2단계 `git mv`** 를 쓴다.

## 변경이력

- **2026-08-16 (2차)** — 추정 수치를 **실측으로 교체**했다(§2·§5).
  착수 시 추정 파일 260 · 폴더 30 이었고 실제는 **파일 261 · 폴더 30 · 링크 1,578** 이다.
  🔴 **`triangle_game` 만 어긋났다** — 세 루트를 따로 세면서 폴더 하나를 겹쳐 셌다(count).
  `Phase G`(체계 규칙 파일 평문)를 조율표에 **더했다** — 착수 때 세지 않은 자리다.

- **2026-08-16** — 최초 작성.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 과도기 관용 | 옛 이름과 새 이름을 둘 다 받는 기간 |
| 회수 | 관용을 걷어 새 규격 하나로 수렴시키는 단계 |
| push-back | subtree prefix 의 변경을 원 저장소로 되돌려 보내는 것 |
| 링크 보수 | 박제 문서에서 링크 대상만 바꾸는 것. 정정이 아니다 |
| `core.ignorecase` | git 이 대소문자를 구별하지 않는 설정. Windows 기본값 `true` |
