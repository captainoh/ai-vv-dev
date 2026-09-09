---
type: work_task
updated: 2026-08-29
status: closed
tag: t407222356516
---

# 「언제 부르나」 채우기 — 진척

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **계획서** | [work_plan.md](work_plan.md)<!--r895709626405--> |
| **보고서** | [walkthrough.md](walkthrough.md)<!--r755058214479--> |
| **성격** | **누적** — 기존 줄을 고치지 않는다 |

---

## 단계

- [x] A — `doc-place` · `doc-verify` → [Phase 172](../../Implementation/skills/doc_procedure/feature_task/phase_172.md)<!--r662082184273-->
- [x] B — `subtree-absorb` → [Phase 4](../../Implementation/skills/repo_ops/feature_task/phase_04.md)<!--r705800297323-->
- [x] C — `pandoc-slide-optimizer`(+ 용어표) → [Phase 2](../../Implementation/skills/pandoc_slide/feature_task/phase_02.md)<!--r713997099606-->
- [x] D — `change-contract` — 아래 §D
- [x] E — 계측기에 열 하나 — 아래 §E
- [x] 검증 · 등재

## D — `change-contract` (Feature 없는 몫)

번호가 없는 문서라 **맨 앞에 `## 언제 부르나`** 를 두었다. 뒤 절은 그대로다.

**경계가 이 skill 의 핵심이다** — *「규칙을 미리 채우고 싶을 때는 부르지 않는다」*.
상상으로 늘리면 노이즈가 되고, 노이즈가 되는 순간 장치가 죽는다.

## E — 계측기에 열 하나

`count_skill_spec.py` 에 **`언제`** 열을 더했고, 같은 자리에서 **영어 `Glossary`** 도 읽게 했다.

| 무엇 | 값 |
|---|---|
| 절 제목만 본다 | 본문 산문이 그 낱말을 설명해도 안 센다 |
| 받는 표기 | `언제 부르나`·`언제 쓰나`·`When to Use`·`When to Call` |
| 앞 번호 허용 | `## 0.`·`## 1.` 이 섞여 있어 `[0-9.]*` 를 둔다 |

## 결과 (2026-08-29)

| 요구 | 전 | 후 |
|---|---:|---:|
| 「언제 부르나」 | 8 / 15 | **15 / 16** |
| 용어표 | 11 / 15 | **13 / 16** |

**남은 `·` 는 전부 판정이 끝난 것이다** — `pilot-hello`(영구 면제) · `wiki-*` 둘(보류).

## 변경이력

- **2026-08-29** — 착수 · 같은 날 마감. 다섯을 채우고 계측기에 열을 더했다.

## 용어 요약표

| 용어 | 쉬운 설명 |
|------|-----------|
| 누적 | 새 항목만 더하고 **기존 줄은 고치지 않는** 수명주기 |
