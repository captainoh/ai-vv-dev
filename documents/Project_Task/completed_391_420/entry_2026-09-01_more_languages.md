---
type: completed_entry
updated: 2026-09-01
status: reviewed
tag: t984387119908
---

# 397차 — dart · sql · js · html 을 아는 언어로 더했다 (2026-09-01)

<!--tag:head_table-->
| 항목 | 내용 |
|------|------|
| **구간** | [391~420차](../completed_391_420.md)<!--r479231018917--> |
| **경위** | [Phase 185](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_185.md)<!--r547809194316--> |
| **대기열** | 예정 `Q-182` 를 이 항목으로 닫았다 — 닻을 승계했다 |
| **성격** | 그때의 사실이다. 날짜·수치·판정을 뒤에 고치지 않는다 |

---

> **이 문서가 쓰는 기호**([체계 §1.2](../../documentation_system/010_notation.md)<!--r786734686802-->):
> **가장 자주 틀리는 곳** 은 🔴 · **되고 있음** 은 🟢

## 🔴 `src_dirs` 와 «짝» 이었다

어제 연 `src_dirs` 만으로는 **더 나빠진다.** 폴더는 찾는데 그 안 파일을 읽을 줄 몰라
심볼이 0이 되고, 문서가 부르는 **모든 이름이 「없다」** 가 된다.

| 저장소 | `src_dirs` 만 | 언어를 더한 뒤 |
|---|--:|--:|
| `triangle_game` | **336** | **231** |
| `supabase2` | **27** | **17** |
| `md_to_video` | 95 | **80** |

**세는 규칙**: `check_docs.py --root <저장소>` 의 `R4` 발생 건수.
앞 둘은 `src_dirs` 를 **임시로** 주고 쟀다 — 그 저장소에 설정을 두지 않았다.

**조용하던 것이 「깨끗함」이 아니었다** — `triangle_game` 의 `R4` 1건은
고쳐져서가 아니라 **거의 아무것도 안 봐서**였다.

## 무엇을 더했나

| 언어 | 잡는 것 |
|---|---|
| `dart` | `class X` · `final/const/var x =` · `void f(` |
| `sql` | `CREATE TABLE/VIEW/FUNCTION/…` — 대소문자를 안 가린다 |
| `javascript` | `function x` · `const/let x =` · `class X` |
| **`html`** | 🔴 **`<script>` 를 뽑아 js 규칙으로** 읽는다 |

**`html` 이 [Phase 184](../../Implementation/rule_monitoring/doc_checker/feature_task/phase_184.md)<!--r132092577132--> 를 요구한 자리다** —
선언이 없어 정규식으로 표현할 수 없고 **절차**가 필요하다. js 규칙을 **빌려 쓴다**.

## 좁게 시작했다 — 남은 오탐은 그 대가다

`md_to_video` 를 고유 심볼로 재면 이렇다.

| 시점 | 고유 심볼 | 그중 실재(= 오탐) |
|---|--:|--:|
| `src_dirs` 전 | 76 | **66** |
| `src_dirs` 후 | 39 | 29 |
| **언어를 더한 뒤** | **32** | **22** |

**진짜 없는 이름은 10건 그대로다** — 줄어든 것은 전부 오탐이다.
남은 22건은 정규식이 좁아서이고, 넓히면 **놓침**이 는다.

## 곁가지

🔴 시험 하나가 `dart` 를 «모르는 언어» 예로 쓰고 있어 깨졌다 — **결함이 아니라 예시가 낡은 것**이다.
`.rb` 로 바꿨다. **언어를 더할 때마다 그 자리를 본다.**

`pytest tests` **1,080 passed · 1 xfailed**.
