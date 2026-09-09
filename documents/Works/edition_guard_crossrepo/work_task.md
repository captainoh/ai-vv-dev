---
type: work_task
updated: 2026-09-07
status: closed
tag: t133287511035
---

# 진척 — 왕복 앞의 규격버전 견주기

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획** | [work_plan.md](work_plan.md)<!--r487308648506--> |
| **현재** | 🟢 **완료** — 세 단 |

> **이 문서가 쓰는 기호**([체계 §1.2]<!--r786734686802-->): 🟢 **끝남** · 🟡 **진행 중** · ⬜ **아직**

---

## A단 — 다섯 자리에 규격버전을 심는다 🟢

- [x] `triangle_game` · `backend` · `hosting`
- [x] `supabase2` · `firebase_proj`
- [x] 값은 **`v8.188`** — 기존 열쇠는 보존됐다(`triangle_game` 의 `ref_marks` 확인)

## B단 — `Test-EditionMatch` 🟢

- [x] `tools/edition_lib.ps1`(순수 함수) + `sync_subtree.ps1`(가드)
- [x] `Invoke-Push`·`Invoke-Pull` 은 멈추고 `Show-Status` 는 보여만 준다
- [x] 시험 **15**개 — `tools/test_edition_lib.ps1`
- [x] 실물 확인 — `backend`·`hosting` 둘 다 「모름」으로 멈춘다(원격에 값이 아직 없다)

## C단 — 마감 🟢

- [x] `triangle_game` 완료 항목 등재
- [x] Feature Phase 3 (`phase_03.md`) · `walkthrough`
- [x] 원 저장소 둘의 `.doccheck.json` 커밋·푸시 — **양쪽이 `v8.188` 로 일치**함을 확인했다

---

## 변경이력

- **2026-09-07 (3차)** — C단을 마쳤다. 원격 양쪽이 `v8.188` 로 일치해
  가드가 통과 갈래로 들어섰다.

- **2026-09-07 (2차)** — A·B단을 마쳤다. 🔴 **PowerShell 에 docstring 이 없어**
  `"""…"""` 가 반환값에 섞였다 — 시험 15개가 전부 깨져 드러났다.
  곁가지 하나를 함께 고쳤다 — `harvest_glossary.py` 가 옛 이름 `98_glossary.md` 를
  박고 있어 생성물이 `검사 E3` 오류를 내고 있었다.

- **2026-09-07** — 착수.

---

## 용어 요약표

| 용어 | 쉬운 설명 |
|---|---|
| 단(段) | 조율형에서 **자리가 다른** 작업 묶음. Phase 와 다르다 |
| 모름 | 값이 없어 **판정할 수 없는** 상태 |
